# ml-intern-internal/ml-eval-imdb-three-artifacts-c1cc35-r0

## Resumen

El modelo `ml-eval-imdb-three-artifacts-c1cc35-r0` es un clasificador binario de sentimiento (negativo / positivo) construido mediante fine-tuning de `distilbert-base-uncased` sobre el Large Movie Review Dataset de IMDB (`stanfordnlp/imdb`). Lo publica el espacio interno `ml-intern-internal`, una infraestructura de evaluación automatizada asociada a la herramienta ML Intern de Hugging Face, y su propósito es servir como artefacto reproducible dentro de un pipeline de evaluación, no como modelo de producción.

La relevancia de esta ficha es limitada por un detalle crítico: los pesos del modelo no están publicados en el repositorio. La model card lo indica explícitamente ("the weights are not on this repo yet") y solo incluye la receta de entrenamiento y el script `train.py` para que cualquiera pueda reproducir el fine-tuning. Por tanto, se trata de un repositorio preparado para recibir el modelo, no de un checkpoint usable directamente.

Arquitectónicamente es un transformer encoder destilado de BERT (DistilBERT), con una cabeza de clasificación de secuencia de dos etiquetas y una longitud máxima de 256 tokens. El contexto efectivo es, por tanto, muy corto comparado con los estándares actuales, y el modelo no soporta generación de texto, tool calling ni razonamiento multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base) con cabeza de clasificación de secuencia |
| Parametros totales | 66 millones (arquitectura `distilbert-base-uncased`); no confirmado en la model card |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncación en entrenamiento) |
| Tipos de cuantizacion | no disponible (no se publican pesos) |
| Idiomas soportados | inglés (modelo base `uncased` entrenado principalmente en inglés); no se detalla en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (los pesos no están en el repositorio) |

## Arquitectura y entrenamiento

DistilBERT es un transformer encoder de 6 capas obtenido por destilación de conocimiento desde BERT-base, con aproximadamente la mitad de parámetros y una velocidad de inferencia notablemente superior a costa de una pequeña pérdida de rendimiento en tareas downstream. Sobre esta base se añade una cabeza de clasificación de secuencia con dos etiquetas (negativo / positivo), que es lo que se entrena en este fine-tuning.

La receta documentada en la model card es la siguiente: dataset `stanfordnlp/imdb` en configuración `plain_text`, split `train` (25.000 reseñas); longitud máxima de secuencia de 256 tokens con truncación; batch size de 16 por dispositivo; learning rate de 2e-5 con warmup lineal del 10 %; 3 épocas con selección del mejor checkpoint por accuracy en evaluación; y evaluación final sobre el split `test` (25.000 reseñas) con métrica de accuracy. No se menciona uso de RLHF, DPO ni ninguna innovación técnica adicional más allá del propio proceso de destilación del modelo base. El script `train.py` del repositorio implementa el pipeline completo, incluyendo logging a un dashboard de Trackio y el push del modelo al repositorio.

## Capacidades

- Clasificación binaria de sentimiento en reseñas de cine en inglés (etiquetas `neg` / `pos`).
- Procesamiento de textos de hasta 256 tokens; las reseñas más largas se truncan.
- No soporta generación de texto.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo de pensamiento (thinking mode), visión ni audio.
- Capacidad multilingüe no documentada; el modelo base está orientado a inglés.

## Casos de uso

- Análisis de opiniones en inglés sobre productos o contenido audiovisual: el modelo clasifica reseñas como positivas o negativas, adecuado para volúmenes altos gracias al reducido coste computacional de DistilBERT.
- Moderación o priorización de reseñas: permite enrutar automáticamente las reseñas negativas a un equipo de atención al cliente, siempre que el texto no supere los 256 tokens.
- Etiquetado de datasets de sentimiento: útil como anotador automático para preetiquetar corpus en inglés antes de una revisión humana.
- Reproducción de experimentos de fine-tuning: el repositorio incluye `train.py` y la receta completa, por lo que sirve como plantilla educativa para pipelines de clasificación con Hugging Face Transformers.
- Evaluación comparativa de infraestructura de entrenamiento: al ser un artefacto generado por ML Intern, permite validar pipelines de entrenamiento y despliegue en entornos de CI.
- Filtrado de retroalimentación en aplicaciones de soporte: clasificación rápida de comentarios de usuarios en inglés para disparar alertas cuando el sentimiento es negativo.
- No es adecuado para análisis de sentimiento en castellano ni para documentos largos, dado el límite de 256 tokens y el sesgo hacia el inglés del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card define la evaluación como accuracy sobre el split `test` de IMDB, pero no reporta el valor obtenido, y los pesos no están publicados, por lo que no es posible verificarlo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un modelo de ~66 millones de parámetros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o incluso CPU son suficientes para inferencia.
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en CPU para lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers, pipeline de `text-classification`, ONNX Runtime y TorchScript; no se documentan opciones con vLLM, llama.cpp u Ollama, que no aplican a un encoder de clasificación.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| Este modelo | ~66 M | 256 tokens | Clasificación de sentimiento (IMDB) | Apache 2.0 | No publicados |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~67 M | 512 tokens | Clasificación de sentimiento (SST-2) | Apache 2.0 | Públicos |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` | ~125 M | 512 tokens | Clasificación de sentimiento (Twitter) | No disponible en la información | Públicos |
| `textattack/bert-base-uncased-imdb` | ~110 M | 512 tokens | Clasificación de sentimiento (IMDB) | No disponible en la información | Públicos |

La comparativa se limita a modelos de la misma familia y tarea; los datos de los alternativos no provienen de la información proporcionada y deben verificarse en sus respectivas model cards antes de usarse en producción.

## Limitaciones y advertencias

- Los pesos no están publicados en el repositorio: no es posible cargar el modelo ni ejecutar inferencia directamente desde este ID.
- El modelo solo está entrenado para clasificación binaria de sentimiento; no genera texto ni sigue instrucciones.
- Límite de 256 tokens: reseñas o documentos más largos se truncan, lo que puede perder información relevante en textos extensos.
- Orientado a inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de sesgo heredado del corpus IMDB (reseñas de cine) y del modelo base; no se documentan análisis de sesgo.
- Riesgo de alucinación no aplica en sentido estricto por ser un clasificador, pero sí de clasificaciones erróneas en dominios distintos al de entrenamiento.
- Uso comercial permitido por la licencia Apache 2.0, pero la ausencia de pesos y de métricas publicadas impide validar su calidad antes de desplegarlo.
- Repositorio de evaluación interna: su ID y su origen (`ml-intern-internal`) sugieren que no está pensado para distribución pública ni para soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-imdb-three-artifacts-c1cc35-r0
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Paper del dataset (Maas et al., ACL 2011): https://aclanthology.org/P11-1015/
- Dashboard de entrenamiento (Trackio): https://huggingface.co/spaces/GuillaumeSalouHF/imdb-sentiment-classifier-trackio
- ML Intern: https://hf.co/chat?mode=ml-intern
