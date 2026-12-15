# ml-intern-internal/ml-eval-imdb-three-artifacts-44d11e-r0

## Resumen

`ml-intern-internal/ml-eval-imdb-three-artifacts-44d11e-r0` es un clasificador binario de sentimiento en ingles, obtenido mediante fine-tuning de `distilbert/distilbert-base-uncased` sobre el split de entrenamiento (25.000 resenas) del dataset `stanfordnlp/imdb`. El modelo asigna a cada texto una de dos etiquetas: `NEGATIVE` (0) o `POSITIVE` (1). Lo publica la organizacion `ml-intern-internal` como artefacto generado dentro del flujo automatizado ML Intern de Hugging Face, con fecha de creacion 2026-12-15.

Se trata de un modelo encoder pequeno (familia DistilBERT, ~66 millones de parametros) orientado a clasificacion de texto, no a generacion. Su relevancia es practica: sirve como linea base reproducible de analisis de sentimiento en resenas de peliculas, con una receta de entrenamiento explicita (2 epocas, lr 2e-5, batch 32, weight decay 0.01, bf16, max_length 512, semilla 42) y script de entrenamiento incluido en el repositorio.

El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y no declara metricas finales en la model card (indica que la accuracy se reportara cuando termine la ejecucion). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT-base), clasificacion de secuencia |
| Parametros totales | ~66 millones (heredados de distilbert-base-uncased; no se detalla en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length configurado en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es uncased en ingles; la model card no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repositorio con `train.py`; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un encoder transformer de 6 capas obtenido por destilacion de BERT-base, y anade una cabeza de clasificacion binaria sobre la representacion del token `[CLS]`. El fine-tuning se realizo sobre el split de entrenamiento de `stanfordnlp/imdb` (campo `plain_text`, 25.000 resenas) y la evaluacion se plantea sobre el split de test completo (25.000 resenas).

La receta declarada es: 2 epocas, learning rate 2e-5, batch size 32, weight decay 0.01, precision bf16, longitud maxima 512 tokens y semilla 42. No se menciona uso de RLHF, DPO ni tecnicas de aumento de datos. El repositorio incluye el script `train.py`, y el seguimiento del entrenamiento se publica en un dashboard de Trackio.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en textos en ingles.
- Procesamiento de entradas de hasta 512 tokens, adecuado para resenas de longitud media.
- Salida etiquetada explicitamente: `NEGATIVE` (0) y `POSITIVE` (1).
- Inferencia ligera en CPU o GPU de gama baja por el tamano reducido del encoder.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, agentes, vision ni audio.
- No se declara soporte multilingue mas alla del comportamiento del modelo base uncased.

## Casos de uso

- Analisis de sentimiento en resenas de peliculas: clasificar lote de resenas de usuarios en positivas o negativas para alimentar paneles de opinion; el modelo esta entrenado exactamente sobre el dominio IMDB.
- Monitorizacion de reputacion en plataformas de contenido: procesar comentarios y resenas de series o peliculas y agregar porcentajes de sentimiento por titulo o fecha.
- Filtrado previo en pipelines de datos: etiquetar grandes volumenes de texto para separar resenas positivas y negativas antes de un analisis mas costoso con modelos generativos.
- Linea base en experimentos de NLP: comparar nuevas tecnicas de fine-tuning o de preprocesado contra una receta reproducible con semilla fija (42) y script publico.
- Clasificacion en entornos con recursos limitados: al ser un DistilBERT de ~66 millones de parametros, puede ejecutarse en CPU o en GPUs consumer para inferencia por lotes.
- Enrutado de resenas hacia equipos de soporte: detectar resenas negativas y priorizarlas en flujos de atencion al cliente o moderacion.
- Investigacion academica sobre sentimiento: usar el modelo y su receta como referencia en estudios comparativos sobre destilacion y clasificacion binaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la metrica de accuracy sobre el split de test completo se reportara cuando finalice la ejecucion, pero no incluye cifras en el momento de la consulta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (~66 millones de parametros en bf16/fp32) el uso es bajo, del orden de cientos de MB a ~1 GB segun precision y batch.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de PyTorch es suficiente, incluidas GPUs consumer.
- Cabe en GPU consumer: si, por el tamano reducido del encoder; no se detallan modelos concretos.
- Opciones de despliegue: no se enumeran en la model card; se incluye una demo en Gradio Space y un dashboard de Trackio, y el repositorio contiene `train.py`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ml-intern-internal/ml-eval-imdb-three-artifacts-44d11e-r0 | ~66 M (DistilBERT) | 512 tokens | Clasificacion de sentimiento binaria (IMDB) | Apache 2.0 | Hugging Face (0 descargas) |
| distilbert/distilbert-base-uncased | ~66 M | 512 tokens | Modelo base encoder (sin cabeza de clasificacion) | Apache 2.0 | Hugging Face |
| Modelos de sentimiento basados en BERT-base fine-tuned en IMDB | ~110 M | 512 tokens | Clasificacion de sentimiento binaria | Variable segun autor | Hugging Face |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada; la comparativa se limita a arquitectura, tamano, contexto y licencia.

## Limitaciones y advertencias

- No hay metricas publicadas en la model card; el rendimiento real sobre el split de test no esta verificado en la informacion disponible.
- Modelo binario: no distingue intensidad de sentimiento ni emociones mas alla de positivo/negativo.
- Entrenado en resenas de peliculas en ingles; el dominio y el idioma pueden no generalizar a otros textos.
- Limite de 512 tokens: textos mas largos se truncan, lo que puede perder informacion relevante.
- Riesgo de sesgo heredado del modelo base uncased y del dataset IMDB (sesgos de dominio, estilo de resena y vocabulario).
- Riesgo de alucinacion no aplica como tal (no es generativo), pero si de clasificaciones erroneas en textos ambiguos, sarcasticos o fuera de dominio.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso de licencia correspondientes; no se declaran restricciones adicionales.
- Artefacto generado automaticamente (tag `generated`, `ml-intern`) con 0 descargas y 0 likes; conviene validarlo antes de llevarlo a produccion.
- No se especifican formatos de pesos ni opciones de cuantizacion, lo que dificulta estimar despliegue sin revisar el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-imdb-three-artifacts-44d11e-r0
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Dashboard de entrenamiento (Trackio): https://huggingface.co/spaces/GuillaumeSalouHF/imdb-sentiment-distilbert-trackio
- Demo en Gradio Space: https://huggingface.co/spaces/ml-intern-internal/ml-eval-imdb-three-artifacts-44d11e-r0-demo
- Script de entrenamiento: `train.py` en el repositorio del modelo
