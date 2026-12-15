# alphaedge-ai/gemma-3-1b-it-ido-16384

## Resumen

`alphaedge-ai/gemma-3-1b-it-ido-16384` es una version recortada (trimmed) de `google/gemma-3-1b-it` optimizada para el idioma ido mediante reduccion del vocabulario. El modelo conserva la arquitectura y los pesos del Gemma 3 de 1.000 millones de parametros, pero elimina los tokens poco frecuentes en ido, pasando de un vocabulario de 262.144 tokens a 16.384. El resultado es un modelo un 28,31 % mas pequeno (716.770.432 parametros frente a 999.885.952) con una huella de memoria notablemente inferior.

La reduccion se realizo con el metodo de trimming documentado por Hugging Face, usando 62.111 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del idioma ido. El modelo mantiene el formato conversacional (it) del modelo base y se distribuye en safetensors para la libreria transformers.

Su relevancia radica en que permite desplegar un modelo conversacional en ido con menos memoria y menor coste de inferencia, a cambio de perder cobertura en otros idiomas. Es un caso de estudio de compresion de vocabulario aplicada a un modelo pequeno de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma3_text), derivada de google/gemma-3-1b-it |
| Parametros totales | 716.770.432 (frente a 999.885.952 del original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | ido (ido) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Tamano del vocabulario | 16.384 tokens (reduccion del 93,75 % respecto a 262.144) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-1b-it`, un transformer denso de la familia Gemma 3 (informe tecnico arXiv:2503.19786). No se ha reentrenado desde cero: el proceso de trimming reduce el vocabulario del tokenizador y recorta las matrices de embedding y de proyeccion de salida asociadas a los tokens eliminados, conservando el resto de los pesos del modelo base. Por eso la reduccion de parametros (28,31 %) es menor que la reduccion de vocabulario (93,75 %), ya que solo afecta a las capas ligadas al vocabulario.

La seleccion de tokens se hizo a partir de 62.111 textos en ido del dataset `lbourdois/fineweb-2-trimming`. No se proporcionan datos sobre tokens de entrenamiento adicionales, ajuste fino posterior, RLHF o DPO. La innovacion tecnica destacable es precisamente el metodo de trimming: reduce el tamano del modelo y la memoria necesaria sin cambiar la arquitectura ni el comportamiento general del modelo base, a costa de degradar el rendimiento en idiomas distintos del ido.

## Capacidades

- Generacion de texto conversacional en ido, con plantilla de chat (it) heredada del modelo base.
- Razonamiento y generacion de codigo y matematicas en la medida en que el modelo base los soporta, aunque el recorte de vocabulario puede afectar a tokens tecnicos poco frecuentes en ido.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: limitadas al ido; el autor advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no frecuentes en el idioma seleccionado.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada; el modelo es de texto (`gemma3_text`).

## Casos de uso

- Generacion de texto en ido: el modelo puede producir respuestas conversacionales en ido con una huella de memoria reducida, adecuado para aplicaciones donde el idioma objetivo es exclusivamente ido.
- Despliegue en entornos con memoria limitada: al tener 716,7 millones de parametros y un vocabulario de 16.384 tokens, ocupa menos memoria que el modelo base y es viable en GPUs de consumo.
- Prototipado de asistentes conversacionales en ido: la plantilla de chat permite integrar el modelo en pipelines de transformers con `apply_chat_template` para pruebas rapidas.
- Investigacion sobre compresion de vocabulario: sirve como referencia para estudiar el impacto del trimming en modelos pequenos y en idiomas de bajos recursos.
- Fine-tuning especifico en ido: el menor tamano del vocabulario reduce el coste de ajuste fino para tareas concretas en ese idioma.
- Evaluacion comparativa de modelos trimmed: util para medir la perdida de rendimiento frente al modelo base en tareas de generacion de texto en ido.
- Inferencia local con transformers: el ejemplo de uso de la model card permite ejecutar el modelo con `torch_dtype="auto"` y `device_map="auto"` en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 716,7 millones de parametros en safetensors (repo de 1,4 GB), la inferencia en fp16 requiere aproximadamente 1,5-2 GB de VRAM, y menos con cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en consumer GPU: si, por el tamano reducido del modelo (716,7 millones de parametros).
- Opciones de despliegue: transformers (ejemplo oficial de la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`); no se mencionan llama.cpp, Ollama ni vLLM en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-it-ido-16384 | 716.770.432 | 16.384 | no disponible | gemma | Hugging Face |
| google/gemma-3-1b-it | 999.885.952 | 262.144 | no disponible | gemma | Hugging Face |
| Otros modelos trimmed de la familia (no disponibles en la informacion) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al modelo base: el trimmed reduce parametros un 28,31 % y vocabulario un 93,75 %, a cambio de perder cobertura multilingue. No se dispone de datos de rendimiento comparativo en benchmarks.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del ido puede degradarse porque se eliminaron tokens no frecuentes en el idioma seleccionado.
- Riesgo de alucinacion: no disponible de forma especifica en la informacion proporcionada; es inherente a los modelos de generacion de texto.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto o idioma: el modelo esta orientado exclusivamente al ido; el contexto maximo no se especifica en la informacion disponible.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- Caveat para produccion: al ser un modelo trimmed, conviene validar el rendimiento en las tareas concretas antes de desplegarlo, ya que la reduccion de vocabulario puede afectar a tokens tecnicos o poco frecuentes.
- El modelo tiene 63 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-ido-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
