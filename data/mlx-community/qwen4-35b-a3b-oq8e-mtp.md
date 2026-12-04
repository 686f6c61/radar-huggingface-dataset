# mlx-community/Qwen4-35B-A3B-oQ8e-mtp

## Resumen

Qwen4-35B-A3B-oQ8e-mtp es una cuantizacion de precision mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, desarrollada por la comunidad mlx-community para su ejecucion en hardware Apple Silicon. El modelo base es un mixture-of-experts (MoE) de tipo vision-lenguaje con 35B parametros totales y 3B activos por token, que combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuertas (Gated Residual streams). El checkpoint anade, ademas del backbone de lenguaje, un encoder de vision, una tabla de embeddings n-gram de 20B parametros y un modulo de prediccion multi-token (MTP) de 2B.

La relevancia de esta ficha reside en su estrategia de cuantizacion: oQ8e asigna bits por sensibilidad medida de cada capa y redondea cada grupo con una matriz de importancia, logrando una media efectiva de 8,736 bits por peso para el checkpoint completo (8,495 en el backbone de lenguaje). El resultado ocupa 62,1 GB en disco, de los cuales 23,0 GB corresponden a la tabla n-gram, que puede mantenerse en SSD mediante la opcion SSD N-gram Offload de oMLX para reducir la huella en memoria a 39,0 GB.

El modelo esta pensado para inferencia local en Macs con Apple Silicon mediante la libreria MLX, con licencia Apache 2.0 heredada del modelo fuente. Requiere Trust Remote Code activado, ya que el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts vision-lenguaje con Gated DeltaNet, Qwen Sparse Attention (QSA), Gated Residual streams y modulo MTP |
| Parametros totales | 56.823.261.843 (35,038B backbone de lenguaje + 20,480B embeddings n-gram + 0,447B encoder de vision + 0,859B cabeza MTP) |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e mixed-precision (afin 8 bits grupo 128 y grupo 64, n-gram afin 8 bits grupo 32, tensores residuales y encoder de vision en BF16); media efectiva 8,736 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con atencion hibrida: combina capas Gated DeltaNet (un mecanismo de estado recurrente lineal) con Qwen Sparse Attention, y emplea flujos residuales con compuertas. Solo 3B de los 35B parametros del backbone se activan por token, lo que reduce el coste computacional de inferencia. A esta estructura se le anaden tres componentes adicionales: un encoder de vision de 0,447B parametros para la entrada image-text-to-text, una tabla de embeddings n-gram de 20,480B parametros y una cabeza de prediccion multi-token (MTP) de 0,859B parametros que permite decodificacion especulativa.

La cuantizacion oQ8e, realizada con oMLX v0.8.5, asigna bits por sensibilidad de capa medida y aplica un redondeo con matriz de importancia (1024 muestras x 512 tokens) y un reajuste por minimos cuadrados ponderados de escala y sesgo. La tabla n-gram sigue su propia politica de cuantizacion, con un minimo de 4 bits, fuera del presupuesto de bits de los pesos residentes. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en el backbone de lenguaje del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el encoder de vision integrado.
- Prediccion multi-token (MTP) para decodificacion especulativa y aceleracion de la generacion.
- Recuperacion de contexto mediante tabla de embeddings n-gram de 20B parametros.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint MLX esta disenado para ejecutarse con la libreria mlx y oMLX, aprovechando la memoria unificada de los chips M-series para cargar el modelo sin GPU dedicada.
- Procesamiento de documentos con imagenes: al ser un modelo image-text-to-text, puede recibir capturas, diagramas o paginas escaneadas junto con instrucciones de texto para extraer y describir contenido.
- Despliegue con memoria limitada: la opcion SSD N-gram Offload de oMLX reduce la huella en memoria de 62,1 GB a 39,0 GB manteniendo la tabla n-gram en disco, lo que permite ejecutar el modelo en equipos con menos RAM unificada.
- Generacion acelerada por decodificacion especulativa: la cabeza MTP permite proponer varios tokens por paso, util en entornos interactivos donde la latencia importa.
- Experimentacion e investigacion en cuantizacion: el checkpoint sirve como referencia reproducible de la estrategia oQ8e para estudiar el impacto de la precision mixta en modelos MoE.
- Prototipado de asistentes multimodales en local: combinando el encoder de vision y el backbone de lenguaje se pueden construir demos de descripcion de imagenes o respuesta a preguntas visuales sin enviar datos a la nube.
- Evaluacion de modelos MoE con atencion hibrida: util para comparar Gated DeltaNet y QSA frente a transformers densos en tareas de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 62,1 GB con la tabla n-gram en memoria (modo por defecto); 39,0 GB con SSD N-gram Offload activado. El KV cache y los buffers de ejecucion se suman a estas cifras.
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente (Mac Studio, MacBook Pro con chip M-series de gama alta). No aplica a GPUs NVIDIA o AMD, ya que el formato es MLX.
- Cabe en consumer GPU: no en el sentido tradicional; requiere un Mac con al menos 64 GB de memoria unificada en modo por defecto, o alrededor de 48 GB con offload.
- Opciones de despliegue: libreria mlx y oMLX (v0.8.5 o superior para la cuantizacion oQ8e). Requiere Trust Remote Code activado.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8e-mtp (este) | 56,8B totales, 3B activos | no disponible | Apache 2.0 | safetensors MLX | Cuantizacion oQ8e, 8,736 bits/peso, incluye n-gram y MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar, sin tabla n-gram ni MTP adicionales |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Requiere Trust Remote Code activado: el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio, lo que implica un riesgo de seguridad si no se revisa la procedencia.
- Formato exclusivo MLX: no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI; solo funciona en hardware Apple Silicon con la libreria mlx u oMLX.
- Huella de memoria elevada: 62,1 GB por defecto, lo que exige equipos con memoria unificada alta; el offload a SSD reduce la RAM pero introduce latencia de lectura de disco.
- La tabla n-gram de 20B parametros representa el 36 % de los pesos logicos y su cuantizacion a 8 bits grupo 32 es menos agresiva que la del backbone, lo que puede afectar la calidad de recuperacion de contexto.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; aplica el comportamiento general del modelo base.
- Limitaciones de contexto o idioma: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Al ser una cuantizacion, puede presentar degradacion respecto al modelo original en tareas sensibles a la precision numerica.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- PR de mejora oQe: https://github.com/jundot/omlx/pull/4930
- PR de refinamiento de redondeo oQe: https://github.com/jundot/omlx/pull/5292
