# 0xrsydn/nuansa-base

## Resumen

Nuansa Base es un clasificador de sentimiento triclase (negativo, neutro, positivo) especializado en texto informal indonesio de redes sociales y comercio electronico. Lo desarrolla el autor independiente 0xrsydn como parte de la familia Nuansa v1.1, que incluye tambien una variante de mayor capacidad denominada nuansa-large. El modelo parte del backbone indolem/indobertweet-base-uncased, un BERT base entrenado sobre tweets en indonesio, y se afina para manejar lenguaje coloquial, code-switching entre indonesio, ingles, javanes y sondanes, resenas de producto contradictorias, quejas corteses y senales emoji.

El problema que aborda es la baja robustez de los clasificadores genericos de sentimiento ante el registro informal del sudeste asiatico: abreviaturas, sarcasmo deadpan, mezcla de idiomas y comentarios de compra-venta en marketplaces. Con 110,5 millones de parametros y un peso de repositorio de 1,2 GB (incluye pesos en safetensors y ONNX), esta pensado para despliegues de baja latencia en CPU, con una tasa declarada de entre 53 y 61 comentarios por segundo en hardware local.

La relevancia actual reside en su enfoque "clean-room": el autor afirma que se entrena exclusivamente con benchmarks academicos publicos y comentarios publicos curados, sin datos de clientes ni texto social redistribuido. La licencia CC BY-SA 4.0, heredada de los datasets de origen (SmSA, NusaX-senti e IndoLEM sentiment), condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base, 12 capas), derivado de indolem/indobertweet-base-uncased |
| Parametros totales | 110.560.515 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el backbone Indobertweet es de 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | indonesio (id), javanes (jv), sondanes (su), ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder BERT base de 12 capas y 110,5 millones de parametros, inicializado desde indolem/indobertweet-base-uncased, un checkpoint preentrenado sobre tweets en indonesio. Sobre esa base se anade una cabeza de clasificacion de tres clases (negative=0, neutral=1, positive=2). El pipeline declarado es text-classification y la libreria transformers, con exportacion adicional a ONNX para inferencia optimizada.

El autor declara un entrenamiento "clean-room" a partir de datasets academicos publicos: IndoNLU (configuracion SmSA), NusaX-senti en sus variantes indonesia, javanesa y sondanesa, SEACrowd/indolem_sentiment y un corpus de sentimiento de e-commerce en bahasa indonesia (jakisjis/e-commerce-sentiment-bahasa-indonesia). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO; en un clasificador de este tipo lo habitual seria fine-tuning supervisado con posible ajuste de desbalance de clases, pero no se confirma. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal, que no aplican a un encoder de clasificacion.

## Capacidades

- Clasificacion de sentimiento en tres clases (negativo, neutro, positivo) sobre texto corto informal.
- Manejo de jerga y abreviaturas indonesias de redes sociales (TikTok, Instagram, Threads) y de comentarios de e-commerce.
- Code-switching entre indonesio, ingles, javanes y sondanes.
- Deteccion de quejas corteses, sarcasmo deadpan y resenas de producto contradictorias (por ejemplo, elogio inicial seguido de fallo).
- Interpretacion de senales emoji como indicadores de polaridad.
- Capacidad multilingue limitada a los cuatro idiomas declarados.
- No soporta tool calling ni function calling (es un clasificador, no un modelo generativo).
- No soporta razonamiento multi-paso ni modo thinking.
- No dispone de vision ni audio.

## Casos de uso

- Moderacion y triaje de comentarios en redes sociales: clasificar en tiempo real el torrente de comentarios de TikTok o Instagram en negativo, neutro y positivo para priorizar la atencion de quejas; su velocidad en CPU (53-61 comentarios/s declarados) permite procesar volumen alto sin GPU.
- Analisis de resenas en marketplaces indonesios: etiquetar automaticamente resenas de producto y detectar resenas contradictorias o sarcasticas que un clasificador generico marcaria como positivas, gracias al entrenamiento sobre corpus de e-commerce.
- Enrutamiento de tickets de atencion al cliente: enviar los comentarios negativos a un agente humano y resolver los neutros con respuestas automaticas, usando la clase neutral para separar preguntas de compra ("¿hay talla L?") de quejas reales.
- Monitorizacion de reputacion de marca: agregar la polaridad de menciones en indonesio, javanes y sondanes para construir paneles de sentimiento por region e idioma.
- Analisis de sentimiento en encuestas y formularios abiertos: procesar respuestas de texto libre en bahasa indonesia en pipelines batch con ONNX o transformers.
- Filtrado previo en pipelines de datos: descartar o marcar comentarios negativos antes de pasarlos a un modelo generativo mayor, reduciendo coste de inferencia.
- Investigacion en PLN del sudeste asiatico: servir como linea base reproducible para comparar con otros clasificadores sobre NusaX-senti o IndoNLU SmSA.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Dataset | Tarea | Accuracy | Macro F1 |
|---|---|---|---|
| IndoNLU SmSA (test) | Sentimiento | 0,942 | 0,924 |
| NusaX-senti indonesio (test) | Sentimiento | 0,918 | 0,905 |
| NusaX-senti javanes (test) | Sentimiento | 0,910 | 0,900 |
| NusaX-senti sondanes (test) | Sentimiento | 0,850 | 0,840 |
| IndoLEM Sentiment 2 clases enmascarado (test) | Sentimiento | 0,913 | 0,896 |
| Product Golden Test, marcas indonesias no vistas (n=842) | Sentimiento | 0,841 | 0,827 |

El autor informa ademas de un 3,5 % de falsos positivos en la clase negativa sobre comentarios de producto y de 0,792 de accuracy y 0,752 de Macro F1 en hilos sociales fuera de dominio no vistos. Estos datos proceden de la propia model card y no consta verificacion externa.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 110,5 millones de parametros; en la practica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier tarjeta con al menos 2 GB (GTX 1650, RTX 3060, RTX 4090, A100, H100) es mas que suficiente.
- Cabe en GPU consumer: si, en todas las gamas actuales, incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (pipeline de text-classification), ONNX Runtime (pesos ONNX incluidos), text-embeddings-inference segun los tags del Hub, y servidores de inferencia compatibles con endpoints. No se menciona soporte explicito de vLLM, llama.cpp ni Ollama, que no aplican a un encoder de clasificacion.
- Latencia y throughput: el autor declara aproximadamente 53-61 comentarios por segundo en despliegue local sobre CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 0xrsydn/nuansa-base | 110,5 M | no disponible | Clasificador de sentimiento indonesio/javanes/sondanes | CC BY-SA 4.0 | Hugging Face |
| 0xrsydn/nuansa-large | 335 M | no disponible | Clasificador de sentimiento y sarcasmo de mayor capacidad | CC BY-SA 4.0 (segun familia Nuansa) | Hugging Face |
| indolem/indobertweet-base-uncased | 110 M aprox. | 512 tokens (backbone) | Modelo base preentrenado en tweets indonesios, sin cabeza de clasificacion | Apache-2.0 | Hugging Face |

La comparacion con nuansa-large procede de la propia model card de la familia: nuansa-large declara 0,944 en SmSA y 0,922 en IndoLEM, frente a 0,942 y 0,913 de nuansa-base, a costa de triplicar el tamano. No se dispone de datos de benchmarks de terceros para una comparacion independiente.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Licencia CC BY-SA 4.0: impone atribucion y compartir igual; el uso comercial queda condicionado a los terminos de esa licencia y a los de los datasets de origen.
- El modelo solo cubre cuatro idiomas (indonesio, javanes, sondanes e ingles); el rendimiento en otros idiomas no esta garantizado.
- El rendimiento cae fuera de dominio: 0,792 de accuracy en hilos sociales no vistos frente a 0,942 en SmSA.
- Riesgo de error en sarcasmo y resenas contradictorias; el autor reconoce un 3,5 % de falsos positivos en la clase negativa en comentarios de producto.
- Es un clasificador, no un generador: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No se detallan sesgos demograficos ni de dominio; al entrenarse con datos de redes sociales y e-commerce, puede heredar sesgos de esos corpus.
- La longitud maxima de entrada no se especifica en la model card; conviene truncar a 512 tokens como maximo del backbone.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xrsydn/nuansa-base
- Modelo companion: https://huggingface.co/0xrsydn/nuansa-large
- Backbone: https://huggingface.co/indolem/indobertweet-base-uncased
- Codigo y benchmarks: https://git.rasyidanaf.com/0xrsydn/nuansa
- Dataset IndoNLU: https://huggingface.co/datasets/indonlp/indonlu
- Dataset NusaX-senti: https://huggingface.co/datasets/indonlp/NusaX-senti
- Dataset SEACrowd indolem_sentiment: https://huggingface.co/datasets/SEACrowd/indolem_sentiment
- Dataset e-commerce sentiment bahasa indonesia: https://huggingface.co/datasets/jakisjis/e-commerce-sentiment-bahasa-indonesia
