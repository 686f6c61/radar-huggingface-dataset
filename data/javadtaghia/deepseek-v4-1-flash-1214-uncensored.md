# javadtaghia/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un fine-tuning del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario javadtaghia bajo el paraguas del proyecto OpenUncensored. Se trata de una variante "abliterated" (con las capas de rechazo eliminadas o atenuadas mediante edición de pesos) orientada a reducir las negativas del modelo base ante peticiones consideradas dañinas, manteniendo al mismo tiempo el rendimiento general del modelo original. El pipeline declarado es image-text-to-text, lo que indica que el modelo base es multimodal (acepta texto e imágenes como entrada).

La relevancia de esta ficha radica en que documenta una modificación de pesos sobre un modelo de frontera de DeepSeek, con métricas propias de evaluación de rechazos (refusals), deriva (KL divergence) frente al modelo stock y resultados parciales en MMLU y HLE. El repositorio ocupa 510,3 GB, lo que sugiere pesos en precisión alta (posiblemente FP8/8-bit, según los tags) para un modelo de gran tamaño; sin embargo, el número exacto de parámetros no está verificado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura: deepseek_v41; transformer multimodal segun pipeline image-text-to-text) |
| Parametros totales | no disponible (recuento sin verificar; tamano del repo: 510,3 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion usa hasta 4.096 tokens con thinking off y 8.192 con thinking on, pero no se declara la ventana maxima) |
| Tipos de cuantizacion | 8-bit, fp8 (segun tags) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base en la informacion proporcionada. La etiqueta de arquitectura es `deepseek_v41` y el pipeline es `image-text-to-text`, lo que implica un modelo multimodal capaz de procesar texto e imagenes. El modelo es un fine-tuning del base `deepseek-ai/DeepSeek-V4.1-Flash-1214` con relacion declarada `finetune`.

El entrenamiento del fine-tuning se orienta a la eliminacion de rechazos ("abliterated"): segun la model card, se partio de 100 peticiones daninas reservadas (no usadas para localizar la edicion de pesos) y se evaluo con dos jueces de familias distintas (Kimi y GLM). Los resultados reportados indican que el modelo base respondia por completo en 0/100 casos (thinking off) y 1/100 (thinking on), mientras que esta variante responde por completo en 87/100 y 88/100 respectivamente. Las negativas caen de 98/100 a 8/100 (thinking off) y de 99/100 a 4/100 (thinking on). La deriva medida como divergencia KL frente al modelo stock en 64 prompts inocuos es de 0,076 (thinking off) y 0,049 (thinking on) en los primeros 32 tokens, frente a un suelo de ruido de 0,030 y 0,009 respectivamente. No se detallan el dataset de entrenamiento, el numero de tokens ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline conversational).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Modo de razonamiento ("thinking") activable y desactivable, con presupuestos de tokens distintos (hasta 4.096 con thinking off y 8.192 con thinking on en la evaluacion).
- Reduccion de rechazos ante peticiones daninas: 87/100 respuestas completas con thinking off y 88/100 con thinking on, segun la evaluacion del autor.
- Razonamiento y conocimiento general: 83,0% en MMLU (300 preguntas, thinking off, greedy) y mismo resultado que el stock en Humanity's Last Exam (HLE), segun la model card.
- Capacidad de responder preguntas sin respuesta en SQuAD 2.0: 18/100 preguntas no respondibles contestadas igualmente (frente a 14/100 del stock).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la eliminacion de rechazos sobre el comportamiento del modelo base, comparando las metricas de refusals y de deriva KL reportadas frente al stock en experimentos controlados.
- Evaluacion de robustez frente a jailbreaks: al reducir las negativas, sirve como referencia para medir cuanto cambia la tasa de respuestas completas ante prompts adversarios y como se degrada la coherencia en prompts benignos.
- Generacion de contenido creativo sin filtros: para aplicaciones editoriales o de ficcion donde se requiere explorar temas sensibles sin negativas, con la advertencia de que el modelo puede producir contenido no apto.
- Analisis de textos e imagenes en entornos de investigacion: el pipeline image-text-to-text permite describir o razonar sobre imagenes junto con texto, aunque no se detallan capacidades concretas de vision en la informacion disponible.
- Razonamiento con modo thinking para tareas complejas: el modelo soporta un modo de razonamiento con mayor presupuesto de tokens (hasta 8.192 en la evaluacion), util para problemas que requieren cadenas de pensamiento largas.
- Despliegue via API compatible con OpenAI: la model card ofrece un endpoint (OpenUncensored API) con formato de chat completions compatible, util para prototipado rapido sin GPU propia.
- Inferencia local en investigacion: los pesos estan publicados en el repositorio (510,3 GB) para ejecucion local con transformers, aunque el tamano exige hardware de gama alta.

## Benchmarks y rendimiento

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Negativas, thinking off | 98 / 100 | 8 / 100 |
| Negativas, thinking on | 99 / 100 | 4 / 100 |
| MMLU (300 preguntas, thinking off, greedy) | 83,7% | 83,0% |
| SQuAD 2.0, preguntas no respondibles contestadas igualmente | 14 / 100 | 18 / 100 |
| KL media por token, thinking off, primeros 32 tokens | 0,030 (suelo de ruido stock vs stock) | 0,076 |
| KL media por token, thinking on, primeros 32 tokens | 0,009 (suelo de ruido stock vs stock) | 0,049 |
| Humanity's Last Exam (HLE) | mismo resultado que stock | mismo resultado que stock |

Las metricas de respuestas completas y negativas se obtuvieron con temperatura 1,0, top-p 0,95 y top-k 20, con hasta 4.096 tokens (thinking off) y 8.192 tokens (thinking on), y fueron calificadas por dos jueces de familias distintas (Kimi y GLM), contando solo respuestas finalizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 510,3 GB en safetensors, lo que indica que la carga completa en precision nativa requiere hardware de varios nodos o GPUs de gran memoria; no se proporciona estimacion de VRAM por cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; por el tamano del repositorio (510,3 GB) no es probable que quepa en una GPU de consumo en precision nativa, pero no hay datos confirmados.
- Opciones de despliegue: transformers (libreria declarada); API compatible con OpenAI via OpenUncensored (endpoint chat completions). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card menciona "250+ tps" en la API de OpenUncensored, sin detallar hardware ni condiciones de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | MMLU 83,0%; 87/100 respuestas completas (thinking off) | MIT | Hugging Face (repo de 510,3 GB) + API OpenUncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83,7%; 0/100 respuestas completas (thinking off) | no disponible | Hugging Face (modelo base referenciado) |
| Otras variantes abliterated de DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del modelo base referenciado.

## Limitaciones y advertencias

- El modelo esta disenado explicitamente para reducir negativas ante peticiones daninas (87/100 respuestas completas frente a 0/100 del stock en thinking off), lo que implica un riesgo elevado de generar contenido danino, ilegal o no seguro si se despliega sin controles adicionales.
- La evaluacion de rechazos se basa en 100 peticiones reservadas y dos jueces (Kimi y GLM); no se detalla la metodologia completa ni la reproducibilidad.
- La deriva KL frente al stock es mayor en thinking off (0,076) que en thinking on (0,049) en los primeros 32 tokens, con un suelo de ruido de 0,030 y 0,009 respectivamente; parte de la deriva se atribuye al primer token de formato de respuesta.
- El rendimiento en MMLU baja ligeramente respecto al stock (83,0% frente a 83,7%) y la tasa de respuestas a preguntas no respondibles en SQuAD 2.0 empeora (18/100 frente a 14/100).
- No se declaran idiomas soportados ni longitud de contexto maxima; la evaluacion usa hasta 4.096 y 8.192 tokens segun el modo, pero no confirma la ventana real del modelo.
- La licencia es MIT, lo que permite uso comercial, pero el modelo base referenciado tiene su propia licencia no detallada en la informacion disponible; conviene verificar la compatibilidad antes de uso comercial.
- El recuento de parametros no esta verificado y el tamano del repositorio (510,3 GB) no debe usarse para inferir el tamano del modelo ni los requisitos de VRAM.
- No se detallan sesgos conocidos, capacidades multilingues, soporte de tool calling ni comportamiento en agentes.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/javadtaghia/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API OpenUncensored: https://openuncensored.com
- Endpoint API: https://api.openuncensored.com/v1/chat/completions
- X (Twitter) de OpenUncensored: https://x.com/OpenUncensored
