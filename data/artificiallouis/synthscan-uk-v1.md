# artificiallouis/SYNTHSCAN-UK-v1

## Resumen

SYNTHSCAN-UK-v1 es un modelo de clasificación de texto en inglés para la detección de texto generado por IA, publicado por el usuario artificiallouis en Hugging Face. Se basa en FacebookAI/xlm-roberta-base, un transformer encoder multilingüe de unos 278 millones de parámetros y ventana de contexto de 512 tokens, ajustado mediante fine-tuning para una tarea de clasificación binaria o multiclase orientada a discriminar texto humano de texto sintético.

El modelo está marcado explícitamente con el tag `deprecated` y su acceso es restringido (gated), requiriendo aceptar condiciones en Hugging Face antes de descargarlo. Su licencia es una licencia propia denominada "synthscan-research", que no figura entre las licencias estándar de código abierto, por lo que su uso comercial queda sujeto a las condiciones del autor. Con 0 descargas y 0 likes en el momento de la consulta, se trata de una publicación experimental de escasa adopción.

La relevancia de este modelo es limitada: aparece en un contexto donde la detección de contenido sintético es una necesidad creciente en medios, educación y plataformas, pero el estado de deprecación, el acceso restringido y la ausencia de documentación pública de rendimiento lo convierten en una referencia histórica o de investigación más que en una herramienta lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de FacebookAI/xlm-roberta-base) |
| Parametros totales | 278 millones (heredados de xlm-roberta-base; no se detalla en la información proporcionada) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (máximo estándar de xlm-roberta-base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (tag `en`) |
| Licencia | synthscan-research (licencia propia del autor, categoría `other`) |
| Formato de pesos | safetensors, PyTorch |
| Pipeline | text-classification |
| Tamano del repositorio | 0,1 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un encoder basado en RoBERTa entrenado con enmascaramiento de lenguaje sobre 100 idiomas, con 278 millones de parámetros y una ventana máxima de 512 tokens. Sobre esa base se ha realizado un fine-tuning para una tarea de clasificación de texto en inglés, previsiblemente orientada a la detección de texto generado por IA, según los tags `ai-text-detection` y `synthscan`.

No se ha publicado en la información disponible el volumen de datos de entrenamiento, la composición del dataset, la técnica de ajuste (supervisión pura, preferencia, etc.) ni innovaciones técnicas concretas. Tampoco se documentan procesos de RLHF o DPO, algo esperable en un clasificador y no en un modelo generativo. El tag `deprecated` sugiere que el autor ha retirado o sustituido el modelo, pero no se especifica el motivo.

## Capacidades

- Clasificación de texto en inglés mediante el pipeline `text-classification`.
- Detección de texto generado por IA (tag `ai-text-detection`).
- Salida de etiquetas de clasificación propias de la tarea de detección.
- No soporta generación de texto.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- Capacidades multilingües limitadas al inglés declarado (aunque el backbone xlm-roberta tenga preentrenamiento multilingüe).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Moderación de contenido en plataformas: usar el clasificador como filtro previo de fragmentos de hasta 512 tokens para señalar publicaciones potencialmente generadas por IA antes de la revisión humana.
- Verificación en medios de comunicación: aplicar el modelo a extractos breves de artículos o redes sociales para obtener una puntuación orientativa de autoría sintética en el flujo editorial.
- Investigación académica sobre detección: emplearlo como línea base (baseline) en experimentos comparativos de detección de texto generado en inglés, dado su origen en xlm-roberta-base y su licencia de investigación.
- Filtrado de datasets: clasificar muestras de conjuntos de datos en inglés para separar contenido humano de contenido sintético antes de reutilizarlos en entrenamiento.
- Análisis de foros y comentarios: procesar hilos de discusión en inglés por fragmentos de hasta 512 tokens para estimar la proporción de mensajes generados por IA en una comunidad.
- Evaluación educativa: como apoyo complementario en la revisión de trabajos escritos en inglés, siempre con supervisión humana dado el riesgo de falsos positivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,1 GB para 278 millones de parámetros; en fp16/bf16, aproximadamente 0,6 GB.
- Cabe holgadamente en cualquier GPU de consumo con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090), así como en CPU para lotes pequeños.
- GPU recomendadas para alto throughput: A100, H100, L40S o RTX 4090 para procesar grandes volúmenes de texto en lotes.
- Opciones de despliegue: PyTorch con `transformers` (pipeline `text-classification`), TorchServe, TGI (Text Generation Inference no aplica; para clasificación usar TEI, Text Embeddings Inference, o servidores propios), ONNX Runtime. No hay pesos GGUF publicados, por lo que llama.cpp y Ollama no son una vía directa sin conversión.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Acceso |
|---|---|---|---|---|---|
| SYNTHSCAN-UK-v1 | 278 M (base xlm-roberta) | 512 tokens | Detección de texto IA (clasificación) | synthscan-research (other) | Gated, deprecated |
| Modelos de detección tipo clasificadores RoBERTa/DistilBERT ajustados a detección de IA | 66-355 M | 512 tokens | Detección de texto IA | Variables (MIT, Apache, otras) | Público |
| Detectores basados en métricas estadísticas (p. ej. estilometría, perplejidad) | No aplica | Variable | Detección de texto IA | Variable | Público |

No se dispone de datos de rendimiento comparativo en la información proporcionada, por lo que la comparativa se limita a características estructurales.

## Limitaciones y advertencias

- Modelo marcado como `deprecated`: no debe introducirse en nuevos desarrollos productivos sin evaluar primero alternativas mantenidas.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede complicar la integración automatizada en pipelines CI/CD.
- Licencia "synthscan-research": no es una licencia estándar de código abierto; las condiciones concretas de uso comercial no están detalladas en la información disponible. Requiere revisión del acuerdo antes de cualquier uso comercial.
- Idioma limitado al inglés declarado; el comportamiento en castellano u otros idiomas no está documentado.
- Ventana de 512 tokens: no es adecuada para documentos largos sin fragmentación previa.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí existe riesgo de falsos positivos y falsos negativos al clasificar texto humano como sintético o viceversa, especialmente en textos no nativos, traducidos o muy editados.
- Sin benchmarks publicados ni documentación de entrenamiento: no es posible estimar su calidad de forma objetiva.
- Cero descargas y cero likes en el momento de la consulta, lo que apunta a una adopción nula y a ausencia de validación comunitaria.
- Sesgos desconocidos: no hay información sobre la composición del dataset de ajuste ni sobre el equilibrio de clases.

## Enlaces

- Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-UK-v1
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
