# Malte-Code/Swift-Qwen4-35B-A3B-DGX-Spark-Basalt-recipe

## Resumen

`Malte-Code/Swift-Qwen4-35B-A3B-DGX-Spark-Basalt-recipe` es una **receta de despliegue** (no un repositorio de pesos) publicada por Malte-Code para ejecutar el modelo `ukisai/Swift-Qwen4-35B-A3B-Basalt` sobre una máquina NVIDIA DGX Spark con GPU GB10 y 128 GB de memoria unificada. La receta pertenece a la versión 1.0.0 de la colección `swift-qwen4-basalt` para la herramienta interna `ai-stack`, que no está publicada; el repositorio actúa como referencia reproducible de cada flag del motor, la revisión exacta de los pesos y la imagen de contenedor utilizada.

El modelo base es un Qwen4 de 35B de parámetros totales con 3B activos (arquitectura MoE, según la nomenclatura A3B), afinado por ukisai bajo el nombre Swift-Qwen4-35B-A3B-Basalt y orientado a agentes de programación con entrada de imagen. La receta lo sirve cuantizado en NVFP4 con caché KV en INT8, decodificación especulativa y una caché de conversaciones en RAM de 32 GiB (con un nivel opcional en disco que la receta desactiva).

Su relevancia ahora es práctica: documenta mediciones reales de rendimiento sobre hardware DGX Spark (GB10), incluyendo 86,5 tok/s con una petición, hasta 295 tok/s agregados con 8 peticiones simultáneas y un tiempo hasta el primer token de 1,14 s con un prompt en frío de 8192 tokens, además de seis días y medio de telemetría con unas 16.000 peticiones completadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Qwen4 (según nomenclatura A3B del nombre del modelo); detalles internos no disponibles |
| Parametros totales | 35B (según nombre del modelo; confirmación no disponible) |
| Parametros activos | 3B (según nomenclatura A3B; confirmación no disponible) |
| Longitud de contexto | Al menos 256k tokens (medido en la receta); máxima oficial no disponible |
| Tipos de cuantizacion | NVFP4 para los pesos, caché KV en INT8 (perfil `NVFP4-INT8-KVINT8-S15-CC32`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos del modelo base `ukisai/Swift-Qwen4-35B-A3B-Basalt` (revisión `6426489350c36128bae5bba7da23fa0eded3aaa9`), ejecutados en la imagen `basalt-local:v0.7.3-fc721dec`; formatos de peso adicionales no disponibles |

Requisitos de la receta: ai-stack 0.1.0 o superior, máquina aarch64 con GB10 (DGX Spark, un nodo), memoria total del sistema de al menos 115 GiB, 45 GiB de disco.

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo, ni los datos de entrenamiento, ni si hubo RLHF, DPO u otras fases de alineación. Lo que sí especifica es la configuración de inferencia: pesos cuantizados en NVFP4, caché KV en INT8, decodificación especulativa (con un 71 % de tokens redactados aceptados en las mediciones) y una caché de conversaciones en RAM de 32 GiB que permite reutilizar prefijos ya procesados.

La receta fija la revisión exacta de los pesos y la imagen del motor para garantizar repetibilidad. En la medición de fidelidad frente a la ejecución de referencia de los mismos pesos, la divergencia KL media fue de 0,0, es decir, la cuantización no altera la distribución de salida de forma medible en esa prueba.

## Capacidades

- Agente de programación con entrada de imagen: el autor describe el despliegue como "fast coding agent with image input".
- Ejecución de tareas con herramientas (tool calling) en varios pasos: se midió una tarea de programación pequeña con herramientas en 32,7 s hasta la solución (2 ejecuciones, temperatura 1,0).
- 15 peticiones en paralelo según el autor, con 256 tok/s agregados con prompts de 32k tokens.
- Caché de conversaciones en RAM: el 87 % de los tokens de prompt servidos de caché en todas las peticiones y el 94 % en peticiones de agente.
- Contexto largo: probado con prompts de 128k y 256k tokens, con 72,8 tok/s de decodificación a 256k de contexto.
- Modo de pensamiento configurable a nivel de servidor (thinking effort), activado por defecto.
- Multilingüismo: no disponible.

## Casos de uso

- Agentes de programación interactivos: el modelo recibe el código del repositorio con herramientas (shell, edición) y, gracias al 94 % de reutilización de caché en peticiones de agente, el siguiente turno arranca con un primer token tras 0,49 s (mediana). Adecuado en sesiones de 31 sesiones observadas con prompts p50 de 58k tokens.
- Revisión de repositorios extensos: con 256k tokens de contexto y 72,8 tok/s de decodificación a esa longitud, se pueden cargar árboles completos de código o documentación técnica sin trocear.
- Procesamiento batch en segundo plano: la curva de saturación (200–250 tok/s agregados desde 3–4 streams) permite lanzar trabajos paralelos con un coste de latencia por stream predecible.
- Extracción de información de capturas y diagramas: la entrada de imagen hace viable procesar pantallas de error, diagramas de arquitectura o documentación escaneada junto con el código que los acompaña.
- Asistente en terminal para una sola persona: 94,6 tok/s por stream (mediana, 14,7 h observadas) y un primer token de 0,36 s cuando hay menos de 1k tokens nuevos de prompt.
- Generación asistida dentro de un flujo de CI/CD no interactivo: los prompts de más de 64k tokens con al menos el 98 % en caché arrancan en 0,41 s (mediana), lo que reduce el coste de repetir contexto estable entre ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las mediciones publicadas son de rendimiento y latencia sobre DGX Spark (GB10, 128 GB) con esta misma configuración.

Rendimiento con prompts sintéticos, hasta 400 tokens de respuesta:

| Prueba | Resultado |
|---|---|
| Tokens/s, 1 petición (prompt 8k) | 86,5 |
| Tokens/s, 8 peticiones en total (prompt 8k) | 295 |
| Prompts de 32k, 1 petición | 79,9 tok/s |
| Prompts de 32k, 8 peticiones en total | 178 tok/s |
| Prompts de 32k, 15 peticiones en total | 256 tok/s |
| Primer token, 32k sin caché | 4,6 s |
| Primer token, 128k / 256k sin caché | 20,1 s / 43,2 s |
| Decodificación a 256k de contexto | 72,8 tok/s |
| Cuatro prompts de ~250k simultáneos | 4 de 4 completados; primer token más lento tras 171 s |
| Turno de seguimiento en sesión de agente | primer token 0,49 s (mediana); 96 % del prompt en caché |

Telemetría de uso real (unos 16.000 peticiones, 2026-12-13 a 2026-12-20):

| Streams paralelos | Por stream, mediana (p25–p75) | Total, mediana |
|---:|---:|---:|
| 1 | 94,6 tok/s (78,6–115,8) | 95 tok/s |
| 2 | 80,6 tok/s (66,1–111,7) | 161 tok/s |
| 3 | 75,2 tok/s (60,0–94,4) | 226 tok/s |
| 4 | 63,3 tok/s (50,5–75,0) | 253 tok/s |
| 5 | 39,9 tok/s (28,6–53,1) | 200 tok/s |
| 6 | 36,1 tok/s (28,9–42,3) | 216 tok/s |
| 7 | 32,8 tok/s (25,0–38,2) | 230 tok/s |
| 8 | 27,7 tok/s (22,0–33,9) | 222 tok/s |

Latencia real: primer token p50/p90 de 0,50 s / 2,5 s en todas las peticiones y 0,63 s / 4,4 s en peticiones de agente; duración de petición p50/p90 de 2,8 s / 27 s y 11 s / 50 s respectivamente. El primer token con 128k y 256k sin caché se midió con una caché reducida a 16 GiB, y los 15 streams y las sesiones de seguimiento con un nivel adicional de caché en disco que la receta desactiva.

## Requisitos de hardware

- VRAM/memoria: la receta exige un mínimo de 115 GiB de memoria total del sistema y 45 GiB de disco en una máquina DGX Spark; el modelo usa memoria unificada de la GB10, por lo que no se separa VRAM de RAM. No hay estimaciones publicadas para GPUs convencionales.
- GPU: NVIDIA GB10 (DGX Spark), arquitectura aarch64, un nodo. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el peso NVFP4 no es estándar en tarjetas de consumo y no se ofrecen alternativas.
- Despliegue: la única vía soportada es la herramienta privada `ai-stack` con la imagen `basalt-local:v0.7.3-fc721dec`. El repositorio indica que `config.toml` sirve como referencia si no se dispone de ai-stack. No se menciona vLLM, llama.cpp, Ollama ni TGI para esta receta.
- Consumo y temperatura bajo carga: GPU a 56 °C de mediana (máximo 72 °C), reloj SM de 2522 MHz de mediana, 42 W de mediana (p99 de 71 W), sin limitación térmica; memoria libre del sistema de 36,7 GiB de mediana y mínimo 23,1 GiB.
- Concurrencia: el autor indica soporte de hasta 15 peticiones paralelas; el rendimiento total se satura en torno a 200–250 tok/s desde 3–4 streams.

## Comparativa con modelos similares

| Aspecto | Swift-Qwen4-35B-A3B con esta receta | Swift 1.5 Qwen3.8 Flash Next (receta vLLM, misma máquina) | Alternativas con receta pública |
|---|---|---|---|
| Parámetros | 35B totales / 3B activos (según nombre) | No disponible | No disponible |
| Contexto | Al menos 256k (medido) | No disponible | No disponible |
| Rendimiento 1 stream | 94,6 tok/s (mediana real) / 86,5 tok/s (sin caché) | 42,8 tok/s | No disponible |
| Rendimiento 2 streams | 161 tok/s desactivando el disco; 295 tok/s con 8 streams en prueba sintética | 60,6 tok/s | No disponible |
| Caché de prompt | 87–94 % de tokens servidos de caché | No disponible | No disponible |
| Licencia | Apache 2.0 (pesos) | Apache 2.0 (receta) | No disponible |

El autor advierte de que la comparación con la receta Swift 1.5 es solo de velocidad: es un modelo distinto y con una carga de trabajo distinta, medida con vLLM 0.31. No se dispone de comparativas de calidad ni con modelos estándar (Llama, Qwen oficial, Mistral) en la información facilitada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo la receta. Sin la herramienta privada `ai-stack` (no publicada) no es posible ejecutar la receta tal cual; `config.toml` actúa únicamente como referencia.
- Licencia distinguida: la Apache 2.0 indicada en el repositorio aplica a los ficheros de la receta; la de los pesos es la del modelo base `ukisai/Swift-Qwen4-35B-A3B-Basalt`, también Apache 2.0 según la tabla del README.
- Sesgos, idiomas soportados y calidad del modelo base no están documentados; no hay evaluación de alucinación ni de tareas generales.
- El rendimiento medido depende de la cuantización NVFP4 y del hardware GB10: no es extrapolable a otras GPU ni a otros formatos de cuantización.
- Las cifras con 4 streams o más provienen de poco tiempo observado y son solo orientativas; los 15 streams, los 128k/256k sin caché y las sesiones de seguimiento se midieron con variantes de configuración (caché de 16 GiB o nivel en disco) distintas de la receta actual.
- Dependencia de caché: la baja latencia se basa en un 87–94 % de tokens reutilizados; cargas con prompts siempre nuevos verán primeros tokens de 8,5–19 s (p50–p90) por encima de 32k tokens nuevos.
- Fechas de medición y herramientas: todas las cifras corresponden a diciembre de 2026 y a una versión concreta del motor y la imagen; cambios de versión pueden alterar el rendimiento.
- El perfil de contexto máximo oficial (RoPE, ventana nominal, comportamiento más allá de 256k) no está confirmado.

## Enlaces

- Repositorio de la receta: https://huggingface.co/Malte-Code/Swift-Qwen4-35B-A3B-DGX-Spark-Basalt-recipe
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- Receta comparada (Swift 1.5 para DGX Spark con vLLM): https://huggingface.co/Malte-Code/Swift-1.5-Qwen3.8-Flash-Next-DGX-Spark-vLLM-recipe
