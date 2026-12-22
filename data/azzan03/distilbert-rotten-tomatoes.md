# azzan03/distilbert-rotten-tomatoes

## Resumen

`azzan03/distilbert-rotten-tomatoes` es un modelo de clasificacion de texto derivado de `distilbert/distilbert-base-uncased`, publicado por el usuario azzan03 en Hugging Face. Por su nombre y su pipeline (`text-classification`), esta orientado a la clasificacion de resenas de la pelicula Rotten Tomatoes, presumiblemente en dos clases (positiva/negativa), aunque la model card no documenta la tarea ni las etiquetas.

Se trata de un fine-tuning ligero: 2 epocas, batch de 8 y tasa de aprendizaje de 2e-05, generado automaticamente con el `Trainer` de Transformers. El repositorio ocupa 1,3 GB y declara 66.955.010 parametros en los metadatos del Hub, cifra que no coincide con los aproximadamente 66 millones de parametros de `distilbert-base-uncased` y que probablemente incluye cabecera y estados del optimizador.

Su relevancia es limitada: no tiene descargas ni likes, la model card esta sin completar y no publica metricas. Es un ejemplo de modelo experimental de bajo coste computacional, adecuado para prototipos de analisis de sentimiento en ingles, no para produccion sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) |
| Parametros totales | 66.955.010 (segun metadatos del Hub; el backbone DistilBERT tiene ~66 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (DistilBERT base: 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion dinamica via PyTorch/ONNX) |
| Idiomas soportados | no disponible (el modelo base es `uncased` en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas obtenido por destilacion de conocimiento de BERT-base, con vocabulario WordPiece en minusculas y sin distincion de mayusculas. Sobre ese backbone se anade una cabecera de clasificacion de secuencia, típica de `AutoModelForSequenceClassification`.

El entrenamiento se realizo con el `Trainer` de Transformers 5.27.1 sobre PyTorch 2.14.1 (CUDA 13.0), con `ADAMW_TORCH_FUSED` (betas 0,9 y 0,999, epsilon 1e-08), scheduler lineal, learning rate 2e-05, batch de entrenamiento y evaluacion de 8, semilla 42 y 2 epocas. El dataset de entrenamiento figura como "unknown dataset" en la model card; por el nombre del repositorio se infiere que se trata de un conjunto de resenas de Rotten Tomatoes, pero no se documenta su tamano, composicion ni particion. No se menciona RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo discriminativo de este tamano.

## Capacidades

- Clasificacion de texto en ingles (pipeline `text-classification`), presumiblemente analisis de sentimiento binario sobre resenas de cine.
- Inferencia rapida y de bajo coste gracias al backbone destilado de 6 capas.
- Compatible con `text-embeddings-inference` y con endpoints compatibles del Hub, segun las etiquetas del repositorio.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue no acreditada: el backbone es `uncased` en ingles.

## Casos de uso

- Analisis de sentimiento de resenas de cine en ingles: el modelo clasifica cada resena en una etiqueta de polaridad; su tamano reducido permite procesar lotes grandes en CPU.
- Filtrado previo de opiniones en plataformas de contenido: se puede usar para separar resenas positivas y negativas antes de un analisis mas profundo con un LLM.
- Prototipado rapido de pipelines de NLP: sirve como linea base para comparar con modelos mas grandes antes de invertir en fine-tuning propio.
- Monitorizacion de reputacion en redes sociales: clasificacion de menciones en ingles a bajo coste y con latencia de milisegundos.
- Etiquetado asistido de datasets: pre-anotacion de resenas para revision humana, reduciendo el coste de anotacion manual.
- Clasificacion en entornos con recursos limitados: despliegue en contenedores pequenos o en CPU para tareas de moderacion de bajo volumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` del modelo aparece vacio (`results: []`) y la seccion "Training results" de la model card esta en blanco.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (aproximadamente 66 M de parametros, unos 270 MB de pesos) y alrededor de 150 MB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU sin problemas.
- Cabe en GPU consumer y en CPU: si, con margen amplio.
- Opciones de despliegue: `transformers` (pipeline), `text-embeddings-inference`, ONNX Runtime, TorchScript; tambien es exportable a formatos ligeros para CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de pocos milisegundos por secuencia en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| azzan03/distilbert-rotten-tomatoes | ~66 M | no disponible (base: 512) | Clasificacion de texto | Apache 2.0 | Hugging Face (0 descargas) |
| distilbert/distilbert-base-uncased | ~66 M | 512 | Modelo base (encoder) | Apache 2.0 | Hugging Face (muy usado) |
| nlptown/bert-base-multilingual-uncased-sentiment | ~110 M | 512 | Analisis de sentimiento multilingue (1-5 estrellas) | Apache 2.0 | Hugging Face (muy usado) |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125 M | 512 | Analisis de sentimiento en redes sociales | Apache 2.0 | Hugging Face (muy usado) |

Frente a estas alternativas, el modelo de azzan03 no aporta metricas publicadas ni documentacion de datos, por lo que su uso en produccion requeriria una evaluacion propia.

## Limitaciones y advertencias

- Model card incompleta: no se documentan el dataset, las etiquetas, las metricas ni las limitaciones.
- Riesgo de alucinacion no aplica (es un clasificador), pero si de clasificaciones erroneas por falta de validacion publicada.
- El backbone `uncased` esta entrenado en ingles; el rendimiento en otros idiomas no esta acreditado.
- La longitud de contexto no se declara; se asume la del modelo base (512 tokens), por lo que resenas mas largas se truncaran.
- La cifra de parametros del Hub (66.955.010) no coincide exactamente con la del backbone; conviene verificar el checkpoint antes de desplegarlo.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion independiente.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo no incluye garantias de calidad.
- Para produccion se recomienda comparar con modelos de sentimiento consolidados y realizar una evaluacion en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/azzan03/distilbert-rotten-tomatoes
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
