# mlx-community/Qwen4-35B-A3B-oQ6e-mtp

## Resumen

Qwen4-35B-A3B-oQ6e-mtp es una cuantizacion mixta en formato MLX del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba y adaptado por la comunidad mlx-community para su ejecucion en hardware Apple Silicon. Se trata de un modelo de mezcla de expertos (MoE) de tipo vision-lenguaje con 35.000 millones de parametros en la columna vertebral del lenguaje y aproximadamente 3.000 millones activados por token, al que se anaden un embedding n-gram de 20.000 millones de parametros y un modulo de prediccion multi-token (MTP) de 2.000 millones, alcanzando un total real de 56.823 millones de parametros almacenados.

El modelo combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuertas (Gated Residual streams), una arquitectura hibrida que busca reducir el coste de atencion en contextos largos manteniendo capacidad de razonamiento. La cuantizacion oQ6e aplica precision mixta guiada por sensibilidad por capa, con un promedio efectivo de 6,665 bits por peso en el backbone y 6,859 bits por peso en el checkpoint completo.

Su relevancia actual reside en que permite ejecutar un modelo multimodal de gran escala en equipos con memoria unificada de Apple, con opciones de offload del embedding n-gram a SSD que reducen el peso residente en memoria de 48,7 GB a 30,8 GB. La licencia Apache 2.0 facilita su adopcion comercial, aunque el uso de codigo remoto de confianza (Trust Remote Code) introduce una consideracion de seguridad operativa relevante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual streams; incluye embedding n-gram y cabecera MTP |
| Parametros totales | 56.823.261.843 (35,038B backbone de lenguaje, 20,480B embedding n-gram, 0,447B vision encoder, 0,859B cabecera MTP) |
| Parametros activos | Aproximadamente 3B por token (denominacion A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ6e de precision mixta: affine 6-bit grupo 64, affine 8-bit grupos 64 y 128, BF16 para escalas, sesgos y tensores sin cuantizar; n-gram en affine 6-bit grupo 32 (minimo 4 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina capas de atencion dispersa Qwen Sparse Attention (QSA) con Gated DeltaNet, un mecanismo de estado recurrente con compuertas que reduce el coste computacional en secuencias largas. Los flujos residuales con compuertas (Gated Residual streams) anaden control sobre la propagacion de informacion entre bloques. El modelo es de tipo mezcla de expertos con 35B parametros totales y 3B activos, e incorpora un encoder de vision de 0,447B parametros para entrada image-text-to-text, ademas de un embedding n-gram de 20,480B parametros y una cabecera de prediccion multi-token (MTP) de 0,859B.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion oQ6e, realizada con oMLX v0.8.5, asigna bits por sensibilidad medida de capa y redondea cada grupo con una matriz de importancia (1024 muestras x 512 tokens) y un reajuste de minimos cuadrados ponderados de escala y sesgo. La tabla n-gram se cuantiza con su propia politica, nunca por debajo de 4 bits y fuera del presupuesto de bits de los pesos residentes. La innovacion destacable es la cabecera MTP, que permite decodificacion especulativa multi-token, y el embedding n-gram de gran tamano, que puede residir en SSD y leerse por filas bajo demanda.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas image-text-to-text, por lo que puede describir, analizar y razonar sobre imagenes junto con texto.
- Razonamiento de multiples pasos y agentes: la cabecera MTP y la arquitectura MoE estan orientadas a decodificacion especulativa y generacion eficiente en pipelines agenticos.
- Codigo y matematicas: el modelo base Qwen4-35B-A3B esta disenado para tareas de programacion y razonamiento matematico, aunque no se detallan resultados concretos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Modo thinking: no confirmado en la informacion disponible.
- Vision: encoder de vision de 0,447B parametros integrado en el checkpoint.
- Prediccion multi-token: cabecera MTP de 0,859B parametros para acelerar la generacion.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede analizar capturas de pantalla, documentos escaneados o fotografias y responder en texto, ejecutandose en Apple Silicon mediante MLX con el embedding n-gram en SSD para reducir el uso de memoria a 30,8 GB.
- Analisis de documentos con imagenes: extraccion y razonamiento sobre tablas, graficos y texto en imagenes dentro de flujos de trabajo de investigacion, aprovechando la entrada image-text-to-text y el contexto del backbone de 35B.
- Generacion de codigo asistida en local: el modelo base esta orientado a programacion y puede integrarse en editores o pipelines de CI/CD en entornos sin GPU dedicada, usando MLX sobre hardware Apple.
- Prototipado de agentes multi-paso: la cabecera MTP permite decodificacion especulativa, lo que reduce la latencia en bucles agenticos con muchas llamadas secuenciales.
- Investigacion en cuantizacion: el checkpoint sirve como referencia para estudiar el impacto de la precision mixta oQ6e (6,665 bits/peso en backbone) frente a cuantizaciones uniformes de 4 u 8 bits.
- Despliegue con offload en equipos de memoria limitada: la opcion de SSD N-gram Offload permite ejecutar el modelo en maquinas con menos de 48,7 GB de memoria unificada, manteniendo solo las filas necesarias en RAM.
- Evaluacion comparativa de arquitecturas hibridas: util para investigadores que comparan Gated DeltaNet + QSA frente a transformers densos en tareas de vision-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 48,7 GB (45,4 GiB) con la tabla n-gram en memoria; 30,8 GB (28,7 GiB) con SSD N-gram Offload activado. El KV cache y los buffers de ejecucion se suman a estas cifras.
- Hardware objetivo: Apple Silicon con memoria unificada, dado que el formato es MLX. Se requiere un equipo con al menos 48 GB de memoria unificada para el modo por defecto, o alrededor de 32 GB con offload a SSD.
- GPU dedicadas: no aplicable de forma nativa; el checkpoint es MLX y no esta pensado para CUDA.
- Opciones de despliegue: oMLX v0.8.5 o superior, con soporte de Trust Remote Code obligatorio para el tokenizador y el renderizado de chat. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6e-mtp (este) | 56,823B totales, ~3B activos | No disponible | Apache 2.0 | MLX safetensors, 6,859 bits/peso | Vision-lenguaje, MTP, embedding n-gram con offload |
| Qwen/Qwen4-35B-A3B (base) | 35B backbone, ~3B activos | No disponible | Apache 2.0 | safetensors BF16 | Modelo original sin cuantizar; mayor huella de memoria |
| Otras cuantizaciones MLX del mismo base | 35B backbone, ~3B activos | No disponible | Apache 2.0 | MLX safetensors | Dependen de la politica de cuantizacion; sin MTP ni n-gram offload documentado |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio, lo que implica un riesgo de seguridad que debe evaluarse antes de cargar el modelo en produccion.
- Huella de memoria elevada: 48,7 GB en modo por defecto, superior a la mayoria de equipos consumer; solo viable con offload a SSD o en hardware de alta memoria unificada.
- Dependencia de hardware Apple: el formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPUs NVIDIA o AMD sin conversion.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni tasas de alucinacion en la informacion disponible.
- Sesgos: no se dispone de informacion sobre sesgos conocidos del modelo base ni de la cuantizacion.
- Idiomas: no se especifican los idiomas soportados, por lo que el rendimiento multilingue es incierto.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar casos de uso con ventanas largas.
- Cuantizacion: la precision mixta de 6,665 bits/peso en el backbone puede degradar ligeramente la calidad frente al modelo BF16 original, especialmente en tareas sensibles a precision numerica.
- Uso comercial: la licencia Apache 2.0 lo permite, pero deben respetarse las condiciones del modelo base Qwen/Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Pull request de mejora oQe: https://github.com/jundot/omlx/pull/4930
- Pull request de refinamiento de redondeo oQe: https://github.com/jundot/omlx/pull/5292
