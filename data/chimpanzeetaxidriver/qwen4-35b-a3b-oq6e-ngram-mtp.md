# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ6e-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ6e-ngram-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.038B parametros logicos en el modelo de lenguaje y aproximadamente 20.48B parametros adicionales en una tabla de embeddings N-gram, lo que eleva el total del checkpoint a 56.823B parametros. La cuantizacion la ha realizado el usuario independiente chimpanzeetaxidriver utilizando la herramienta oQ (oMLX v0.8.6rc1), un esquema de cuantizacion de precision mixta orientado a la inferencia en Apple Silicon mediante MLX.

El modelo incorpora ademas una cabeza MTP (multi-token prediction) de 0.859B parametros y un codificador visual de 0.447B, lo que sugiere capacidades multimodales. La cuantizacion resultante tiene un promedio efectivo de 6.779 bits por peso excluyendo la tabla N-gram, o 10.103 bits por peso considerando el checkpoint completo. El repositorio ocupa 71.8 GB.

Este artefacto es relevante para desarrolladores que necesiten ejecutar un modelo MoE de gran tamano en hardware Apple con memoria unificada, ya que la combinacion de cuantizacion selectiva (6 y 8 bits) con pesos en BF16 para componentes sensibles busca preservar calidad mientras reduce el uso de memoria. No obstante, no se dispone de informacion sobre la licencia, los idiomas soportados ni el pipeline de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP y codificador visual |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ precision mixta: affine 6-bit grupo 64, affine 8-bit grupo 64, affine 8-bit grupo 128, BF16, I64 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) identificado con el tag `qwen4_moe`. El checkpoint se descompone en cuatro componentes: el modelo de lenguaje (35.038B parametros logicos, 29.192 GB de almacenamiento), una tabla de embeddings N-gram (20.480B parametros, 40.961 GB), una cabeza MTP de prediccion multi-token (0.859B parametros, 0.711 GB) y un codificador visual (0.447B parametros, 0.893 GB). La presencia de la cabeza MTP sugiere soporte para decodificacion especulativa o generacion multi-token, y el codificador visual indica capacidades multimodales.

El proceso de cuantizacion aplica precision mixta: el 58.106% de los pesos logicos (33.018B) se almacena en affine 6-bit con grupo 64 (6.50 bits efectivos por peso), el 4.798% (2.726B) en affine 8-bit grupo 64, el 0.227% (0.129B) en affine 8-bit grupo 128, y el 36.869% (20.950B) se mantiene en BF16. La tabla N-gram, que representa el 36% de los parametros logicos, permanece integramente en BF16, lo que explica el elevado promedio de 10.103 bits por peso del checkpoint completo. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el modelo de lenguaje de 35.038B parametros logicos con arquitectura MoE esta disenado para tareas generativas y de razonamiento.
- Procesamiento de vision: el checkpoint incluye un codificador visual de 0.447B parametros, lo que habilita tareas de comprension de imagenes.
- Prediccion multi-token: la cabeza MTP de 0.859B parametros permite generar varios tokens por paso, lo que puede acelerar la inferencia.
- Integracion con N-gram embeddings: la tabla de 20.480B parametros sugiere un mecanismo de recuperacion o memorizacion de secuencias que puede mejorar la coherencia en dominios especificos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion mixta permiten ejecutar el modelo en Macs con memoria unificada de 96 GB o superior, aprovechando la tabla N-gram en BF16 para tareas de recuperacion de contexto.
- Asistentes multimodales en escritorio: gracias al codificador visual integrado, el modelo puede procesar imagenes y texto en aplicaciones de escritorio nativas para macOS sin depender de la nube.
- Generacion acelerada con decodificacion especulativa: la cabeza MTP permite implementar esquemas de prediccion multi-token que reducen la latencia en generacion de texto largo.
- Prototipado de agentes conversacionales: un MoE de 35B parametros logicos ofrece capacidad de razonamiento suficiente para gestionar dialogos multi-turno, aunque el numero de parametros activos no esta documentado.
- Investigacion en cuantizacion: el checkpoint sirve como referencia para estudiar el impacto de la precision mixta (6 y 8 bits) en la calidad de modelos MoE con componentes N-gram.
- Procesamiento de documentos con imagenes: la combinacion de vision y lenguaje permite extraer y resumir informacion de documentos escaneados en un entorno local.
- Fine-tuning sobre la base cuantizada: aunque la cuantizacion limita el entrenamiento completo, el modelo puede servir para adaptaciones ligeras o evaluacion de tecnicas de destilacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint completo ocupa 66.829 GiB (71.757 GB), por lo que se necesita un equipo con al menos 80 GB de memoria unificada para cargarlo integramente.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon; se requiere un Mac con chip M-series y memoria unificada de 96 GB o superior (por ejemplo, M2 Ultra o M3 Ultra con 96-192 GB).
- Cabe en GPU de consumo: no en GPUs NVIDIA de consumo (24 GB o menos); en Apple Silicon de gama alta con 96 GB o mas, si.
- Opciones de despliegue: MLX (libreria nativa), oMLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors MLX no es directamente compatible con ellos.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6e-ngram-mtp | 56.823B (35.038B LM + 20.480B N-gram) | no disponible | no disponible | safetensors MLX | Hugging Face |
| Qwen4-35B-A3B (original) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas MoE de ~35B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa con modelos comparables en parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo original Qwen4-35B-A3B antes de cualquier despliegue en produccion.
- Cuantizacion con perdida: la precision mixta (6 y 8 bits) puede degradar la calidad en tareas sensibles, especialmente en razonamiento matematico o codigo, en comparacion con el modelo en BF16.
- Tamano elevado: 66.829 GiB de checkpoint limitan el despliegue a equipos con memoria unificada muy alta; no es viable en GPUs de consumo convencionales.
- Dependencia de MLX: el formato esta atado al ecosistema Apple Silicon, lo que excluye su uso en infraestructura NVIDIA o AMD sin conversion previa.
- Tabla N-gram en BF16: el 36% de los parametros permanece sin cuantizar, lo que encarece el almacenamiento y la memoria frente a una cuantizacion completa.
- Idiomas no documentados: se desconoce el soporte multilingue real y el comportamiento en castellano.
- Riesgo de alucinacion: no hay evaluaciones publicadas que cuantifiquen la tasa de alucinacion de esta cuantizacion.
- Sesgos: no se dispone de informacion sobre sesgos conocidos del modelo original ni del proceso de cuantizacion.
- Contexto no documentado: se desconoce la longitud maxima de contexto soportada, lo que impide planificar casos de uso con ventanas largas.
- Repositorio sin descargas ni likes: el artefacto no cuenta con validacion de la comunidad, por lo que su calidad no esta contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ6e-ngram-mtp
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
