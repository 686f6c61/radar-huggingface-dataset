# ibyteohdear/qwen3_vl_32b_bnb_nf4_v3

## Resumen

qwen3_vl_32b_bnb_nf4_v3 es una cuantizacion de 4 bits del modelo multimodal mbhdev/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic, publicada por el usuario ibyteohdear. Se trata de un derivado de la familia Qwen3-VL orientado a tareas image-text-to-text, es decir, recibe imagenes y texto y genera texto. El autor aplica cuantizacion bitsandbytes en formato NF4 con doble cuantizacion (nested absmax), pensada para reducir el uso de memoria respecto al checkpoint de precision original y facilitar su despliegue en GPUs con menos VRAM.

El modelo base es una variante "heretic" y "abliterated" (sin censura), lo que implica que se ha modificado el comportamiento de rechazo del modelo original. El repositorio ocupa 76,8 GB, un dato relevante porque sugiere que el checkpoint cuantizado se distribuye junto a componentes no cuantizados o en bf16. La model card indica que el modulo visual, los embeddings, la normalizacion final y la cabeza de lenguaje se mantienen en bfloat16. No se dispone de licencia, idiomas, parametros verificados ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3-VL, licencia no disponible; modulo visual + modelo de lenguaje) |
| Parametros totales | no disponible (el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bitsandbytes 4-bit NF4 con doble cuantizacion (nested absmax), almacenamiento en uint8, computo en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3-VL, una arquitectura multimodal con un codificador visual y un modelo de lenguaje basado en transformer. En esta version cuantizada, el autor mantiene en bfloat16 el modulo `model.visual`, los embeddings de tokens (`model.language_model.embed_tokens`), la normalizacion final (`model.language_model.norm`) y la cabeza de lenguaje (`lm_head`), mientras que el resto de pesos se almacenan en 4 bits con formato NF4 y doble cuantizacion. La carga se realiza directamente con `Qwen3VLForConditionalGeneration.from_pretrained` sin necesidad de pasar una `quantization_config` explicita, segun la model card.

El modelo base lleva las etiquetas "heretic", "uncensored" y "abliterated", lo que indica que su entrenamiento o ajuste ha modificado el comportamiento de rechazo respecto al modelo instruct original. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. Tampoco hay detalles sobre innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto a partir de entradas que combinan imagen y texto (pipeline image-text-to-text).
- El modelo base es de tipo instruct, por lo que cabe esperar capacidades de seguimiento de instrucciones, aunque no se documentan explicitamente.
- El tag "abliterated"/"uncensored" indica que el comportamiento de rechazo ha sido atenuado o eliminado.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matematicas, codigo o audio.
- Capacidades multilingues no disponibles en la informacion.

## Casos de uso

- Descripcion y anotacion de imagenes en lote: el modelo puede procesar pares imagen-texto y generar descripciones o etiquetas, aprovechando el codificador visual mantenido en bf16 para preservar calidad.
- Prototipado de asistentes visuales en entornos con VRAM limitada: la cuantizacion NF4 permite cargar un modelo de 32B nominales en GPUs donde el checkpoint en bf16 no cabria.
- Investigacion sobre comportamiento de modelos sin censura: util para estudiar como la cuantizacion afecta a las tasas de rechazo en un modelo "abliterated".
- Evaluacion de pipelines de cuantizacion: los embedding, norm y lm_head en bf16 junto con el modulo visual son un caso practico para medir degradacion frente al modelo de referencia.
- Generacion de texto multimodal en notebooks y entornos de investigacion con `transformers>=4.57`, `bitsandbytes` y `accelerate`.
- Aplicaciones de conversacion multimodal en las que se prioriza el ahorro de memoria sobre el maximo rendimiento.

No se documentan casos de uso especificos por parte del autor; las limitaciones de licencia y calidad hacen que estos escenarios deban validarse antes de cualquier uso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma precisa, ya que el recuento de parametros no esta verificado. El modelo se denomina "32B" y usa cuantizacion 4-bit, pero el repositorio ocupa 76,8 GB, por lo que el espacio en disco no debe tomarse como indicador de la VRAM de inferencia.
- GPU recomendadas: no especificadas por el autor. Por el formato de cuantizacion (bitsandbytes NF4 con computo en bf16), se requiere una GPU NVIDIA compatible con bitsandbytes y bfloat16.
- Uso en GPU consumer: no se puede confirmar sin el dato de parametros; con 32B en 4 bits la carga de pesos rondaria los 16 GB teoricos, pero no es un dato verificado.
- Opciones de despliegue: `transformers` con `Qwen3VLForConditionalGeneration` y `device_map="auto"`, junto con `bitsandbytes`, `accelerate` y `transformers>=4.57`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ibyteohdear/qwen3_vl_32b_bnb_nf4_v3 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| mbhdev/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Modelos Qwen3-VL oficiales | no disponible en esta busqueda | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos para comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion 4-bit NF4 puede degradar la calidad frente al modelo base en bf16, aunque el autor no publica mediciones.
- El modelo base es "uncensored"/"abliterated": puede generar contenido que otros modelos rechazarian, lo que implica riesgo legal y de seguridad en produccion.
- Riesgo de alucinacion no evaluado.
- Licencia no disponible, por lo que no se puede confirmar el uso comercial.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible.
- El tag "heretic" y el ajuste del comportamiento de rechazo pueden invalidar evaluaciones de seguridad estandar.
- El tamano del repositorio (76,8 GB) no coincide con el de un checkpoint puramente 4-bit, lo que debe tenerse en cuenta al planificar el almacenamiento.
- No se documentan resultados de benchmarks ni comparativas con el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4_v3
- Modelo base: https://huggingface.co/mbhdev/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic
