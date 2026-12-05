# GabrielVidal/Qwen4-35B-A3B-heretic

## Resumen

Qwen4-35B-A3B-heretic es un modelo publicado en Hugging Face por el usuario GabrielVidal bajo licencia Apache 2.0. Por la nomenclatura del identificador (35B-A3B) se trata presumiblemente de una variante de la familia Qwen con arquitectura de mezcla de expertos (MoE), con aproximadamente 35 mil millones de parametros totales y unos 3 mil millones de parametros activos por token, aunque el autor no documenta estos datos en la model card. El sufijo "heretic" es habitual en la comunidad para designar ajustes o ablaciones orientadas a eliminar el alineamiento de rechazo (refusals) del modelo base.

La model card publicada es practicamente vacia: unicamente contiene la declaracion de licencia Apache 2.0, sin descripcion del modelo, sin datos de entrenamiento, sin especificaciones de contexto ni resultados de evaluacion. El repositorio ocupa 97,9 GB, un tamano coherente con pesos en precision bf16/fp16 de un modelo de unos 35 mil millones de parametros, aunque tambien podria incluir multiples formatos o checkpoints adicionales.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: se trata de una publicacion sin documentacion tecnica, sin descargas ni interacciones en el momento de la consulta, y cuya naturaleza exacta (fine-tuning, merge, ablacion o adaptacion) no puede verificarse a partir de la informacion disponible. Cualquier uso en produccion requeriria una evaluacion independiente del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por nomenclatura, presumiblemente transformer MoE) |
| Parametros totales | no disponible (por nomenclatura, ~35B) |
| Parametros activos | no disponible (por nomenclatura, ~3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo de 97,9 GB, compatible con pesos de ~35B en bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 97,9 GB; presumiblemente safetensors) |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna, el proceso de entrenamiento, el volumen de tokens utilizados, la composicion del dataset ni las tecnicas de alineamiento aplicadas (RLHF, DPO u otras). El identificador sugiere una base de la familia Qwen con atencion de tipo transformer y mezcla de expertos, pero el autor no lo confirma en ningun momento.

El sufijo "heretic" apunta a la practica comunitaria de aplicar tecnicas de ablacion direccional o fine-tuning sobre modelos alineados para reducir la tasa de rechazos ante peticiones consideradas sensibles. Sin embargo, no se especifica que metodo se ha empleado, sobre que checkpoint base se ha trabajado ni que hiperparametros se han utilizado. Tampoco se documenta si se ha realizado merging de pesos o si se trata de un fine-tuning directo.

## Capacidades

- Generacion de texto: capacidad presumible por herencia del modelo base, no verificada en la informacion disponible.
- Razonamiento y matematicas: no documentado.
- Generacion de codigo: no documentado.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentado.
- Capacidades especiales (modo thinking, vision, audio): no documentado.
- Reduccion de rechazos: presumible por el sufijo "heretic", sin datos cuantitativos que lo respalden.

## Casos de uso

- Evaluacion comparativa de alineamiento: el checkpoint puede utilizarse en entornos de investigacion para medir el efecto de la ablacion de rechazos sobre la tasa de respuestas afirmativas frente a un modelo base de referencia, siempre que se disponga del modelo original para contrastar.
- Investigacion sobre seguridad de modelos: util como caso de estudio para analizar como varian las respuestas ante prompts sensibles tras un proceso de "abliteracion", en un entorno controlado y con supervision.
- Fine-tuning posterior en dominio especifico: si la base es efectivamente un MoE de ~35B con ~3B activos, resultaria relativamente economico en computo reentrenar cabezas o adaptadores para tareas concretas, aunque esto requiere validacion previa.
- Despliegue experimental en laboratorio: con 97,9 GB de pesos, puede servirse en infraestructura con multiples GPUs para pruebas internas de inferencia y latencia, no para produccion sin evaluacion.
- Generacion de texto creativo sin restricciones tematicas: uso en entornos editoriales o de ficcion donde se busca menor tasa de rechazo, asumiendo la necesidad de filtros propios aguas abajo.
- Benchmarking de herramientas de inferencia: util para probar vLLM, TGI o llama.cpp con un checkpoint MoE de este tamano y medir throughput y uso de VRAM en hardware concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con pesos de 97,9 GB, la inferencia en bf16/fp16 requiere al menos ~98 GB de VRAM agregada, es decir, varias GPUs de 80 GB o un nodo con memoria unificada suficiente.
- Cuantizacion: no se ofrecen quantizations en el repo; para caber en una sola GPU de 80 GB seria necesario cuantizar a 8 bits o inferior, lo que reduce el peso a ~35-40 GB en 8 bits y ~18-20 GB en 4 bits, aunque estos calculos son estimaciones basadas en el tamano del repo y no en especificaciones del autor.
- GPU recomendadas: no documentadas; por tamano, un nodo con 2x H100 80 GB o 4x A100 40 GB seria el minimo razonable en precision completa.
- Consumer GPU: no cabe en GPUs de consumo (RTX 4090 24 GB, RTX 3090 24 GB) sin cuantizacion agresiva a 4 bits, y aun asi requeriria offloading a CPU/RAM.
- Opciones de despliegue: no documentadas; por formato presumible safetensors, serian aplicables vLLM, TGI o llama.cpp si se generan GGUF, pero no hay confirmacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-heretic | no disponible (~35B totales, ~3B activos por nomenclatura) | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Model card vacia, sin benchmarks |
| Modelo base Qwen de referencia | no disponible | no disponible | no disponible | no disponible | No se identifica el checkpoint base exacto |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No es posible establecer una comparativa rigurosa con alternativas concretas porque la informacion proporcionada no identifica el modelo base ni aporta metricas de rendimiento.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card no describe arquitectura, entrenamiento, datos ni evaluacion, lo que impide validar cualquier afirmacion sobre el modelo.
- Riesgo elevado de alucinacion y de comportamiento impredecible: sin benchmarks ni evaluacion de seguridad, no hay garantia de calidad en tareas de razonamiento, codigo o matematicas.
- El sufijo "heretic" implica una reduccion deliberada de los mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido danino, sesgado o inapropiado; requiere filtros y moderacion propios en cualquier despliegue.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias ni asume responsabilidad sobre el comportamiento del modelo.
- Idiomas soportados no documentados: no se puede asegurar un rendimiento adecuado en castellano ni en otros idiomas distintos del presumible ingles/chino de la base.
- Contexto maximo desconocido: no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- Repositorio sin descargas ni interacciones: no hay evidencia de comunidad que haya validado el checkpoint, lo que aumenta el riesgo de pesos corruptos o mal convertidos.
- Tamano de 97,9 GB: el despliegue requiere infraestructura significativa y no es viable en hardware de consumo sin cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/GabrielVidal/Qwen4-35B-A3B-heretic

No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
