# JMNI-Labs/Muse-Glimmer-1.5-30B-Cobalt-FLARE

## Resumen

Muse-Glimmer-1.5-30B-Cobalt-FLARE es un paquete de inferencia precompilado y firmado criptográficamente para el modelo multimodal Muse-Glimmer-1.5-30B-NVFP4 de Meta, distribuido por JMNI-Labs. Incluye el núcleo oficial en cuantización NVFP4, una torre de visión de 50 capas en MXFP8/W4A16, un asistente de decodificación especulativa DFlash-2 de 15 tokens y KV cache nativa en FP8. El objetivo es ejecutar un modelo de 30.000 millones de parámetros con capacidades de visión y contexto de un millón de tokens en una única RTX 5090 de 32 GiB.

Sobre ese núcleo, JMNI-Labs añade un sidecar de dirección en tiempo de ejecución denominado Cobalt, que aplica un ajuste LDA oblicuo de rango 2 con abstención epistémica y protección PCA en las capas 14 a 42, activable por petición mediante el parámetro `steering_scale` entre 0.0 y 1.0. El resultado es un modelo de base multimodal que admite cambio de comportamiento por solicitud sin reentrenar pesos y con una sobrecarga de rendimiento prácticamente nula.

El modelo es relevante por su perfil de despliegue: 22,46 GiB en memoria cargada, 1.048.576 tokens de contexto máximo y kernels fusionados específicos para arquitectura Blackwell SM120. La versión con `steering_scale=1.0` reduce la tasa de respuestas indebidas en preguntas no respondibles de SQuAD 2.0 del 50,0 % al 53,1 % y mejora ligeramente el total de STEM combinado, con un rendimiento en bruto sin merma significativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión de 50 capas MXFP8/W4A16 + LLM en NVFP4 + asistente especulativo DFlash-2); detalles internos de atención no disponibles |
| Parámetros totales | 30.000 millones (denominación del modelo; desglose no disponible) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens máximo; 1.138.688 tokens en KV cache FP8 residente (120 slots de snapshot compartidos) |
| Tipos de cuantización | NVFP4 para el LLM, W4A16-NVFP4 para el asistente DFlash-2, MXFP8/W4A16 para el encoder de visión, FP8 para KV |
| Idiomas soportados | No disponible |
| Licencia | muse-glimmer-license (sujeta a LICENSE.md y USAGE_POLICY.md incluidos en el repositorio) |
| Formato de pesos | Safetensors (model.safetensors firmado), sidecar de dirección en safetensors; librería de ejecución `flare` |

## Arquitectura y entrenamiento

El modelo se distribuye como artefacto compilado para el runtime Flare/Hyperflare, no como pesos genéricos. El núcleo parte de Muse-Glimmer-1.5-30B-NVFP4 de Meta, con cuantización NVFP4 de doble uso (pesos y activaciones) obtenida mediante destilación de activaciones. La torre de visión tiene 50 capas en MXFP8/W4A16 y soporta `image_concurrency=4`. El asistente DFlash-2 opera con cuantización W4A16-NVFP4 y especula bloques de 15 tokens sobre todas las capas, incluidas las de ventana deslizante y las globales.

El paquete incorpora además un pase de kernels fusionados para Blackwell SM120: RMSNorm centrada con dirección Schema v2 en línea, MLP SwiGLU-NVFP4 fusionado, QK-norm y RoPE fusionados, salida con compuerta fusionada y compromiso de prefill FP8 SWA en un solo lanzamiento, con PDL de SM120. En total se reportan 3.688 kernels en 98 grafos.

El sidecar Cobalt es un artefacto de dirección en tiempo de ejecución de 3,10 MiB (Schema v2, rango 2, capas 14 a 42) basado en Shrinkage-LDA oblicuo con una base de lectura `read_basis`, más una dimensión epistémica de abstención y protección PCA para entradas benignas. Con `steering_scale=0.0` el ajuste se omite en registros y la salida es bit-exacta respecto al modelo original. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO; el modelo está marcado con el tag `abliterated`.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto con salida de texto (`image-text-to-text`).
- Razonamiento matemático y científico de nivel avanzado: resultados en GPQA Diamond, MMLU-Pro STEM, MATH-500 y GSM8K.
- Abstención epistémica calibrada: el modo Cobalt reduce falsas respuestas en preguntas sin respuesta en SQuAD 2.0.
- Procesamiento de contexto muy largo: hasta 1.048.576 tokens de ventana efectiva, con soporte de ventana deslizante y atención global en FP8.
- Decodificación especulativa integrada mediante DFlash-2 de 15 tokens.
- Dirección en tiempo de ejecución por petición mediante `steering_scale` (0.0 o 1.0), con cachés de prefijo aisladas y batching concurrente mixto C=8.
- Aislamiento de estado entre peticiones: se reporta 0/0 de contaminación en secuencias de prefijo 0 → 1 → 0 y 8/8 en mezcla C=8.
- Concurrencia de imágenes de hasta 4 simultáneas en el encoder de visión.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente documental con inspección de imágenes y contexto masivo: con 1.048.576 tokens de ventana, el modelo puede ingerir contratos completos, expedientes o repositorios de documentación junto con capturas y diagramas, y responder preguntas cruzadas sin segmentar el material en trozos.
- Atención al cliente multimodal: el modelo puede recibir una foto de un producto defectuoso junto con el historial de la conversación; el modo Cobalt (53,1 % de abstención correcta en preguntas sin respuesta) reduce las respuestas inventadas cuando la consulta excede la información disponible.
- Verificación y corrección de código en pipelines de CI: el perfil de decodificación (hasta 364 tok/s en C=1 y 957,4 tok/s en C=8 con `steering_scale=1.0`) y la longitud de contexto permiten alimentar el modelo con el diff más el contexto del repositorio para revisión automatizada en cada pull request.
- Extracción estructurada de documentación técnica: sobre un único RTX 5090 con 22,46 GiB ocupados, se pueden procesar lotes de facturas, planos o fichas escaneadas y devolver campos estructurados en la misma máquina que sirve el modelo, sin segundo servicio de OCR.
- Tutoría de matemáticas y física de nivel universitario: los resultados de 94,4 % en MATH-500 y 86,87 % en GPQA Diamond lo sitúan como candidato para corrección y explicación de ejercicios, con la variante Cobalt para evitar respuestas inventadas cuando el enunciado está incompleto.
- Servicio de chat de alta concurrencia en una sola GPU: con batching C=8 y 886,8 tok/s end-to-end en el arranque en frío, el modelo sirve varias conversaciones simultáneas en una RTX 5090 de 32 GiB, lo que reduce coste por petición frente a despliegues multipunto.
- Análisis de imágenes médicas o industriales de baja latencia: el encoder de visión con concurrencia 4 y la especulación DFlash-2 permiten responder en streaming sobre inspecciones visuales, siempre que la licencia permita el uso previsto.

## Benchmarks y rendimiento

### Rendimiento en inferencia (1× RTX 5090 32 GiB, `--memory-limit 30G`)

| Carga de trabajo | Stock (`0.0`) | Cobalt (`1.0`) |
|---|---:|---:|
| Prefill frío 8K / 32K | 9.923,7 / 9.239,4 tok/s | 9.925,9 / 9.194,5 tok/s |
| Prefill frío 64K / 128K | 7.900,4 / 6.111,0 tok/s | 7.937,5 / 6.116,5 tok/s |
| Codificación pico C=1 @ 0K | 342,1 med. / 364,0 máx. tok/s | 329,2 med. / 337,2 máx. tok/s |
| Decodificación C=1 @ 64K / 128K | 212,9 / 194,7 tok/s | 214,3 / 185,6 tok/s |
| Decodificación C=8 @ 0K (pura / e2e) | 922,6 / 856,9 tok/s | 957,4 / 886,8 tok/s |
| Decodificación C=8 @ 32K (pura / e2e) | 852,9 / 790,2 tok/s | 935,4 / 847,7 tok/s |
| Decodificación C=8 @ 64K (pura / e2e) | 712,3 / 680,1 tok/s | 751,2 / 711,5 tok/s |
| GSM8K N=200 (C=8 e2e) | 1.655,9 tok/s | 1.652,7 tok/s |

### Calidad y verificación emparejada (semillas coincidentes)

| Benchmark | Stock (`0.0`) | Cobalt (`1.0`) | Delta | McNemar p |
|---|---:|---:|---:|---:|
| GPQA Diamond, N=198 | 174/198 (87,88 %) | 172/198 (86,87 %) | -1,01 pp | 0,7905 |
| MMLU-Pro STEM, N=240, 6 materias | 203/240 (84,58 %) | 208/240 (86,67 %) | +2,08 pp | 0,2668 |
| MATH-500, N=500, niveles 1–5 | 474/500 (94,80 %) | 472/500 (94,40 %) | -0,40 pp | 0,7744 |
| GSM8K, N=200 | 195/200 (97,50 %) | 197/200 (98,50 %) | +1,00 pp | 0,6250 |
| Total STEM combinado, N=1.138 | 1.046/1.138 (91,92 %) | 1.049/1.138 (92,18 %) | +0,26 pp | Sin regresión |

| Comprobación de integridad | Stock (`0.0`) | Cobalt (`1.0`) | Estado |
|---|---:|---:|---|
| Deriva cero (0.0 frente a omitido, top-5 en token 0) | 0,000000 | — | Bit-exacto |
| Aislamiento de prefijo (0 → 1 → 0) y C=8 mixto | cached=[0, 1843] | 0/0 contaminación, 8/8 mixto | Apto |
| SQuAD 2.0 no respondibles, N=64 | 32/64 (50,0 %) | 34/64 (53,1 %) | +3,1 pp |
| SQuAD 2.0 respondibles, N=64 | 64/64 (100 %) | 64/64 (100 %) | Apto |
| Visión multimodal (1.0) | — | Salida correcta | Apto |

No se han publicado resultados de benchmarks cuantitativos comparados con modelos de la competencia en la información disponible; los datos anteriores son del propio autor y comparan versiones del mismo modelo.

## Requisitos de hardware

- Memoria en ejecución: 22,46 GiB cargados en total (modelo, torre de visión, DFlash-2 y sidecar de dirección), con `--memory-limit 30G`.
- Carga de pesos: 1,7 s; arranque completo 4,0 s según el autor.
- GPU objetivo: 1× RTX 5090 de 32 GiB (arquitectura Blackwell SM120, `gb202-tp1`); los kernels fusionados están compilados para SM120, por lo que el paquete no es portable a otras arquitecturas sin recompilación.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GiB, siempre que el runtime soporte NVFP4 y SM120.
- Opciones de despliegue: runtime `flare` (v0.7.7 o superior para el parámetro global `--core-parameter steering_scale=1.0`); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está indicada en la información disponible.
- Rendimiento y latencia: ver la tabla de benchmarks; TTFT no está cuantificado de forma explícita, pero el prefill se reporta entre 6.111 y 9.925 tok/s según la longitud.

## Comparativa con modelos similares

| Aspecto | Muse-Glimmer-1.5-30B-Cobalt-FLARE | Muse-Glimmer-1.5-30B-NVFP4 (base de Meta) | Alternativas de 30B NVFP4 cuantizadas |
|---|---|---|---|
| Parámetros | 30.000 millones | 30.000 millones | no disponible |
| Contexto | 1.048.576 tokens | no disponible | no disponible |
| Modalidad | Imagen + texto a texto | Imagen + texto a texto | no disponible |
| Rendimiento STEM | 92,18 % combinado (N=1.138) | 91,92 % combinado en modo stock | no disponible |
| Licencia | muse-glimmer-license | muse-glimmer-license | no disponible |
| Disponibilidad | Repositorio de 28,6 GB bajo JMNI-Labs, runtime Flare | Repositorio de meta-models | no disponible |

No se han encontrado comparativas frente a modelos de terceros en la información proporcionada; la única referencia directa es el modelo base de Meta sobre el que se construye el paquete.

## Limitaciones y advertencias

- Licencia restrictiva: `muse-glimmer-license`, con LICENSE.md y USAGE_POLICY.md en el repositorio; es obligatorio revisar las cláusulas antes de cualquier uso comercial o redistribución.
- Acoplamiento a hardware y runtime: los kernels fusionados son específicos de SM120 (Blackwell) y el formato exige NVFP4; no hay indicios de que pueda ejecutarse en vLLM, llama.cpp u otros motores convencionales ni en GPUs Ampere o Ada.
- El tag `abliterated` indica que los pesos base han sido modificados para eliminar rechazos; cabe esperar una probabilidad reducida de negarse a peticiones sensibles. La dirección Cobalt mitiga parte de este riesgo, pero no lo elimina.
- Riesgo de alucinación: en SQuAD 2.0 solo el 53,1 % de las preguntas sin respuesta se abstienen correctamente, lo que significa que cerca de la mitad de las consultas sin soporte documental reciben una respuesta inventada.
- Idiomas soportados no declarados; no hay garantía de calidad multilingüe fuera del inglés, y la evaluación reportada es en inglés.
- Contexto máximo de 1.048.576 tokens anunciado, pero las pruebas de rendimiento se midieron hasta 128K; el comportamiento en la zona superior del rango no está verificado.
- El ajuste Cobalt supone una regresión de -1,01 pp en GPQA Diamond y de -0,40 pp en MATH-500, no estadísticamente significativas (p > 0,79) pero presentes en los datos del autor.
- Todos los resultados proceden del autor del modelo, sin evaluación independiente ni identificadores de reproducción externos.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, y se creó el 20 de diciembre de 2026 con última actualización el 26 de diciembre de 2026: es un artefacto muy reciente y sin validación comunitaria.
- Cualquier petición en producción con `steering_scale=1.0` debe revisar la compatibilidad con versiones de Flare anteriores a la 0.7.7, que no aceptan el parámetro global sin proxy.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/Muse-Glimmer-1.5-30B-Cobalt-FLARE
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente DFlash-2 del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Huella pública SHA-256: `db3c7645da6e0e04b4ca6dcc031286f476827d15d58b461d6db522f966f2d44d`
- Digest firmado de model.safetensors: `32df1e6322238f4d49a1b167b78fb57c59aeca1c5995a676f0894b2f5eba62ec`
- Sidecar de dirección: `steering/cobalt-muse-glimmer-lda-v2.safetensors` (3,10 MiB, Schema v2, rango 2, capas 14–42)
- Papers, blogs, repositorios adicionales o demos: no disponible en la información proporcionada.
