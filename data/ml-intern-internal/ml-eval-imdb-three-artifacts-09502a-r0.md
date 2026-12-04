# ml-intern-internal/ml-eval-imdb-three-artifacts-09502a-r0

## Resumen

El modelo `ml-eval-imdb-three-artifacts-09502a-r0`, publicado por la organizacion `ml-intern-internal`, es un clasificador binario de sentimiento en resenas de cine. Se construye mediante fine-tuning de `distilbert-base-uncased` (67 millones de parametros) sobre el split de entrenamiento del dataset `stanfordnlp/imdb`, con una cabeza de clasificacion inicializada desde cero. La tarea es asignar una etiqueta positiva o negativa a cada resena, un problema clasico de analisis de sentimiento a nivel de documento.

El aspecto mas relevante de esta publicacion es su estado: la model card indica explicitamente que el modelo **no ha sido entrenado todavia**. El repositorio contiene la configuracion de entrenamiento y los scripts listos para ejecutar, pero los pesos publicados no reflejan un proceso de fine-tuning completado. El autor estima que, al terminar el entrenamiento con la configuracion descrita, se alcanzaria en torno a un 92-93 % de exactitud y F1 sobre el split de test, un valor tipico para DistilBERT en IMDB.

Por tanto, se trata de un artefacto de evaluacion y reproducibilidad dentro del ecosistema ML Intern, no de un modelo listo para produccion. Su interes es metodologico: documenta de forma completa el pipeline de entrenamiento (dataset, hiperparametros, metricas, logging con Trackio) y permite reproducir el experimento con dos comandos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), 6 capas, cabeza de clasificacion binaria |
| Parametros totales | 67 millones (modelo base); cabeza de clasificacion entrenada desde cero |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncacion en resenas mas largas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo base entrenado en ingles; el dataset IMDB es en ingles) |
| Licencia | other |
| Formato de pesos | no disponible (el repositorio usa el formato estandar de `transformers`; no se confirma safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder tipo DistilBERT, una version destilada de BERT con 6 capas y 67 millones de parametros, sobre la que se anade una cabeza de clasificacion lineal para dos clases (positivo/negativo). La cabeza se inicializa desde cero y se entrena junto con el encoder durante el fine-tuning.

La configuracion de entrenamiento documentada es la siguiente: dataset `stanfordnlp/imdb`, split `plain_text/train` con 25 000 filas para entrenamiento y `plain_text/test` con 25 000 filas para evaluacion; longitud de secuencia de 512 tokens con truncacion; batch de 16 por dispositivo; 2 epocas; tasa de aprendizaje 2e-5; warmup ratio 0.06; weight decay 0.01. Las metricas registradas son exactitud y F1 sobre el split de test, con logging en Trackio (proyecto `imdb-sentiment-classifier`). No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo esperable en un clasificador. Tampoco se especifica el numero total de tokens procesados ni la composicion exacta del dataset mas alla de su origen.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto en ingles, orientada a resenas de cine de hasta 512 tokens.
- Analisis de sentimiento a nivel de documento, no a nivel de aspecto ni de frase.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un modelo discriminativo, no generativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el modelo base es `uncased` en ingles y el dataset es en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de resenas de cine en pipelines de moderacion o analisis: dado que el modelo se entrena especificamente sobre IMDB, es adecuado para etiquetar resenas de peliculas como positivas o negativas con una ventana de 512 tokens que cubre la mayoria de resenas del dataset.
- Analisis de sentimiento en encuestas de satisfaccion sobre productos culturales: se puede aplicar a textos de hasta 512 tokens en ingles para obtener una etiqueta binaria agregable en dashboards.
- Filtrado previo en sistemas de recomendacion: usar la etiqueta de sentimiento como senal adicional para ordenar o descartar resenas antes de un modelo mas costoso.
- Reproduccion de experimentos academicos: el repositorio incluye `train.py` y `smoke.py` para reproducir el fine-tuning completo o una pre-flight de 2 minutos sobre un subconjunto, util para validar pipelines de entrenamiento.
- Base para fine-tuning sobre dominios propios: al ser un DistilBERT pequeno, se puede reentrenar sobre resenas etiquetadas de otro dominio (libros, series, restaurantes) con coste computacional bajo.
- Evaluacion comparativa de tecnicas de clasificacion: sirve como linea base de referencia (92-93 % de exactitud esperada) frente a modelos mas grandes o enfoques alternativos en tareas de sentimiento binario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo no ha sido entrenado todavia y que las cifras de evaluacion se anadiran cuando finalice el entrenamiento. El autor estima, sin confirmacion empirica, en torno a un 92-93 % de exactitud y F1 sobre el split de test de IMDB.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (67 millones de parametros, aproximadamente 268 MB en fp32); en fp16 en torno a 134 MB, sin contar activaciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso CPU son viables para inferencia.
- Cabe en cualquier GPU consumer y en CPU para lotes pequenos; el cuello de botella en produccion seria el throughput, no la memoria.
- Opciones de despliegue: `transformers` con PyTorch, ONNX Runtime, o exportacion a otros runtimes. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ml-eval-imdb-three-artifacts-09502a-r0` | 67 M | 512 tokens | Clasificacion de sentimiento binaria | other | Repositorio publico, sin pesos entrenados |
| `distilbert-base-uncased-finetuned-sst-2-english` | 67 M | 512 tokens | Clasificacion de sentimiento binaria | Apache 2.0 | Publico, pesos entrenados |
| `bert-base-uncased` (fine-tuned en IMDB) | 110 M | 512 tokens | Clasificacion de sentimiento binaria | Apache 2.0 | Publico, requiere fine-tuning |
| `roberta-base` (fine-tuned en IMDB) | 125 M | 512 tokens | Clasificacion de sentimiento binaria | MIT | Publico, requiere fine-tuning |

La comparativa se basa en caracteristicas conocidas de los modelos alternativos; no se dispone de resultados de benchmarks del modelo evaluado para comparar rendimiento numerico.

## Limitaciones y advertencias

- El modelo **no ha sido entrenado**: los pesos publicados no reflejan un proceso de fine-tuning completado. No debe usarse en produccion en su estado actual.
- Las cifras de exactitud y F1 (92-93 %) son una estimacion del autor, no un resultado medido.
- Entrenado exclusivamente sobre resenas de cine en ingles; el rendimiento en otros dominios o idiomas no esta validado y probablemente sea deficiente.
- Ventana de 512 tokens con truncacion: resenas mas largas pierden informacion, lo que puede sesgar la clasificacion.
- Riesgo de sesgo heredado del corpus IMDB y del modelo base `distilbert-base-uncased`, que puede reflejar sesgos de genero, raza o culturales presentes en los datos de entrenamiento originales.
- Riesgo de alucinacion no aplica en sentido estricto (modelo discriminativo), pero si de clasificaciones erroneas en textos ambiguos, sarcasticos o fuera de dominio.
- Licencia `other`: no se especifican los terminos exactos de uso comercial; es necesario consultar al autor antes de un uso en produccion.
- Idiomas soportados no documentados; asumir solo ingles.
- El repositorio no confirma el formato de pesos ni incluye informacion sobre cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-imdb-three-artifacts-09502a-r0
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Dashboard de entrenamiento (Trackio): https://huggingface.co/spaces/GuillaumeSalouHF/imdb-sentiment-classifier-trackio
- Demo Space: https://huggingface.co/spaces/ml-intern-internal/ml-eval-imdb-three-artifacts-09502a-r0-demo
- ML Intern: https://hf.co/chat?mode=ml-intern
