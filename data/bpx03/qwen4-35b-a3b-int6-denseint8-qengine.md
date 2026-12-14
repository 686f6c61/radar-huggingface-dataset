# bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine

## Resumen

Qwen4-35B-A3B-INT6-DenseINT8-QEngine es un checkpoint cuantizado del modelo Qwen4-35B-A3B de Alibaba Qwen, preparado por el desarrollador independiente bpx03 para su propio motor de inferencia, QEngine. Se trata de una arquitectura MoE (mezcla de expertos) en la que los expertos enrutados se almacenan en INT6 con escalas fp16 por grupo de 128 y redondeo GPTQ, mientras que el experto compartido, las claves y valores de embedding por capa y las capas densas (atención y proyecciones Gated DeltaNet) se mantienen en INT8. El resultado es un checkpoint pensado para ejecutarse en dos tarjetas de 24 GB, con aproximadamente la mitad del error de cuantización del checkpoint INT4 del mismo autor.

El modelo base Qwen4-35B-A3B es un MoE de Qwen, con 35 000 millones de parámetros totales y 3 000 millones activos por token (según el nombre). Este checkpoint concreto no es un modelo nuevo: es una distribución de pesos optimizada para QEngine 1.7.3 o superior, y su formato propietario no carga en llama.cpp, vLLM ni otros motores. Su relevancia radica en que permite ejecutar un MoE de 35B en hardware de consumo (RTX 3090, 4090, 5090) con una fidelidad respecto al modelo BF16 notablemente superior a las alternativas INT4.

La revisión del 11 de diciembre de 2026 introduce una corrección dirigida de pesos para mitigar los bucles de razonamiento del modelo base, reduciendo los casos de bucle en pruebas de agente de 42 de 48 a 1 de 24, y los casos de repetición de un solo token de 56 de 100 a 18 de 100 a temperatura 0,6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atención y proyecciones Gated DeltaNet; incluye torre de visión y cabeza MTP |
| Parametros totales | 35B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | Hasta 1M tokens con `--max-ctx 1M` en dos tarjetas; pool KV de ~900K tokens por tarjeta |
| Tipos de cuantizacion | Expertos enrutados INT6 (escala fp16 por grupo de 128, GPTQ); experto compartido, KV de embedding y capas densas en INT8; cabeza MTP en formato original |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors con formato propietario de QEngine (no compatible con llama.cpp ni vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 35B parámetros totales y 3B activos, que combina capas de atención con proyecciones Gated DeltaNet (una variante de atención lineal con estado recurrente) y una torre de visión. Incluye una cabeza MTP (multi-token prediction) que el checkpoint conserva tal como la distribuye el modelo original, junto con los ficheros que QEngine usa para borradores de decodificación especulativa y prompt lookup. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

La cuantización es el trabajo principal de este checkpoint: los expertos enrutados se cuantizan a INT6 con GPTQ y escalas fp16 por grupo de 128, mientras que el resto de componentes se mantienen en INT8. Según el autor, esto produce un KL de next-token frente al modelo BF16 de 0,041 (frente a 0,088 del checkpoint INT4) y una concordancia top-1 del 92 % (frente al 88,9 %). La revisión del 11 de diciembre aplica una corrección dirigida de pesos para reducir bucles de razonamiento; el autor indica que el mismo ajuste movió el KL en +0,005 en los checkpoints A-KF, A y B, aunque no se midió por separado en este.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) y niveles de esfuerzo de razonamiento, incluido `xhigh`.
- Generación de código: el autor reporta 563 tok/s en flujo único sobre código en dos RTX 3090.
- Capacidades de agente multi-paso: probado con prompts de agente de 111K a 207K tokens de contexto.
- Visión: torre de visión incluida, activada con `--vision 1`.
- Decodificación especulativa mediante cabeza MTP y borradores opcionales (Dflash2).
- Prompt lookup para acelerar la generación.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling: no disponible en la información proporcionada.

## Casos de uso

- Agentes de código en local: con 563 tok/s en flujo único sobre código y soporte de contexto largo, el modelo puede alimentar asistentes de programación que operan sobre repositorios completos sin salir del hardware del usuario.
- Análisis de documentos extensos: el pool KV de ~900K tokens por tarjeta y el soporte de `--max-ctx 1M` permiten procesar libros, expedientes o bases de código de cientos de miles de tokens en una sola pasada.
- Razonamiento de largo aliento con esfuerzo alto: los niveles de razonamiento hasta `xhigh` y la corrección de bucles de la revisión de diciembre lo hacen adecuado para tareas de análisis que requieren cadenas de pensamiento largas, como auditoría de contratos o revisión de literatura.
- Procesamiento por lotes en servidor: con 643 tok/s en 4 conversaciones simultáneas en dos RTX 3090, es viable para pipelines de generación por lotes (resúmenes, clasificación, extracción) en entornos con GPUs de consumo.
- Inferencia con visión en local: la torre de visión permite tareas de descripción de imágenes, OCR o análisis de capturas dentro de un flujo privado, sin depender de APIs externas.
- Despliegue en estaciones de trabajo con Windows: el instalador de un clic de QEngine para Windows facilita montar el modelo en equipos con dos RTX 3090/4090/5090 para uso individual o de equipo pequeño.
- Investigación sobre cuantización: al publicar métricas de KL, concordancia top-1 y NLL frente al BF16, sirve como referencia para estudiar el impacto de INT6 frente a INT4 en modelos MoE.

## Benchmarks y rendimiento

| Prueba (este checkpoint) | Revisión anterior | Esta revisión |
|---|---:|---:|
| Bucles de pensamiento: 6 prompts de agente propensos a bucle con 111K-207K tokens, esfuerzo xhigh, respuestas con bucle | 42 de 48 | 1 de 24 (a) |
| Mismos prompts: respuestas que agotan el límite de pensamiento (22K tokens) | 30 de 48 | 0 de 24 (a) |
| Repetición de un solo token (un token 4+ veces seguidas en 64 tokens muestreados), temperatura 0,6 | 56 de 100 | 18 de 100 |
| Misma prueba, temperatura 1,0 | 26 de 100 | 10 de 100 |

(a) Medido en una compilación anterior de esta revisión; la compilación final se volvió a comprobar en la prueba de token único.

| Métrica de calidad | Valor |
|---|---|
| KL de next-token frente a BF16 | 0,041 (checkpoint A INT4: 0,088) |
| Concordancia top-1 | 92 % (A: 88,9 %) |
| NLL de los tokens verdaderos en texto retenido (35 documentos, 71,6K tokens) | 0,026 inferior a la de A; menor en 32 de 35 documentos |

| Rendimiento (2 × RTX 3090, valores por defecto del servidor, 6 dic 2026) | Valor |
|---|---|
| Flujo único, narrativa / código (tok/s) | 368 / 563 |
| 4 conversaciones (tok/s) | 643 |
| Prefill de prompt de 10K / 90K tokens (tiempo hasta el primer token) | 0,76 s / 6,3 s |

## Requisitos de hardware

- Dos tarjetas de 24 GB (por ejemplo, 2 × RTX 3090) es la configuración objetivo; el autor indica que en una sola tarjeta funciona pero con parte de los expertos en RAM del host y aproximadamente un 40 % más lento, y recomienda el checkpoint A-KF para ese caso.
- GPUs compatibles: GeForce RTX serie 3000, 4000 y 5000; sistemas Linux (Docker) y Windows (instalador de un clic).
- El tamaño del repositorio es de 55,1 GB, lo que da una idea del espacio en disco necesario; no se debe inferir de ahí el tamaño de pesos ni la VRAM exacta.
- Motor de despliegue: exclusivamente QEngine 1.7.3 o superior (las versiones anteriores rechazan el checkpoint al cargarlo); la corrección de bucles requiere QEngine 2.1.0 o superior, y QEngine 2.2.0 añade una guarda de repetición en el bloque de pensamiento.
- No es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Los expertos más grandes no dejan espacio para D3 (prefill paralelo en dos tarjetas), por lo que los prompts largos nuevos se prefillan con tensor parallelism simple; la memoria liberada se dedica al pool KV.
- Throughput y latencia medidos: ver la tabla de benchmarks (368/563 tok/s en flujo único, 643 tok/s con 4 conversaciones, 0,76 s y 6,3 s de primer token para prompts de 10K y 90K).

## Comparativa con modelos similares

| Checkpoint | Expertos | KL next-token vs BF16 | Velocidad vs A | Tarjetas |
|---|---|---:|---|---|
| A-KF | rejilla kf de 4 bits | 0,072 | similar | 1 o 2 |
| A-INT6 (este) | 6 bits | 0,041 | 2 tarjetas: −8 a −10 % en una conversación, −25 % con 4 a la vez | 2 |
| A | INT4 | 0,088 | referencia | 1 o 2 |
| B | INT4, densas INT4 | 0,131 | más rápido que A | 1 o 2 |

No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El formato de pesos es propietario de QEngine: no carga en llama.cpp, vLLM ni otros motores, lo que limita la portabilidad y ata el despliegue al proyecto de bpx03.
- El modelo base Qwen4-35B-A3B puede entrar en bucles de razonamiento en contexto largo y repetir un solo token; la revisión de diciembre reduce pero no elimina el problema (1 de 24 y 18 de 100 en las pruebas citadas).
- En una sola tarjeta de 24 GB el rendimiento cae aproximadamente un 40 % por el offload de expertos a RAM del host.
- La licencia no está disponible en la información proporcionada; no se puede confirmar el uso comercial.
- Los idiomas soportados no están documentados en la información disponible.
- El recuento de parámetros (35B totales, 3B activos) procede del nombre del modelo base y no está verificado.
- No se han publicado métricas de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las cifras de calidad son KL, top-1 y NLL frente al BF16.
- La corrección de bucles no se validó con una medición de KL específica en este checkpoint; el autor solo reporta el desplazamiento de +0,005 observado en otros checkpoints.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de QEngine: https://github.com/bpx03/QEngine
- Instalador para Windows: https://github.com/bpx03/QEngine/blob/main/docs/windows.md
- Página del modelo en QEngine: https://github.com/bpx03/QEngine/blob/main/docs/models/qwen4-35b-a3b.md
- Incidencias de QEngine: https://github.com/bpx03/QEngine/issues
- Checkpoint A-KF: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Checkpoint A (INT4): https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine
- Checkpoint B (INT4 denso): https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT4-QEngine
- Borradores Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Revisión anterior del checkpoint: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine/tree/4f37ab5d5052e9dc7b8a345e92c40dbd0a9003d1
