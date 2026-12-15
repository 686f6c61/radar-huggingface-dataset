# alphaedge-ai/gemma-3-270m-it-khm-32768

## Resumen

`alphaedge-ai/gemma-3-270m-it-khm-32768` es una version recortada (trimmed) del modelo `google/gemma-3-270m-it` de Google, optimizada especificamente para el idioma jemer (khm, Khmer). El autor, alphaedge-ai, aplica la tecnica de trimming de vocabulario para reducir el tamano del vocabulario original de 262.144 tokens a 32.768 tokens, lo que se traduce en una reduccion del 87,50% en el vocabulario y del 54,76% en el numero total de parametros, pasando de 268.098.176 a 121.297.536 parametros.

El modelo conserva la arquitectura Gemma 3 de texto (`gemma3_text`) y el ajuste instructivo del modelo base, pero elimina los tokens poco frecuentes en jemer, lo que reduce drasticamente la huella de memoria (el repositorio ocupa 0,2 GB). Es relevante para despliegues en entornos con recursos muy limitados que necesiten generacion de texto conversacional en jemer, aunque el recorte de vocabulario degrada el rendimiento en otros idiomas.

La seleccion de tokens se realizo mediante mineria sobre 200.000 textos del conjunto de datos `lbourdois/fineweb-2-trimming`. El modelo se distribuye bajo los terminos de uso de Gemma y esta pensado para inferencia ligera con la libreria `transformers` y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`gemma3_text`, derivado de Gemma 3) |
| Parametros totales | 121.297.536 (frente a 268.098.176 del original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el modelo base aparece como `base_model:quantized`, sin detalle de esquemas) |
| Idiomas soportados | jemer (km) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` del modelo base `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3. No se ha realizado un reentrenamiento completo: la modificacion consiste en el recorte del vocabulario (trimming), reduciendo la matriz de embeddings y la cabeza de salida de 262.144 a 32.768 tokens. Esto elimina los tokens no utilizados en jemer y reduce el numero de parametros en un 54,76%.

La seleccion de tokens se hizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El modelo conserva el ajuste instructivo (it) del original, por lo que mantiene el formato conversacional y la plantilla de chat. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico un ajuste posterior tras el recorte. La innovacion tecnica principal es precisamente el metodo de trimming descrito en el blog de Hugging Face referenciado.

## Capacidades

- Generacion de texto conversacional en jemer, con soporte de plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredadas del ajuste instructivo del modelo base.
- Generacion de codigo y matematicas: capacidad residual del modelo base, aunque degradada por el recorte de vocabulario.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al jemer; el autor advierte que el rendimiento en otros idiomas puede ser deficiente porque se eliminaron tokens no frecuentes en el idioma seleccionado.
- Capacidades especiales (modo thinking, vision, audio): no disponible; el modelo es exclusivamente de texto (`gemma3_text`).

## Casos de uso

- Generacion de texto en jemer en dispositivos con recursos limitados: el modelo ocupa 0,2 GB en el repositorio y 121 millones de parametros, lo que permite ejecutarlo en CPU o en GPU de gama baja para tareas de generacion de texto conversacional en jemer.
- Chatbots de atencion al cliente en jemer: el modelo conserva la plantilla de chat y el ajuste instructivo, por lo que puede gestionar conversaciones multi-turno en jemer con un consumo de memoria muy reducido.
- Prototipado rapido de aplicaciones NLP en jemer: al ser un modelo pequeno y compatible con `transformers` y text-generation-inference, sirve para validar pipelines de generacion antes de escalar a modelos mayores.
- Traduccion y resumen de textos en jemer: aunque no se garantiza calidad, el modelo puede utilizarse para tareas basicas de resumen o reescritura en jemer en entornos de bajo coste.
- Despliegue en entornos embebidos o edge: la reduccion del 54,76% en parametros y del 87,50% en vocabulario facilita la integracion en dispositivos con memoria restringida para generacion de texto en jemer.
- Filtrado y clasificacion de contenido en jemer: el modelo puede usarse para generar etiquetas o respuestas cortas en jemer en pipelines de moderacion o clasificacion, siempre que se valide su calidad.
- Investigacion sobre tecnicas de trimming: el modelo sirve como caso de estudio para evaluar el impacto del recorte de vocabulario en el rendimiento de modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 121 millones de parametros, el modelo es muy ligero; en precision completa (fp32) ocuparia aproximadamente 0,5 GB, y en fp16/bf16 alrededor de 0,25 GB, pero estos calculos no aparecen en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano, el modelo cabe en practicamente cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y previsiblemente en CPU, aunque no se confirma en la informacion proporcionada.
- Si cabe en consumer GPU: previsiblemente si, dado el tamano de 0,2 GB del repositorio, pero no se especifica en la informacion proporcionada.
- Opciones de despliegue: `transformers` (confirmado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y previsiblemente llama.cpp/Ollama si se generan pesos GGUF, aunque no se confirma.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-khm-32768 | 121.297.536 | no disponible | jemer (km) | Gemma Terms of Use | Hugging Face |
| google/gemma-3-270m-it | 268.098.176 | no disponible | multilingue (segun modelo base) | Gemma Terms of Use | Hugging Face |
| Otros modelos trimmed de Gemma 3 (no especificados) | no disponible | no disponible | no disponible | Gemma Terms of Use | no disponible |

La comparativa principal es con el modelo base `google/gemma-3-270m-it`: el trimmed reduce parametros en un 54,76% y vocabulario en un 87,50%, a cambio de perder cobertura en idiomas distintos del jemer. No se dispone de datos de rendimiento comparativo en benchmarks.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en jemer, por lo que el rendimiento en otros idiomas puede degradarse significativamente, segun advierte el autor.
- Riesgo de alucinacion: no se dispone de evaluaciones especificas; al ser un modelo de 121 millones de parametros, la fiabilidad factica es limitada.
- Sesgos conocidos: no disponible en la informacion proporcionada; hereda los posibles sesgos del modelo base Gemma 3.
- Restricciones de licencia: el uso esta sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- Limitacion de contexto: la longitud de contexto no se especifica en la informacion proporcionada.
- Caveat para produccion: el modelo tiene solo 38 descargas y 0 likes en el Hub, lo que sugiere poca validacion comunitaria; conviene evaluar su calidad antes de usarlo en produccion.
- El modelo es exclusivamente de texto; no soporta vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-khm-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
