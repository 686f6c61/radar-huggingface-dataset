# MayankGupta063/movie-sentiment-distilbert-onnx

## Resumen

`MayankGupta063/movie-sentiment-distilbert-onnx` es un modelo de clasificación de sentimiento en películas derivado de DistilBERT y exportado al formato ONNX. Lo publica el usuario MayankGupta063 en Hugging Face, con un tamaño de repositorio de 0,3 GB, lo que es coherente con un DistilBERT base (unos 66 millones de parámetros) en precisión completa o mixta. El pipeline declarado no está disponible en la ficha, pero por el nombre y los tags (`distilbert`, `onnx`) se trata de un modelo de análisis de sentimiento orientado a textos de crítica cinematográfica.

Su relevancia práctica es acotada: no es un modelo de propósito general, sino un artefacto pequeño y desplegable en formato ONNX, pensado para inferencia ligera en CPU o en entornos con recursos limitados. La combinación de DistilBERT (destilado de BERT, aproximadamente un 40 % menos de parámetros y unas dos veces más rápido que BERT base) con ONNX Runtime permite integrarlo en servicios de clasificación binaria o multiclase de reseñas sin necesidad de GPU.

La información pública disponible es mínima: 27 descargas, 0 likes, sin licencia declarada, sin idiomas declarados y sin pipeline especificado. Cualquier evaluación seria de este modelo exige inspeccionar el repositorio (archivos ONNX, tokenizer y configuración) y validar su comportamiento sobre un conjunto de prueba propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo DistilBERT (destilado de BERT base) |
| Parametros totales | No disponible en la ficha; por arquitectura DistilBERT base se estiman ~66 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; DistilBERT base admite 512 tokens como máximo |
| Tipos de cuantizacion | No disponible (el repo contiene pesos ONNX; la cuantizacion ONNX Runtime es posible a posteriori) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | ONNX (según tag `onnx`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es DistilBERT, un encoder transformer de 6 capas obtenido por destilación de conocimiento de BERT base (12 capas, 768 dimensiones ocultas). DistilBERT conserva aproximadamente el 97 % del rendimiento de BERT base en tareas de comprensión con alrededor del 60 % de los parámetros y un coste de inferencia menor. El artefacto publicado está exportado a ONNX, formato de grafo portable que permite ejecutar el modelo con ONNX Runtime en CPU, GPU o aceleradores especializados.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, el procedimiento de ajuste fino (fine-tuning) sobre la tarea de sentimiento ni si se aplicó alguna técnica de regularización o calibración. Tampoco consta si el ajuste se hizo sobre un corpus de críticas de cine etiquetadas (por ejemplo, IMDB o SST) o sobre un conjunto propio. El nombre del repositorio sugiere una tarea de análisis de sentimiento en dominio cinematográfico, pero no hay documentación que lo confirme.

## Capacidades

- Clasificación de sentimiento sobre textos en el dominio de reseñas de películas (polaridad positiva/negativa o categorías similares, según la cabeza de clasificación).
- Inferencia en formato ONNX, ejecutable con ONNX Runtime en CPU y GPU.
- Procesamiento de secuencias de hasta 512 tokens (límite típico de DistilBERT), adecuado para críticas y reseñas de longitud media.
- No consta soporte de tool calling, function calling ni razonamiento multi-paso.
- No consta soporte multilingüe declarado; el modelo base DistilBERT es predominantemente inglés.
- No consta modo de razonamiento extendido, visión, audio ni capacidades de agente.

## Casos de uso

- Análisis de reseñas de películas en plataformas: clasificar automáticamente críticas de usuarios en positivas o negativas para agregar puntuaciones de satisfacción y alimentar sistemas de recomendación.
- Moderación y curación de contenido: filtrar opiniones extremadamente negativas o detectar reseñas con sentimiento hostil antes de su publicación en foros o secciones de comentarios.
- Monitorización de reputación de estrenos: procesar en lote reseñas de prensa y redes sociales para medir la recepción de una película en las primeras 48 horas.
- Clasificación en pipelines de bajo coste: al ser un modelo ONNX de ~0,3 GB, puede desplegarse en contenedores ligeros o funciones serverless con CPU, sin GPU, para clasificar miles de textos por segundo.
- Etiquetado de datasets: generar etiquetas preliminares de sentimiento sobre corpus de críticas para entrenar o validar modelos más grandes, usando este DistilBERT como anotador débil.
- Integración en aplicaciones móviles o de borde: la exportación ONNX permite ejecutar el modelo en dispositivos con recursos limitados mediante ONNX Runtime Mobile, por ejemplo en una app de cine que resume el tono de las reseñas de una película.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, un DistilBERT base en FP32 ocupa aproximadamente 250-300 MB de memoria, y en FP16 alrededor de 130-150 MB, más el overhead de activaciones y del runtime.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se requiere A100 ni H100. Una RTX 4090 o una T4 están sobredimensionadas para este modelo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1050 en adelante) e incluso en iGPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), ONNX Runtime Mobile, Triton Inference Server con backend ONNX, o conversión a otros formatos si se dispone del tokenizer y la configuración.
- Latencia y throughput estimados: no disponible en la información proporcionada; para un DistilBERT base en CPU moderna se espera del orden de milisegundos por secuencia corta, pero no hay mediciones publicadas para este artefacto concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MayankGupta063/movie-sentiment-distilbert-onnx | ~66 M (estimado) | 512 tokens (DistilBERT) | Sentimiento en reseñas de cine | No disponible | Hugging Face, formato ONNX |
| distilbert-base-uncased-finetuned-sst-2-english | ~66 M | 512 tokens | Sentimiento binario en inglés | Apache 2.0 | Hugging Face, formato PyTorch/safetensors |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125 M | 512 tokens | Sentimiento en redes sociales | No disponible (verificar) | Hugging Face, formato PyTorch |
| nlptown/bert-base-multilingual-uncased-sentiment | ~110 M | 512 tokens | Sentimiento multilingüe (1-5 estrellas) | No disponible (verificar) | Hugging Face, formato PyTorch |

La comparativa es aproximada: los modelos alternativos son referencias habituales de la categoría, pero no se dispone de métricas de este artefacto concreto para comparar rendimiento numéricamente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de DistilBERT entrenado sobre corpus web en inglés, es previsible sesgo de dominio y de idioma.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí riesgo de clasificaciones erróneas en textos ambiguos, sarcásticos o fuera del dominio cinematográfico.
- Limitaciones de contexto o idioma: ventana máxima típica de 512 tokens; el modelo base es inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Restricciones de licencia: la licencia no está declarada en la ficha, lo que impide asumir uso comercial sin verificar los términos en el repositorio o contactar con el autor.
- Caveats para producción: no hay model card, ni métricas, ni pipeline declarado; antes de usarlo en producción conviene validar la cabeza de clasificación, el tokenizer asociado y el etiquetado de salida, y evaluar sobre un conjunto de prueba propio. El número de descargas (27) y la ausencia de likes sugieren un artefacto poco contrastado.

## Enlaces

- Hugging Face: https://huggingface.co/MayankGupta063/movie-sentiment-distilbert-onnx
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
