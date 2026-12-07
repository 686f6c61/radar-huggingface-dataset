# kingjones777/Qwen4-35B-A3B-ROCmFP4-GGUF

## Resumen

Qwen4-35B-A3B-ROCmFP4-GGUF es una cuantización de 4 bits del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, publicado por el usuario kingjones777. El modelo base lo desarrolla el equipo Qwen (Alibaba) e incluye capacidades de visión y tool calling. Esta variante concreta emplea tipos de tensor ROCmFP4 (tipos GGUF 100 y superiores) pensados específicamente para máquinas AMD "Strix Halo" con GPU integrada gfx1151, como el Ryzen AI Max+ 395 con 128 GiB de memoria unificada.

El problema que resuelve es la ausencia de soporte para estos tipos de tensor en llama.cpp estándar: el autor publica el fichero junto con un runtime propio, Super ROC, que sirve el modelo con decodificación especulativa MTP, caché de prompt, tool calls e entrada de imagen mediante una API compatible con OpenAI. La relevancia actual radica en que demuestra que un MoE de 35B puede ejecutarse a velocidades de 85-101 tok/s de generación en hardware de consumo integrado AMD, con una calidad (perplejidad) muy próxima al Q4_K_M oficial.

La ficha se centra en la variante cuantizada; los datos de arquitectura y entrenamiento del modelo base no se detallan en la información proporcionada más allá de lo indicado en las etiquetas (MoE, MTP, visión, tool calling).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con decodificación especulativa MTP; arquitectura GGUF `qwen4exp` |
| Parametros totales | 35B (modelo base); el dato safetensors del repo indica 146.882.560, probablemente parcial o del overlay |
| Parametros activos | Aproximadamente 3B por token (MoE) |
| Longitud de contexto | No disponible (se han medido prompts de hasta 36.061 tokens sin degradación aparente) |
| Tipos de cuantizacion | ROCmFP4 (expertos, atención y expertos compartidos), Q8_0 (tensores de hiperconexión), F32 (mezcla SSM), Q6_K (cabeza de salida); overlay opcional Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (34,51 GB el fichero principal + 0,16 GB overlay opcional) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y unos 3B activos, que incorpora atención, expertos compartidos y componentes de mezcla SSM según los tipos de tensor descritos en el fichero (SSM mixing F32, hyper-connection tensors). Incluye un cabezal MTP (multi-token prediction) que el runtime Super ROC emplea como drafter para decodificación especulativa con verificación exacta. También soporta entrada de imagen y tool calling, según las etiquetas del repositorio.

Esta cuantización se generó a partir del GGUF BF16 y de la importance matrix publicados en el repositorio oficial ggml-org/Qwen4-35B-A3B-GGUF. La innovación técnica principal es el uso de tipos de tensor ROCmFP4 (GGUF tipos 100+) optimizados para la GPU gfx1151 de AMD, junto con un esquema "STRIX_LEAN" que combina precisión Q8_0 en tensores sensibles (expertos compartidos, router, hiperconexiones) y Q6_K en la cabeza de salida para preservar calidad. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento, con modo "thinking" desactivable (las tablas de rendimiento se midieron con thinking off).
- Procesamiento de imágenes (visión) según etiquetas del repositorio y soporte de entrada de imagen en el runtime Super ROC.
- Tool calling / function calling, servido a través de la API compatible con OpenAI de Super ROC.
- Decodificación especulativa MTP con verificación exacta, que acelera la generación.
- Soporte de prompts largos (medido hasta 36.061 tokens) con caché de prompt.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en estación de trabajo AMD Strix Halo: el modelo se sirve con Super ROC sobre un Ryzen AI Max+ 395 con 128 GiB de memoria unificada, ofreciendo 85-101 tok/s de generación para uso interactivo sin GPU dedicada.
- Procesamiento de documentos largos: con prompts de hasta 36.061 tokens medidos y procesamiento de prompt de ~2.460-2.800 tok/s, es adecuado para resumir o analizar contratos, informes técnicos o código extenso en una sola pasada.
- Análisis de imágenes en local: la entrada de imagen del runtime permite extraer texto de capturas, describir diagramas o clasificar contenido visual sin enviar datos a la nube.
- Automatización con agentes y tool calling: la API compatible con OpenAI y el soporte de llamadas a funciones permiten integrarlo en flujos multi-paso que consultan APIs, bases de datos o ejecutan comandos.
- Generación de código asistida en el IDE: con 3B parámetros activos y ~88 tok/s sostenidos, la latencia es compatible con autocompletado y explicación de código en un entorno de desarrollo local.
- Prototipado de chatbots multi-turno: la caché de prompt y el contexto largo reducen el coste de reprocesar historial en conversaciones extensas.
- Evaluación de modelos MoE en hardware de consumo: sirve como banco de pruebas para medir perplejidad y throughput de cuantizaciones FP4 en GPUs integradas AMD frente a llama.cpp.

## Benchmarks y rendimiento

Rendimiento medido en un Ryzen AI Max+ 395 (gfx1151, ROCm 7.2.4, 128 GiB), un request, temperatura 0, caché fría, drafter MTP con `--draft-tokens 2`, Super ROC 0.22.5:

| Prompt (tokens) | Este fichero: prompt tok/s | Este fichero: generación tok/s | Q4_K_M oficial: prompt tok/s | Q4_K_M oficial: generación tok/s |
|---|---:|---:|---:|---:|
| 942 | 2.525,8 | 88,7 | 2.084,9 | 88,5 |
| 2.112 | 2.708,3 | 85,5 | 2.350,0 | 83,2 |
| 9.141 | 2.524,6 | 88,4 | 2.278,5 | 88,1 |
| 36.061 | 2.462,2 | 92,4 | 2.259,9 | 87,2 |
| 3.231 (respuesta corta) | 2.798 | 101,3 | 2.485 | 87,2 |

Comparativa con llama.cpp (prompt de 3.231 tokens, 2026-12-04):

| Configuración | Prompt tok/s | Generación tok/s |
|---|---:|---:|
| Este fichero, Super ROC 0.22.1, MTP | 2.733 | 100,2 |
| Q4_K_M oficial, Super ROC 0.22.1, MTP | 1.616 | 72,6 |
| Q4_K_M oficial, llama.cpp Vulkan, MTP | 801 | 66,5 |
| Q4_K_M oficial, llama.cpp ROCm, MTP | 1.004 | 60,2 |

Calidad: la perplejidad es un 1,0 % superior en texto técnico largo y un 0,7 % inferior en WikiText-2 respecto al Q4_K_M oficial; con el overlay opcional, 0,6 % superior y 0,5 % inferior respectivamente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el fichero principal ocupa 34,51 GB y el overlay 0,16 GB; con 128 GiB de memoria unificada en el Ryzen AI Max+ 395 hay margen amplio para contexto y caché.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (gfx1151) es el objetivo declarado; no se garantiza funcionamiento en otras GPUs AMD o NVIDIA con los tipos ROCmFP4.
- GPU de consumo: el modelo está pensado para hardware integrado AMD de gama alta con memoria unificada; no cabe en GPUs de consumo con 24 GB o menos por el tamaño del fichero (34,5 GB).
- Despliegue: requiere Super ROC 0.22.6 o superior (servidor HTTP compatible con OpenAI, caché de prompt, tool calls, entrada de imagen, MTP). No funciona con llama.cpp estándar por los tipos GGUF 100+.
- Rendimiento estimado: 85-101 tok/s de generación y 2.460-2.800 tok/s de procesamiento de prompt en Ryzen AI Max+ 395; un segundo equipo midió 2.834 tok/s y 98,0 tok/s con Super ROC 0.22.1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fichero (ROCmFP4 STRIX_LEAN) | 35B totales / ~3B activos | No disponible | 85-101 tok/s gen; 2.460-2.800 tok/s prompt | Apache 2.0 | Hugging Face, requiere Super ROC |
| Qwen4-35B-A3B Q4_K_M oficial (ggml-org) | 35B totales / ~3B activos | No disponible | 83-88 tok/s gen; 2.085-2.485 tok/s prompt (Super ROC) | Apache 2.0 | Hugging Face, llama.cpp/Super ROC |
| Qwen4-35B-A3B Q4_K_M en llama.cpp Vulkan/ROCm | 35B totales / ~3B activos | No disponible | 60-67 tok/s gen; 801-1.004 tok/s prompt | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Requiere un runtime no estándar (Super ROC 0.22.6+); no es compatible con llama.cpp estándar ni con las herramientas habituales del ecosistema GGUF.
- Las versiones de Super ROC anteriores a 0.22.6 podían calcular mal parte de un prompt si otro programa usaba la GPU simultáneamente.
- El rendimiento está medido exclusivamente en Ryzen AI Max+ 395 (gfx1151); en otro hardware los tipos ROCmFP4 pueden no estar soportados.
- La perplejidad es ligeramente superior (1,0 %) al Q4_K_M oficial en texto técnico largo, lo que puede afectar a tareas de alta precisión.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de sesgo en la información disponible.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime Super ROC (repositorio del mismo autor) debe evaluarse para producción.
- El dato de parámetros safetensors del repo (146.882.560) no coincide con los 35B declarados y probablemente corresponde a un componente parcial; conviene verificar antes de planificar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen4-35B-A3B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF oficial: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Runtime Super ROC: https://github.com/kingjones30/superroc
