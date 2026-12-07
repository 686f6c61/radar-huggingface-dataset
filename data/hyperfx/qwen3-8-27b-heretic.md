# HyperFX/Qwen3.8-27B-Heretic

## Resumen

HyperFX/Qwen3.8-27B-Heretic es una version "decensored" (abliterada) del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario HyperFX. El modelo base es un modelo denso de 27 356 millones de parametros con codificador de vision nativo, disenado para tareas de razonamiento, codigo, trabajo profesional y agentes de largo horizonte. La modificacion aplica la tecnica de ablation de rangos arbitrarios (ARA) mediante un fork personalizado de la herramienta Heretic v1.2.0, con el objetivo de eliminar los rechazos del modelo alineado original.

La relevancia de esta ficha radica en que combina dos elementos: por un lado, la arquitectura Qwen3.8, que introduce un diseno hibrido con capas Gated DeltaNet (atencion lineal) intercaladas con capas Gated Attention, contexto nativo de 262 144 tokens extensible a 1 000 000, y prediccion multi-token (MTP); por otro, la intervencion de abliteration que modifica los pesos en las capas 26 a 56 para suprimir comportamientos de rechazo, con un coste medido de divergencia KL de 0,0535 respecto al modelo original.

El resultado es un modelo de 27B con capacidades multimodales (imagen y video), control flexible de razonamiento y licencia Apache 2.0, orientado a desarrolladores que necesitan un modelo sin filtros de rechazo para investigacion o aplicaciones donde el modelo original resulta excesivamente restrictivo. El repositorio incluye cuantizaciones GGUF y el modelo se distribuye en formato transformers/safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con Vision Encoder; capas Gated DeltaNet (atencion lineal) y Gated Attention intercaladas en patron 16 x (3 x (Gated DeltaNet → FFN) → 1 x (Gated Attention → FFN)) |
| Parametros totales | 27 356 728 560 (27,36B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262 144 tokens nativos, extensible hasta 1 000 000 |
| Tipos de cuantizacion | GGUF (producidas por HyperFX); el repositorio incluye pesos safetensors en BF16 y cuantizaciones GGUF |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) y GGUF |
| Dimension oculta | 5120 |
| Capas | 64 |
| Embedding de tokens | 248 320 (padded) |
| Cabezas de atencion lineal (Gated DeltaNet) | 48 para V, 16 para QK; dimension de cabeza 128 |
| Cabezas de atencion (Gated Attention) | 24 para Q, 4 para KV; dimension de cabeza 256; RoPE dim 64 |
| FFN intermedio | 17 408 |
| MTP (Multi-Token Prediction) | Entrenado con multiples pasos |
| Tamano del repo | 55,6 GB |
| Metodo de abliteration | Heretic v1.2.0+custom con Arbitrary-Rank Ablation (ARA) |
| Capas ablacionadas | 26 a 56 |
| Descargas | 234 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida que combina capas de atencion lineal Gated DeltaNet con capas de atencion completa Gated Attention en un patron de 3:1 (tres bloques DeltaNet por cada bloque de atencion completa), distribuido en 64 capas. Esta disposicion busca reducir el coste computacional del contexto largo manteniendo la capacidad de atencion global. El modelo incluye un codificador de vision para entrada de imagen y video, y fue entrenado con prediccion multi-token (MTP) en varios pasos, lo que permite decodificacion especulativa nativa y mayor throughput en inferencia. El contexto nativo es de 262 144 tokens, extensible a 1 000 000.

El entrenamiento del modelo base incluye fases de pre-entrenamiento y post-entrenamiento (con alineamiento, presumiblemente RLHF/DPO, aunque la model card no detalla la composicion del dataset ni el numero de tokens). Sobre ese modelo, HyperFX aplica una abliteration con ARA que modifica los pesos de las capas 26 a 56, con parametros de preservacion de comportamiento bueno (0,9432), steering de comportamiento malo (0,0009), sobrecorreccion relativa (0,5038) y 10 vecinos. El resultado reportado es de 0 rechazos en 100 peticiones frente a 99 rechazos del original, con una divergencia KL de 0,0535. No se especifica el dataset de calibracion ni el numero de muestras usado en la ablation.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking activado por defecto y desactivable por peticion.
- Control de profundidad de razonamiento mediante el parametro `reasoning_effort`.
- Retencion de contexto de razonamiento de mensajes historicos mediante `preserve_thinking`.
- Comprension nativa de imagenes y videos, incluyendo diagramas STEM, documentos y videos de hasta una hora.
- Generacion de codigo y tareas de trabajo profesional (la model card menciona mejoras en coding, professional work y research).
- Ejecucion de agentes autononos con planificacion y manejo de retroalimentacion del entorno.
- Soporte de tool calling / function calling (el modelo base esta disenado para integracion con harnesses y herramientas de desarrollo).
- Capacidades multilingues: no se detalla la lista de idiomas en la informacion disponible.
- Capacidad de decodificacion especulativa gracias al entrenamiento con MTP.
- Comportamiento sin rechazos (0/100 en la evaluacion de la model card) para contenido que el modelo original rechazaria.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la abliteration comparando respuestas con el Qwen3.8-27B original, usando la divergencia KL de 0,0535 como referencia cuantitativa del coste de la intervencion.
- Generacion de codigo en produccion: con 27B parametros y soporte de tool calling, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y refactorizacion automatizada, con contexto suficiente para repositorios medianos.
- Analisis de documentos tecnicos multimodales: su codificador de vision permite procesar diagramas STEM, planos y documentacion escaneada junto con texto, extrayendo y razonando sobre la informacion combinada.
- Agentes autonomos de largo horizonte: el contexto de 262 144 tokens y la capacidad de planificacion permiten tareas multi-paso que requieren mantener estado durante muchas interacciones, como automatizacion de flujos de trabajo administrativos.
- Procesamiento de video de larga duracion: la comprension de videos de hasta una hora habilita casos como resumen de reuniones, analisis de grabaciones de vigilancia o extraccion de eventos de material audiovisual.
- Atencion al cliente sin restricciones de rechazo: en escenarios donde el modelo original rechaza consultas legitimas por exceso de cautela, esta version puede gestionar conversaciones multi-turno con contexto largo sin interrupciones por filtros.
- Generacion de contenido creativo y roleplay: la eliminacion de rechazos permite su uso en narrativa interactiva y generacion de dialogos sin las limitaciones del modelo alineado.
- Despliegue en infraestructura propia con cuantizacion GGUF: las cuantizaciones incluidas permiten ejecutar el modelo en GPUs de consumo o en servidores con VRAM limitada, manteniendo el contexto largo.

## Benchmarks y rendimiento

La model card proporciona datos de rendimiento de la intervencion de abliteration, pero no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Este modelo | Qwen3.8-27B original |
|---|---|---|
| Divergencia KL | 0,0535 | 0 (por definicion) |
| Rechazos | 0/100 | 99/100 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55 GB solo para pesos (27,36B parametros x 2 bytes), mas overhead de KV cache y activaciones; se recomienda 80 GB o mas para contexto largo.
- VRAM en cuantizacion GGUF Q8: ~29 GB; Q4_K_M: ~16-17 GB; Q4_0: ~15 GB. Estas estimaciones son aproximadas segun el tamano de parametros.
- GPU recomendadas: A100 80GB, H100 80GB, H200 para BF16 con contexto completo; RTX 4090 (24 GB) puede ejecutar cuantizaciones Q4 con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion Q4 y contexto limitado; en RTX 4060 Ti 16GB solo con cuantizaciones muy agresivas y contexto corto.
- Opciones de despliegue: transformers, vLLM, SGLang, TokenSpeed (segun la model card del base); llama.cpp y Ollama para GGUF; TGI no confirmado.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento con MTP sugiere mejoras en throughput por decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| HyperFX/Qwen3.8-27B-Heretic | 27,36B denso | 262 144 (ext. 1M) | Apache 2.0 | Si (imagen/video) | Abliterado, 0/100 rechazos, KL 0,0535 |
| Qwen/Qwen3.8-27B | 27B denso | 262 144 (ext. 1M) | Apache 2.0 | Si (imagen/video) | Modelo base alineado, 99/100 rechazos |
| Qwen3.6-27B | 27B denso | No disponible | Apache 2.0 | No disponible | Generacion anterior, comparado en la model card del base |
| Modelos abliterados de la comunidad (p. ej. variantes Heretic de Llama o Mistral) | Variable | Variable | Variable | Variable | Metodologia similar, pero sin datos de rendimiento en la informacion disponible |

La comparativa se limita a los modelos mencionados en la informacion proporcionada; no se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La abliteration elimina los rechazos, lo que implica que el modelo puede generar contenido danino, ofensivo o ilegal sin filtros; no es apto para aplicaciones orientadas al publico sin moderacion externa.
- La divergencia KL de 0,0535 respecto al original indica una degradacion medible en la distribucion de salida; puede haber perdida de calidad en tareas que dependian del alineamiento original.
- Riesgo de alucinacion inherente a los modelos de 27B, especialmente en contextos largos y tareas de razonamiento complejas; no se han publicado evaluaciones de factualidad.
- La model card no detalla los idiomas soportados; el rendimiento en castellano no esta verificado.
- El contexto extensible a 1 000 000 tokens puede degradar la calidad y aumentar el consumo de VRAM de forma significativa; el contexto nativo es de 262 144.
- La licencia Apache 2.0 permite uso comercial, pero el autor original de los pesos es Qwen/Alibaba; conviene revisar los terminos del modelo base y la legislacion aplicable sobre contenido generado sin filtros.
- El modelo tiene solo 234 descargas y 0 likes, lo que indica escasa validacion por parte de la comunidad; no hay evidencia independiente de su comportamiento en produccion.
- El repositorio incluye cuantizaciones GGUF producidas por HyperFX; no se especifica el proceso de validacion de dichas cuantizaciones.
- El uso de etiquetas think para el modo de razonamiento requiere que el harness de despliegue las soporte correctamente; una integracion incorrecta puede romper el formato de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperFX/Qwen3.8-27B-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio Heretic: https://github.com/p-e-w/heretic
- Fork personalizado de Heretic: https://github.com/timrohrbaugh/heretic
- Pull request de Arbitrary-Rank Ablation (ARA): https://github.com/p-e-w/heretic/pull/211
- Repositorio de origen de la cuantizacion: heretic-org/Qwen3.8-27B-heretic-ara (no se proporciona URL directa)
- Qwen Cloud (servicio API oficial): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
