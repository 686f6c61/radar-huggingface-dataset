# hif1000/Qwen3.8-27B-SHI2-GGUF

## Resumen

Qwen3.8-27B-SHI2-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.8-27B, publicada por el usuario hif1000. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un modelo denso de 27.345.074.474 parametros (27B) de tipo vision-lenguaje, construido sobre la arquitectura de Qwen3.5 y disenado para tareas de codigo, trabajo profesional, investigacion y agentes de largo horizonte. Esta version concreta emplea el esquema de cuantizacion propietario Shifter (SHI2), descrito en el paper arXiv:2611.33080, y requiere el runtime Shifter para su inferencia.

La relevancia de esta publicacion es doble. Por un lado, ofrece una via para ejecutar un modelo de 27B con capacidades multimodales y contexto nativo de 262.144 tokens en hardware mas modesto que el checkpoint original en Transformers. Por otro, introduce una dependencia critica: los ficheros no son compatibles con llama.cpp estandar, sino que exigen el launcher Shifter sobre Linux x86-64 con CUDA.

El modelo base incorpora control flexible de razonamiento (modo thinking activado por defecto, desactivable por peticion, con ajuste de profundidad mediante `reasoning_effort`), comprension nativa de imagenes y videos, y prediccion multi-token (MTP). La licencia del checkpoint cuantizado es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con encoder de vision; capas Gated DeltaNet (atencion lineal) y Gated Attention |
| Parametros totales | 27.345.074.474 (27B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantizacion | SHI2 (esquema Shifter); no disponible el detalle de bits por tensor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Qwen3.8-27B-SHI2.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con encoder de vision integrado. La pila de 64 capas sigue un layout hibrido de 16 bloques, cada uno compuesto por tres subcapas Gated DeltaNet seguidas de una subcapa Gated Attention. La Gated DeltaNet emplea 48 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128; la Gated Attention usa 24 cabezas para Q y 4 para KV, con dimension de cabeza 256 y RoPE de dimension 64. La dimension oculta es 5120, la dimension intermedia de la FFN es 17.408 y el vocabulario tiene 248.320 entradas (con padding). El modelo fue entrenado con prediccion multi-token (MTP) en varios pasos, lo que habilita decodificacion especulativa nativa.

El entrenamiento consta de fases de preentrenamiento y postentrenamiento, aunque la model card no detalla el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO. La innovacion tecnica principal de esta publicacion es la cuantizacion Shifter, que segun el paper busca representaciones compactas para computacion nativa en enteros; el autor no documenta el numero de bits ni la metodologia exacta de calibracion en la model card.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto, desactivable por peticion y ajustable en profundidad mediante `reasoning_effort`.
- Razonamiento multi-paso y ejecucion de agentes de largo horizonte, con manejo de retroalimentacion del entorno.
- Comprension nativa de imagenes y videos, incluyendo diagramas STEM, documentos y videos de hasta una hora.
- Generacion y comprension de codigo, con soporte declarado para multiples harnesses y herramientas de desarrollo.
- Capacidades de trabajo profesional e investigacion segun la model card del modelo base.
- Retencion de contexto de razonamiento en mensajes historicos mediante `preserve_thinking`.
- Soporte de tool calling / function calling: no documentado explicitamente en la informacion disponible.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Analisis de documentos tecnicos con diagramas: el modelo puede procesar imagenes de esquemas STEM, planos o figuras de papers junto con el texto asociado, aprovechando el encoder de vision y el contexto de 262.144 tokens para mantener documentos completos en memoria.
- Revision de codigo en pipelines de integracion continua: con 27B parametros y capacidad de razonamiento multi-paso, puede analizar diffs y detectar regresiones, aunque la integracion exigiria verificar el soporte de tool calling no confirmado.
- Agentes autonomos de largo horizonte: el modelo esta disenado para tareas de varios pasos con retroalimentacion del entorno, adecuado para automatizacion de flujos de trabajo donde se requiere planificacion sostenida.
- Analisis de video de vigilancia o formacion: la comprension de videos de hasta una hora permite resumir sesiones, extraer eventos o generar transcripciones anotadas sin segmentar manualmente.
- Asistencia en investigacion: sintesis de literatura con figuras y tablas incluidas, gracias a la combinacion de vision y contexto largo.
- Despliegue en estaciones de trabajo con GPU unica: al ser un GGUF cuantizado de 21,8 GB, puede ejecutarse en una GPU consumer de gama alta con suficiente VRAM, a diferencia del checkpoint original en Transformers.
- Generacion de codigo asistida en IDE: el modelo puede integrarse en entornos de desarrollo mediante el runtime Shifter, aunque la falta de compatibilidad con llama.cpp limita las opciones de integracion estandar.

## Benchmarks y rendimiento

La model card del modelo base incluye una seccion de resultados de benchmarks (rendimiento en texto) cuyo contenido no se ha reproducido en la informacion proporcionada. No se dispone de cifras concretas de MMLU, HumanEval, GSM8K ni de otras evaluaciones.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 21,8 GB, por lo que se necesita al menos esa cantidad de VRAM mas overhead de contexto; con contexto largo la demanda crece de forma significativa.
- GPU recomendadas: no disponible en la informacion proporcionada. El runtime Shifter requiere Linux x86-64, glibc 2.35 o superior y un driver NVIDIA compatible.
- Cabe en GPU consumer: probablemente en tarjetas con 24 GB o mas de VRAM (por ejemplo, RTX 4090), aunque el autor no lo confirma.
- Opciones de despliegue: exclusivamente el runtime Shifter (`pip install shifter-launcher`; `shifter serve hif1000/Qwen3.8-27B-SHI2-GGUF`). llama.cpp estandar no puede cargar estos ficheros. vLLM, TGI, Ollama y SGLang no estan soportados para este GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-SHI2-GGUF (este) | 27B | 262.144 (ext. 1M) | GGUF Shifter, solo runtime Shifter | Apache 2.0 | Hugging Face, 723 descargas |
| Qwen/Qwen3.8-27B (base) | 27B | 262.144 (ext. 1M) | safetensors, Transformers / vLLM / SGLang / TokenSpeed | Apache 2.0 | Hugging Face oficial |
| Alternativas de 27B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con modelos de terceros no puede completarse con la informacion disponible. La diferencia principal frente al checkpoint base es el formato y el runtime: el original es compatible con el ecosistema estandar de inferencia, mientras que esta cuantizacion queda atada al launcher Shifter.

## Limitaciones y advertencias

- Dependencia de runtime: los ficheros no cargan en llama.cpp estandar ni en otras herramientas habituales; solo funcionan con Shifter sobre Linux x86-64 con CUDA y driver NVIDIA compatible.
- Plataforma restringida: no hay soporte documentado para macOS, Windows nativo ni aceleradores distintos de NVIDIA.
- Perdida de precision por cuantizacion: el esquema SHI2 no documenta bits por tensor ni evaluaciones de degradacion respecto al modelo original.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos del ingles sin evaluacion propia.
- Riesgo de alucinacion: inherente a los modelos generativos; el modo thinking activado por defecto puede aumentar la latencia y el consumo de tokens.
- Soporte de tool calling no confirmado en la informacion disponible, lo que limita su uso en pipelines de agentes que dependan de function calling estandar.
- Contexto extensible a 1M solo documentado para la version alojada en Qwen Cloud; la extension en local no esta verificada para este GGUF.
- Ausencia de likes y comunidad reducida (0 likes, 723 descargas): poca validacion externa del checkpoint cuantizado.
- Licencia Apache 2.0 permite uso comercial, pero el runtime Shifter tiene su propia licencia y condiciones de instalacion que conviene revisar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hif1000/Qwen3.8-27B-SHI2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Model card original del base (revision referenciada): https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
- Paper de cuantizacion Shifter: https://arxiv.org/abs/2611.33080
- Guia de instalacion de Shifter: https://github.com/yufenghuang/shifter/blob/main/docs/install.md
- Repositorio Shifter: https://github.com/yufenghuang/shifter
- Servicio alojado Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
