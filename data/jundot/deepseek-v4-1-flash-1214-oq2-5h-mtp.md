# Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-mtp

## Resumen

DeepSeek-V4.1-Flash-1214-oQ2.5h-mtp es un checkpoint cuantizado con precision mixta en formato oQh trellis, publicado por el usuario Jundot, del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. El modelo original es un vision-language de arquitectura mixture-of-experts (MoE) con 552B parametros en el modelo de lenguaje, 197B adicionales en tablas Engram de n-gramas y un modulo MTP (multi-token prediction) de 14B. La release 1214 se presenta como una mejora sobre DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017, con mejores resultados en coding-agent, tareas de largo horizonte, matematicas de investigacion y tool calling en paralelo.

La relevancia de esta ficha concreta radica en la cuantizacion: el checkpoint comprime 763.205B pesos logicos a 342.006 GB (318.518 GiB) con una media efectiva de 3.585 bits/peso, lo que permite ejecutar un modelo de esta escala en memoria unificada de Apple Silicon mediante la libreria MLX y el runtime oMLX (version 0.8.6rc2 o superior). El formato oQh almacena la mayoria de pesos como codigos trellis en lugar de niveles equiespaciados, lo que segun el autor reduce la divergencia KL frente al formato oQe en un 51% en Aya y un 62% en codigo al mismo nivel de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE vision-language con tablas Engram de n-gramas y modulo MTP (multi-token prediction) |
| Parametros totales | 763.205B logicos en el checkpoint (551.881B LM + 196.614B Engram + 0.485B vision + 14.225B MTP); el modelo base declara 552B en el LM, 197B en Engram y 14B en MTP |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 2-bit, 2.5-bit, 3-bit y 6-bit con row scale; MXFP4 grupo 32; MXFP8 grupo 32; affine 8-bit grupo 64; affine 4-bit grupo 32 para Engram; BF16 y FP32 para capas sensibles. Media efectiva de 3.585 bits/peso (3.094 excluyendo Engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors en formato oQh trellis v2, para MLX/oMLX |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts vision-language de DeepSeek. El checkpoint incluye el modelo de lenguaje (551.881B parametros logicos), las tablas Engram de n-gramas (196.614B), el encoder de vision (0.485B) y la cabeza MTP (14.225B). La arquitectura Engram almacena n-gramas en tablas consultables, de las que el runtime oMLX puede leer solo las filas necesarias por token si se activa el modo SSD N-gram Offload, manteniendo 122.9 GB de tablas en disco. La cabeza MTP permite decodificacion especulativa multi-token.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion del checkpoint se realizo con oQ, el planificador de precision mixta de oMLX, que asigna bits por tensor segun un score de sensibilidad de capa. En la actualizacion del 17 de diciembre de 2026 se recuantizaron los expertos enrutados con el nuevo score de sensibilidad de capa oQ, reduciendo la KL aproximadamente un 11% sin cambiar el tamano del archivo. La distribucion de bits resultante concentra el 64.1% de los pesos logicos en trellis 3-bit y el 25.8% en tablas Engram affine 4-bit.

## Capacidades

- Generacion de texto y razonamiento en el modelo de lenguaje subyacente.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el encoder de vision de 0.485B parametros.
- Programacion y tareas de coding-agent, segun la model card del modelo base.
- Razonamiento matematico de investigacion y tareas de largo horizonte.
- Tool calling en paralelo, que segun el autor reduce el tiempo total de ejecucion de tareas.
- Decodificacion especulativa mediante la cabeza MTP incluida en el checkpoint.
- Modo de razonamiento con etiquetas think (el benchmark de calidad del autor se midio con thinking desactivado).
- Soporte multilingue: no disponible en detalle; el benchmark de calidad usa 304 documentos en 7 idiomas.

## Casos de uso

- Agentes de programacion autonomos: el modelo base esta optimizado para coding-agent y tool calling en paralelo, de modo que un pipeline de agentes puede lanzar varias llamadas a herramientas en una sola vuelta y reducir la latencia total de tareas de edicion de codigo.
- Asistente de analisis de documentos con imagenes: al combinar encoder de vision y LM en un solo checkpoint, permite extraer informacion de capturas, diagramas o PDF renderizados y razonar sobre ella en la misma sesion.
- Investigacion matematica asistida: la release 1214 mejora los resultados en research-math respecto a versiones anteriores del modelo, lo que lo hace adecuado para exploracion de demostraciones y comprobacion de pasos intermedios.
- Ejecucion local en Apple Silicon: con 219.1 GB de pesos en memoria (modo SSD N-gram Offload activado) y 122.9 GB de tablas Engram en disco, es viable en estaciones Mac con memoria unificada muy alta, sin depender de GPUs de datacenter.
- Prototipado de agentes de largo horizonte: las tareas multi-paso con muchas llamadas a herramientas se benefician del tool calling paralelo y de la cabeza MTP para acelerar la generacion.
- Evaluacion de tecnicas de cuantizacion: el checkpoint publica tablas de KL frente a la referencia oQ4e y la distribucion de bits por tensor, lo que lo convierte en un caso de estudio para medir el impacto de la cuantizacion trellis en modelos MoE de gran escala.
- Despliegue de bajo consumo energetico en entornos de desarrollo: al ejecutarse sobre MLX en hardware Apple, permite experimentar con un modelo de 552B parametros en LM sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta divergencia KL frente a la referencia oQ4e-ngram-mtp (oQ4e con tablas Engram FP8 originales), con thinking desactivado:

| Nivel | Tamano oQe / oQh | Aya KL (oQe -> oQh) | Code KL (oQe -> oQh) |
|---|---|---|---|
| oQ2.5 | 342.7 GB / 342.0 GB | 0.101 -> 0.0494 (-51%) | 0.00562 -> 0.00212 (-62%) |

El conjunto Aya son 304 documentos en 7 idiomas y el conjunto Code son 64 documentos Python. La referencia comparativa oQe es mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp.

## Requisitos de hardware

- Memoria en inferencia: 219.1 GB (204.1 GiB) de pesos en memoria con SSD N-gram Offload activado; la cache KV y los buffers de runtime se suman a esa cifra.
- Almacenamiento: 342.006 GB (318.518 GiB) de pesos en el repositorio, mas 122.9 GB de tablas Engram que pueden residir en SSD con el modo de offload.
- GPU recomendadas: no disponible; el checkpoint esta disenado para MLX en Apple Silicon con memoria unificada muy alta, no para GPUs NVIDIA.
- Cabe en GPU consumer: no, con 219.1 GB de pesos en memoria no cabe en ninguna GPU consumer actual.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o superior, por el formato oQh trellis v2; versiones anteriores de oMLX no pueden cargarlo. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor indica que la decodificacion es unos pocos por ciento mas lenta que en oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-oQ2.5h-mtp (este) | 763.205B logicos (552B LM + 197B Engram + 14B MTP) | no disponible | KL 0.0494 en Aya y 0.00212 en Code frente a oQ4e | MIT | Hugging Face, solo oMLX 0.8.6rc2+ |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp | mismos pesos logicos | no disponible | KL 0.101 en Aya y 0.00562 en Code frente a oQ4e | MIT | Hugging Face, formato MLX estandar |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | 552B LM + 197B Engram + 14B MTP | no disponible | referencia de alta precision | MIT | Hugging Face |

El checkpoint oQh ofrece mejor fidelidad que el oQe al mismo nivel de bits, a cambio de requerir un runtime especifico (oMLX) y una decodificacion ligeramente mas lenta. El oQe, al usar el formato MLX estandar, es portable a cualquier motor MLX compatible con el modelo.

## Limitaciones y advertencias

- Dependencia de runtime: el formato oQh trellis v2 solo se carga en oMLX 0.8.6rc2 o superior; no hay soporte en vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de memoria muy altos: 219.1 GB en memoria con offload activado, fuera del alcance de cualquier GPU consumer y de la mayoria de estaciones de trabajo.
- Checkpoint actualizado el 17 de diciembre de 2026: las descargas anteriores a esa fecha deben repetirse para obtener la recuantizacion con el nuevo score de sensibilidad (KL aproximadamente 11% menor).
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la model card proporcionada.
- Idiomas: no se detalla la cobertura linguistica; el benchmark de calidad solo cubre 7 idiomas.
- Contexto: la longitud de contexto no esta disponible, lo que impide planificar cargas de trabajo con ventanas largas sin verificar el modelo base.
- Licencia MIT: permite uso comercial, pero conviene revisar el LICENSE del repositorio y las condiciones del modelo base.
- La cuantizacion a 3.585 bits/peso implica perdida de precision frente al modelo original; el autor solo reporta KL, no evaluaciones de tareas.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-mtp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Referencia oQe: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- PR del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
- PR del score de sensibilidad oQ: https://github.com/jundot/omlx/pull/6554
