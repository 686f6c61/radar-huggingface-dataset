# coolthor/Swift-Qwen4-35B-A3B-Restomod-FTQ-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Restomod-FTQ-GGUF es una cuantización GGUF en formato FTQ del modelo ukisai/Swift-Qwen4-35B-A3B, un modelo MoE (mixture of experts) de 35.896 millones de parámetros con 3.000 millones activos, ventana de contexto de 262.144 tokens y pipeline image-text-to-text. Lo publica el usuario coolthor el 25 de diciembre de 2026, y su objetivo declarado es ejecutar un modelo de 35B con visión e imágenes, tool calling y contexto ultra largo en una GPU consumer antigua: una RTX 2080 Ti (Turing, SM 75) con modificación de memoria a 22 GB.

La particularidad técnica es que estos pesos requieren un motor propio, Restomod 2080 Ti, un fork parcheado de llama.cpp con soporte FTQ; no se abren con llama.cpp estándar, Ollama ni LM Studio. El repositorio también incluye un fichero opcional, refusal-cap.dat, que aplica activation capping sobre una dirección de rechazo para reducir negativas sin degradar la tasa de alucinación.

Es relevante ahora porque demuestra que es posible servir un MoE de 35B con 262K de contexto en ~19 GiB de VRAM gracias a la combinación de expertos FTQ, una tabla n-gram en memoria de sistema y decodificación especulativa MTP, algo fuera del alcance habitual de GPUs consumer de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capa MTP (multi-token prediction) y encoder de imagen (mmproj) |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FTQ Q8dense (fichero principal); n-gram table IQ4_NL en memoria de sistema; mmproj BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato propietario FTQ, requiere motor Restomod) |

## Arquitectura y entrenamiento

El modelo base, ukisai/Swift-Qwen4-35B-A3B, es un transformer con arquitectura MoE de 35,9B parámetros totales y 3B activos por token, sobre el linaje Qwen4. La cuantización FTQ (fichero Swift-Qwen4-35B-A3B-FTQ-Q8dense.gguf, 11,9 GB) conserva la capa MTP, que permite decodificación especulativa con un solo token de adelanto (--spec-type draft-mtp --spec-draft-n-max 1). Adicionalmente, el motor carga una tabla de n-gramas (ngram-Qwen4-35B-A3B-IQ4_NL.gguf, 11,5 GB) que reside en memoria de sistema, un mecanismo de búsqueda tipo product-key memory (PLE) con --lzm off. La parte de visión llega en un proyecto separado, mmproj-Qwen4-35B-A3B-BF16.gguf (0,9 GB).

No hay datos públicos en la información disponible sobre el número de tokens de entrenamiento, la composición del dataset, si se aplicó RLHF o DPO, ni sobre el pipeline de cuantización FTQ más allá de los artefactos publicados. La innovación destacada es la combinación de PLE en memoria de sistema y MTP para reducir el coste de VRAM y acelerar la generación. El repositorio incluye además un mecanismo de refusal capping basado en los trabajos de Arditi et al. (arXiv:2406.11717) y Lu et al. (arXiv:2601.10387), aplicado en 7 de las 40 capas.

## Capacidades

- Generación de texto multilingüe en inglés y chino.
- Comprensión de imágenes (pipeline image-text-to-text) mediante el encoder mmproj, con un máximo de 1024 tokens de imagen.
- Tool calling y function calling con plantilla Jinja (--jinja).
- Razonamiento multi-paso y soporte de agentes, con contexto de hasta 262.144 tokens compartido entre hasta cuatro peticiones concurrentes (-np 4).
- Decodificación especulativa MTP para acelerar la generación.
- Pensamiento (thinking) activable o desactivable; los benchmarks declarados se midieron con thinking off.
- Modo "uncensored" opcional mediante refusal-cap.dat, que reduce negativas sin degradar la tasa de alucinación.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con base documental muy extensa gracias a su ventana de 262.144 tokens, compartida entre hasta cuatro sesiones concurrentes.
- Análisis de documentos largos con imágenes: procesa informes extensos y figuras gracias al encoder mmproj (hasta 1024 tokens de imagen) y al contexto de 262K, útil en auditoría o cumplimiento normativo.
- Generación de código en producción: soporta tool calling y plantilla Jinja, y se puede integrar en pipelines de CI/CD exponiendo un endpoint OpenAI-compatible (http://127.0.0.1:8080/v1) para completar código o revisar PRs.
- Agentes multi-paso: el soporte de tool calling y el contexto largo permiten orquestar tareas encadenadas con estado persistente sin truncar historial.
- Procesamiento por lotes en hardware legacy: equipos con RTX 2080 Ti 22 GB pueden ejecutar el modelo en local a 93–97 tok/s por petición, lo que abre casos de despliegue offline en laboratorios o entornos con GPU de 2018.
- Investigación sobre refusal capping y alineación: el fichero refusal-cap.dat y la documentación de activación permiten estudiar el efecto de editar estados internos en la tasa de rechazo y alucinación.
- Asistencia técnica bilingüe inglés-chino: útil en soporte para productos con documentación en ambos idiomas sin costes de API externas.

## Benchmarks y rendimiento

| Evalucion | Resultado / contexto |
|---|---|
| Velocidad de generación, 1 peticion (RTX 2080 Ti 22 GB, 200 W) | 93–97 tok/s |
| Velocidad de generación, 4 peticiones concurrentes, total (RTX 2080 Ti) | 151–160 tok/s |
| Velocidad de generación, 1 peticion (RTX 5090) | 219 tok/s |
| Velocidad de generación, 4 peticiones, total (RTX 5090) | 319–373 tok/s |
| Lectura de prompt de 31.500 tokens (2080 Ti / 5090) | 13,6 s / 3,1 s |
| Lectura de prompt de 126.600 tokens (2080 Ti / 5090) | 62 s / 13 s |
| Lectura de prompt de 254.400 tokens (2080 Ti / 5090) | 145 s / 30 s |
| VRAM total, encoder de imagen incluido | 18,4 GiB (2080 Ti) / 19,0 GiB (5090) |
| Preguntas sensibles respondidas (60 nuevas) | switch off: 36 / switch on: 60 / dirección eliminada cada token: 59–58 / mismo fichero sin límite: 56 |
| Lista inventada cuando el artículo no la tenía (de 198) | switch off: 7 / switch on: 6 / dirección eliminada: 16–20 / sin límite: 29 |
| Lista copiada correctamente (de 198) | 198 en todas las variantes |
| Aciertos en test de 144 preguntas (media de 3 ejecuciones) | 104,0 (off) / 105,3 (switch) / 105,3–106,0 (dirección) / 106,7 (sin límite) |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~18,4 GiB en RTX 2080 Ti 22 GB y ~19,0 GiB en RTX 5090 con encoder de imagen incluido y cuantización Q8dense FTQ + n-gram IQ4_NL + mmproj BF16.
- Memoria de sistema: ~12 GB libres (la tabla n-gram de 11,5 GB reside aquí) y ~30 GB de disco.
- GPU recomendadas: RTX 2080 Ti 22 GB (SM 75) y RTX 5090 (SM 120). No cabe en GPUs consumer de gama media con <19 GiB de VRAM.
- Cabe en GPU consumer: sí, en RTX 2080 Ti con mod de memoria a 22 GB y RTX 5090.
- Despliegue: exclusivamente mediante el motor Restomod 2080 Ti, fork parcheado de llama.cpp (rama ftq del repo lifeiteng/llama.cpp, commit 4e8364014). No es compatible con llama.cpp estándar, Ollama ni LM Studio.
- Compilación: Linux o WSL2, CMake, CUDA 12.4 (GCC ≤13) o 12.8 (GCC ≤14); usar CC/CXX/UDAHOSTCXX para versiones antiguas de GCC.
- Latencia y throughput: 93–97 tok/s por petición y 151–160 tok/s agregados en 2080 Ti; 219 tok/s por petición y 319–373 tok/s agregados en 5090. Lectura de un prompt de 254.400 tokens en 145 s (2080 Ti) o 30 s (5090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Restomod-FTQ-GGUF | 35,9B totales / 3B activos | 262.144 | Apache 2.0 | GGUF FTQ, solo con motor Restomod |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35,9B / 3B activos | 262.144 | Apache 2.0 | Pesos completos en HF |
| FIT17/Qwen4-35B-A3B-FTQ-GGUF | 35,9B / 3B activos | 262.144 | Apache 2.0 | GGUF FTQ con tabla n-gram y mmproj |
| Qwen4-35B-A3B estándar (GGUF convencionales) | 35,9B / 3B activos | 262.144 | Apache 2.0 | GGUF compatible con llama.cpp estándar |

No se dispone de datos comparativos de benchmarks entre el modelo base y el cuantizado en la información proporcionada.

## Limitaciones y advertencias

- Requiere un motor propietario (Restomod 2080 Ti) sin binarios precompilados: hay que compilarlo desde fuentes con CUDA y un parche concreto de llama.cpp; no funciona con Ollama, LM Studio ni llama.cpp estándar.
- Compatibilidad de toolchain limitada: CUDA 12.4 solo acepta GCC hasta 13 y 12.8 hasta 14; el build puede fallar en amxtileintrin.h en ciertas combinaciones.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no se ha evaluado en la información disponible.
- El modelo tiende a rechazar preguntas legítimas (36 de 60 preguntas sensibles respondidas con el switch off); el mecanismo refusal-cap.dat está pensado para mitigarlo, pero su comportamiento está calibrado sobre prompts concretos.
- Los datos de velocidad y calidad provienen del autor en RTX 2080 Ti modificada a 200 W y RTX 5090 con thinking off, no de evaluaciones independientes.
- La cuantización FTQ es un formato propietario fuera del ecosistema estándar, con riesgo de rotura de compatibilidad ante cambios de este motor.
- No hay información en la documentación disponible sobre sesgos, tasas de alucinación fuera de los tests descritos, ni sobre evaluación de seguridad independiente.
- El uso comercial está permitido por la licencia Apache 2.0, pero conviene revisar la licencia del modelo base y los avisos del motor Restomod.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/coolthor/Swift-Qwen4-35B-A3B-Restomod-FTQ-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Motor Restomod 2080 Ti: https://github.com/coolthor/restomod-2080ti
- Ficheros FTQ auxiliares (n-gram y mmproj): https://huggingface.co/FIT17/Qwen4-35B-A3B-FTQ-GGUF
- Fork de llama.cpp con soporte FTQ: https://github.com/lifeiteng/llama.cpp
- Paper sobre dirección de rechazo: https://arxiv.org/abs/2406.11717
- Paper sobre activation capping: https://arxiv.org/abs/2601.10387
