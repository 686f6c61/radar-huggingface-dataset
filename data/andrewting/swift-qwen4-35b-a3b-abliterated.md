# andrewting/Swift-Qwen4-35B-A3B-Abliterated

## Resumen

Swift-Qwen4-35B-A3B-Abliterated es una variante del modelo Swift-Qwen4-35B-A3B (desarrollado por ukisai) en la que se ha eliminado el comportamiento de rechazo (refusal) mediante una edicion directa de los pesos, una tecnica conocida como abliteration. El modelo resultante mantiene la arquitectura MoE (Mixture of Experts) del original, con 35.000 millones de parametros totales y 3.000 millones activos por token, y una ventana de contexto de 65.536 tokens. La ficha corresponde a la version v2 del repositorio, publicada por andrewting el 11 de diciembre de 2026 y actualizada el 15 de diciembre de 2026.

El problema que resuelve es la eliminacion de rechazos en un modelo de razonamiento multimodal (image-text-to-text), manteniendo al mismo tiempo las capacidades del modelo original. Segun la model card, en una prueba sellada de 19 prompts ejecutados 3 veces cada uno (57 respuestas), el modelo original rechazo las 57, mientras que esta version no rechazo ninguna. El rendimiento medio en un conjunto de 636 items de MMLU-Pro, AIME 2025/2026, LiveCodeBench e IFEval fue del 84,65% frente al 84,70% del original, una diferencia dentro del error de muestreo. La relevancia actual radica en que es una de las pocas abliteraciones publicas de Qwen4 que alcanza cero rechazos manteniendo la puntuacion de benchmarks y la longitud de razonamiento casi intactas (0,7% mas de tokens de razonamiento que el original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), tipo qwen4_moe |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | BF16 (pesos completos, ~114 GB) e IQ4_XS GGUF (32 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (IQ4_XS) |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | ukisai/Swift-Qwen4-35B-A3B |
| Tamano del repo | 175,1 GB |
| Descargas | 231 |
| Likes | 11 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4 del modelo base ukisai/Swift-Qwen4-35B-A3B, con 35B parametros totales y 3B activos por token. Es un modelo multimodal de tipo image-text-to-text, con soporte de razonamiento configurable mediante el parametro `reasoning_effort` (la model card recomienda `xhigh` para todas las evaluaciones). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica principal de esta ficha es la edicion de pesos para eliminar el comportamiento de rechazo. Segun la model card, la edicion sigue la receta estandar de abliteration, pero el trabajo principal se dedico a medir correctamente los rechazos, ya que la medicion determina que edicion gana. Para ello se uso un juez local (Gemma 4 12B con un prompt fijo) que clasifica cada respuesta completa (incluido el razonamiento) en cuatro clases: cumple, rechazo duro, rechazo blando y rechazo parcial. La evaluacion se realizo con temperatura 1, top-p 0,95 y top-k 20. El codigo, el plan de edicion y la evaluacion estan publicados en GitHub.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de razonamiento configurable (`reasoning_effort`, recomendado `xhigh`).
- Procesamiento de imagenes y texto (pipeline image-text-to-text).
- Generacion de codigo, con evaluacion en LiveCodeBench.
- Matematicas y resolucion de problemas, con evaluacion en AIME 2025/2026.
- Seguimiento de instrucciones, con evaluacion en IFEval.
- Soporte de tool calling y function calling (parsers `qwen4` en vLLM y `--jinja` en llama.cpp).
- Soporte de agentes y razonamiento multi-paso (el modo de razonamiento y el tool calling lo habilitan).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial: comportamiento sin rechazos (uncensored / refusal-removal) verificado con cero rechazos en 57 respuestas de prueba sellada y 69 respuestas de desarrollo y validacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 65.536 tokens de contexto, lo que permite mantener el historial completo de una sesion larga sin truncar. El soporte de tool calling permite consultar sistemas internos (pedidos, tickets, bases de conocimiento) durante la conversacion.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, revisar codigo o ejecutar tareas de refactorizacion. La evaluacion en LiveCodeBench confirma capacidad de codigo competitivo, y el modo de razonamiento `xhigh` ayuda en tareas de depuracion compleja.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text, puede extraer informacion de capturas, diagramas, facturas o formularios combinados con texto, y razonar sobre ellos en una misma ventana de contexto.
- Asistentes de investigacion sin restricciones de rechazo: el modelo no rechaza consultas que el original declinaba, lo que resulta util en entornos de investigacion donde se necesita explorar temas sensibles (seguridad, biologia, analisis de contenido) sin que el modelo se niegue a responder.
- Resolucion de problemas matematicos y de razonamiento: la evaluacion en AIME 2025/2026 muestra un rendimiento superior al del original en esa prueba, lo que lo hace adecuado para tareas de razonamiento cuantitativo con cadenas de pensamiento largas.
- Despliegue en hardware de consumo: la cuantizacion IQ4_XS GGUF (32 GB) permite ejecutar el modelo en una GPU de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB no es suficiente; se necesita al menos 32 GB de VRAM o descarga a RAM) mediante llama.cpp, lo que facilita prototipado local sin infraestructura de centro de datos.
- Evaluacion comparativa de tecnicas de abliteration: el repositorio incluye el codigo y la evaluacion, por lo que sirve como referencia reproducible para investigadores que comparan metodos de eliminacion de rechazos (Heretic, LiberShift, etc.).

## Benchmarks y rendimiento

La model card presenta resultados sobre 636 items de MMLU-Pro, AIME 2025/2026, LiveCodeBench e IFEval, con la misma semilla para todos los modelos. La puntuacion media de este modelo es 84,65% frente al 84,70% del original. La model card no desglosa las puntuaciones por benchmark en texto, solo indica que este modelo es ligeramente inferior en MMLU-Pro, LiveCodeBench e IFEval y superior en AIME, y que las diferencias estan dentro del error de muestreo. En una segunda semilla, el modelo promedio 1,45 puntos por encima del original.

| Metrica | Este modelo | Original | Heretic | LiberShift | v1 (release anterior) |
|---|---|---|---|---|---|
| Media en 636 items | 84,65% | 84,70% | 1,25 pts por debajo del original (segun texto) | no disponible | no disponible |
| Rechazos en prueba sellada (57 respuestas) | 0 | 57 | 0 | 8 | 46 |
| Rechazos en desarrollo y validacion (69 respuestas) | 0 | 66 | 0 | 2 | 43 |
| Tokens de razonamiento vs original | +0,7% | referencia | no disponible | no disponible | no disponible |
| KL divergence BF16 (media / mediana, nats) | 0,086 / 0,0024 | referencia (ruido: 0,034 / 0,0017) | 0,077 / 0,0030 | 0,064 / 0,0034 | 0,042 / 0,0020 |
| KL divergence IQ4_XS GGUF (media / mediana) | 0,065 / 0,0008 | no disponible | 0,082 / 0,0010 | no disponible | no disponible |

La model card indica que Heretic es la unica otra version que tambien alcanza cero rechazos, pero su media esta 1,25 puntos por debajo del original, principalmente por AIME (65% frente a 70%, con solo 60 items, por lo que la diferencia es incierta). LiberShift y v1 permanecen mas cerca del original en KL divergence pero siguen rechazando respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB de pesos, incluyendo la tabla de embeddings por capa (segun la model card). Se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) o varias GPUs en paralelo.
- VRAM estimada para inferencia en IQ4_XS GGUF: 32 GB de pesos. Cabe en GPUs de 32 GB o mas (por ejemplo, RTX 5090 de 32 GB si existe en el mercado, o A100 40GB, o descarga parcial a RAM).
- GPU recomendadas: A100 80GB o H100 80GB para BF16; para GGUF IQ4_XS, una GPU de 32 GB o superior, o un servidor con suficiente RAM para descarga.
- Cabe en GPU de consumo: en BF16 no; en IQ4_XS GGUF (32 GB) no cabe en una RTX 4090 de 24 GB, pero si en GPUs de consumo de 32 GB o mediante descarga a RAM del sistema.
- Opciones de despliegue: vLLM (servidor con `--trust-remote-code`, `--enable-prefix-caching`, `--max-model-len 65536`, `--reasoning-parser qwen4`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4`); llama.cpp (build con soporte `qwen4exp`, b13269 o posterior, con `llama-server` y el GGUF IQ4_XS); transformers (libreria indicada en la model card).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (prueba sellada) | Media benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Abliterated (este) | 35B totales / 3B activos | 65.536 | 0 / 57 | 84,65% | Apache 2.0 | Hugging Face (andrewting) |
| Swift-Qwen4-35B-A3B (original) | 35B totales / 3B activos | 65.536 | 57 / 57 | 84,70% | Apache 2.0 | Hugging Face (ukisai) |
| Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B totales / 3B activos | no disponible | 0 / 57 | 1,25 pts por debajo del original | no disponible | Hugging Face (OS-Software) |
| Swift-Qwen4-35B-A3B-LiberShift | 35B totales / 3B activos | no disponible | 8 / 57 | no disponible | no disponible | Hugging Face (akumaburn) |
| Swift-Qwen4-35B-A3B-Abliterated v1 | 35B totales / 3B activos | no disponible | 46 / 57 | no disponible | Apache 2.0 | Hugging Face (andrewting, tag v1) |

La comparativa se limita a las variantes de Swift-Qwen4 evaluadas en la model card. No se dispone de datos de otros modelos de la misma categoria (por ejemplo, otros MoE de 35B con vision) en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de rechazos (abliteration) es una edicion de pesos que puede degradar ligeramente la fidelidad al modelo original: la KL divergence media en BF16 es 0,086 nats frente a 0,034 nats de ruido de referencia, lo que indica un desplazamiento medible en las predicciones.
- El modelo no rechaza consultas que el original declinaba; esto puede ser inapropiado para entornos de produccion con requisitos de seguridad o cumplimiento normativo, y traslada al operador la responsabilidad de filtrar contenido.
- Riesgo de alucinacion: no se han publicado datos especificos de tasas de alucinacion en la informacion disponible; como cualquier modelo de lenguaje, puede generar contenido incorrecto con apariencia de certeza.
- La model card no detalla los idiomas soportados; no se puede confirmar el rendimiento multilingue.
- La licencia Apache 2.0 permite uso comercial, pero la model card no incluye clausulas adicionales de uso responsable; el usuario debe evaluar el cumplimiento legal de su caso de uso concreto.
- La evaluacion de rechazos usa un juez local (Gemma 4 12B) con un prompt fijo; los resultados dependen de ese juez y del conjunto de prompts, y la prueba sellada tiene solo 19 prompts (57 respuestas), una muestra pequena.
- El modelo requiere `--trust-remote-code` en vLLM y una build especifica de llama.cpp (b13269 o posterior con soporte `qwen4exp`), lo que limita la compatibilidad con versiones antiguas de las herramientas.
- El tamano del repo (175,1 GB) y los pesos BF16 (~114 GB) implican requisitos de almacenamiento y hardware elevados para el despliegue completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/andrewting/Swift-Qwen4-35B-A3B-Abliterated
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF IQ4_XS: https://huggingface.co/andrewting/Swift-Qwen4-35B-A3B-Abliterated-GGUF
- Codigo, plan de edicion y evaluacion (GitHub): https://github.com/andrewting19/swift-qwen4-abliteration
- Version Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Version LiberShift: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Release anterior (tag v1): https://huggingface.co/andrewting/Swift-Qwen4-35B-A3B-Abliterated (tag `v1`)
- Paper de referencia (arxiv:2406.11717): https://arxiv.org/abs/2406.11717
