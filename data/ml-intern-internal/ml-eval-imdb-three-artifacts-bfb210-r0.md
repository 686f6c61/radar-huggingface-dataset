# ml-intern-internal/ml-eval-imdb-three-artifacts-bfb210-r0

## Resumen

`ml-intern-internal/ml-eval-imdb-three-artifacts-bfb210-r0` es un modelo de clasificacion de sentimiento en resenas de cine (dataset IMDB) obtenido mediante fine-tuning de `distilbert/distilbert-base-uncased`. Lo publica la organizacion `ml-intern-internal` como artefacto reproducible de un flujo automatizado de evaluacion y entrenamiento ("ML Intern"), con repositorio de codigo, demo y registro de metricas asociados.

El modelo resuelve una tarea concreta de clasificacion binaria de texto (`NEGATIVE` / `POSITIVE`) sobre resenas en ingles. Su relevancia es de infraestructura y evaluacion mas que de capacidades generales: sirve como referencia reproducible de un pipeline completo (script de entrenamiento, demo en Spaces y seguimiento de metricas en Trackio) sobre un dataset estandar de 25.000 resenas de entrenamiento y 25.000 de test.

Arquitectura transformer encoder tipo DistilBERT (destilacion de BERT-base), con contexto de 512 tokens, sin capacidades generativas ni de razonamiento. La licencia es Apache 2.0 y el modelo base tambien es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base) |
| Parametros totales | no disponible en la informacion proporcionada (DistilBERT-base tiene ~66M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max length usado en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dataset y modelo base en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo Hugging Face estandar; probablemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

Se trata de un fine-tuning de clasificacion de secuencias sobre `distilbert/distilbert-base-uncased`, un encoder transformer de 6 capas obtenido por destilacion de BERT-base. La cabeza de clasificacion produce dos etiquetas: `NEGATIVE` y `POSITIVE`.

El entrenamiento se realizo sobre el split `train` de `stanfordnlp/imdb` (25.000 resenas), durante 2 epocas, con longitud maxima de 512 tokens, batch de 16, tasa de aprendizaje 2e-5 y precision fp16. La evaluacion se hizo sobre el split `test`. No se indica en la informacion disponible el uso de RLHF, DPO ni tecnicas de aumento de datos. El script de entrenamiento (`train.py`) registra metricas en Trackio y publica el repositorio.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en resenas de texto en ingles.
- Salida de etiquetas `NEGATIVE` / `POSITIVE` compatible con el pipeline `text-classification`.
- Procesamiento de entradas de hasta 512 tokens.
- No soporta generacion de texto, codigo, matematicas, razonamiento multi-paso ni tool calling.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue: no disponible; el modelo base y el dataset son en ingles.

## Casos de uso

- Analisis de sentimiento en resenas de productos o cine: el modelo clasifica cada resena en `NEGATIVE` o `POSITIVE` en una sola pasada, adecuado para lotes de hasta 512 tokens por documento.
- Monitorizacion de reputacion en redes o foros: procesamiento por lotes de comentarios en ingles para agregar polaridad por periodo o producto.
- Filtrado previo en pipelines de moderacion: descarte rapido de contenido claramente negativo antes de pasar a modelos mas costosos.
- Etiquetado automatico de corpus para entrenamiento: generacion de etiquetas debiles sobre grandes volumenes de texto en ingles para preentrenar clasificadores mas especificos.
- Baseline reproducible en evaluacion de pipelines: el repositorio incluye script, demo y metricas, util para comparar configuraciones de entrenamiento sobre IMDB.
- Analisis de encuestas abiertas: clasificacion de respuestas textuales en ingles para calcular ratios de satisfaccion por pregunta o segmento.
- Investigacion academica sobre destilacion: punto de partida para estudiar el rendimiento de DistilBERT frente a BERT-base en tareas de clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se evaluo sobre el split `test` de IMDB con la metrica `accuracy`, pero no se incluye el valor numerico en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Por el tamano tipico de DistilBERT-base (66M parametros), la inferencia en fp32 rondaria 0,3-0,5 GB y en fp16 aproximadamente 0,15-0,3 GB, pero estos valores son estimaciones no confirmadas por la ficha.
- GPU recomendadas: no disponible. El modelo es lo suficientemente pequeno para ejecutarse en CPU y en cualquier GPU consumer.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1 GB de VRAM (estimacion no confirmada).
- Opciones de despliegue: pipeline `text-classification` de Hugging Face Transformers; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (estos no aplican a un encoder de clasificacion de este tamano).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ml-intern-internal/ml-eval-imdb-three-artifacts-bfb210-r0` | no disponible (base DistilBERT) | 512 | Clasificacion de sentimiento IMDB | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| `distilbert/distilbert-base-uncased` | ~66M (dato externo, no en la ficha) | 512 | Modelo base encoder | apache-2.0 | Hugging Face |
| `textattack/bert-base-uncased-imdb` | ~110M (dato externo, no en la ficha) | 512 | Clasificacion de sentimiento IMDB | apache-2.0 | Hugging Face |
| `lvwerra/distilbert-imdb` | ~66M (dato externo, no en la ficha) | 512 | Clasificacion de sentimiento IMDB | apache-2.0 | Hugging Face |

Nota: los datos de parametros de los modelos comparables son externos a la informacion proporcionada y no se han verificado en la ficha.

## Limitaciones y advertencias

- Entrenado exclusivamente en resenas de cine en ingles; el rendimiento fuera de ese dominio o en otros idiomas no esta documentado.
- Clasificacion binaria: no distingue intensidad de sentimiento ni emociones mas alla de positivo/negativo.
- Riesgo de alucinacion no aplica (no es generativo), pero si de clasificaciones erroneas en textos sarcasticos, ambiguos o fuera de dominio.
- Limite de 512 tokens: resenas mas largas se truncan, lo que puede perder informacion relevante.
- Sesgos: no se documentan analisis de sesgos ni evaluaciones de robustez en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion externa.
- Caveat de produccion: el nombre del repositorio sugiere un artefacto interno de evaluacion; conviene verificar el script `train.py` y las metricas en Trackio antes de reutilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-imdb-three-artifacts-bfb210-r0
- Script de entrenamiento: https://huggingface.co/ml-intern-internal/ml-eval-imdb-three-artifacts-bfb210-r0/resolve/main/train.py
- Demo en Spaces: https://huggingface.co/spaces/ml-intern-internal/ml-eval-imdb-three-artifacts-bfb210-r0-demo
- Metricas de entrenamiento (Trackio): https://huggingface.co/spaces/ml-intern-internal/ml-eval-imdb-three-artifacts-bfb210-r0-trackio
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
