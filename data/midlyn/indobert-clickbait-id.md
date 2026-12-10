# midlyn/indobert-clickbait-id

## Resumen

`midlyn/indobert-clickbait-id` es un modelo de clasificación de texto en indonesio obtenido por fine-tuning del checkpoint `indobenchmark/indobert-base-p1` (familia BERT, 124,4 millones de parámetros). Su tarea es la detección binaria de titulares de noticias con clickbait frente a titulares informativos convencionales, etiquetas `clickbait` y `non-clickbait`. El autor lo publica como parte de un trabajo de fin de carrera (skripsi) y el modelo se ha entrenado sobre el dataset CLICK-ID.

El modelo resuelve un problema acotado y bien definido: filtrar o marcar titulares sensacionalistas en agregadores de noticias, sistemas de recomendación y herramientas de verificación. No es un modelo generativo ni un asistente conversacional; es un clasificador de secuencias con una ventana máxima de 64 tokens, suficiente para titulares pero insuficiente para cuerpos de artículo completos.

Su relevancia es limitada y muy específica: cubre el indonesio, un idioma con poca cobertura en modelos de clasificación especializados, y ofrece un punto de partida reproducible para tareas de moderación de contenido. Con 20 descargas y sin likes en el momento de la consulta, es un artefacto de investigación, no un modelo de producción consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (IndoBERT base p1) |
| Parametros totales | 124.442.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (max length de entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantizacion dinamica estandar de PyTorch) |
| Idiomas soportados | indonesio (id) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | indobenchmark/indobert-base-p1 |
| Tamano del repositorio | 1,0 GB |
| Fecha de creacion | 2026-10-18 |
| Ultima actualizacion | 2026-11-02 |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT estándar de 12 capas con atención bidireccional completa, heredado de IndoBERT base p1, que a su vez se preentrenó sobre corpus indonesios (Wikipedia, noticias, medios sociales). El fine-tuning añade una cabeza de clasificación sobre el token `[CLS]` con dos salidas, entrenada con entropía cruzada para la tarea binaria de clickbait.

El entrenamiento se realizó sobre el dataset CLICK-ID, con titulares etiquetados por anotadores humanos. El autor advierte explícitamente de que los anotadores no siempre coinciden, por lo que las etiquetas contienen ruido inherente. La longitud máxima se fija en 64 tokens, coherente con la naturaleza corta de los titulares. No se documentan en la información disponible el número de ejemplos de entrenamiento, la composición exacta del dataset, el uso de técnicas de regularización, ni si hubo ajuste fino adicional con DPO o RLHF (no aplicable en un clasificador). Tampoco se detalla la estrategia de división train/validation/test más allá del tamaño del conjunto de test.

## Capacidades

- Clasificación binaria de titulares en indonesio: `clickbait` frente a `non-clickbait`.
- Procesamiento de secuencias de hasta 64 tokens, adecuado para titulares y frases cortas.
- Salida de logits y probabilidades por clase, integrable en pipelines de `transformers`.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints compatibles (`endpoints_compatible`), lo que permite desplegarlo como servicio HTTP.
- No soporta generación de texto, razonamiento multi-paso, tool calling ni function calling.
- No tiene capacidades multimodales (sin visión ni audio).
- No es un modelo multilingüe: está entrenado y evaluado únicamente en indonesio.

## Casos de uso

- Filtrado de titulares en agregadores de noticias: el clasificador puntúa cada titular entrante y permite degradar o marcar los que superan un umbral de probabilidad de clickbait. La ventana de 64 tokens encaja con la longitud típica de un titular.
- Moderación de contenido en foros y portales indonesios: integrado como paso previo a la publicación, bloquea o revisa titulares sensacionalistas antes de que lleguen a los lectores.
- Señal auxiliar en sistemas de recomendación: la probabilidad de clickbait puede usarse como característica para penalizar contenido de baja calidad informativa y reducir la amplificación de titulares engañosos.
- Investigación en periodismo computacional: sirve como línea base reproducible para estudiar la prevalencia de clickbait en corpus de noticias indonesias y comparar con clasificadores alternativos.
- Enriquecimiento de datasets: etiquetado automático de grandes volúmenes de titulares para construir corpus anotados que después se revisan manualmente.
- Detección de discrepancia titular-cuerpo (con matices): aunque el modelo solo ve el titular, su salida puede combinarse con un segundo clasificador sobre el cuerpo del artículo para detectar piezas donde el titular promete más de lo que el texto entrega.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Accuracy | 0,8255 | Test CLICK-ID (1.496 titulares) |
| F1 macro | 0,8214 | Test CLICK-ID (1.496 titulares) |

No se han publicado resultados comparativos con otros modelos en la información disponible. Las cifras proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (124,4 M de parámetros) más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB.
- VRAM estimada con cuantización dinámica int8: en torno a 0,15-0,2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, T4 o superiores funcionan sin problema. Para lotes grandes, A100 o H100 aportan throughput, no capacidad.
- Cabe holgadamente en GPU de consumo e incluso en CPU para inferencia de baja concurrencia.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (TEI), TorchServe, FastAPI con ONNX Runtime, o servicios de inferencia compatibles con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos por titular en GPU moderna, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| midlyn/indobert-clickbait-id | 124,4 M | 64 tokens | Clasificación clickbait (indonesio) | no disponible | Hugging Face, 20 descargas |
| indobenchmark/indobert-base-p1 | ~124 M | 512 tokens | Modelo base general (indonesio) | no disponible en la información | Hugging Face, ampliamente usado |
| Modelos BERT multilingües (p. ej. bert-base-multilingual-cased) | ~178 M | 512 tokens | Clasificación genérica multilingüe | Apache 2.0 (habitual) | Hugging Face |

La comparación directa con alternativas específicas de detección de clickbait en indonesio no está disponible en la información proporcionada. Frente al modelo base IndoBERT, este checkpoint está especializado y limitado a 64 tokens, lo que reduce su flexibilidad pero concentra el rendimiento en la tarea concreta. Frente a un BERT multilingüe genérico, la ventaja esperada es un mejor ajuste al dominio indonesio, aunque no hay evaluación cruzada publicada.

## Limitaciones y advertencias

- Sesgos y ruido de etiquetas: el propio autor señala que los anotadores humanos del dataset CLICK-ID no siempre coinciden, por lo que las predicciones no deben tratarse como verdad absoluta.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, especialmente en titulares ambiguos o irónicos.
- Limitación de contexto: la ventana de 64 tokens impide analizar cuerpos de artículo completos; solo es válido para titulares o fragmentos muy cortos.
- Limitación de idioma: entrenado exclusivamente en indonesio; su uso en malayo, inglés u otros idiomas no está validado y probablemente degrade el rendimiento.
- Licencia no disponible: la ausencia de licencia explícita impide asumir permisos de uso comercial; conviene contactar con el autor antes de integrarlo en un producto.
- Madurez: 20 descargas, 0 likes y origen en un trabajo académico; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Evaluación limitada: las métricas provienen de un único conjunto de test de 1.496 titulares y no han sido replicadas de forma independiente.
- Sin documentación sobre el proceso de entrenamiento (hiperparámetros, número de épocas, split exacto), lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/midlyn/indobert-clickbait-id
- Modelo base IndoBERT: https://huggingface.co/indobenchmark/indobert-base-p1
- Repositorio IndoBenchmark: https://github.com/indobenchmark/indobenchmark-toolkit
- Documentación de Transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
