# mawbbot/mawbt-qwen05b-aspect

## Resumen

mawbt-qwen05b-aspect es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen2.5-0.5B, desarrollado por mawbbot dentro de la iniciativa automatizada MawbT/MawbSwarm. Su funcion es realizar analisis de sentimiento basado en aspectos (ABSA, aspect-based sentiment analysis): dado un texto de resena y un termino de aspecto concreto, el modelo predice el sentimiento asociado a ese aspecto como una de tres etiquetas: negative, neutral o positive.

El modelo resuelve un problema clasico del NLP de opinion: una misma resena puede expresar sentimientos distintos sobre aspectos diferentes (por ejemplo, comida positiva y servicio negativo). A diferencia de los adaptadores previos de la misma familia, que operan sobre el documento completo, este condiciona la prediccion al termino de aspecto, lo que permite extraer senal por entidad dentro del texto.

Es relevante por su tamano minimo (adaptador de aproximadamente 1,08 millones de parametros entrenables sobre una base de 0,5B) y por sus metricas verificadas en un holdout disjunto: precision de 0,767 frente a 0,017 del modelo base sin adaptador. Esta pensado para entornos con recursos muy limitados y para tareas de clasificacion acotada en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B) con adaptador LoRA (PEFT) |
| Parametros totales | Base Qwen2.5-0.5B; adaptador con ~1,08 M de parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con max_len 384) |
| Tipos de cuantizacion | No disponible (entrenamiento en fp16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B, un transformer decoder-only de la familia Qwen2.5. La capa de adaptacion es un LoRA de rango bajo entrenado con la libreria PEFT, con aproximadamente 1,08 millones de parametros entrenables sobre el modelo base congelado. El entrenamiento se realizo con precision mixta fp16, gradient checkpointing, tamano de lote 2 y longitud maxima de secuencia de 384 tokens, durante 600 pasos, alcanzando una perdida final de 0,0109 en unos 1037 segundos sobre una GPU NVIDIA Quadro P2200 (arquitectura Pascal).

El conjunto de datos es mawbbot/aspect_sentiment_coarse, derivado de kshitij230/twitter_aspect_based_sentiment_analysis, con tres clases balanceadas (negative, neutral, positive). Se usaron 1200 ejemplos de entrenamiento (400 por clase, barajados) y un holdout disjunto de 60 ejemplos (20 por clase). Una innovacion practica destacable es el uso obligatorio de la plantilla de chat de Qwen (chat template) durante el entrenamiento y la inferencia: el autor documenta que un prompt sin plantilla degrada la precision de 7/8 a 2/8 en frases nuevas, porque el modelo pasa a continuar el texto en lugar de clasificar.

## Capacidades

- Clasificacion de sentimiento a nivel de aspecto (ABSA) con salida de una sola palabra: negative, neutral o positive.
- Condicionamiento por termino de aspecto: permite etiquetas distintas para aspectos distintos dentro de la misma resena.
- Generacion de texto restringida a la respuesta de clasificacion (no es un modelo conversacional general).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no dispone de modo thinking, vision ni audio.

## Casos de uso

- Analisis de resenas de productos: dado un comentario con varios aspectos (precio, envio, calidad), el adaptador permite obtener el sentimiento de cada uno por separado, algo que un clasificador de documento completo no captura.
- Monitorizacion de reputacion en redes sociales: sobre textos estilo Twitter, el modelo clasifica el sentimiento hacia una marca o caracteristica concreta mencionada en el tuit, con un coste computacional minimo.
- Extraccion de senal en encuestas abiertas: procesar respuestas de clientes y etiquetar el sentimiento por atributo (atencion, limpieza, rapidez) para alimentar dashboards de calidad.
- Analisis de resenas de restaurantes y hoteles: separar la opinion sobre comida, servicio y ambiente dentro de una misma critica, aprovechando el formato REVIEW | ASPECT.
- Filtrado y enrutado en pipelines de soporte: clasificar rapidamente el tono de un comentario respecto a un aspecto (por ejemplo, facturacion) para priorizar tickets, dado el bajo coste de inferencia del modelo de 0,5B.
- Prototipado e investigacion en NLP: servir como linea base ligera y reproducible para experimentos de ABSA en ingles, con metricas de referencia publicadas y un adaptador de apenas 1,08 M de parametros.
- Despliegue en hardware modesto: al ejecutarse sobre una base de 0,5B, es viable en GPUs de gama baja o incluso CPU para volumenes moderados, lo que lo hace util en entornos sin aceleradores de alta gama.

## Benchmarks y rendimiento

Datos publicados por el autor sobre el holdout disjunto de 60 ejemplos (20 por clase) del dataset mawbbot/aspect_sentiment_coarse:

| Metrica | Modelo base (sin adaptador) | LoRA (este adaptador) |
|---|---|---|
| Precision (accuracy) | 0,017 (1/60) | 0,767 (46/60) |
| Perplejidad | 152,6 | 1,407 |
| Distribucion de predicciones | Predice "the" en 57/60 | negative: 20, neutral: 17, positive: 23 |
| Supera mayoria (0,333) | No | Si |
| Cobertura de las 3 clases | No | Si |

El autor reporta que la compuerta de validacion (gate) pasa las cuatro comprobaciones: accuracy por encima de la mayoria, accuracy minima (>= 0,35), cobertura completa de clases y base por debajo del adaptador. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: reducida; el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB de pesos, mas el adaptador LoRA (unos pocos MB). En cuantizacion de 4 bits el uso de VRAM seria inferior a 1 GB, aunque no se documentan cuantizaciones oficiales del adaptador.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el autor entreno en una NVIDIA Quadro P2200 (Pascal, fp16). Una RTX 4090, A100 o H100 sobran para esta carga.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers + peft (metodo documentado por el autor); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo (600 pasos) tardo unos 1037 segundos en una Quadro P2200, lo que sugiere una inferencia muy rapida por muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mawbt-qwen05b-aspect | Base 0,5B + LoRA ~1,08 M | No disponible | ABSA 3 clases (ingles) | MIT | Hugging Face |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | No disponible | Modelo generativo general | Apache 2.0 (segun modelo base) | Hugging Face |
| Adaptadores previos de MawbT/MawbSwarm | Base 0,5B + LoRA | No disponible | Sentimiento de documento, emocion, rating, topico, etc. | MIT (segun familia) | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de ABSA especializados en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre sentimiento de aspecto de grano grueso (3 clases); no ofrece intensidad ni etiquetas finas.
- Precision en dominio de aproximadamente 0,77; la formulacion de aspectos fuera de dominio puede degradar el rendimiento.
- Exige el formato de prompt exacto y una respuesta de una sola palabra; entradas libres reducen la precision.
- Requiere envolver el prompt con la plantilla de chat de Qwen (apply_chat_template); sin ella el modelo continua el texto en lugar de clasificar.
- Solo soporta ingles.
- Riesgo de alucinacion y de predicciones erroneas en textos ambiguos o con aspectos no mencionados explicitamente.
- Sesgos: al derivarse de un dataset de Twitter, puede heredar sesgos de dominio, estilo y demografia de esa fuente.
- Licencia MIT, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-0.5B y del dataset de origen.
- Para produccion, conviene validar el adaptador sobre datos propios antes de desplegarlo, dado el tamano reducido del holdout (60 ejemplos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mawbbot/mawbt-qwen05b-aspect
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/mawbbot/aspect_sentiment_coarse
- Dataset de origen: https://huggingface.co/datasets/kshitij230/twitter_aspect_based_sentiment_analysis
- Libreria PEFT: https://github.com/huggingface/peft
