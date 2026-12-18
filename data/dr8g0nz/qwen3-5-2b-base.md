# Dr8g0nZ/Qwen3.5-2B-Base

## Resumen

Qwen3.5-2B-Base es un modelo base de vision-lenguaje (image-text-to-text) de la familia Qwen3.5, publicado originalmente por el equipo Qwen (Alibaba) y distribuido aqui a traves de un mirror de terceros gestionado por el usuario Dr8g0nZ. Se trata de la variante "Base", es decir, el checkpoint preentrenado sin post-entrenamiento conversacional, pensado como punto de partida para fine-tuning e investigacion y no como modelo de chat listo para usar.

El repositorio ocupa 4,57 GB en formato safetensors y declara 2.274.069.824 parametros totales (aproximadamente 2,3 mil millones), lo que lo situa en la gama compacta de modelos multimodales. La licencia es Apache 2.0, heredada del proyecto upstream, lo que facilita su uso comercial y su integracion en pipelines de investigacion.

Su relevancia actual radica en que ofrece una base multimodal de ~2B parametros con licencia permisiva y pesos en formato estandar de Transformers, adecuada para equipos que necesitan un modelo ligero de vision-lenguaje sobre el que aplicar SFT, DPO o adaptadores LoRA sin partir de un modelo de decenas de miles de millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 2.274.069.824 (~2,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo; no se incluye GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo como un modelo base de vision-lenguaje en formato Transformers safetensors, con pipeline `image-text-to-text` y arquitectura de tipo `qwen3_5`. No se proporcionan detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion, codificador visual ni si emplea tecnicas como atencion lineal o decodificacion especulativa. Tampoco se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; al tratarse de un checkpoint "Base", lo esperable es que no incluya post-entrenamiento conversacional, pero esto no se confirma en la documentacion disponible.

El mirror no anade entrenamiento ni modificaciones: el autor indica explicitamente que no ha entrenado ni creado el modelo y que la documentacion autoritativa corresponde al repositorio upstream Qwen/Qwen3.5-2B-Base. No se incluye plantilla de chat, adaptadores ni archivos GGUF en esta copia.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) como tarea principal declarada.
- Capacidad base de modelado de lenguaje, al ser un checkpoint preentrenado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan modos especiales (thinking mode, audio, etc.).
- Al ser un modelo Base sin post-entrenamiento, no se garantiza comportamiento conversacional ni seguimiento de instrucciones.

## Casos de uso

- Fine-tuning multimodal para dominio especifico: partir de este checkpoint base de ~2,3B parametros para aplicar SFT con pares imagen-texto propios (por ejemplo, informes medicos con radiografias o catalogacion de producto) y obtener un modelo especializado con coste de computo reducido.
- Investigacion en vision-lenguaje: usar los pesos como linea base reproducible en experimentos de alineacion (DPO, RLHF) o de cuantizacion, dado que el formato safetensors y la licencia Apache 2.0 simplifican la comparacion con otros modelos.
- Destilacion y adaptadores LoRA: entrenar adaptadores de bajo rango sobre la base para tareas concretas (subtitulado de imagenes, VQA de dominio cerrado) sin modificar los pesos originales, aprovechando el tamano compacto del modelo.
- Prototipado de asistentes visuales en entornos con GPU limitada: el modelo cabe en GPUs de consumo en precision reducida, lo que permite iterar rapidamente en pipelines de descripcion de imagenes o extraccion de informacion de documentos escaneados.
- Generacion de datos sinteticos: emplear el modelo base para producir descripciones o respuestas preliminares sobre imagenes que luego se filtran y se usan como datos de entrenamiento de modelos mayores.
- Evaluacion comparativa de mirrors y reproducibilidad: este repositorio sirve como copia auditada (12 archivos, revision fijada) para verificar integridad de pesos frente al upstream en entornos con requisitos de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,6 GB en fp16/bf16 (coincide con el tamano del repo de 4,57 GB); en cuantizacion de 8 bits rondaria 2,3-2,5 GB y en 4 bits alrededor de 1,2-1,5 GB, aunque el repositorio no incluye archivos cuantizados.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o mas para fp16; A100, H100 o L40S para entrenamiento y fine-tuning a mayor escala.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070) en precision reducida; en 4 bits podria caber en GPUs de 6 GB.
- Opciones de despliegue: Transformers (libreria declarada); vLLM, TGI o llama.cpp requeririan conversion o soporte adicional no confirmado en la informacion disponible; no se incluye GGUF para Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Base (este mirror) | ~2,3B | no disponible | imagen-texto | Apache 2.0 | Hugging Face (mirror de terceros) |
| Qwen/Qwen3.5-2B-Base (upstream) | ~2,3B | no disponible | imagen-texto | Apache 2.0 | Hugging Face (oficial) |
| Alternativas de ~2B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la relacion entre este mirror y su upstream.

## Limitaciones y advertencias

- Es un mirror no oficial: el autor no ha entrenado ni validado el modelo; la documentacion, ejemplos y limites autoritativos estan en el repositorio upstream.
- Modelo Base sin post-entrenamiento: no sigue instrucciones de forma fiable ni mantiene conversaciones coherentes sin fine-tuning previo.
- Riesgo de alucinacion inherente a un modelo preentrenado de 2,3B parametros; no se han publicado evaluaciones que lo cuantifiquen.
- Sin plantilla de chat incluida, lo que complica el uso directo en frameworks conversacionales.
- No se incluyen pesos cuantizados (GGUF, AWQ, GPTQ), por lo que el despliegue en entornos ligeros requiere conversion manual.
- Longitud de contexto e idiomas soportados no documentados: no se puede asumir cobertura multilingue ni ventanas largas.
- Licencia Apache 2.0 permisiva para uso comercial, pero sujeta a los terminos del upstream y a los archivos LICENSE/NOTICE del repositorio.
- Repositorio con solo 40 descargas y 0 likes: baja adopcion y escasa validacion comunitaria de esta copia concreta.

## Enlaces

- Repositorio del mirror: https://huggingface.co/Dr8g0nZ/Qwen3.5-2B-Base
- Repositorio upstream: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.5-2B-Base/blob/main/LICENSE
