# Manuel2839/finetuning-sentiment-model-hw4

## Resumen

`finetuning-sentiment-model-hw4` es un modelo de clasificación de sentimiento obtenido mediante ajuste fino (fine-tuning) de `distilbert-base-uncased`, la variante destilada de BERT desarrollada por Hugging Face. Lo publica el usuario Manuel2839 en Hugging Face y está pensado para tareas de análisis de sentimiento sobre texto en inglés, aunque la model card no especifica el conjunto de datos de entrenamiento ni el número exacto de clases.

Se trata de un modelo encoder-only de tipo transformer, con 66.955.010 parámetros totales, lo que lo sitúa en la gama ligera: es apto para inferencia en CPU y en GPUs de consumo con un coste computacional muy bajo. El autor declara métricas en el conjunto de evaluación (accuracy 0,8891, F1 0,8907, recall 0,9000, precision 0,8815 y loss 0,7781), si bien no se documenta la composición del dataset ni el esquema de etiquetas.

Su relevancia es práctica más que innovadora: sirve como ejemplo de pipeline de ajuste fino con `Trainer` de Transformers y como clasificador de sentimiento rápido y desplegable, aunque su documentación es mínima y su uso en producción exigiría validar previamente el dominio y las etiquetas. La licencia Apache 2.0 facilita su reutilización, incluso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, destilado de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (la arquitectura DistilBERT admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible vía herramientas externas) |
| Idiomas soportados | no disponible (modelo base entrenado principalmente en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `distilbert-base-uncased`, un transformer encoder-only de 6 capas obtenido por destilación de conocimiento a partir de BERT-base. DistilBERT reduce el número de capas y parámetros manteniendo una parte importante de las capacidades del modelo original, lo que se traduce en menor latencia y menor huella de memoria. Al ser uncased, el tokenizador normaliza el texto a minúsculas y elimina la distinción de mayúsculas, algo relevante para tareas de clasificación de sentimiento donde esa información rara vez es determinante.

El entrenamiento se realizó con el `Trainer` de Transformers 4.35.2 sobre PyTorch 2.1.0, con un learning rate de 1e-05, batch size de entrenamiento de 16, acumulación de gradientes de 4 pasos (batch efectivo de 64), semilla 42, optimizador Adam (betas 0,9 y 0,999, epsilon 1e-08), scheduler lineal y 2 épocas. No se documenta el dataset de entrenamiento, el número de tokens, la composición de las clases ni si hubo técnicas de aumento de datos. La model card no menciona RLHF, DPO ni ninguna innovación técnica adicional; es una cabecera de clasificación estándar sobre el encoder.

## Capacidades

- Clasificación de sentimiento sobre texto: el modelo devuelve una predicción de clase (presumiblemente binaria o multiclase, aunque el esquema no se documenta) a partir de una secuencia de entrada.
- Procesamiento de texto en inglés: hereda el vocabulario y el preentrenamiento de `distilbert-base-uncased`.
- Inferencia rápida y ligera: 66,9 millones de parámetros permiten ejecución en CPU con latencias de milisegundos por muestra.
- Integración con la librería Transformers: pipeline de clasificación de texto disponible mediante `AutoModelForSequenceClassification`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo thinking, visión, audio ni generación de texto libre.
- Capacidades multilingües: no documentadas; el modelo base está orientado al inglés.

## Casos de uso

- Análisis de opiniones de clientes: clasificar reseñas de productos o comentarios en inglés en positivas y negativas para alimentar dashboards de satisfacción; el modelo es lo bastante pequeño para procesar lotes grandes en CPU.
- Moderación de comentarios en foros: detectar tono negativo en publicaciones y priorizar la revisión humana, con un coste de inferencia mínimo por mensaje.
- Enrutamiento de tickets de soporte: etiquetar automáticamente el sentimiento de correos entrantes para dirigirlos a colas de atención prioritaria o estándar.
- Monitorización de redes sociales: analizar en tiempo casi real el sentimiento de menciones de marca en inglés, desplegando el modelo en un contenedor ligero junto al recolector de datos.
- Filtrado previo en pipelines de datos: descartar o etiquetar muestras negativas antes de un proceso de anotación más costoso, reduciendo el volumen que llega a revisores humanos.
- Prototipado y docencia: servir como ejemplo reproducible de ajuste fino con `Trainer` para experimentos de clasificación, dado su bajo requisito de hardware y su licencia permisiva.
- Clasificación por lotes en entornos sin GPU: procesar ficheros CSV de comentarios en un servidor modesto usando `pipeline("text-classification")` con PyTorch en CPU.

## Benchmarks y rendimiento

La model card declara resultados en el conjunto de evaluación, pero el `model-index` no incluye entradas de benchmarks estándar (MMLU, GLUE, etc.). Los únicos datos disponibles son las métricas de evaluación del autor:

| Metrica | Valor |
|---|---|
| Loss | 0,7781 |
| Accuracy | 0,8891 |
| Recall | 0,9000 |
| Precision | 0,8815 |
| F1 | 0,8907 |

No se han publicado resultados de benchmarks estandarizados ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 270 MB en FP32 (66,9 M de parámetros × 4 bytes), alrededor de 135 MB en FP16 y menos de 70 MB en int8.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona sin problemas en GTX 1650, RTX 3060, RTX 4090, A100 o H100, aunque el modelo no aprovecha la capacidad de estas últimas.
- Cabe holgadamente en GPU de consumo e incluso en CPU: es viable ejecutarlo en un portátil sin GPU dedicada.
- Opciones de despliegue: `transformers` con `pipeline`, TorchServe, FastAPI + PyTorch, ONNX Runtime, o exportación a GGUF para llama.cpp/Ollama si se convierte el encoder.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo, se esperan latencias de pocos milisegundos por muestra en GPU y de decenas de milisegundos en CPU, con throughput alto en lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| finetuning-sentiment-model-hw4 | 66,9 M | hasta 512 tokens (arquitectura) | Apache 2.0 | Ajuste fino de DistilBERT para sentimiento; métricas declaradas por el autor |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | hasta 512 tokens | Apache 2.0 | Clasificador de sentimiento oficial de Hugging Face sobre SST-2, ampliamente validado |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125 M | hasta 512 tokens | MIT | RoBERTa afinado para sentimiento en redes sociales, más grande y específico de dominio |
| bert-base-uncased (sin ajustar) | ~110 M | hasta 512 tokens | Apache 2.0 | Requiere ajuste fino para clasificación; sirve como referencia de arquitectura |

La comparación directa de rendimiento no es posible porque el modelo no publica resultados en benchmarks estandarizados que permitan contrastarlo con las alternativas.

## Limitaciones y advertencias

- La model card está generada automáticamente y deja sin documentar el dataset, el esquema de etiquetas y el dominio de aplicación, lo que impide conocer qué tipo de sentimiento clasifica exactamente.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas fuera del dominio de entrenamiento, que se desconoce.
- Sesgos potenciales heredados de `distilbert-base-uncased` y del corpus de ajuste no documentado; no se han realizado evaluaciones de sesgo.
- Limitación idiomática: el modelo base está orientado al inglés; su comportamiento en castellano u otros idiomas no está validado.
- Longitud de contexto limitada a 512 tokens por la arquitectura DistilBERT; textos más largos requieren truncamiento o segmentación.
- Las métricas declaradas (accuracy 0,8891, F1 0,8907) proceden de un conjunto de evaluación no descrito, por lo que no son directamente extrapolables a producción.
- Licencia Apache 2.0 permite uso comercial, pero al no documentarse el dataset de entrenamiento no puede garantizarse la ausencia de restricciones sobre los datos subyacentes.
- No apto para generación de texto, razonamiento, código ni tareas agénticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manuel2839/finetuning-sentiment-model-hw4
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentación de DistilBERT en Transformers: https://huggingface.co/docs/transformers/model_doc/distilbert
- Referencia de clasificación de sentimiento con DistilBERT: https://huggingface.co/distilbert-base-uncased-finetuned-sst-2-english
