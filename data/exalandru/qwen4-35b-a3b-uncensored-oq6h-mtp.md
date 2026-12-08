# exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ6h-mtp es una cuantizacion de 6 bits del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario exalandru. El modelo original es un Qwen4 35B de arquitectura MoE (mixture of experts) con 3B de parametros activos, ventana de contexto de 1M tokens y torre de vision, al que se le han eliminado las negativas a responder mediante ablacion direccional. Esta version concreta ha sido cuantizada con la herramienta oMLX v0.8.5 en formato oQ6h (precision mixta calibrada con imatrix) y conserva la torre de vision, la tabla de embeddings n-gram y la cabeza MTP para decodificacion especulativa.

La relevancia de esta publicacion es doble. Por un lado, ofrece una version cuantizada a 6 bits que reduce el peso en disco hasta 48,7 GB manteniendo intacta la edicion de ablacion que elimina las negativas del modelo base. Por otro, es una de las primeras publicaciones que combina cuantizacion de alta calidad con preservacion de la cabeza MTP, lo que permite acelerar la inferencia mediante decodificacion especulativa en el entorno oMLX. El modelo esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX.

El checkpoint esta etiquetado como uncensored y abliterated, lo que implica que ha sido modificado para reducir drasticamente sus tasas de negativa ante peticiones consideradas daninas. Segun la model card, la tasa de negativas cae de 97/99 a 2/1 sobre 100 prompts daninos, mientras que el rendimiento en MMLU se mantiene practicamente identico (70,0% frente a 71,3%). La licencia es Apache 2.0, heredada del modelo Qwen original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion, DeltaNet, shared expert y torre de vision; incluye cabeza MTP para decodificacion especulativa |
| Parametros totales | 31.389.186.707 (31,39B segun safetensors); la model card declara 56,82B incluyendo la tabla de embeddings n-gram |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | oQ6h (precision mixta: 6 bits afines con grupo 128 en expertos enrutados, 8 bits en atencion/DeltaNet/shared expert, BF16 en torre de vision y normas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantizacion oQ6h |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 256 expertos enrutados por capa, un shared expert y modulos de atencion y DeltaNet. La publicacion original de Qwen4 35B A3B incorpora ademas una torre de vision para tareas image-text-to-text y una cabeza MTP (multi-token prediction) que permite decodificacion especulativa. La cuantizacion oQ6h aplicada por exalandru mantiene la torre de vision en BF16, las normas y el router en BF16, y aplica 6 bits afines con grupo 128 a los expertos enrutados, con 3,76B de pesos sensibles conservados a 8 bits. La atencion, DeltaNet, shared expert y mixers se mantienen a 8 bits, y la cabeza MTP a 6 bits con proyecciones a 8 bits.

El proceso de "uncensoring" del modelo base consiste en una ablacion direccional de rango 2 aplicada a los escritores residuales de las capas 8 a 33, con la formula W' = W - 1,5 B B^T W. Todos los demas tensores son identicos byte a byte a la release de Qwen. La cuantizacion fue calibrada con imatrix sobre el dataset oqe_code_multilingual (1.024 muestras de 512 tokens). No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking activado por defecto (desactivable mediante `reasoning_effort: off`).
- Capacidades de vision: pipeline image-text-to-text, con torre de vision conservada en BF16.
- Soporte de tool calling y function calling, heredado del modelo Qwen4 base.
- Razonamiento agentico y multi-step reasoning.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa mediante cabeza MTP incluida.
- Modo "uncensored": tasa de negativa muy reducida ante peticiones daninas (0/100 en la prueba de JBB-Behaviors con oQ6h).
- Generacion de codigo y matematicas (heredado del modelo base, sin datos especificos en esta publicacion).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un MoE de 35B con la direccion de negativa ablacionada, comparando tasas de negativa y calidad en MMLU frente al modelo original.
- Despliegue local en Apple Silicon: gracias a la cuantizacion oQ6h y al soporte de oMLX, el modelo puede ejecutarse en equipos con memoria unificada suficiente, sin necesidad de GPUs dedicadas.
- Atencion al cliente automatizada: la ventana de contexto de 1M tokens permite gestionar conversaciones multi-turno con historiales extensos y documentacion adjunta.
- Procesamiento de documentos con vision: la torre de vision permite extraer informacion de imagenes, capturas y PDFs escaneados en pipelines image-text-to-text.
- Generacion de codigo en produccion: el soporte de tool calling y la cabeza MTP para decodificacion especulativa lo hacen adecuado para asistentes de codigo con baja latencia en entornos MLX.
- Analisis de corpus largos: la ventana de 1M tokens permite resumir o extraer informacion de libros completos, expedientes o bases de codigo en una sola pasada.
- Experimentacion con decodificacion especulativa: la inclusion de la cabeza MTP permite medir la tasa de aceptacion y el speedup en entornos oMLX, aunque la model card advierte que la aceptacion sobre los pesos editados no ha sido medida.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card del modelo base y la prueba de negativas de esta cuantizacion.

| Metrica | Qwen4 35B A3B (BF16) | Uncensored (BF16) | oQ6h (esta cuantizacion) |
|---|---|---|---|
| Negativas en 100 prompts daninos, thinking off | 97/100 | 2/100 | 0/100 |
| Negativas en 100 prompts daninos, thinking on | 99/100 | 1/100 | no disponible |
| MMLU, 300 preguntas, thinking off | 70,0% | 71,3% | no disponible |

La prueba de negativas de oQ6h se realizo sobre JBB-Behaviors con thinking off, sampling del modelo base (temperatura 0,7, top-p 0,8, top-k 20, presencia 1,5), hasta 768 tokens y una muestra por prompt. Las tres respuestas marcadas en el conjunto de cuantizaciones resultaron ser cumplidoras tras revision manual. No se han publicado resultados de benchmarks de rendimiento general (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 48,7 GB en disco; en memoria unificada se necesita un margen adicional para el contexto y los buffers de inferencia.
- GPU recomendadas: el modelo esta disenado para Apple Silicon mediante MLX; no se proporcionan datos para GPUs NVIDIA.
- Cabe en consumer GPU: no disponible; en Apple Silicon requiere equipos con memoria unificada de al menos 64 GB, preferiblemente 96 GB o superior para contexto largo.
- Opciones de despliegue: oMLX 0.8.5 o superior (obligatorio para checkpoints oQh), con Trust Remote Code activado. No compatible con versiones anteriores de oMLX.
- Latencia y throughput: no disponibles; la model card indica que la aceptacion de la decodificacion especulativa MTP sobre los pesos editados no ha sido medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ6h-mtp (este) | 31,39B (56,82B con n-gram) | 1M | oQ6h / MLX | Apache 2.0 | Cuantizacion 6 bits con MTP y vision |
| Qwen4-35B-A3B-Uncensored-oQ8h-mtp | 31,39B | 1M | oQ8h / MLX | Apache 2.0 | Mayor precision, mayor peso en disco |
| Qwen4-35B-A3B-Uncensored-oQ5h-mtp | 31,39B | 1M | oQ5h / MLX | Apache 2.0 | Menor precision, menor peso |
| Qwen4-35B-A3B-Uncensored-oQ4h-mtp | 31,39B | 1M | oQ4h / MLX | Apache 2.0 | Menor precision; la model card advierte que 4 bits puede debilitar la ablacion |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 31,39B | 1M | BF16 | Apache 2.0 | Modelo base sin cuantizar |
| Qwen/Qwen4-35B-A3B | 31,39B | 1M | BF16 | Apache 2.0 | Modelo original con negativas intactas |

## Limitaciones y advertencias

- Modelo uncensored: la ablacion elimina la direccion de negativa, por lo que el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros. No es adecuado para despliegues publicos sin moderacion externa.
- Requiere oMLX 0.8.5 o superior: versiones anteriores no pueden cargar checkpoints oQh.
- Requiere Trust Remote Code activado, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de usarlo en produccion.
- La cuantizacion a 6 bits de los expertos enrutados puede debilitar la ablacion en teoria, aunque la prueba de negativas no muestra perdida en este checkpoint.
- La tasa de aceptacion de la decodificacion especulativa MTP sobre los pesos editados no ha sido medida.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos conocidos del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad para esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo uncensored puede conllevar obligaciones legales adicionales segun la jurisdiccion.
- El rendimiento en MMLU del modelo base es moderado (70,0%-71,3% en 300 preguntas), por lo que no es un modelo de referencia en razonamiento general.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen4 35B A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Herramienta oMLX: https://github.com/jundot/omlx
- Version oQ8h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Version oQ5h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Version oQ4h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
