# hif1000/Qwen3.8-27B-SQ2-GGUF

## Resumen

Qwen3.8-27B-SQ2-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.8-27B, publicada por el usuario hif1000. Se trata de un checkpoint de 27.345.074.474 parametros (27B) desarrollado originalmente por el equipo Qwen (Alibaba), un modelo denso causal con codificador de vision, disenado para tareas de codigo, trabajo profesional, investigacion y tareas agenticas de largo horizonte. La particularidad de esta publicacion es el esquema de cuantizacion SQ2 del proyecto Shifter, descrito en el paper "Shifter Quantization: Compact Representations for Native Integer Computation" (arXiv:2611.33080).

El modelo base Qwen3.8-27B emplea una arquitectura hibrida que combina Gated DeltaNet (atencion lineal) con Gated Attention clasica, organizada en 16 bloques que alternan tres capas de DeltaNet con una de atencion completa. Soporta una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.000.000, e incorpora Multi-Token Prediction (MTP) entrenado con multiples pasos. Es un modelo nativo vision-lenguaje, capaz de procesar imagenes y videos de hasta una hora de duracion.

La relevancia de esta ficha radica en que la cuantizacion SQ2 no es compatible con llama.cpp estandar: requiere el runtime Shifter, disponible solo para Linux x86-64 con CUDA y glibc 2.35 o superior. El repositorio ocupa 21,8 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial con las condiciones de atribucion correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con Vision Encoder: Gated DeltaNet (atencion lineal) + Gated Attention |
| Parametros totales | 27.345.074.474 (27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos, extensible a 1.000.000 |
| Tipos de cuantizacion | SQ2 (Shifter Quantization, esquema propietario del runtime Shifter) |
| Idiomas soportados | No disponible (la model card no enumera idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere runtime Shifter; no compatible con llama.cpp estandar) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer causal denso con codificador de vision. Su "hidden layout" se organiza en 16 bloques, cada uno compuesto por tres sub-bloques de Gated DeltaNet seguidos de FFN y un sub-bloque de Gated Attention seguido de FFN. La dimension oculta es 5120, con 64 capas, embedding de tokens de 248.320 (con padding) y una FFN de dimension intermedia 17.408. La Gated DeltaNet emplea 48 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128; la Gated Attention usa 24 cabezas para Q y 4 para KV, con dimension de cabeza 256 y dimension de RoPE de 64. El modelo fue entrenado en dos etapas (pre-entrenamiento y post-entrenamiento) e incorpora Multi-Token Prediction entrenado con multiples pasos, lo que permite decodificacion especulativa nativa.

La cuantizacion SQ2 aplicada por hif1000 transforma los pesos a una representacion compacta orientada a computo entero nativo, segun el paper de Shifter. Esta es una innovacion tecnica relevante porque reduce el tamano del checkpoint a 21,8 GB, pero introduce una dependencia de runtime no estandar: el binario de llama.cpp no puede cargar estos ficheros, y es necesario instalar el launcher `shifter-launcher` (Python 3.11 o superior) sobre Linux x86-64 con CUDA y glibc 2.35+. No se dispone de informacion sobre la composicion exacta del dataset de entrenamiento ni sobre el uso de RLHF o DPO en la model card proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" activado por defecto, desactivable por peticion y ajustable mediante el parametro `reasoning_effort`.
- Retencion del contexto de razonamiento de mensajes historicos mediante `preserve_thinking`.
- Comprension nativa de imagenes y videos, incluyendo diagramas STEM, documentos y videos de hasta una hora de duracion.
- Generacion de codigo y soporte para tareas de trabajo profesional e investigacion.
- Planificacion autonoma y manejo de retroalimentacion del entorno para tareas agenticas de largo horizonte.
- Soporte de tool calling / function calling (el modelo base esta disenado para integracion en harnesses y herramientas de desarrollo).
- Capacidades multilingues: no especificadas en la informacion disponible.
- Multi-Token Prediction (MTP) para decodificacion especulativa.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (262K tokens nativos) y razonamiento controlable, lo que permite mantener el hilo de incidencias complejas sin perder informacion previa.
- Generacion de codigo en produccion: su soporte de tool calling y su entrenamiento en tareas de codigo lo hacen apto para integrarse en pipelines de CI/CD, revision de parches y generacion de tests, siempre que el entorno de despliegue disponga de GPU NVIDIA y del runtime Shifter.
- Analisis de documentos tecnicos y diagramas: gracias a su codificador de vision nativo, puede procesar diagramas STEM, planos y documentacion escaneada, extrayendo informacion estructurada para su posterior procesamiento.
- Analisis de video de larga duracion: puede resumir y responder preguntas sobre videos de hasta una hora, util en supervision de procesos, analisis de reuniones o revision de material audiovisual.
- Agentes autonomos de largo horizonte: su capacidad de planificacion y de manejo de feedback del entorno permite encadenar tareas multi-paso, como investigacion web con verificacion de fuentes o automatizacion de flujos administrativos.
- Asistencia a investigacion cientifica: el modelo puede razonar sobre literatura tecnica, extraer relaciones entre conceptos y apoyar la redaccion de informes, con la ventaja de su ventana de contexto extensible hasta 1M tokens para corpus grandes.
- Despliegue en infraestructura con requisitos de compacidad: la cuantizacion SQ2 reduce el checkpoint a 21,8 GB, lo que facilita su almacenamiento y distribucion en entornos con ancho de banda limitado, aunque requiere el runtime Shifter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del modelo base incluye una seccion de "Benchmark Results" con tablas en HTML, pero los datos numericos no se han proporcionado en el material de referencia, por lo que no se presentan cifras que no puedan verificarse.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint SQ2 ocupa 21,8 GB en disco, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: no especificadas en la informacion disponible. El runtime Shifter requiere Linux x86-64, glibc 2.35+ y driver NVIDIA compatible con CUDA.
- Cabe en GPU consumer: no confirmado; por el tamano del checkpoint (21,8 GB) podria ajustarse en GPUs con 24 GB o mas de VRAM, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: exclusivamente el runtime Shifter (`pip install shifter-launcher`, `shifter serve hif1000/Qwen3.8-27B-SQ2-GGUF`). No compatible con llama.cpp estandar, vLLM, SGLang, TGI ni Ollama para este checkpoint cuantizado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-SQ2-GGUF (este) | 27B | 262K (ext. 1M) | Apache 2.0 | GGUF + Shifter | Cuantizacion SQ2, vision nativa, runtime no estandar |
| Qwen3.8-27B (base) | 27B | 262K (ext. 1M) | Apache 2.0 | Safetensors + Transformers/vLLM/SGLang | Checkpoint original, sin cuantizar |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Compatibilidad restringida: el checkpoint SQ2 no puede cargarse con llama.cpp estandar ni con la mayoria de los runtimes habituales; requiere el runtime Shifter, lo que limita su portabilidad.
- Dependencia de plataforma: el runtime Shifter solo esta disponible para Linux x86-64 con CUDA y glibc 2.35+, excluyendo macOS, Windows y entornos sin GPU NVIDIA.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en tareas de razonamiento largo o con contexto extenso.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; se recomienda evaluacion propia antes de uso en produccion.
- Idiomas: la model card no enumera los idiomas soportados, por lo que no puede garantizarse un rendimiento homogeneo fuera del ingles y el chino.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse la atribucion y las notas de licencia del modelo base y del checkpoint cuantizado.
- Madurez del ecosistema: el proyecto Shifter y el esquema SQ2 son recientes (paper arXiv:2611.33080), con menos validacion comunitaria que las cuantizaciones GGUF convencionales.
- Datos de benchmarks no verificados: la model card del modelo base incluye tablas de resultados, pero no se han podido extraer cifras concretas del material proporcionado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hif1000/Qwen3.8-27B-SQ2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper de Shifter Quantization: https://arxiv.org/abs/2611.33080
- Guia de instalacion de Shifter: https://github.com/yufenghuang/shifter/blob/main/docs/install.md
- Repositorio Shifter en GitHub: https://github.com/yufenghuang/shifter
- Model card del modelo base (revision referenciada): https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
- Servicio alojado Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
