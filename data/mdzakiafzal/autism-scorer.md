# MdZakiAfzal/autism-scorer

## Resumen

autism-scorer es un modelo de clasificación de texto derivado de RoBERTa-base, desarrollado por MdZakiAfzal, que asigna una puntuación de regresión entre 0 y 1 a un mensaje de una conversación según su grado de respeto hacia una persona autista. Un valor de 0 indica respeto y un valor de 1 indica una actitud muy irrespetuosa o capacitista (ableist). El modelo resuelve un problema concreto de moderación y análisis de discurso: detectar paternalismo, condescendencia y bajas expectativas hacia personas autistas en interacciones escritas.

Técnicamente es un ajuste fino de FacebookAI/roberta-base con 124,6 millones de parámetros, orientado a una tarea de regresión sobre la última línea de una conversación en formato `Nombre: texto`. El entrenamiento se realizó en dos fases: primero sobre el conjunto Don't Patronize Me! (DPM) y después sobre 60 conversaciones sintéticas de trabajo en grupo más 100 párrafos de DPM reproducidos.

Su relevancia es acotada pero específica: cubre una necesidad poco atendida en moderación de comunidades y análisis de sesgos capacitistas, aunque con un conjunto de entrenamiento muy pequeño y métricas de precisión moderadas que condicionan su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base), cabeza de clasificación para regresión |
| Parametros totales | 124.646.401 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens nativos de RoBERTa; el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | FacebookAI/roberta-base |
| Tarea | text-classification (regresión escalar 0-1) |
| Tamaño del repositorio | 0,5 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte de RoBERTa-base, un transformer encoder de 12 capas y 124 millones de parámetros, al que se le añade una cabeza de clasificación configurada para producir un logit escalar que se recorta al intervalo [0, 1]. La tokenización se realiza con `truncation_side="left"`, de modo que al truncar se conserva el final de la conversación, que es precisamente el mensaje que se puntúa.

El entrenamiento consta de dos etapas documentadas por el autor. En la primera se ajusta sobre el conjunto Don't Patronize Me! (DPM), usando la etiqueta dividida entre 4 como puntuación objetivo. En la segunda se añaden 60 conversaciones cortas de proyecto en grupo escritas específicamente para este modelo y 100 párrafos de DPM reproducidos. No se documenta el uso de RLHF, DPO ni datos de preferencias. El conjunto de entrenamiento es pequeño y en buena parte sintético, lo que constituye la principal limitación técnica del ajuste.

## Capacidades

- Puntuación de regresión de respeto/capacitismo en un mensaje concreto de una conversación (el último de la entrada).
- Procesamiento de conversaciones multi-turno en formato `Nombre: texto`, una línea por mensaje.
- Detección de paternalismo y bajas expectativas hacia personas autistas.
- Análisis de discurso en inglés.
- No soporta tool calling ni function calling.
- No está orientado a agentes ni a razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Moderación de comunidades y foros: el modelo puede puntuar automáticamente mensajes dirigidos a usuarios autistas y marcar para revisión aquellos con puntuaciones altas, ayudando a los equipos de moderación a priorizar casos de condescendencia o capacitismo.
- Análisis de sesgos en corpus: investigadores pueden aplicar el modelo sobre grandes volúmenes de texto para cuantificar la prevalencia de actitudes capacitistas en foros, redes o documentación interna.
- Formación y concienciación: una organización puede usar las puntuaciones para ilustrar ejemplos reales de lenguaje paternalista en talleres de diversidad, con la cautela de revisar manualmente los casos límite.
- Auditoría de asistentes conversacionales: evaluar si las respuestas de un chatbot a usuarios autistas contienen formulaciones condescendientes antes de desplegarlo.
- Investigación en lingüística computacional: estudiar patrones de paternalismo en diálogos de trabajo en grupo o entornos colaborativos.
- Filtrado previo en pipelines de anotación: usar la puntuación como señal de triaje para reducir el volumen que los anotadores humanos deben revisar, dado el MAE aproximado de 0,10 en conversaciones no vistas.

## Benchmarks y rendimiento

| Metrica | Tras paso 1 | Tras paso 2 |
|---|---|---|
| DPM test AUC | 0,935 | 0,917 |
| DPM test F1 | 0,575 | 0,437 |
| MAE en 8 conversaciones no vistas | no disponible | ~0,10 |

El autor no publica comparaciones con otros modelos. Los datos muestran que la segunda fase de entrenamiento mejora ligeramente el error absoluto en conversaciones nuevas pero degrada el AUC y el F1 sobre el conjunto de test de DPM, lo que sugiere un cierto sobreajuste al conjunto sintético.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,5 GB; en fp16, aproximadamente 0,25 GB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1060, RTX 3060, RTX 4090 y superiores.
- También puede ejecutarse en CPU para volúmenes moderados, dado el reducido tamaño del modelo.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, y conversión a GGUF para llama.cpp u Ollama si se desea.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autism-scorer | 124,6 M | 512 tokens | Regresión de capacitismo (0-1) | no disponible | Hugging Face |
| roberta-base (base) | 125 M | 512 tokens | Masked LM / clasificación general | MIT (según el modelo original) | Hugging Face |
| Modelos de moderación de toxicidad (p. ej. Detoxify) | variable | variable | Clasificación de toxicidad | variable | Hugging Face |

No se dispone de comparaciones directas publicadas con otros modelos especializados en capacitismo hacia personas autistas; la categoría específica no tiene alternativas documentadas en la información disponible.

## Limitaciones y advertencias

- Conjunto de entrenamiento pequeño y en gran parte sintético, lo que limita la generalización.
- Los casos sutiles (bajas expectativas expresadas con suavidad) reciben puntuaciones demasiado bajas, según el propio autor.
- El autor recomienda usar nombres reales de hablantes en lugar de "AI" en el formato de entrada.
- El modelo solo funciona en inglés.
- Riesgo de alucinación y de falsos positivos/negativos en la puntuación; no debe usarse como único criterio para sancionar o moderar sin revisión humana.
- Sesgos potenciales derivados de los datos de entrenamiento (DPM y conversaciones sintéticas), no cuantificados por el autor.
- Licencia no especificada: no se puede confirmar la legalidad del uso comercial sin consultar al autor.
- El modelo tiene 0 descargas y 0 likes, sin validación externa de la comunidad.
- No apto para diagnóstico clínico ni para evaluar a personas; su única función es puntuar el tono de un mensaje.

## Enlaces

- Hugging Face: https://huggingface.co/MdZakiAfzal/autism-scorer
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset Don't Patronize Me! (referenciado en la model card, sin enlace directo en la información disponible)
