# KreatixLabs/kilogram-text-qwen3.5-9b-halo

## Resumen

Kilogram text Qwen3.5-9B Halo es un adaptador LoRA de clasificación de texto construido sobre el modelo base Qwen/Qwen3.5-9B. Lo desarrolla KreatixLabs como componente del sistema de detección de contenido generado por IA de Kilogram, que abarca texto, imagen y vídeo muestreado por fotogramas. El adaptador convierte el modelo base en un clasificador binario de secuencias: la clase 1 indica texto generado por máquina y la clase 0 indica texto escrito por humanos.

El modelo se entrenó con el framework Halo para la competición White Circle Halo y se publica bajo licencia Apache 2.0. Su relevancia radica en que reutiliza un modelo de lenguaje de 9B parámetros como extractor de representaciones para una tarea discriminativa, en lugar de entrenar un clasificador desde cero, lo que permite aprovechar el conocimiento lingüístico del modelo base con un coste de adaptación reducido (el repositorio ocupa solo 0,1 GB, coherente con un adaptador LoRA y no con pesos completos).

La información pública disponible es escasa: no se detallan los datos de entrenamiento, la composición del dataset, el número de tokens vistos ni los hiperparámetros del adaptador. Los únicos datos de rendimiento son los reportados por el autor en la model card, procedentes del script de evaluación de la competición.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-9B) con adaptador LoRA para clasificación de secuencias |
| Parámetros totales | 9B en el modelo base; tamaño del adaptador no disponible (repo de 0,1 GB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B; no especificada) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el adaptador podría combinarse con cuantizaciones del base, no documentado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, compatible con PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un transformer decoder-only de 9B parámetros. La cabeza de clasificación se obtiene mediante `AutoPeftModelForSequenceClassification` de la librería PEFT, que añade una capa de clasificación binaria sobre las representaciones del modelo base. El entrenamiento se realizó con el framework Halo en el contexto de la competición White Circle Halo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset (salvo el recuento de filas de evaluación: 1303 filas humanas y 2605 generadas por máquina, 3908 en total), el uso de RLHF/DPO ni innovaciones técnicas específicas más allá del propio esquema de adaptación LoRA. Tampoco se documentan detalles sobre el preprocesado, la longitud máxima de secuencia empleada ni el régimen de entrenamiento.

## Capacidades

- Clasificación binaria de texto: distingue entre texto generado por máquina (clase 1) y texto escrito por humanos (clase 0).
- Detección de contenido generado por IA en el marco del sistema Kilogram, que integra también detección en imagen y vídeo.
- Aprovechamiento de las representaciones lingüísticas del modelo base Qwen3.5-9B para la tarea discriminativa.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: el adaptador está especializado exclusivamente en clasificación.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- No se documenta ningún modo especial (thinking, visión, audio).

## Casos de uso

- Moderación de contenido en plataformas: filtrar en pipelines de publicación textos sospechosos de haber sido generados por IA antes de su difusión, usando la salida probabilística del clasificador.
- Verificación académica: como señal auxiliar en la revisión de trabajos, complementando (no sustituyendo) la evaluación humana, dado el AUROC reportado de 0,9873.
- Detección de spam y granjas de contenido: clasificar automáticamente grandes volúmenes de texto entrante para identificar campañas de contenido sintético.
- Enriquecimiento de datasets: etiquetar corpus mixtos humano/máquina para construir conjuntos de entrenamiento o auditorías de calidad de datos.
- Investigación sobre detección de IA: servir como línea base reproducible (licencia Apache 2.0) para comparar técnicas de detección sobre el mismo modelo base.
- Integración en el sistema Kilogram: como módulo de texto dentro de una arquitectura multimodal de detección que ya cubre imagen y vídeo.
- Auditoría de contenidos editoriales: revisar borradores o contribuciones de terceros antes de su publicación en medios.

## Benchmarks y rendimiento

Resultados reportados por el autor, procedentes del script de evaluación de la competición (3908 filas: 1303 humanas, 2605 de máquina):

| Métrica | Valor |
|---|---|
| Accuracy | 0,9304 |
| AUROC | 0,9873 |
| Balanced accuracy | 0,9428 |
| F1 (clase máquina) | 0,9455 |
| FPR con 90 % de recall en máquina | 0,0153 |
| MCC | 0,8561 |

No se han publicado comparaciones con otros detectores en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,1 GB; el coste real de inferencia lo determina el modelo base Qwen3.5-9B.
- VRAM estimada para el base en fp16/bf16: en torno a 18-20 GB, más overhead de activaciones y del clasificador.
- En cuantización de 8 bits: aproximadamente 10-12 GB; en 4 bits: aproximadamente 6-8 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción en precisión completa; RTX 4090 (24 GB) puede alojar el base en bf16 con margen ajustado.
- Cabe en GPU de consumo con cuantización de 8 o 4 bits del modelo base (por ejemplo, RTX 3090/4090, y GPUs de 12-16 GB en 4 bits).
- Despliegue: transformers + PEFT (vía `AutoPeftModelForSequenceClassification`), potencialmente vLLM o TGI para servir el base con la cabeza de clasificación (no documentado por el autor); llama.cpp/Ollama no soportan directamente cabezas de clasificación PEFT sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre detectores comparables en la documentación proporcionada. Como referencia estructural, este adaptador comparte categoría con clasificadores de texto generado por IA basados en modelos transformer, pero no se han publicado comparaciones directas de rendimiento, parámetros o contexto con alternativas concretas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kilogram text Qwen3.5-9B Halo | 9B (base) + LoRA | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especialización estrecha: solo clasifica texto; no genera, razona ni responde a instrucciones.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento, por lo que no puede evaluarse el sesgo por dominio, idioma, registro o estilo.
- Riesgo de falsos positivos y negativos: el FPR al 90 % de recall es 0,0153, lo que implica que aproximadamente 1,5 de cada 100 textos humanos se marcarían erróneamente en ese punto de operación.
- Evaluación limitada: las métricas provienen de un único conjunto de evaluación de la competición (3908 filas); no hay validación externa ni por dominio.
- Idiomas no especificados: no puede asumirse un rendimiento multilingüe sin verificación previa.
- Dependencia del modelo base: requiere descargar y ejecutar Qwen3.5-9B, con el coste computacional asociado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación sobre robustez frente a ataques de evasión (parafraseo, edición humana del texto generado).
- No debe usarse como única evidencia en decisiones con consecuencias (académicas, laborales o legales).

## Enlaces

- Hugging Face: https://huggingface.co/KreatixLabs/kilogram-text-qwen3.5-9b-halo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Librería PEFT: https://github.com/huggingface/peft
