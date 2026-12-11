# firelzrd/Qwen4-35B-A3B-Unbound-RR-QEngine

## Resumen

Qwen4-35B-A3B-Unbound-RR-QEngine es una cuantización INT4 del modelo Qwen4-35B-A3B-Unbound-RR, una variante del Qwen4-35B-A3B de Alibaba Cloud (arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos) modificada por el usuario nokeep para reducir la tendencia a entrar en bucles de repetición durante conversaciones agénticas largas. El autor de esta ficha de cuantización es el usuario de Hugging Face firelzrd, que publica el checkpoint en el formato propietario de QEngine, un servidor de inferencia CUDA con soporte de decodificación especulativa mediante el modelo borrador DFlash2.

La relevancia de esta publicación no reside en una mejora de calidad medida, sino en el empaquetado: aplica GPTQ INT4 calibrado a los expertos enrutados y compartidos de las 40 capas, mantiene los pesos densos en BF16 (redondeados a INT8 en carga por QEngine) y conserva la edición "RR" del modelo base, que anula las columnas de entrada de `o_proj` en las cabezas de atención 9 y 12 de la capa 39 para mitigar bucles.

El propio autor la marca explícitamente como **candidata**: solo se han medido el efecto anti-bucle y la velocidad de inferencia; no hay benchmarks de precisión ni divergencia KL frente al BF16. Es, por tanto, un artefacto para experimentación controlada en entornos con GPU CUDA y el servidor QEngine, no un modelo listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 40 capas, no looped-layer |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, segun nomenclatura del modelo base) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de despliegue con `--max-ctx 262144`) |
| Tipos de cuantizacion | GPTQ INT4 simetrico (group size 128, damping 0.01, sin act-order) en expertos enrutados y compartidos; pesos densos BF16 en disco, INT8 en carga |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con atribucion obligatoria a "Qwen4-35B-A3B-Unbound by nokeep" en servicios alojados) |
| Formato de pesos | safetensors (layout QEngine: `base.safetensors`, `layer-00..39.safetensors`, `experts-00..39.safetensors`, `mtp.safetensors`, `mtp-int4.safetensors`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) de 40 capas con expertos enrutados y compartidos, del que no se detallan en la información disponible el número exacto de expertos por capa ni la composición del dataset de preentrenamiento original. La variante "Unbound" de nokeep y la edición "RR" (Repetition-Reduced) son modificaciones posteriores: la edición RR anula las columnas de entrada de `o_proj` en las cabezas de atención 9 y 12 de la capa 39, un ajuste quirúrgico inspirado en la discusión #130 del repositorio de Qwen4-35B-A3B, sin reentrenamiento.

La cuantización se realizó capa por capa con GPTQ simétrico INT4 (group size 128, damping 0.01, sin act-order) sobre los expertos enrutados y compartidos de las 40 capas, propagando activaciones a través de las capas ya cuantizadas. La calibración usó 128 fragmentos de 2048 tokens con la siguiente composición por caracteres: 35% código fuente de la biblioteca estándar de Python, 20% `glaiveai/glaive-function-calling-v2`, 13% Wikipedia en inglés (20231101), 12% Wikipedia en japonés (20231101), 10% `openai/gsm8k` (train) y 10% `kunishou/databricks-dolly-15k-ja`. El error relativo de pesos por capa se sitúa en 0,13-0,15. La edición RR se aplicó al checkpoint convertido después de la calibración, sobre un tensor no cuantizado, por lo que no afecta a la cuantización del resto.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de contexto de hasta 262.144 tokens.
- Razonamiento de varios pasos y modo "thinking" (el ejemplo de despliegue permite desactivarlo con `thinking off`).
- Generación de código y matemáticas (la calibración incluye GSM8K y código Python, y las pruebas de velocidad cubren código, prosa y matemáticas).
- Soporte de tool calling y function calling (la calibración incorpora un 20% de `glaive-function-calling-v2`).
- Capacidades agénticas para conversaciones largas de coding agéntico, con mitigación de bucles de repetición.
- Decodificación especulativa mediante el modelo borrador DFlash2 (aceptación media de longitud 3,20; aceptación de tokens borrador del 57,5%).
- Capacidades multilingües: no disponible (la calibración incluye inglés y japonés, pero no se documenta el conjunto de idiomas soportados).
- Visión: desactivada en el ejemplo de despliegue (`--vision 0`); no disponible su soporte real.

## Casos de uso

- **Asistentes de coding agéntico de sesión larga**: el modelo está específicamente ajustado para reducir bucles de repetición en conversaciones agénticas de coding reales (de 16/24 a 7/24 en el primer conjunto de prueba). Encaja en entornos donde el agente encadena muchas llamadas a herramientas y el contexto crece hasta decenas de miles de tokens.
- **Generación de código en pipelines internos con GPU CUDA**: con 529-547 tokens/s en código sobre 2x RTX 3090 en TP2, es viable para tareas de completado y generación en lote dentro de un clúster con GPUs de 24 GB.
- **Razonamiento matemático y resolución de problemas**: el rendimiento medido en matemáticas (720-722 tokens/s en greedy) y la inclusión de GSM8K en la calibración lo hacen adecuado para pipelines de verificación y resolución paso a paso, siempre que se valide la precisión.
- **Atención al cliente con contexto largo**: la ventana de 262.144 tokens permite mantener historiales de conversación extensos y documentación de producto en contexto, con decodificación especulativa para reducir latencia.
- **Procesamiento de documentación técnica multilingüe (inglés/japonés)**: la calibración cubre Wikipedia en ambos idiomas y dolly-15k en japonés, lo que sugiere un comportamiento razonable en tareas de resumen y extracción en esos idiomas, pendiente de validación.
- **Despliegue de investigación en GPUs de consumo**: el checkpoint INT4 (25,1 GB en repo) cabe en configuraciones de 2x RTX 3090 con tensor parallelism 2 y unos 40 GiB de RAM de host residente, lo que permite experimentar con un MoE de 35B en hardware asequible.
- **Evaluación de técnicas anti-bucle**: sirve como referencia para estudiar el efecto de la ablación de cabezas de atención en la estabilidad de generación de modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, KL frente a BF16) en la información disponible. El autor indica explícitamente que la calidad no se ha medido.

Los únicos datos medidos son de velocidad y de reducción de bucles:

| Metrica | Resultado |
|---|---|
| Bucles de repetición, conjunto 1 (original Unbound -> este modelo) | 16/24 (67%) -> 7/24 (29%), p = 0,02 |
| Bucles de repetición, conjunto 2 | 10/27 -> 2/27, p = 0,019 |
| Bucles en prompts que no fallaban antes | 0/8 |
| Velocidad, código (2x RTX 3090, TP2 + DFlash2, greedy, 256 tokens) | 529-547 tokens/s |
| Velocidad, prosa (mismas condiciones) | 417-422 tokens/s |
| Velocidad, matemáticas (mismas condiciones) | 720-722 tokens/s |
| Velocidad con temperatura 1.0, código / prosa / matemáticas | 503-552 / 382-389 / 627-664 tokens/s |
| Aceptación media de longitud DFlash2 | 3,20 (57,5% de tokens borrador aceptados) |
| RAM de host residente | ~40 GiB |

## Requisitos de hardware

- **VRAM estimada**: el repo ocupa 25,1 GB; con overhead de servidor QEngine y caché KV para contexto largo, se recomienda al menos 48 GB de VRAM en total (por ejemplo, 2x RTX 3090 de 24 GB en TP2, configuración medida por el autor).
- **GPU recomendadas**: 2x RTX 3090 (configuración validada), A100 40/80 GB, H100; el servidor QEngine es solo CUDA.
- **GPU de consumo**: sí, en 2x RTX 3090; no se documenta que quepa en una sola GPU de 24 GB.
- **Despliegue**: exclusivamente mediante el servidor QEngine (build `f82b3ff`, QEngine 1.7.2) en Docker con `--gpus all`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Dependencias externas**: requiere descargar aparte `ngram_int8.safetensors` y `token_rank.bin` de `bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine`, y el modelo borrador `RadixArk/Qwen4-35B-A3B-Dflash2` en la subcarpeta `dflash2/`.
- **Latencia y throughput**: 529-547 tokens/s en código, 417-422 en prosa y 720-722 en matemáticas con decodificación especulativa y thinking desactivado, sobre 2x RTX 3090.
- **RAM de sistema**: unos 40 GiB residentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| firelzrd/Qwen4-35B-A3B-Unbound-RR-QEngine | 35B totales / 3B activos | 262.144 | GPTQ INT4 + densos INT8 | Apache-2.0 (atribucion nokeep) | Edicion RR anti-bucle; sin benchmarks de calidad |
| firelzrd/Qwen4-35B-A3B-Unbound-RR (BF16) | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 (atribucion nokeep) | Modelo base de esta cuantizacion; mismas mediciones de bucle |
| bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine | 35B totales / 3B activos | no disponible | INT4 + densos INT8 | no disponible | Mismo layout QEngine, sin edicion RR; fuente de los assets n-gram |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 (original) | Apache-2.0 | Modelo base de Alibaba Cloud, sin modificaciones anti-bucle |

No se dispone de datos de rendimiento comparativo (benchmarks de precisión) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- **Estado candidato**: el autor declara que solo se midieron el efecto anti-bucle y la velocidad; no hay benchmarks de precisión ni KL frente al BF16, por lo que la degradación de calidad por la cuantización INT4 es desconocida.
- **Muestras pequeñas**: las mediciones de bucles provienen de una única sesión de conversaciones agénticas de coding (24 y 27 casos), con tamaños muestrales reducidos.
- **Dependencia de infraestructura propietaria**: requiere el servidor QEngine (solo CUDA) y assets externos (tabla n-gram, modelo borrador DFlash2); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- **Riesgo de alucinación**: no evaluado; la cuantización INT4 y la edición de cabezas de atención pueden alterar el comportamiento en tareas de precisión factual.
- **Idiomas**: no se documenta el conjunto de idiomas soportados; la calibración solo cubre inglés y japonés además de código y function calling.
- **Licencia**: Apache-2.0, pero el NOTICE del modelo base exige atribuir "Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai a cualquiera que ofrezca el modelo o un derivado como servicio alojado, API o parte de un producto.
- **Edición RR no validada de forma independiente**: la anulación de columnas en `o_proj` de la capa 39 se aplicó tras la calibración y no se ha medido su impacto en tareas distintas de la reducción de bucles.
- **Visión desactivada**: el ejemplo de despliegue arranca con `--vision 0`; no se documenta el soporte multimodal real.
- **Contexto de 262.144 tokens**: aunque configurado, no se aportan mediciones de calidad ni de latencia con contextos cercanos al máximo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR-QEngine
- Modelo base (BF16, edición RR): https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR
- Servidor QEngine (MIT): https://github.com/bpx03/QEngine
- Checkpoint de referencia del layout QEngine: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine
- Modelo borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo original de Alibaba Cloud: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Discusión sobre ablación de cabezas (idea original): https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/130
- nokeep: https://nokeep.ai
