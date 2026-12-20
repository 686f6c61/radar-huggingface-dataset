# EapenV/Sentiment_analysis_finetuning

## Resumen
`EapenV/Sentiment_analysis_finetuning` es un modelo de clasificación de texto obtenido mediante fine-tuning de `distilbert-base-uncased`, una variante destilada de BERT con 66.955.010 parámetros. El modelo está pensado para tareas de análisis de sentimiento y clasificación binaria o multiclase de textos cortos en inglés, aunque la model card no especifica el número de etiquetas ni el dataset empleado.

El autor (EapenV) lo publica bajo licencia Apache 2.0 con pesos en formato safetensors y compatibilidad con la librería `transformers` y con `text-embeddings-inference`. Su relevancia práctica es limitada: se trata de un experimento de fine-tuning con métricas modestas (accuracy 0,8733 y F1 0,8782 sobre un conjunto de evaluación no documentado) y sin información sobre los datos de entrenamiento, por lo que debe tratarse como un modelo de demostración más que como un componente listo para producción.

Al estar basado en DistilBERT, hereda una arquitectura transformer encoder de 6 capas con una longitud de contexto típica de 512 tokens, lo que lo hace muy ligero y apto para inferencia en CPU o GPU de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (DistilBERT base admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es `uncased` en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66,9 millones de parámetros obtenido por destilación de BERT-base. Sobre esa base se ha realizado un fine-tuning supervisado para clasificación de texto (`text-classification`) con los siguientes hiperparámetros declarados en la model card: learning rate 2e-05, batch size de entrenamiento y evaluación de 16, semilla 42, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal y 2 épocas. El framework utilizado fue Transformers 5.24.1 con PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3.

No se documenta el dataset de entrenamiento ("unknown dataset" en la model card), ni el número de tokens procesados, ni si hubo técnicas de regularización o aumento de datos. Tampoco se indica ninguna innovación técnica adicional: es un fine-tuning estándar con `Trainer` de Hugging Face, marcado con la etiqueta `generated_from_trainer`.

## Capacidades
- Clasificación de texto (`pipeline: text-classification`), orientada a análisis de sentimiento.
- Generación de etiquetas de sentimiento sobre textos cortos en inglés (el modelo base es `uncased`).
- Integración directa con la librería `transformers` y con `text-embeddings-inference`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento.

## Casos de uso
- Análisis de sentimiento en reseñas de productos: el modelo puede clasificar reseñas breves en inglés en lotes de 16 o más, aprovechando su bajo coste computacional para procesar volúmenes altos en CPU.
- Monitorización de redes sociales: clasificación de publicaciones cortas para detectar polaridad, siempre que el texto esté en inglés y no supere la longitud de contexto de DistilBERT.
- Filtrado de comentarios en plataformas: uso como primera etapa de un pipeline para marcar comentarios negativos que requieran revisión humana.
- Clasificación de tickets de soporte: etiquetado automático de quejas frente a felicitaciones como señal auxiliar en un sistema de enrutamiento.
- Análisis de encuestas abiertas: procesamiento por lotes de respuestas cortas para agregar sentimiento a nivel de pregunta.
- Prototipado de pipelines de NLP: base de comparación para experimentos de fine-tuning en clasificación de texto, dado su reducido tamaño y su licencia permisiva.
- Investigación académica: punto de partida para reproducir experimentos de destilación y fine-tuning con presupuesto computacional mínimo.

## Benchmarks y rendimiento
La model card declara resultados sobre un conjunto de evaluación no documentado:

| Metrica | Valor |
|---|---|
| Loss | 0,3455 |
| Accuracy | 0,8733 |
| F1 | 0,8782 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, SST-2, etc.) en la información disponible. El `model-index` aparece vacío (`results: []`), por lo que no hay comparación oficial con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en fp32 (66,9 M de parámetros); aproximadamente 250 MB en fp16.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es sobrada.
- Cabe en cualquier GPU consumer y en Raspberry Pi o entornos sin GPU.
- Opciones de despliegue: `transformers` (pipeline de text-classification), `text-embeddings-inference`, endpoints de Hugging Face. No se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| EapenV/Sentiment_analysis_finetuning | 66,9 M | no disponible (512 típico en DistilBERT) | Apache 2.0 | Fine-tuning sin dataset documentado; accuracy 0,8733 en eval propio |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 tokens | Apache 2.0 | Fine-tuning estándar sobre SST-2, ampliamente usado y con métricas públicas |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125 M | 512 tokens | MIT | Basado en RoBERTa, entrenado en Twitter; mayor tamaño y mejor cobertura de dominio social |
| bert-base-uncased | 110 M | 512 tokens | Apache 2.0 | Modelo base sin fine-tuning; no es directamente comparable en tarea |

La comparativa se basa en características conocidas de los modelos alternativos; no se dispone de una evaluación cruzada en el mismo conjunto de datos.

## Limitaciones y advertencias
- El dataset de entrenamiento y evaluación no está documentado ("unknown dataset"), por lo que las métricas declaradas no son reproducibles ni comparables de forma fiable.
- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"), lo que indica que el autor no ha validado la documentación.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero sí existe riesgo de clasificaciones erróneas fuera de la distribución de entrenamiento.
- El modelo base es `uncased` en inglés; no hay evidencia de soporte multilingüe.
- La longitud de contexto no está declarada explícitamente; se asume la de DistilBERT (512 tokens).
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre el dataset de entrenamiento impide verificar la procedencia de los datos y posibles restricciones derivadas.
- No se recomienda su uso en producción sin una evaluación propia sobre el dominio objetivo.
- El número de descargas (68) y de likes (0) sugiere que el modelo no ha sido validado por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/EapenV/Sentiment_analysis_finetuning
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
