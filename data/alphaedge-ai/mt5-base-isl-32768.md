# alphaedge-ai/mt5-base-isl-32768

## Resumen

`mt5-base-isl-32768` es una version reducida de `google/mt5-base` optimizada para islandes mediante la tecnica de trimming de vocabulario. El modelo conserva la arquitectura encoder-decoder original de mT5, pero recorta el vocabulario de 250.112 a 32.768 tokens, lo que reduce el numero de parametros de 582.401.280 a 248.560.896 (un 57,32% menos). Lo publica el usuario `alphaedge-ai` y se distribuye con licencia Apache 2.0.

La motivacion principal es reducir la huella de memoria y el coste de despliegue para un unico idioma, manteniendo un comportamiento cercano al modelo original en islandes. Al eliminar los tokens poco frecuentes en ese idioma, el modelo pierde cobertura multilingue y queda orientado casi exclusivamente al islandes. Es relevante para quienes necesitan un modelo de generacion texto-a-texto o fill-mask en islandes con menos requisitos de VRAM que el mT5-base completo.

El recorte se realizo con 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El modelo conserva los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | islandes (`is`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/mt5-base`, un transformer encoder-decoder preentrenado de forma masiva y multilingue (paper arXiv:2010.11934). La modificacion aplicada es exclusivamente de vocabulario: se recorta el tokenizador y la matriz de embeddings para quedarse con 32.768 tokens considerados relevantes para el islandes. El resto de la arquitectura y de los pesos se mantiene respecto al modelo base.

El proceso de trimming utiliza 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens del vocabulario original son frecuentes en islandes. Se preservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`, necesarios para tareas de denoising y para la codificacion de caracteres fuera del vocabulario. No se indica en la informacion disponible si hubo un reentrenamiento adicional tras el recorte, ni datos sobre RLHF, DPO o ajuste fino.

## Capacidades

- Generacion de texto texto-a-texto (pipeline `text2text-generation`).
- Relleno de mascaras (pipeline `fill-mask`).
- Tareas de denoising y reconstruccion de texto gracias a los tokens centinela `<extra_id_N>`.
- Procesamiento de islandes como idioma principal.
- Codificacion de caracteres no presentes en el vocabulario mediante byte fallback.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas, ya que el vocabulario se recorto para islandes.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Relleno de texto en islandes: el modelo puede usarse con el pipeline `fill-mask` para completar frases o detectar tokens enmascarados en contenidos islandeses, aprovechando que el vocabulario esta adaptado a ese idioma.
- Generacion de texto en islandes: mediante `text2text-generation` se pueden construir tareas de resumen, parafraseo o reescritura sobre textos en islandes con un modelo mas ligero que el mT5-base completo.
- Denoising y correccion de texto: los tokens centinela `<extra_id_N>` permiten entrenar o aplicar tareas de reconstruccion de fragmentos corruptos, util en pipelines de limpieza de corpus islandeses.
- Fine-tuning para tareas especificas en islandes: al tener un 57,32% menos de parametros, el ajuste fino en tareas como clasificacion o generacion controlada requiere menos memoria que el modelo original.
- Despliegue en entornos con VRAM limitada: el menor tamano permite servir el modelo en GPUs de gama media o incluso en CPU para cargas ligeras, algo inviable con el mT5-base completo en muchos casos.
- Investigacion sobre trimming de vocabulario: sirve como referencia reproducible para estudiar el impacto del recorte de vocabulario en el rendimiento por idioma, dado que el proceso y el dataset estan documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de tamano (vocabulario y parametros) y afirma que el modelo "deberia comportarse de forma similar al original" en islandes, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 248.560.896 parametros, en precision completa (fp32) rondaria 1 GB de pesos, y en fp16/bf16 aproximadamente 0,5 GB, mas el overhead de activaciones y tokenizador.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, el modelo es apto para GPUs consumer de gama media.
- Cabe en GPU consumer: si, por el numero de parametros (248,5 M) es compatible con GPUs consumer habituales, aunque no se detallan modelos concretos.
- Opciones de despliegue: libreria `transformers` (se muestra ejemplo con `AutoModel` y `AutoTokenizer`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/mt5-base-isl-32768` | 248.560.896 | no disponible | islandes | Apache 2.0 | Hugging Face |
| `google/mt5-base` | 582.401.280 | no disponible | multilingue | Apache 2.0 | Hugging Face |
| Otros modelos trimmed de mT5 | no disponible | no disponible | segun recorte | Apache 2.0 | no disponible |

La comparativa principal es frente a `google/mt5-base`: este modelo reduce parametros un 57,32% y vocabulario un 86,90%, a cambio de perder cobertura multilingue. No se dispone de datos de rendimiento comparado ni de otros modelos trimmed concretos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de mT5-base hereda los sesgos del preentrenamiento original, pero no se documentan.
- Riesgo de alucinacion: no evaluado en la model card; como modelo generativo texto-a-texto puede producir contenido incorrecto, pero no hay datos especificos.
- Limitaciones de contexto o idioma: el recorte de vocabulario elimina tokens poco frecuentes en islandes, por lo que el rendimiento en otros idiomas puede degradarse notablemente, segun advierte la propia model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con las obligaciones habituales de atribucion y aviso de licencia.
- Caveat para produccion: el modelo tiene muy pocas descargas (9) y 0 likes en el momento de la consulta, lo que indica poca validacion comunitaria; no hay benchmarks publicados que respalden el rendimiento declarado.
- El pipeline declarado es `fill-mask`, aunque los tags incluyen `text2text-generation`; conviene verificar la configuracion de tarea al integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-isl-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
