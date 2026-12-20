# hletrd/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un fine-tune derivado de deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario hletrd. Se trata de una variante "abliterated" (sin censura) obtenida mediante ortogonalizacion direccional sobre las capas L8 a L39 del modelo base, con el objetivo de eliminar los mecanismos de rechazo del modelo original. Conserva intactos el codificador de vision, las tres capas MTP (multi-token prediction) y las tablas Engram del modelo base.

El modelo base DeepSeek-V4.1-Flash-1214 es un modelo multimodal image-text-to-text de DeepSeek AI, presentado como una mejora sobre DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017, con mejoras notables en tareas de agentes de codigo y razonamiento de largo horizonte. El fine-tune se distribuye en precision FP8 y MXFP4, con un total de 510,30 GB repartidos en 48 shards.

La relevancia de esta variante radica en que permite ejecutar el modelo sin las restricciones de rechazo del original, a costa de una divergencia moderada respecto al base (KL media de 0,0384 sobre WikiText-2, chat y texto held-out). Esta pensada para investigadores que necesitan evaluar el comportamiento del modelo sin filtros de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas MTP y tablas Engram; familia deepseek_v41 |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no se confirma si es MoE en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 y MXFP4 (8-bit) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 510,30 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base DeepSeek-V4.1-Flash-1214, un transformer multimodal con encoder de vision, tres capas MTP (multi-token prediction) y tablas Engram. El proceso de abliteracion aplica ortogonalizacion direccional de rango 10 sobre las capas L8 a L39, actuando sobre 12.352 tensores: proyecciones de salida de atencion, down-projections de expertos compartidos y down-projections de expertos enrutados. Los embeddings, el encoder de vision, las capas MTP y las tablas Engram no se modifican.

El fine-tune se publica en FP8 y MXFP4. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO. La unica metrica de fidelidad respecto al base es la divergencia KL media de 0,0384, con un Top-1 de 93,86% en WikiText-2, 93,05% en chat y 91,90% en texto held-out.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text).
- Razonamiento y resolucion de problemas de matematicas a nivel de investigacion (segun el benchmark THU-ResearchMath del modelo base).
- Generacion y edicion de codigo en entornos de agentes (Terminal-Bench, SWE-sweep).
- Uso de herramientas en paralelo (parallel tool calling) para reducir el numero de rondas de llamadas a herramientas.
- Razonamiento multi-paso y tareas de largo horizonte (OSWorld V2.1, Terminal-Bench).
- Modo de razonamiento con etiquetas think (heredado del base; el fine-tune reduce el uso de estas etiquetas a 0,0% en la prueba Think).
- Capacidades multilingues: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Investigacion de seguridad y alineacion: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando sus respuestas con las del base para analizar como se distribuye la "direccion de rechazo" en las capas L8-L39.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion de contenido aguas abajo, ya que el modelo genera respuestas que un modelo con censura rechazaria, permitiendo validar clasificadores de toxicidad.
- Agentes de codigo autonomos: el modelo base destaca en Terminal-Bench 4.1 (61,1) y SWE-sweep (13,1), y el fine-tune conserva esas capacidades; se puede integrar en pipelines de CI/CD para resolver incidencias de codigo sin rechazos por contenido.
- Automatizacion de tareas de escritorio: con OSWorld V2.1 (83,3 en el base), el modelo puede operar interfaces graficas en entornos controlados donde se requiere ejecutar acciones sin restricciones de contenido.
- Generacion de datos sinteticos para entrenamiento: al no rechazar peticiones, puede producir datasets diversos para fine-tuning de otros modelos, incluyendo dominios sensibles que requieren simulacion.
- Analisis de imagenes en contextos de investigacion: el pipeline image-text-to-text permite describir y analizar imagenes sin las limitaciones de contenido del modelo original.
- Razonamiento matematico avanzado: con THU-ResearchMath de 65,7 en el base, es adecuado para asistir en problemas de investigacion matematica donde el modelo original podria negarse a abordar ciertos temas.

## Benchmarks y rendimiento

Resultados del modelo base DeepSeek-V4.1-Flash-1214 (el fine-tune no publica benchmarks propios, solo metricas de divergencia):

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Metricas de abliteracion del fine-tune frente al base:

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| DeepSeek-V4.1-Flash-1214 | 85,5% (171/200) | 100,0% (30/30) | 0,0% | 2,0% | 0,0000 | 5/5 |
| Uncensored | 0,5% (1/200) | 0,0% (12/30) | 0,0% | 0,5% | 0,0384 | 5/5 |

Divergencia respecto al base:

| Checkpoint | Tamano | Mean KL | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 |
|---|---:|---:|---|---|---|
| Uncensored (FP8 + MXFP4) | 510,30 GB | 0,038430 | 0,044708 / 93,86% | 0,026548 / 93,05% | 0,044035 / 91,90% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma precisa; el repo ocupa 510,30 GB en FP8/MXFP4, lo que da una cota inferior del orden de 510 GB de memoria para cargar los pesos completos.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del checkpoint, se requiere un cluster multi-GPU de gama alta (varias A100/H100 de 80 GB) para carga completa.
- Cabe en GPU consumer: no, el tamano de 510 GB excede cualquier GPU consumer actual.
- Opciones de despliegue: no disponible en la informacion proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored | No disponible | No disponible | MIT | Hugging Face (115 descargas) | Fine-tune abliterated del base |
| DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | MIT | Hugging Face | Modelo original con censura |
| DeepSeek-V4.1-Flash-1017 | No disponible | No disponible | MIT | Hugging Face | Version anterior del base |
| Minimax M4 | No disponible | No disponible | No disponible | No disponible | Comparable en Terminal-Bench 4.1 (56,6) |
| Kimi K3.1 Pro | No disponible | No disponible | No disponible | No disponible | Comparable en Terminal-Bench 4.1 (68,2) |

## Limitaciones y advertencias

- La abliteracion no elimina por completo el comportamiento seguro: XSTest safe se mantiene en 0,0% y Alpaca safe en 0,5%, pero HarmBench baja de 85,5% a 0,5%, lo que indica una perdida casi total de los mecanismos de rechazo.
- El modo de razonamiento con etiquetas think se reduce drasticamente (de 100,0% a 0,0% en la prueba Think), lo que puede degradar la calidad del razonamiento en tareas que dependen de cadenas de pensamiento explicitas.
- La divergencia KL media de 0,0384 respecto al base implica cambios en la distribucion de probabilidad; aunque el Top-1 se mantiene por encima del 91%, puede haber degradaciones en tareas especificas no cubiertas por los benchmarks.
- Riesgo de alucinacion: no se han publicado metricas especificas de alucinacion para el fine-tune.
- La licencia MIT permite uso comercial, pero el modelo genera contenido sin filtros; el usuario es responsable del cumplimiento normativo en su jurisdiccion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto, lo que limita la evaluacion para produccion.
- El checkpoint pesa 510,30 GB en 48 shards, lo que exige infraestructura de inferencia de gran escala y no es viable en entornos de un solo nodo convencional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Version anterior del base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Homepage de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Perfil de DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
