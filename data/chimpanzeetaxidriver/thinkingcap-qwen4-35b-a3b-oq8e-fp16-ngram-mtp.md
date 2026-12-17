# chimpanzeetaxidriver/ThinkingCap-Qwen4-35B-A3B-oQ8e-fp16-ngram-mtp

## Resumen

ThinkingCap-Qwen4-35B-A3B-oQ8e-fp16-ngram-mtp es un checkpoint cuantizado en formato MLX del modelo Qwen4-35B-A3B, publicado por el usuario chimpanzeetaxidriver. Se trata de una variante de Qwen4 con arquitectura MoE (mixture of experts) de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones de parametros activos por token, segun indica el sufijo "A3B" del nombre. El checkpoint incorpora una tabla de embeddings N-gram de gran tamano (20.480B de pesos logicos) y una cabeza MTP (multi-token prediction), ademas de un modulo de vision.

La cuantizacion se ha realizado con oQ (oMLX v0.8.6rc2) en precision mixta: la mayor parte del modelo (60,779 % de los pesos logicos) esta en 8 bits afines con grupo 64, un 36,083 % permanece en FP16 y una fraccion pequena en FP32. El resultado es un checkpoint de 80,9 GB (75,3 GiB) con una media efectiva de 11,385 bits por peso considerando el checkpoint completo, o 8,784 bits por peso excluyendo la tabla N-gram.

Es relevante porque muestra una aproximacion practica a la cuantizacion selectiva de modelos MoE grandes para ejecucion local en hardware Apple Silicon mediante MLX, manteniendo en FP16 las componentes sensibles (embeddings N-gram, cabeza MTP y vision) mientras se comprime el cuerpo del transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (transformer con mixture of experts) con modulo de vision y cabeza MTP |
| Parametros totales | 56,823B logicos en el checkpoint (35,038B en el modelo de lenguaje; el resto en N-gram, vision y MTP) |
| Parametros activos | Aproximadamente 3B (segun el sufijo A3B del nombre; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixed-precision: affine 8-bit grupo 128 (2,351 %), affine 8-bit grupo 64 (60,779 %), FP16 (36,083 %), FP32 (0,786 %) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen4-35B-A3B, un modelo de lenguaje con arquitectura MoE de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. El sufijo "ThinkingCap" sugiere una variante orientada a razonamiento con modo de pensamiento, aunque la model card no describe el proceso de entrenamiento ni los datos utilizados. El checkpoint incluye tres componentes adicionales al cuerpo del transformer: una tabla de embeddings N-gram de 20,480B de pesos logicos (40,961 GB en almacenamiento), un modulo de vision de 0,447B (1,786 GB) y una cabeza MTP (multi-token prediction) de 0,859B (0,912 GB).

La innovacion tecnica principal de este checkpoint es la cuantizacion mixta con oQ (oMLX v0.8.6rc2), que mantiene en FP16 las componentes mas sensibles (tabla N-gram, vision y MTP) y comprime a 8 bits afines el cuerpo del modelo con grupos de 64 y 128. No se dispone de informacion sobre el dataset de entrenamiento, el uso de RLHF/DPO ni detalles de la decodificacion especulativa que podria habilitar la cabeza MTP.

## Capacidades

- Generacion de texto y razonamiento en modo de pensamiento (etiquetas think), segun sugiere el nombre "ThinkingCap".
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0,447B de parametros.
- Decodificacion especulativa mediante la cabeza MTP incluida en el checkpoint.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta en formato MLX, optimizado para ejecucion en chips M-series de Apple mediante la libreria mlx, lo que permite desplegar un modelo MoE de 35B en un Mac con memoria unificada suficiente (el checkpoint ocupa 80,9 GB).
- Investigacion en cuantizacion mixta: sirve como referencia reproducible de la tecnica oQ de oMLX, con una distribucion de bits documentada por componente (8-bit grupo 64/128, FP16, FP32).
- Evaluacion de decodificacion especulativa: la cabeza MTP incluida permite experimentar con prediccion multi-token para acelerar la generacion, midiendo el impacto en latencia y calidad.
- Aplicaciones multimodales: el modulo de vision habilita tareas de comprension de imagenes combinadas con generacion de texto, aunque no se documentan benchmarks especificos.
- Razonamiento con modo de pensamiento: el nombre "ThinkingCap" sugiere uso en tareas que requieren cadenas de razonamiento extendidas, aunque no hay datos de rendimiento que lo confirmen.
- Prototipado de asistentes conversacionales en local: al ser un checkpoint autocontenido en MLX, permite probar un asistente de chat sin depender de APIs externas, siempre que el hardware tenga memoria suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 80,9 GB (75,3 GiB) en disco; para inferencia en MLX se necesita memoria unificada al menos igual al tamano del checkpoint mas el espacio de trabajo (KV cache y activaciones), por lo que se requiere un Mac con 96 GB o 128 GB de memoria unificada.
- GPU recomendadas: no aplica para MLX (orientado a Apple Silicon); no se documentan requisitos para GPUs NVIDIA.
- Cabe en GPU consumer: no, el checkpoint de 80,9 GB excede la VRAM de cualquier GPU consumer (RTX 4090 con 24 GB, por ejemplo).
- Opciones de despliegue: libreria mlx (formato nativo del checkpoint); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-oQ8e-fp16-ngram-mtp | 56,823B logicos (35,038B LM) | no disponible | no disponible | MLX safetensors | Hugging Face (0 descargas) |
| Qwen4-35B-A3B (modelo base) | ~35B totales, ~3B activos | no disponible | no disponible | safetensors | no disponible en la informacion |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base Qwen4-35B-A3B antes de cualquier despliegue en produccion.
- Checkpoint con 0 descargas y 0 likes: no hay evidencia de validacion comunitaria ni de calidad de la cuantizacion.
- El recuento de parametros no esta verificado por la plataforma y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Tamano muy elevado (80,9 GB): inviable en GPUs consumer y en la mayoria de estaciones de trabajo; restringido a equipos con memoria unificada muy alta o servidores.
- Formato MLX: no es portable a ecosistemas CUDA/vLLM/llama.cpp sin conversion previa.
- La cuantizacion mixta puede degradar la calidad respecto al modelo original en tareas sensibles; no se aportan benchmarks que cuantifiquen la perdida.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento en castellano.
- La tabla N-gram de 20,480B de pesos logicos domina el almacenamiento (40,961 GB) y podria limitar la portabilidad del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/ThinkingCap-Qwen4-35B-A3B-oQ8e-fp16-ngram-mtp
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
