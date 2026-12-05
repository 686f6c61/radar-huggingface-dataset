# emee-ai/Qwen4-35B-A3B-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-mtp es una cuantizacion mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La version original combina 35.038B parametros en el backbone del lenguaje con solo 3B parametros activos por token, a los que se suman un modulo de embedding n-gram de 20.480B parametros y una cabeza de prediccion multi-token (MTP) de 0.859B, alcanzando 56.823B parametros logicos totales. El checkpoint ha sido producido por el usuario emee-ai mediante la herramienta oQ de oMLX v0.8.5, con cuantizacion de precision mixta guiada por sensibilidad por capa.

El modelo resuelve el problema de ejecutar un VLM MoE de gran tamano en hardware Apple Silicon con un presupuesto de memoria contenido: el checkpoint completo ocupa 35.2 GB (32.8 GiB), y gracias a la opcion de offload del n-gram a SSD se reduce a 22.4 GB (20.9 GiB) en memoria. Emplea una media efectiva de 4.958 bits por peso en el checkpoint completo y 4.797 bits por peso en el backbone del lenguaje, manteniendo el encoder de vision y las escalas en BF16.

Es relevante porque combina tres innovaciones arquitectonicas (Gated DeltaNet, Qwen Sparse Attention y Gated Residual streams) con decodificacion especulativa via MTP y un embedding n-gram de gran capacidad, todo bajo licencia Apache 2.0. La ficha se centra en este checkpoint cuantizado; los datos del modelo base no incluidos en la informacion disponible se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual streams; incluye encoder de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (56.823B logicos) |
| Parametros activos | 3B (backbone MoE, segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e mixta: affine 4-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16; n-gram affine 4-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), requiere Trust Remote Code |
| Bits efectivos por peso | 4.958 (checkpoint completo), 4.797 (backbone de lenguaje) |
| Tamano del repositorio | 35.2 GB (32.797 GiB) |
| Desglose de almacenamiento | Backbone 19.569 GiB; n-gram 11.921 GiB; vision 0.832 GiB; MTP 0.475 GiB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer MoE con capacidad de vision, que combina capas Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) con Qwen Sparse Attention (QSA) y flujos residuales con compuerta (Gated Residual streams). El backbone del lenguaje concentra 35.038B parametros logicos de los cuales solo 3B se activan por token, lo que reduce el coste computacional de inferencia frente a un modelo denso equivalente. El checkpoint incorpora ademas un encoder de vision de 0.447B parametros, un embedding n-gram de 20.480B parametros y una cabeza MTP de 0.859B parametros que habilita decodificacion especulativa multi-token.

Sobre el proceso de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se dispone de informacion en la documentacion proporcionada. La cuantizacion de este checkpoint se realizo con oQ (oMLX v0.8.5), que asigna bits por sensibilidad medida de cada capa y redondea cada grupo con una matriz de importancia construida sobre 1024 muestras de 512 tokens, seguida de un refit de escala y sesgo por minimos cuadrados ponderados. La tabla n-gram se cuantiza con su propia politica a no menos de 4 bits, fuera del presupuesto de bits de los pesos residentes.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con encoder de vision integrado.
- Comprension y generacion de codigo y matematicas (capacidad heredada del modelo base Qwen; sin datos especificos en la informacion disponible).
- Decodificacion especulativa mediante la cabeza MTP, que predice varios tokens por paso.
- Recuperacion aumentada por embedding n-gram de 20.480B parametros integrado en el propio checkpoint.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en local sobre Apple Silicon: el checkpoint MLX permite ejecutar un VLM MoE de 35B en un Mac con suficiente memoria unificada, procesando imagenes y texto sin depender de la nube.
- Analisis de documentos con imagenes: el encoder de vision y el contexto conversacional permiten extraer informacion de capturas, diagramas o formularios y responder preguntas sobre ellos.
- Generacion de codigo asistida en el escritorio: el backbone MoE con 3B activos mantiene latencia baja por token, adecuado para autocompletado interactivo en entornos de desarrollo locales.
- Prototipado de agentes multimodales: la cabeza MTP acelera la generacion especulativa, util en bucles de razonamiento donde se encadenan muchas llamadas cortas.
- Investigacion en cuantizacion: el checkpoint sirve como referencia reproducible de cuantizacion mixta oQ4e con distribucion de bits documentada por capa, para estudiar el impacto en calidad frente al modelo BF16.
- Despliegue con memoria limitada: activando el SSD N-gram Offload el modelo baja a 20.9 GiB residentes, lo que permite ejecutarlo en equipos con 24-32 GB de memoria unificada.
- Busqueda semantica y recuperacion: el embedding n-gram de gran capacidad puede emplearse para tareas de recuperacion o ranking dentro de pipelines de RAG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 35.2 GB (32.8 GiB) con la tabla n-gram en memoria; 22.4 GB (20.9 GiB) con SSD N-gram Offload activado. El KV cache y los buffers de ejecucion se suman a estas cifras.
- Hardware objetivo: Apple Silicon con MLX; se recomienda un Mac con al menos 48 GB de memoria unificada para el modo completo y 32 GB para el modo con offload.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas directamente por este checkpoint, que es especifico de MLX.
- Despliegue: libreria MLX y runtime oMLX; requiere activar Trust Remote Code porque el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-mtp (este) | 56.823B logicos (35.038B backbone) | 3B | no disponible | Apache 2.0 | MLX safetensors 4-bit mixto |
| Qwen/Qwen4-35B-A3B (base) | 35B backbone | 3B | no disponible | Apache 2.0 | safetensors BF16 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan codigo Python del repositorio, lo que implica un riesgo de seguridad si no se audita la fuente.
- Exclusivo de MLX: no es desplegable en vLLM, llama.cpp, Ollama ni TGI sin conversion previa, lo que limita su uso a hardware Apple.
- La cuantizacion a 4.958 bits por peso puede degradar la calidad frente al modelo base en BF16; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El embedding n-gram de 20.480B parametros domina el 36% de los pesos logicos y 11.921 GiB de almacenamiento; sin offload a SSD el requisito de memoria es elevado.
- Riesgo de alucinacion inherente a los modelos generativos; no hay datos especificos de mitigacion en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Longitud de contexto: no disponible; planificar los casos de uso con contexto largo requiere verificacion empirica.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero las restricciones del modelo base deben confirmarse en su propia model card.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/emee-ai/Qwen4-35B-A3B-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- PR de mejora oQe: https://github.com/jundot/omlx/pull/4930
- PR de refinamiento de redondeo oQe: https://github.com/jundot/omlx/pull/5292
