# CobuildX-AI/cbx-indim-sentiment-classifier-32M

## Resumen

cbx-indim-sentiment-classifier-32M es un clasificador de sentimiento de tres clases (positivo, negativo, neutro) desarrollado por CobuildX-AI para 12 lenguas indias y el ingles, incluyendo texto en escritura nativa, romanizado y code-mixed. Se construye sobre InDIM-small, un encoder de 32 millones de parametros, mediante un ajuste fino supervisado especifico para la tarea de analisis de sentimiento. El modelo resuelve un problema practico del procesamiento de lenguaje natural multilingue: la mayoria de clasificadores de sentimiento estan dominados por el ingles y por lenguas de altos recursos, dejando sin cubrir a cientos de millones de hablantes de hindi, bengali, tamil, telugu y otras lenguas del subcontinente.

La propuesta diferencial es el equilibrio entre tamano y cobertura: con solo 31,5 millones de parametros, el modelo procesa una frase de 15 tokens en 5,7 ms en CPU y una entrada larga de unas 200 palabras en 22,8 ms, lo que lo hace viable en entornos sin GPU. A pesar de su tamano reducido, segun la model card iguala a mmBERT-small (140M) en el conjunto IndicSentiment y lo supera en telugu, aunque queda por debajo de IndicBERT v2 (278M) en la tarea principal.

El modelo se distribuye con licencia Apache 2.0, en formatos safetensors y ONNX (fp32), e incluye un modulo Python de conveniencia (`cbx_sentiment`) para cargar y ejecutar el clasificador. Es relevante ahora porque cubre un nicho poco atendido (sentimiento en lenguas indias con soporte de texto romanizado y code-mixed) con un coste computacional minimo y una licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivada de InDIM-small, familia ModernBERT segun tags) |
| Parametros totales | 31.492.611 (32M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (texto mas largo se trunca) |
| Tipos de cuantizacion | fp32 (principal), fp16 (misma decision que fp32), int8 dinamico PyTorch (95-97% de etiquetas conservadas), ONNX fp32 (unico archivo ONNX publicado) |
| Idiomas soportados | hi, bn, mr, ta, te, kn, ml, gu, pa, or, as, ur, en (12 lenguas indias + ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32), modulo Python `cbx_sentiment.py` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 32M de parametros derivado de InDIM-small, ajustado fino para clasificacion de sentimiento en tres clases. La model card no detalla la composicion exacta del dataset de preentrenamiento de InDIM-small ni el numero de tokens utilizados; lo que si se especifica es el procedimiento de ajuste fino: fine-tuning plano con tasa de aprendizaje seleccionada sobre validacion, y los resultados reportados corresponden a la media de 3 ejecuciones de entrenamiento con desviacion estandar, salvo donde se indica una sola ejecucion.

Un aspecto tecnico relevante es el origen de las etiquetas: la model card indica explicitamente que las etiquetas de entrenamiento provienen de LLMs siguiendo una guia escrita, no de anotadores humanos. Esto condiciona el comportamiento del modelo en dominios donde las reglas de etiquetado difieren (por ejemplo, noticias que reportan un crimen se etiquetan como neutras, no como negativas). El repositorio contiene la ejecucion con mejor puntuacion de validacion (IndicSentiment 0,811; source-labelled 0,518). No se menciona uso de RLHF ni DPO; es un ajuste supervisado clasico. La innovacion destacable no es arquitectonica sino de eficiencia: el modelo mantiene decisiones identicas en fp16 respecto a fp32 y conserva el 95-97% de etiquetas con cuantizacion int8 dinamica, lo que facilita el despliegue en CPU.

## Capacidades

- Clasificacion de sentimiento en tres clases (positive, negative, neutral) sobre comentarios, resenas, publicaciones y frases sueltas.
- Soporte de 12 lenguas indias (hindi, bengali, marathi, tamil, telugu, kannada, malayalam, gujarati, punjabi, odia, assames, urdu) y ingles.
- Procesamiento de texto en escritura nativa, romanizado (por ejemplo, hindi en caracteres latinos) y code-mixed (mezcla de lenguas y escrituras en un mismo texto).
- Distincion entre sentimiento del autor y sentimiento del evento: noticias que reportan hechos se clasifican como neutras.
- Manejo de sarcasmo con su significado intencionado, y resolucion de textos con ambas polaridades segun la que domine o la conclusion del autor.
- Capacidad de truncado controlado: el campo `truncated` indica si la entrada supero los 256 tokens.
- Inferencia en CPU en milisegundos, sin necesidad de GPU.
- Ejecucion via PyTorch y via ONNX Runtime con decisiones equivalentes (1.000 de 1.000 textos en el test del autor).
- No soporta tool calling, function calling, agentes ni generacion de texto: es un clasificador, no un modelo generativo.
- No soporta vision ni audio.

## Casos de uso

- Moderacion de comentarios en plataformas indias: clasificar en tiempo real comentarios en hindi, tamil o bengali (nativos o romanizados) para detectar negatividad y priorizar revision humana, aprovechando la latencia de 5,7 ms por frase en CPU.
- Analisis de resenas de productos en comercio electronico: procesar resenas multilingues de compradores indios y agregar la polaridad por producto o vendedor, con la precaucion de comparar solo las puntuaciones positive y negative cuando todas las resenas llevan opinion.
- Monitorizacion de redes sociales y reputacion de marca: ingerir publicaciones y comentarios en varias lenguas indias y detectar picos de sentimiento negativo, gracias al soporte de texto code-mixed y romanizado tipico de Twitter y YouTube.
- Analisis de encuestas abiertas y feedback de clientes: clasificar respuestas de texto libre en encuestas NPS o CSAT recogidas en varias lenguas, sin necesidad de traducir previamente al ingles.
- Filtrado de resenas para equipos de soporte: enrutar automaticamente las resenas negativas a agentes humanos y las neutras a un buzon informativo, reduciendo el volumen de triaje manual.
- Procesamiento por lotes en entornos sin GPU: desplegar el modelo en un servidor modesto o en el borde para clasificar grandes volumenes de texto en CPU, usando ONNX Runtime fp32 o PyTorch int8 con la perdida de precision asumida (3-5% de etiquetas cambiadas).
- Enriquecimiento de datasets para investigacion: etiquetar corpus de lenguas indias con polaridad como paso previo a estudios de opinion publica o como señal auxiliar en pipelines de NLP.

## Benchmarks y rendimiento

Resultados reportados en la model card. Dos conjuntos de test etiquetados por personas y no usados en entrenamiento. Media de 3 ejecuciones ± desviacion estandar, salvo donde se indica una sola ejecucion.

| Modelo | Parametros | IndicSentiment accuracy | Source-labelled macro F1 | English tweets | Romanized Hindi | Telugu |
|---|---|---|---|---|---|---|
| InDIM-small (base de este modelo) | 32M | 0,822 ± 0,016 | 0,512 ± 0,005 | 0,640 | 0,560 | 0,443 |
| mmBERT-small | 140M | 0,839 ± 0,004 | 0,508 ± 0,015 | 0,706 | 0,565 | 0,415 |
| mmBERT-base (1 ejecucion) | 307M | 0,901 | 0,524 | 0,716 | 0,601 | 0,421 |
| IndicBERT v2 | 278M | 0,944 ± 0,003 | 0,547 ± 0,002 | 0,713 | 0,577 | 0,475 |

El repositorio contiene la ejecucion con mejor validacion: IndicSentiment 0,811 y source-labelled 0,518. En IndicSentiment el modelo queda a la par de mmBERT-small con un cuarto de sus parametros y lo supera en telugu; los modelos mayores, especialmente IndicBERT v2, son claramente mejores en la tarea principal. Las lenguas mas debiles del modelo en IndicSentiment son ingles, hindi y urdu.

Latencia en CPU (Intel i7-10700, 8 hilos, un texto a la vez, PyTorch fp32): 5,7 ms para una frase de 15 tokens y 22,8 ms para una entrada larga de unas 200 palabras.

Precision: fp16 produce las mismas etiquetas que fp32 en ambos conjuntos de test. int8 dinamico de PyTorch (per-channel) conserva el 95-97% de etiquetas; ONNX int8 cambio el 4% de decisiones, por lo que solo se publica el archivo ONNX fp32.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (32M de parametros), practicamente despreciable; cabe en cualquier GPU consumer e incluso en entornos integrados.
- GPU recomendadas: no requiere GPU; funciona en CPU. En caso de usar GPU, cualquier RTX 3060 o superior es mas que suficiente.
- Cabe en GPU consumer: si, en cualquier modelo, incluida una GTX 1650 o una GPU integrada.
- Opciones de despliegue: PyTorch (transformers), ONNX Runtime, modulo `cbx_sentiment`, y compatible con text-embeddings-inference y endpoints segun los tags del repositorio.
- Latencia y throughput: 5,7 ms por frase corta y 22,8 ms por entrada larga en CPU (i7-10700, 8 hilos, PyTorch fp32). El throughput por lotes no se reporta en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IndicSentiment accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-indim-sentiment-classifier-32M | 32M | 256 tokens | 0,822 ± 0,016 | Apache 2.0 | Hugging Face |
| mmBERT-small | 140M | no disponible | 0,839 ± 0,004 | no disponible | Hugging Face |
| mmBERT-base | 307M | no disponible | 0,901 (1 ejecucion) | no disponible | Hugging Face |
| IndicBERT v2 | 278M | no disponible | 0,944 ± 0,003 | no disponible | Hugging Face |

El modelo ofrece el mejor equilibrio tamano-rendimiento de la comparativa: iguala a mmBERT-small con un cuarto de parametros y supera a todos en telugu dentro del conjunto source-labelled (0,443 frente a 0,415 de mmBERT-small). IndicBERT v2 es claramente superior en IndicSentiment y en macro F1, pero con casi nueve veces mas parametros. La licencia Apache 2.0 es una ventaja frente a alternativas cuya licencia no se detalla en la informacion disponible.

## Limitaciones y advertencias

- Exceso de etiquetas neutras: en conjuntos donde todos los textos llevan opinion (como IndicSentiment), la decision de tres clases tiende a marcar neutro; se recomienda comparar solo las puntuaciones positive y negative en esos casos.
- Etiquetas de entrenamiento generadas por LLMs: no provienen de anotadores humanos, por lo que datos etiquetados bajo reglas distintas (por ejemplo, noticias reportadas como negativas) obtendran puntuaciones mas bajas.
- Contexto limitado: sarcasmo, ironia, citas y respuestas a contenido que el modelo no ve se malinterpretan con frecuencia.
- Sesgo por lengua: los errores no se distribuyen de forma uniforme entre lenguas y escrituras; ingles, hindi y urdu son las lenguas mas debiles en IndicSentiment.
- Ventana de 256 tokens: textos mas largos se truncan, lo que puede perder informacion relevante en resenas extensas.
- Sin contexto conversacional: el modelo juzga el texto de forma aislada y no ve la conversacion ni la publicacion a la que responde un comentario.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base InDIM-small si se redistribuye.
- No es un modelo generativo: no debe usarse para tareas de generacion, razonamiento multi-paso ni agentes.
- Cuantizacion int8: la version ONNX int8 no se publica por la perdida de precision observada (4% de decisiones cambiadas); usar fp32 o fp16 para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-indim-sentiment-classifier-32M
- Modelo base InDIM-small: https://huggingface.co/CobuildX-AI/InDIM-small
- Dataset IndicSentiment (AI4Bharat): https://huggingface.co/datasets/ai4bharat/IndicSentiment
