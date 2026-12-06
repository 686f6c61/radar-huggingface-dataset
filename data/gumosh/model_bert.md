# Gumosh/model_bert

## Resumen

`Gumosh/model_bert` es un clasificador de sentimiento binario (positivo/negativo) en ingles obtenido mediante fine-tuning de `distilbert-base-uncased`, un transformer encoder destilado de BERT base. Lo desarrollan Gumoshabe Sandra y Keeya Tracy, y se publica en Hugging Face bajo el identificador `Gumosh/model_bert`. El modelo resuelve una tarea acotada y bien definida: asignar una etiqueta de polaridad a un texto corto, con un sesgo claro hacia resenas de cine en ingles.

El modelo cuenta con 66.955.010 parametros en formato safetensors (aproximadamente 0,8 GB de repositorio) y se entrena sobre el dataset `stanfordnlp/imdb`. Su interes practico esta en que ofrece un punto de partida ligero y rapido para tareas de analisis de sentimiento en entornos con recursos limitados, no en que compita en capacidades generales de lenguaje: es un clasificador, no un modelo generativo, y no admite instrucciones, tool calling ni razonamiento multi-paso.

La relevancia de esta ficha es doble: por un lado, documenta un modelo pequeno y facil de desplegar; por otro, advierte de sus limites, ya que la model card reconoce explicitamente dificultades con sarcasmo y textos complejos o de polaridad mixta, y el entrenamiento se restringe a resenas de peliculas en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT base, 6 capas) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens de entrada, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo DistilBERT, la variante destilada de BERT base que reduce el numero de capas y parametros manteniendo gran parte del rendimiento del modelo original. Sobre esa base se anade una cabeza de clasificacion para dos etiquetas (positivo/negativo), lo que da lugar a los 66.955.010 parametros reportados. Al ser un modelo encoder-only, no genera texto: produce una distribucion de probabilidad sobre las clases a partir de la representacion del token de clasificacion.

El entrenamiento se realizo mediante fine-tuning supervisado sobre el dataset `stanfordnlp/imdb`, compuesto por resenas de peliculas en ingles con etiquetas de polaridad. La model card no detalla el numero de tokens, la composicion exacta del conjunto, ni si se aplicaron tecnicas de RLHF o DPO (en un clasificador de este tipo no serian el mecanismo habitual). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, propias de modelos generativos y no aplicables aqui.

## Capacidades

- Clasificacion de texto binaria: asigna sentimiento positivo o negativo a fragmentos de texto en ingles.
- Analisis de sentimiento orientado a resenas: el entrenamiento con IMDB lo hace especialmente adecuado para opiniones de productos, peliculas o servicios.
- Procesamiento de entradas cortas y medianas: funciona bien con frases y parrafos, dentro de los limites de contexto de DistilBERT.
- Inferencia ligera: 66,9 millones de parametros permiten ejecucion rapida en CPU y GPU de gama baja.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue: solo ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Moderacion de resenas de cine y streaming: clasificar automaticamente criticas de usuarios como positivas o negativas para ordenar o filtrar contenido; el entrenamiento en IMDB lo alinea directamente con este dominio.
- Analisis de opinion de producto en comercio electronico: procesar resenas en ingles y agregar la polaridad por articulo para calcular una puntuacion de satisfaccion; su tamano reducido permite procesar lotes grandes en CPU.
- Monitorizacion de reputacion en redes sociales: clasificar menciones o comentarios en ingles y detectar picos de sentimiento negativo que activen alertas.
- Enrutamiento de tickets de soporte: etiquetar el tono de los mensajes entrantes para priorizar casos con sentimiento negativo y derivarlos a agentes humanos.
- Analisis de encuestas de satisfaccion (NPS): convertir respuestas abiertas en ingles en una etiqueta de polaridad que alimente dashboards sin revision manual.
- Preetiquetado para anotacion humana: usar el modelo como primer paso en un pipeline de etiquetado y reservar la revision manual para los casos de baja confianza, reduciendo el coste de anotacion.
- Filtrado de datasets: descartar o separar ejemplos por polaridad antes de entrenar otros modelos, aprovechando su bajo coste de inferencia.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de test:

| Metrica | Valor |
|---|---|
| Accuracy | 0,8868 |
| F1 | 0,89 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) ni curvas de calibracion o matrices de confusion.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en precision completa (fp32); aproximadamente 130-270 MB en fp16/int8, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU moderna es suficiente; una NVIDIA T4, RTX 3060 o superior ofrece holgura. Tambien funciona en CPU sin problemas.
- Cabe en cualquier GPU de consumo, incluidas integradas, y en Raspberry Pi para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, TorchServe, FastAPI con Uvicorn, ONNX Runtime o TGI (aunque TGI esta orientado a modelos generativos). No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en CPU y muy alto en GPU, pero sin cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gumosh/model_bert | 66,9 M | no disponible (hasta 512 en DistilBERT) | Clasificacion de sentimiento binaria (en) | no disponible | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 67 M | 512 tokens | Clasificacion de sentimiento binaria (en) | Apache 2.0 | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment-latest | 125 M | 512 tokens | Clasificacion de sentimiento en 3 clases (en) | MIT | Hugging Face |
| ProsusAI/finbert | 110 M | 512 tokens | Clasificacion de sentimiento financiero (en) | Apache 2.0 | Hugging Face |

La comparativa se basa en caracteristicas publicas de esos modelos; no se dispone de resultados de benchmarks comunes para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Entrenado exclusivamente con resenas de peliculas en ingles; su rendimiento puede degradarse en otros dominios (finanzas, redes sociales, soporte tecnico).
- La model card reconoce dificultades con sarcasmo y con textos complejos o de polaridad mixta.
- Clasificacion binaria: no distingue neutro ni intensidad del sentimiento, lo que puede forzar etiquetas erroneas en textos ambiguos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos; no se documentan umbrales de confianza ni calibracion.
- Licencia no disponible: antes de usarlo en produccion comercial conviene contactar con los autores o verificar los terminos del repositorio.
- No es multilingue; el uso con textos en castellano u otros idiomas no esta soportado.
- No se documentan sesgos demograficos ni de dominio; al entrenarse con IMDB, puede heredar sesgos de ese corpus.
- Sin informacion sobre cuantizaciones oficiales ni pesos GGUF; el despliegue con llama.cpp u Ollama no esta soportado de forma directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gumosh/model_bert
- Dataset de entrenamiento: https://huggingface.co/datasets/stanfordnlp/imdb
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentacion de DistilBERT (paper): https://arxiv.org/abs/1910.01108
