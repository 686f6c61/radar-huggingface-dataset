# nahcmon/Qwen4-35B-A3B-fast-GGUF

## Resumen

Qwen4-35B-A3B-fast-GGUF es una cuantización GPTQ en formato GGUF del modelo Qwen4-35B-A3B, publicada por el usuario nahcmon. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen, con capacidades multimodales (vision) y una arquitectura que combina atención dispersa con un indexador de routing top-8. Esta ficha describe la cuantización, no el modelo original, y por tanto los datos de arquitectura y entrenamiento del modelo base se indican como no disponibles cuando no aparecen en la información proporcionada.

El interés de esta publicación no es el modelo en sí, sino el trabajo de ingeniería alrededor de la cuantización: el autor afirma haber obtenido un KLD (divergencia KL) inferior al de la cuantización UD-Q4_K_XL de Unsloth con un tamaño similar, y ofrece un modo "Original" con dos planos de activación que se acerca más al modelo en precisión flotante que una ejecución Q8_0 estándar de llama.cpp. Además, incluye un launcher que permite ejecutar el modelo en una GPU de 12 GB (RTX 3080 Ti) manteniendo los expertos en RAM del sistema y una caché parcial en VRAM.

La relevancia práctica reside en la combinación de modos de ejecución (Fast, Fast + DFlash2, Quality y Original) con decodificación especulativa y soporte de entrada de imágenes, lo que permite desplegar un modelo de 35B totales con 3B activos en hardware de consumo. El repositorio ocupa 55,6 GB e incluye los ficheros de pesos, el drafter especulativo y la documentación de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con routing top-8 y atención dispersa con indexador; multimodal (vision). Detalle completo de la arquitectura del modelo base no disponible |
| Parametros totales | 35B (modelo base); el campo safetensors del repo indica 395.158.784, cifra que no coincide con el nombre del modelo y que probablemente corresponde a un subconjunto de tensores |
| Parametros activos | 3B (según el nombre del modelo, A3B) |
| Longitud de contexto | Hasta 128k en modo Quality; 96k en modo Fast; 64k en modos Fast + DFlash2 y Original |
| Tipos de cuantizacion | GGUF con tipos mixtos: Q4_K / Q5_K / Q6_K para expertos, Q8_0 para el resto; fichero Original con expertos Q6_K y resto Q8_0; drafter en Q5_K_M; tabla de tokens Q8_0 reutilizada de Unsloth |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dividido en ficheros de 25,1 GB y 30,2 GB, más drafter de 0,29 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, según el nombre del modelo. La información proporcionada menciona componentes concretos: routing top-8, un indexador de atención dispersa (sparse-attention indexer), capas GDN, mezcladores de hiperconexión (hyper-connection mixers), router, experto compartido y embeddings. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El trabajo de cuantización descrito en la model card es el siguiente: los expertos se cuantizan con GPTQ procesando bloques de 256 columnas con compensación de error, usando la covarianza de entrada real de cada experto registrada con `llama-imatrix`. Se mantienen los mismos tipos Q4_K / Q5_K / Q6_K que UD-Q4_K_XL, con una reducción declarada de aproximadamente el 20 % en el error de salida por experto. Los tensores no expertos (atención, GDN, mezcladores de hiperconexión, router, experto compartido, embeddings) se tratan por separado. El modo Original emplea dos planos de activación de 8 bits (`GGML_CUDA_FLOAT_ACT=2`) para aproximar una precisión de activación de unos 15 bits con kernels enteros. La decodificación especulativa se apoya en un drafter DFlash2 convertido a GGUF en Q5_K_M.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imágenes: el launcher carga el codificador de imágenes (`mmproj-F16.gguf`); una foto de 4032x3024 tarda aproximadamente 1 segundo en procesarse.
- Decodificación especulativa mediante el drafter DFlash2 en el modo Fast + DFlash2, con 157 tok/s declarados.
- Ejecución con contexto largo: hasta 128k tokens en modo Quality, con 123k tokens probados a 1.582 tok/s de prefill sin desbordamiento a memoria compartida.
- Gestión de múltiples conversaciones: el launcher por defecto reparte el contexto entre 4 chats.
- Soporte de cuantización de caché KV a 4 bits (modos Fast) y 8 bits (modos Quality y Original).
- Capacidades de tool calling, function calling, agentes o multilingüismo del modelo base: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de un modelo de 35B en una GPU de consumo de 12 GB: el modo Quality mantiene los expertos en RAM del sistema y una caché de 3,75 GB en VRAM, logrando 50 tok/s de decodificación en una RTX 3080 Ti; adecuado para prototipos y desarrollo local sin acceso a GPUs de centro de datos.
- Procesamiento de documentos largos con imágenes: el contexto de 128k en modo Quality y el codificador de imágenes permiten analizar informes, capturas o diagramas junto con texto extenso en una sola pasada.
- Asistentes conversacionales multi-turno: el launcher reparte el contexto entre 4 chats y mantiene la caché KV en 8 bits, lo que permite sesiones concurrentes con contexto compartido.
- Evaluación de calidad de cuantizaciones: el repositorio incluye el script `kld.py` y datos de KLD y acuerdo top-1 frente a Q8_0, útil para investigadores que comparan esquemas de cuantización sobre modelos MoE.
- Servicio de inferencia con requisitos de latencia media: 1.554 tok/s de prefill en caliente y 54,5 tok/s de decodificación tras un prompt de 28,8k tokens en modo Quality, suficiente para tareas interactivas de resumen o extracción sobre documentos largos.
- Investigación sobre decodificación especulativa: el drafter DFlash2 en Q5_K_M permite medir el impacto de la decodificación especulativa en un MoE con routing top-8 y comparar con la ejecución sin drafter (142 frente a 157 tok/s).
- Pruebas de fidelidad numérica: el modo Original con dos planos de activación ofrece una alternativa intermedia entre Q8_0 normal y precisión flotante, útil para validar diferencias de comportamiento atribuibles a la cuantización.

## Benchmarks y rendimiento

Datos de calidad de cuantización publicados en la model card (kld.py, 80 x 512 tokens, KLD y acuerdo top-1 frente a Q8_0 de Unsloth):

| Fichero | KLD medio | KLD 99 % | Top-1 | PPL |
|---|---:|---:|---:|---:|
| Unsloth UD-Q4_K_XL | 0,0812 | 1,179 | 92,72 % | 2,700 |
| Unsloth UD-Q4_K_XL + tabla Q8 | 0,0691 | 1,010 | 93,34 % | 2,688 |
| Esta cuantización | 0,0647 | 0,951 | 93,28 % | 2,688 |
| Esta cuantización, KV 8 bits | 0,0669 | 1,006 | 93,29 % | 2,697 |
| Esta cuantización, KV 4 bits | 0,0750 | 1,103 | 92,90 % | 2,698 |

Fidelidad frente a una ejecución en precisión flotante de los pesos Q8 (referencia `GGML_CUDA_EXACT=1`, lotes de 512 tokens):

| Configuración | Pesos | KLD medio | Top-1 |
|---|---:|---:|---:|
| Referencia con lotes de 128 tokens (suelo de ruido) | 35,6 GiB | 0,016 | 96,6 % |
| Unsloth Q8_0, dos planos de activación | 35,6 GiB | 0,0181 | 96,68 % |
| Fichero Original, dos planos de activación | 28,2 GiB | 0,0377 | 95,10 % |
| Unsloth Q8_0, kernels normales | 35,6 GiB | 0,0465 | 94,49 % |
| Fichero Quality | 23,4 GiB | 0,0646 | 93,53 % |
| Unsloth UD-IQ1_M (Fast) | 10,1 GiB | 0,4136 | 82,65 % |

Rendimiento por modo en RTX 3080 Ti 12 GB, Ryzen 5 5600X, 32 GB RAM, NVMe:

| Modo | Modelo | Decode | Prefill 28,8k | Contexto | KLD / top-1 |
|---|---|---:|---:|---:|---:|
| Fast + DFlash2 | UD-IQ1_M + drafter | 157 tok/s | 2.296 tok/s | 64k | 0,416 / 82,5 % |
| Fast | UD-IQ1_M en VRAM | 142 tok/s | 2.361 tok/s | 96k | 0,416 / 82,5 % |
| Quality | Cuantización de este repo | 50 tok/s | 1.554 tok/s | 128k | 0,067 / 93,3 % |
| Original | Fichero de 6 bits | 43 tok/s | 761-846 tok/s | 64k | 95,1 % vs float math |

Comparativa de velocidad en modo Quality frente a llama.cpp estándar con UD-Q4_K_XL: 50,2 frente a 29,1 tok/s de decodificación con prompt corto, y 1.554 frente a 76 tok/s de prefill a 28,8k tokens. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,4 GB en modo Original con caché de 5,1 GB; 3,75 GB de caché de GPU en modo Quality; los modos Fast mantienen todo el modelo en VRAM (el fichero UD-IQ1_M ocupa 10,1 GiB).
- RAM del sistema: 32 GB recomendados; el modo Original necesita unos 27 GB de RAM libre; el modo `-Mode Original -Q8` requiere 48 GB de RAM.
- GPU probada: RTX 3080 Ti de 12 GB. No se han publicado pruebas en A100, H100 ni otras GPU de centro de datos.
- Cabe en GPU de consumo de 12 GB en los cuatro modos, según los datos del autor.
- Opciones de despliegue: llama.cpp con la rama de motor del autor (`nahcmon/qwen4-fast-llama.cpp`); requiere el launcher incluido para los modos Quality y Original, y `mmproj-F16.gguf` de Unsloth para entrada de imágenes.
- Almacenamiento: el repositorio ocupa 55,6 GB; además hay que descargar el segundo fichero Q8_0 de Unsloth (21,8 GB) para completar los modos Quality y Original.
- Latencia y throughput: los indicados en la tabla de benchmarks; el primer prompt tras el arranque se sirve a 870-1.003 tok/s para 6,4k tokens gracias a la precarga de expertos en RAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KLD vs Q8) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta cuantización (Quality) | 35B totales / 3B activos | 128k | 0,0647 | Apache 2.0 | GGUF en HF |
| Unsloth UD-Q4_K_XL | 35B totales / 3B activos | No disponible | 0,0812 | Apache 2.0 | GGUF en HF |
| Unsloth UD-IQ1_M (Fast) | 35B totales / 3B activos | No disponible | 0,4136 | Apache 2.0 | GGUF en HF |
| Unsloth Q8_0 (referencia) | 35B totales / 3B activos | No disponible | 0 (referencia) | Apache 2.0 | GGUF en HF |

Las tres alternativas son cuantizaciones del mismo modelo base, por lo que la comparación se limita a calidad y tamaño. No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de 35B con 3B activos) en la documentación proporcionada.

## Limitaciones y advertencias

- El campo de parámetros totales en safetensors (395.158.784) no coincide con el nombre del modelo (35B) ni con el tamaño del repositorio (55,6 GB); conviene verificar la integridad de los ficheros antes de usarlos en producción.
- El autor reconoce que el routing top-8 y el indexador de atención dispersa de Qwen4 se alteran ante perturbaciones mínimas, lo que fija un suelo de KLD de 0,0533 incluso para Q8_0 de llama.cpp; ninguna cuantización reproduce exactamente el modelo en precisión flotante.
- El modo Original requiere descargar un fichero adicional de 21,8 GB de Unsloth y enlazarlo manualmente; sin él, los modos Quality y Original no funcionan.
- Los modos Fast dependen de un fichero IQ1_M de Unsloth con KLD de 0,416 y acuerdo top-1 del 82,5 %, muy por debajo de los modos Quality y Original; no son adecuados para tareas que requieran fidelidad alta.
- Los datos de rendimiento proceden de un único sistema (RTX 3080 Ti, Ryzen 5 5600X, 32 GB RAM, NVMe) y no se han validado en otras configuraciones.
- El launcher y las modificaciones del motor de llama.cpp son específicos del autor; no se garantiza su compatibilidad con versiones estándar de llama.cpp, vLLM, Ollama o TGI.
- No hay información sobre sesgos, riesgo de alucinación, limitaciones idiomáticas ni comportamiento del modelo base en producción.
- La licencia Apache 2.0 permite uso comercial, pero se aplica al modelo base y a esta cuantización; conviene revisar los términos del modelo Qwen4 original y de los ficheros de Unsloth reutilizados.
- El repositorio tiene 0 likes y 2.213 descargas en la fecha de consulta; es un trabajo independiente sin revisión por pares.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nahcmon/Qwen4-35B-A3B-fast-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor y launcher: https://github.com/nahcmon/qwen4-fast-llama.cpp
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter especulativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
