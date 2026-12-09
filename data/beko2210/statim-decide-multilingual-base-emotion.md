# Beko2210/statim-decide-multilingual-base-emotion

## Resumen

Statim Decide Multilingual Base: Emotion es un adaptador LoRA de 3,38 millones de parametros que se aplica sobre el modelo base Beko2210/statim-decide-multilingual-base 0.7.0, desarrollado por el autor independiente Beko2210. Su proposito es especializar al modelo base en la tarea de clasificacion de emociones (zero-shot classification con criterios como anger, disgust, fear, joy, sadness o surprise) en ocho idiomas: aleman, ingles, espanol, frances, hindi, portugues, ruso y chino.

El modelo no es un LLM generativo al uso, sino un adaptador que modifica las decisiones de un modelo de clasificacion ya entrenado. Se distribuye en formato GGUF como LoRA de ejecucion (runtime LoRA) y como fichero f32 que se fusiona en carga, y requiere el runtime Statim 0.8.0 o superior. La relevancia actual es limitada pero concreta: ofrece una mejora medible en una tarea acotada sobre un modelo base pequeno, con un protocolo de evaluacion estadistica explicito.

La licencia es un punto critico: desde el 3 de octubre de 2026, tanto el modelo base como este adaptador se distribuyen solo bajo PolyForm Noncommercial 1.0.0, porque el modelo base se entreno parcialmente con datos no comerciales, ShareAlike o de licencia desconocida. El autor anuncia una version de reemplazo entrenada solo con datos limpios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base transformer (statim-decide-multilingual-base 0.7.0) |
| Parametros totales | 3.379.200 (adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f32 (fusionado en carga) y q8_0 (LoRA en runtime) |
| Idiomas soportados | de, en, es, fr, hi, pt, ru, zh |
| Licencia | statim-weights (PolyForm Noncommercial 1.0.0 desde 2026-10-03) |
| Formato de pesos | GGUF (safetensors y GGUF en el repo) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de 3,38 millones de parametros que se aplica sobre el modelo base statim-decide-multilingual-base 0.7.0. El modelo base no es un generador de texto libre, sino un modelo de decision que responde a preguntas estructuradas con criterios y opciones (tipo choice). El adaptador especializa esa capacidad de decision para la categoria "emotion", de modo que el modelo elige entre un conjunto de emociones dado en las instrucciones.

El entrenamiento del adaptador se realizo sobre la propia categoria de emociones, segun indica el autor, mientras que la comparacion con Qwen3-8B se hizo en regimen zero-shot. La evaluacion se diseno con 150 items por idioma (semilla 20260927) y un criterio de promocion estadistico: se promueve la categoria cuando la familia de resultados gana mas de 2 errores estandar agrupados, sin regresiones, con correccion Holm-Bonferroni para comparaciones multiples por idioma. El cambio agrupado fue de +4,75 puntos con 2 SE de 3,88 puntos, lo que el autor clasifica como ganancia. No se detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados.

## Capacidades

- Clasificacion de emociones zero-shot con criterios definidos por el usuario (por ejemplo, anger, disgust, fear, joy, sadness, surprise).
- Decision estructurada mediante preguntas con tipo choice e instrucciones en lenguaje natural.
- Soporte multilingue en ocho idiomas: aleman, ingles, espanol, frances, hindi, portugues, ruso y chino.
- Integracion con el runtime Statim mediante API HTTP (`/v1/systemone`) y SDK de Python (version 0.8.3 o superior).
- Carga como LoRA en runtime (fichero q8_0) o fusionado en carga (fichero f32).
- No dispone de generacion de texto libre, tool calling, razonamiento multi-paso ni capacidades de vision o audio, segun la informacion disponible.

## Casos de uso

- Analisis de sentimiento y emocion en resenas de producto: el adaptador permite clasificar resenas en categorias emocionales concretas definidas por el equipo, con un modelo pequeno que se ejecuta en local y sin dependencia de APIs externas.
- Triaje de tickets de soporte: se puede etiquetar automaticamente la emocion predominante de un mensaje de cliente (frustracion, enfado, sorpresa) para priorizar la atencion, usando la API HTTP de Statim con el adaptador "emotion".
- Moderacion de comunidades multilingues: clasificacion de mensajes en foros o chats en los ocho idiomas soportados para detectar tono hostil o emocionalmente cargado antes de la revision humana.
- Investigacion en psicologia computacional: uso del adaptador como linea base reproducible en estudios de emociones en texto, con el protocolo estadistico documentado y semillas fijas.
- Enrutamiento de conversaciones en centros de contacto: deteccion de la emocion del usuario para derivar la llamada a un agente especializado o a un flujo automatizado distinto.
- Analisis de encuestas abiertas: clasificacion de respuestas de texto libre en categorias emocionales para agregar resultados por idioma, aprovechando el soporte de aleman, espanol, frances, portugues, ruso, hindi, ingles y chino.
- Prototipado de pipelines de NLP en local: al ser un adaptador pequeno en GGUF, permite experimentar con clasificacion emocional sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor (accuracy, 150 items por idioma, semilla 20260927, no verificados):

| Idioma | Base | Adaptador | Cambio (puntos) | Veredicto | Qwen3-8B zero-shot |
|---|---:|---:|---:|---|---:|
| de | 0,4533 | 0,4600 | +0,67 | dentro del ruido | 0,587 |
| en | 0,5733 | 0,6200 | +4,67 | dentro del ruido | 0,693 |
| es | 0,5733 | 0,5800 | +0,67 | dentro del ruido | 0,740 |
| fr | 0,6600 | 0,7867 | +12,67 | ganancia (2 SE) | 0,800 |
| hi | 0,7133 | 0,8267 | +11,34 | ganancia (2 SE) | 0,880 |
| pt | 0,5067 | 0,5400 | +3,33 | dentro del ruido | 0,587 |
| ru | 0,6933 | 0,7200 | +2,67 | dentro del ruido | 0,887 |
| zh | 0,5400 | 0,5600 | +2,00 | dentro del ruido | 0,653 |
| Media | 0,5892 | 0,6367 | +4,75 | ganancia agrupada | 0,728 |

El cambio agrupado de la familia es de +4,75 puntos con 2 SE de 3,88 puntos, clasificado como ganancia. Solo las celdas de frances e hindi superan por si solas 2 errores estandar; la decision se toma sobre la familia agrupada. Qwen3-8B supera al adaptador en todos los idiomas en regimen zero-shot, salvo en la comparacion con el modelo base, que no se ofrece en la tabla.

## Requisitos de hardware

- VRAM estimada: el adaptador tiene 3,38 millones de parametros; en f32 ocupa aproximadamente 13,5 MB y en q8_0 alrededor de 3,4 MB. La VRAM total depende del modelo base, no del adaptador.
- GPU recomendadas: no disponible en la informacion proporcionada; al ser un modelo de clasificacion pequeno, es probable que quepa en GPU consumer, pero no hay datos oficiales.
- Opciones de despliegue: runtime Statim 0.8.0 o superior (servidor HTTP y SDK de Python). No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy media (emocion) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| statim-decide-multilingual-base-emotion | 3,38 M (adaptador) | no disponible | 0,6367 | PolyForm Noncommercial 1.0.0 | Hugging Face, runtime Statim |
| Qwen3-8B (zero-shot) | 8 000 M | no disponible | 0,728 | no disponible en la informacion | Hugging Face |
| statim-decide-multilingual-base (sin adaptador) | no disponible | no disponible | 0,5892 | PolyForm Noncommercial 1.0.0 | Hugging Face |

No se dispone de datos de otros adaptadores de emociones comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: desde el 3 de octubre de 2026, el modelo base y este adaptador solo se ofrecen bajo PolyForm Noncommercial 1.0.0; las licencias Small Business, Free Trial y comercial no aplican. No es apto para uso comercial sin autorizacion.
- El modelo base se entreno parcialmente con datos no comerciales, ShareAlike o de licencia desconocida, lo que motivo el cambio de licencia.
- Solo dos idiomas (frances e hindi) muestran una mejora estadisticamente significativa por celda; el resto de mejoras quedan dentro del ruido.
- Qwen3-8B en zero-shot supera al adaptador en todos los idiomas evaluados, con una media de 0,728 frente a 0,6367.
- Los resultados no estan verificados (verified: false en el model-index) y se basan en 150 items por idioma, una muestra pequena.
- El modelo no es generativo: no sirve para generar texto, razonar en varios pasos ni usar herramientas.
- Requiere el runtime Statim 0.8.0 o superior; no se documenta compatibilidad con otros motores de inferencia.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser un clasificador, el riesgo se manifiesta como asignaciones erroneas de emocion.
- No hay datos sobre sesgos por idioma o dominio, ni sobre el rendimiento en textos fuera de los conjuntos de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beko2210/statim-decide-multilingual-base-emotion
- Modelo base: https://huggingface.co/Beko2210/statim-decide-multilingual-base
- Licencia del modelo: https://huggingface.co/Beko2210/statim-decide-multilingual-base-emotion/blob/main/LICENSE-MODEL.md
- Documentacion de licencias de datos: https://github.com/BEKO2210/statim/blob/main/DATA_LICENSES.md#licence-findings-2026-10-03
- Documentacion de lineas base: https://github.com/BEKO2210/statim/blob/main/docs/BASELINES.md
- Repositorio del proyecto: https://github.com/BEKO2210/statim
