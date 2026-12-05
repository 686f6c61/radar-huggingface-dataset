# mlx-works/Qwen4-35B-A3B-oQ3e-mtp

## Resumen

Qwen4-35B-A3B-oQ3e-mtp es una version cuantizada del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen, adaptada por el usuario mlx-works para su ejecucion en Apple Silicon mediante la libreria MLX. La cuantizacion se ha realizado con oQ (oMLX v0.8.5), un esquema de cuantizacion de precision mixta que asigna distintos niveles de bits a distintas partes del modelo segun su sensibilidad.

El checkpoint contiene 56.823 millones de parametros totales, de los cuales 35.038 millones corresponden al modelo de lenguaje, 20.480 millones a una tabla de embeddings N-gram, 0.447 millones a un modulo de vision y 0.859 millones a una cabeza MTP (multi-token prediction). El peso efectivo es de 4.344 bits por parametro en el checkpoint completo, lo que reduce el almacenamiento a 28.736 GiB.

Su relevancia radica en que permite ejecutar en hardware Apple un modelo MoE de gran tamano con capacidades multimodales y decodificacion especulativa mediante MTP, manteniendo un tamano de descarga manejable (30.9 GB). No obstante, se trata de un artefacto de cuantizacion de terceros, sin model card original completa ni datos de licencia o idiomas declarados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo qwen4_moe) con modulo de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 3-bit g64, 4-bit g64, 5-bit g64, 6-bit g64, 8-bit g64, 8-bit g128, BF16; N-gram affine 4-bit g32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con una rama de vision y una cabeza de prediccion multi-token (MTP). Segun el desglose de almacenamiento, el modelo de lenguaje concentra 35.038B de parametros logicos, mientras que una tabla de embeddings N-gram de 20.480B parametros ocupa el 36% del total y se almacena en 4-bit con grupo 32. La cabeza MTP (0.859B) habilita decodificacion especulativa, y el modulo de vision (0.447B) aporta capacidades multimodales.

La cuantizacion oQ asigna 3-bit de grupo 64 al 56.7% de los pesos logicos (32.212B), reservando 4, 5, 6 y 8 bits para capas mas sensibles y BF16 para 0.470B de parametros. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo original. Tampoco se detalla la innovacion de la tabla N-gram mas alla de su almacenamiento cuantizado.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0.447B parametros, lo que sugiere soporte de entrada de imagenes (no confirmado con detalle en la model card).
- Decodificacion especulativa mediante cabeza MTP, orientada a acelerar la inferencia.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta disenado para MLX y ocupa 28.736 GiB, por lo que puede cargarse en equipos con memoria unificada de 32 GB o superior para prototipado y experimentacion.
- Investigacion sobre cuantizacion de precision mixta: sirve para evaluar el impacto de oQ (3 a 8 bits segun capa) en la calidad frente al modelo original.
- Evaluacion de decodificacion especulativa con MTP: permite medir la aceleracion que aporta la cabeza multi-token en tareas de generacion larga.
- Pruebas de capacidades multimodales en local: el modulo de vision integrado permite experimentar con entrada de imagenes sin depender de servicios en la nube.
- Desarrollo de prototipos de asistentes conversacionales: util para validar flujos multi-turno en un entorno de escritorio antes de migrar a infraestructura de produccion.
- Benchmarking de rendimiento en MLX: comparar throughput y latencia frente a otras cuantizaciones del mismo modelo base en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 28.736 GiB para cargar el checkpoint completo en BF16-mixto; se recomienda al menos 32 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: hardware Apple Silicon (series M1/M2/M3/M4 con 32 GB o mas); no esta pensado para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; no aplica a GPUs NVIDIA de consumo por el formato MLX.
- Opciones de despliegue: MLX (libreria declarada); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan indicadas y requeririan conversion de formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-mtp (este) | 56.823B totales | no disponible | no disponible | safetensors MLX | Cuantizacion oQ de precision mixta, MTP, vision |
| Qwen4-35B-A3B (original) | no disponible | no disponible | no disponible | no disponible | Modelo base sin cuantizar; referencia de calidad |
| Otras cuantizaciones del mismo base (p. ej. 4-bit estandar) | no disponible | no disponible | no disponible | no disponible | Comparables en tamano pero sin precision mixta ni MTP preservado |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas.

## Limitaciones y advertencias

- Artefacto de cuantizacion de terceros: no es un modelo oficial de Alibaba Qwen; la calidad puede diferir del original.
- Licencia no declarada en el repositorio: no se puede confirmar el uso comercial sin consultar la licencia del modelo base.
- Idiomas soportados no especificados: el comportamiento multilingue no esta garantizado.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- La cuantizacion a 3-bit en el 56.7% de los pesos puede degradar tareas sensibles (matematicas, codigo) frente al modelo en BF16.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- Sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.
- Compatibilidad limitada a MLX: no es directamente usable en stacks CUDA sin conversion.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-works/Qwen4-35B-A3B-oQ3e-mtp
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
