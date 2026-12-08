# mlx-community/Qwen4-35B-A3B-oQ8e-mtp

## Resumen

Qwen4-35B-A3B-oQ8e-mtp es una cuantizacion mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, desarrollada por la comunidad mlx-community para su ejecucion en hardware Apple Silicon. El modelo base es un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) con 35B parametros totales y 3B activos, que combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuerta (Gated Residual). Esta version anade a la arquitectura un embedding n-gram de 20B parametros y un modulo de prediccion multi-token (MTP) de 2B, lo que eleva el total real del checkpoint a 56.823 millones de parametros.

El checkpoint emplea la tecnica de cuantizacion oQ8e de oMLX (v0.8.5), que asigna bits por sensibilidad medida de cada capa y redondea cada grupo con una matriz de importancia, logrando un promedio efectivo de 8.495 bits por peso en el backbone del lenguaje y 8.736 bits por peso en el conjunto completo. El resultado ocupa 62.053 GB (57.792 GiB) en disco, con la tabla n-gram representando 23.041 GB del total.

Su relevancia actual radica en que permite ejecutar un modelo multimodal MoE de gran tamano en equipos Apple Silicon con memoria unificada, mediante la opcion de offload de la tabla n-gram a SSD, que reduce los pesos residentes en memoria a 39.0 GB (36.3 GiB). La licencia Apache 2.0 y el soporte de decodificacion MTP lo hacen atractivo tanto para experimentacion como para despliegues locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje con Gated DeltaNet + Qwen Sparse Attention (QSA) y Gated Residual; incluye embedding n-gram y modulo MTP |
| Parametros totales | 56.823.261.843 (35B backbone + 20B n-gram + 2B MTP + vision encoder) |
| Parametros activos | 3B (segun denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e mixta: affine 8-bit grupo 128, affine 8-bit grupo 64, BF16 para tensores no cuantizados, n-gram affine 8-bit grupo 32; promedio 8.736 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, que sustituye la atencion estandar por una combinacion de Gated DeltaNet (un mecanismo de estado lineal con compuerta) y Qwen Sparse Attention (QSA), complementado con flujos residuales con compuerta. Esta version cuantizada anade dos componentes: un embedding n-gram de 20B parametros que actua como tabla de recuperacion, y una cabeza de prediccion multi-token (MTP) de 2B que permite decodificacion especulativa rapida. El encoder de vision (0.447B) y la cabeza MTP (0.859B) se mantienen en BF16, mientras que el backbone del lenguaje (35.038B) y la tabla n-gram (20.480B) se cuantizan con la politica oQ8e.

El proceso de cuantizacion oQ8e asigna bits por capa segun sensibilidad medida y aplica redondeo con matriz de importancia (1024 muestras x 512 tokens) y un reajuste de escala y sesgo por minimos cuadrados ponderados. La tabla n-gram se cuantiza con su propia politica, con un minimo de 4 bits, fuera del presupuesto de bits de los pesos residentes. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline image-text-to-text indica soporte de entrada de imagen y texto.
- Procesamiento de vision mediante el encoder dedicado de 0.447B parametros.
- Decodificacion multi-token (MTP) para acelerar la generacion mediante prediccion especulativa.
- Recuperacion mediante embedding n-gram de 20B parametros, que actua como tabla de conocimiento auxiliar.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta disenado para MLX y permite ejecutar un MoE multimodal de 35B activos en Macs con memoria unificada, usando la opcion de offload de la tabla n-gram a SSD para reducir los pesos residentes a 36.3 GiB.
- Descripcion y analisis de imagenes: gracias al encoder de vision y al pipeline image-text-to-text, puede emplearse para generar descripciones, responder preguntas sobre imagenes o extraer informacion de documentos escaneados en local.
- Prototipado de asistentes multimodales: la decodificacion MTP acelera la generacion, lo que resulta util en entornos de desarrollo e iteracion rapida sobre prompts y plantillas de chat.
- Investigacion en cuantizacion: el checkpoint sirve como referencia para estudiar el impacto de la cuantizacion mixta oQ8e (8.495 bits/peso en el backbone) frente a alternativas de menor precision.
- Evaluacion de arquitecturas hibridas: permite experimentar con la combinacion Gated DeltaNet + QSA y con el modulo MTP en tareas de generacion y vision sin necesidad de infraestructura de GPU.
- Despliegue de bajo coste en estaciones de trabajo: con la tabla n-gram en SSD, el modelo cabe en equipos con 64 GB de memoria unificada, ofreciendo una alternativa local a APIs en la nube para tareas de vision-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 62.1 GB (57.8 GiB) con la tabla n-gram en memoria; 39.0 GB (36.3 GiB) con SSD N-gram Offload activado. El KV cache y los buffers de ejecucion se suman a estas cifras.
- Hardware objetivo: Apple Silicon con memoria unificada; la libreria es MLX, por lo que no esta pensada para GPUs NVIDIA.
- Cabe en consumer hardware: si, en equipos Apple con 64 GB o mas de memoria unificada (con offload a SSD); con la tabla en memoria se recomienda 96 GB o superior.
- Opciones de despliegue: oMLX (v0.8.5 o superior), con ajuste SSD N-gram Offload; requiere Trust Remote Code activado por el tokenizer y el renderizado de chat.
- Latencia y throughput: no disponible en la informacion proporcionada; la actualizacion de los pesos MTP se indica como mejora de velocidad de decodificacion MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8e-mtp (este) | 56.8B totales / 3B activos | no disponible | Apache 2.0 | MLX, safetensors |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizer y el renderizado de chat ejecutan codigo Python incluido en el repositorio, lo que implica un riesgo de seguridad si no se confia en el origen.
- Exclusivo de MLX: no es compatible con vLLM, llama.cpp, Ollama ni TGI; solo puede ejecutarse en el ecosistema MLX (Apple Silicon).
- Huella de memoria elevada: 57.8 GiB con la tabla n-gram en memoria, lo que excluye equipos con menos de 64 GB de memoria unificada salvo que se active el offload a SSD.
- La tabla n-gram de 20B parametros anade latencia de acceso a disco cuando se usa SSD N-gram Offload.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Los pesos no cuantizados (encoder de vision y cabeza MTP) se almacenan en BF16, por lo que la precision del modelo no es uniforme entre componentes.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Pull request de mejora oQe: https://github.com/jundot/omlx/pull/4930
- Pull request de refinamiento de redondeo oQe: https://github.com/jundot/omlx/pull/5292
