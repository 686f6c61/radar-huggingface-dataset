# kingjones777/Muse-Glimmer-1.5-30B-ROCmFP4-GGUF

## Resumen

Muse-Glimmer-1.5-30B-ROCmFP4-GGUF es una cuantización en 4 bits con el formato propietario ROCmFP4 (tipo GGUF 101) del modelo denso Muse-Glimmer-1.5-30B, publicada por el usuario kingjones777. El modelo base lo desarrolla Meta (repositorio meta-models/Muse-Glimmer-1.5-30B) y esta variante está optimizada específicamente para máquinas AMD "Strix Halo" con GPU integrada gfx1151, como el Ryzen AI Max+ 395 con 128 GiB de memoria unificada.

El modelo base es un transformer denso de 52 capas con 27.854.794.240 parámetros, contexto de entrenamiento de 1M de tokens, capacidades de razonamiento, tool calling y entrada de texto e imagen. Esta build añade el drafter DFlash2 de Meta para decodificación especulativa con verificación exacta, y se sirve mediante el motor Super Roc (versión 0.26.5 o superior), que no depende de llama.cpp porque este no reconoce el tipo tensorial ROCmFP4.

Su relevancia es acotada pero específica: cubre el hueco de ejecución de un modelo de 30B en hardware AMD integrado con memoria unificada, donde las cuantizaciones estándar Q4_K_M rinden peor, y publica cifras medidas en un chip concreto en lugar de estimaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, arquitectura GGUF `muse-glimmer` |
| Parámetros totales | 27.854.794.240 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 1M tokens en entrenamiento; 32.768 tokens en la configuración medida |
| Tipos de cuantización | ROCmFP4 (tipo GGUF 101) para todas las matrices de pesos; normas en F32; drafter INT4-Q4_K; proyector de visión INT4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo, drafter y proyector de visión en ficheros separados) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con 27.854.794.240 parámetros, según los metadatos del Hub. La model card indica contexto de entrenamiento de 1M de tokens, capacidades de razonamiento y tool calling, y entrada multimodal de texto e imagen mediante un proyector de visión propio de Meta. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La contribución técnica de esta variante es la cuantización ROCmFP4 generada con la herramienta `superroc-quant` a partir del GGUF BF16 convertido del modelo base (revisión `4bc2b4050e`). Se cuantizan todas las matrices de pesos 2-D a tipo 101 y se mantienen las normas en F32. La decodificación especulativa usa el drafter DFlash2 de Meta sin modificar (revisión `916bf4e673`), con 4 tokens de borrador y verificación exacta: cada token propuesto se contrasta con el siguiente token del propio modelo antes de aceptarse. El motor Super Roc fija y renderiza de forma nativa la plantilla de chat de Muse Glimmer 1.5 y mantiene la caché de conversación en RAM y en disco.

## Capacidades

- Generación de texto conversacional con plantilla de chat nativa.
- Razonamiento con etiquetas think y niveles de esfuerzo configurables: `low`, `medium`, `high` y `xhigh` (por defecto), ajustables por petición mediante `reasoning_effort`.
- Modo sin razonamiento: `"chat_template_kwargs": {"enable_thinking": false}`.
- Tool calling / function calling nativo, con soporte de turnos de dos llamadas y de la petición de seguimiento.
- Entrada de imagen mediante el proyector de visión de Meta (2,9-4,3 s por imagen, incluida la respuesta).
- Decodificación especulativa con drafter DFlash2 y verificación exacta.
- Servidor HTTP compatible con la API de OpenAI.
- Contexto operativo medido hasta 32K tokens; el entrenamiento declara 1M.
- Multilingüismo: no disponible (no se documentan idiomas).

## Casos de uso

- Asistente de código local en un Ryzen AI Max+ 395: con 42,9 tok/s de generación tras un prompt de 1K y 22,7 tok/s a 32K, el modelo sirve para autocompletado y refactorización en un equipo sin GPU dedicada, usando tool calling para invocar el sistema de ficheros o ejecutar tests.
- Agente con múltiples pasos y herramientas: el soporte nativo de tool calling, verificado con 30 de 30 casos sin razonamiento, permite cadenas de llamadas a herramientas con seguimiento de la conversación y caché en disco para reanudar sesiones.
- Atención al cliente con contexto largo: la ventana medida de 32K tokens y la caché de conversación en RAM permiten mantener hilos multi-turno extensos sin reprocesar el historial completo.
- Análisis de documentos e imágenes: el proyector de visión procesa una imagen en 2,9-4,3 s, adecuado para extracción de datos de capturas, diagramas o documentos escaneados en un flujo local.
- Razonamiento matemático y científico con esfuerzo ajustable: los niveles `low` a `xhigh` permiten gastar más tokens de razonamiento en problemas complejos y desactivarlo en consultas simples; en un conjunto fijo de 27 preguntas de matemáticas, ciencia y opción múltiple, esta build respondió 26 correctamente (96,3 %).
- Despliegue en entornos con memoria unificada AMD: el fichero de 14,82 GB más 1,88 GB de drafter y 1,66 GB de proyector caben con holgura en 128 GiB de memoria unificada, lo que permite servir el modelo junto a otras cargas en el mismo chip.
- Procesado por lotes de prompts largos: el preprocesado de prompts alcanza 631,4 tok/s con 30.612 tokens, útil para indexación, resumen o clasificación de documentos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas cifras de calidad son las de la evaluación propia del autor sobre 27 preguntas de razonamiento: 26 de 27 correctas (96,3 %), frente a 25 de 27 de la receta anterior de Super Roc.

Rendimiento medido en un Ryzen AI Max+ 395 (gfx1151, ROCm 7.2.4, 128 GiB), Super Roc 0.26.5, media de 3 ejecuciones con caché de prompt en frío:

| Prompt (tokens) | 2.786 | 10.312 | 30.612 |
|---|---:|---:|---:|
| Preprocesado (tok/s) | 719,4 | 672,2 | 631,4 |

| Generación (tok/s) | 1K | 8K | 16K | 32K |
|---|---:|---:|---:|---:|
| Código | 42,9 | 24,6 | 25,9 | 22,7 |
| Prosa | 38,1 | 29,6 | 26,8 | 22,3 |

Comparación de referencia con Muse Glimmer 1.0 en el mismo chip (modelo y fichero distintos, no es una comparación emparejada):

| Motor, fichero, fecha | Prompt 2K | Prompt 8K | Generación, prompt corto | Generación, 32K |
|---|---:|---:|---:|---:|
| Otro motor, Q4_K_M + DFlash2 (profundidad 3), 2026-12-01 | 526,6 | 524,2 | 28,2 | 23,3 |
| llama.cpp ROCm, Q4_K_M + DFlash2, 2026-11-13 | 369,7 | 379,2 | 21,0 | 21,0 |
| llama.cpp ROCm b10362, cuantización de 17 GB, 2026-08-11 | 427,9 | no disponible | 12,4 (sin drafter) | no disponible |

## Requisitos de hardware

- VRAM/memoria: el fichero del modelo ocupa 14,82 GB; con drafter (1,88 GB) y proyector de visión (1,66 GB) el total ronda los 18,4 GB, que coincide con el tamaño del repositorio. En memoria unificada se suma el espacio de la caché KV para el contexto elegido.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo) con 128 GiB de memoria unificada es el único hardware con cifras publicadas. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: encaja en equipos con memoria unificada de 32 GiB o más; no hay mediciones en GPUs de consumo discretas.
- Despliegue: exclusivamente Super Roc 0.26.5 o superior, mediante `superroc serve llm -m Muse-Glimmer-1.5-30B-Q4_0-ROCmFP4-FAST.gguf --recipe auto`. llama.cpp estándar no es compatible porque no reconoce el tipo tensorial 101 (ROCmFP4).
- Latencia y throughput: preprocesado de 631,4 a 719,4 tok/s; generación de 38,1 a 42,9 tok/s con prompt de 1K y de 22,3 a 22,7 tok/s a 32K; 2,9-4,3 s por imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en Strix Halo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B ROCmFP4 (esta build) | 27,85B denso | 1M entrenamiento, 32K medido | 719 tok/s preprocesado, 38-43 tok/s generación a 1K | Apache 2.0 | GGUF en Hugging Face, requiere Super Roc |
| Muse Glimmer 1.0 30B, Q4_K_M + DFlash2 (otro motor) | 30B | no disponible | 526,6 tok/s preprocesado 2K, 28,2 tok/s generación corta | no disponible | GGUF |
| Muse Glimmer 1.0 30B, Q4_K_M + DFlash2 (llama.cpp ROCm) | 30B | no disponible | 369,7 tok/s preprocesado 2K, 21,0 tok/s generación | no disponible | GGUF, llama.cpp |
| Muse Glimmer 1.0 30B, cuantización 17 GB (llama.cpp ROCm b10362) | 30B | no disponible | 427,9 tok/s preprocesado 2K, 12,4 tok/s sin drafter | no disponible | GGUF, llama.cpp |

Las filas de Muse Glimmer 1.0 son versiones anteriores y ficheros distintos: sirven como referencia de orden de magnitud, no como comparación emparejada.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp estándar: el tipo GGUF 101 (ROCmFP4) solo lo entiende Super Roc 0.26.5 o posterior; el modelo no arranca en motores convencionales.
- Dependencia de un motor de un único autor: Super Roc es un proyecto de kingjones30; no hay ecosistema alternativo verificado para este formato.
- Contexto operativo: las mediciones llegan a 32K tokens; el contexto de entrenamiento de 1M no está validado en esta build.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación; la única métrica de calidad es un conjunto propio de 27 preguntas.
- Sesgos: no hay información sobre sesgos demográficos, culturales o lingüísticos; los idiomas soportados no están documentados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los ficheros de drafter y proyector provienen de meta-models/Muse-Glimmer-1.5-30B y conviene verificar sus términos.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin verificación independiente de las cifras publicadas.
- Los resultados de rendimiento corresponden a un único chip y una única configuración de software; no hay datos en otras GPUs ni en otros niveles de cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Muse-Glimmer-1.5-30B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF oficial del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Medición publicada de llama.cpp en Strix Halo con Muse Glimmer 30B: https://www.soothill.io/blog/2026/08/11/muse-glimmer-30b-strix-halo-rocm-vulkan/
