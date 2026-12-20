# Hooshaai/svd-linear-attention-distilbert-agnews-full-salr

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-agnews-full-salr` es un checkpoint de clasificación de texto publicado por Hooshaai, derivado de `distilbert/distilbert-base-uncased` y sometido a un proceso de compresión post-entrenamiento denominado SALR con factorización de las proyecciones de atención mediante descomposición en valores singulares (SVD). Según la model card, el objetivo es reducir la huella estructurada del backbone mediante truncamiento de subespacio y un reparto simétrico de valores singulares (√Σ) para mantener estabilidad numérica en FP16.

El modelo está etiquetado como `text-classification`, con soporte declarado únicamente para inglés y licencia MIT. La model card menciona evaluación sobre GLUE y un nombre de repositorio que sugiere AG News, pero no publica métricas numéricas propias: la tabla de benchmarks muestra valores "N/A" tanto en exactitud como en F1, y el ratio de compresión reportado es 1.00x, lo que implica que no se documenta una reducción efectiva de parámetros en el checkpoint publicado.

Su relevancia actual es limitada y de carácter experimental: se presenta como una validación de una técnica de factorización de atención lineal sobre un transformer pequeño, pero la ausencia de métricas medidas, de pesos en formatos estándar (safetensors/GGUF) y de detalles sobre el procedimiento SALR impide considerarlo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, dimensión oculta 768) con proyecciones de atención factorizadas por SVD |
| Parametros totales | 66.955.779 (modelo denso base); parámetros tras factorización: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (DistilBERT base usa típicamente 512 tokens, pero no se declara en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (PyTorch state dict); no se declaran safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas con 12 cabezas de atención y dimensión oculta de 768, preentrenado originalmente por destilación de BERT-base. Sobre este backbone, el autor aplica una etapa de factorización de las proyecciones Q, K, V y O mediante SVD, con un reparto simétrico de valores singulares (√Σ) que, según la model card, busca preservar el rango de representación y la estabilidad numérica en FP16. El módulo de compresión se denomina "salr" y el rango de descomposición se describe como "adaptive".

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si hubo etapas de RLHF, DPO o ajuste supervisado adicional. La model card cita el dataset `glue` como referencia de evaluación y el nombre del repositorio alude a AG News, pero no se documenta el conjunto de entrenamiento ni el procedimiento de validación. Tampoco se detalla el algoritmo SALR ni la formulación exacta de la atención lineal aplicada.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Representaciones de texto derivadas de DistilBERT, potencialmente utilizables como embeddings.
- No se declara soporte de generación de texto, razonamiento, código, matemáticas ni visión.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe: no disponible; solo inglés.
- No se declaran modos especiales (thinking mode, audio, etc.).

## Casos de uso

- Clasificación de titulares y noticias en inglés: el modelo está etiquetado para `text-classification` y el nombre del repositorio apunta a AG News, por lo que podría emplearse para categorizar textos cortos en un pipeline de ingestión de contenidos, siempre que se validen las métricas reales antes de desplegar.
- Filtrado de contenido en inglés en pipelines de datos: un clasificador DistilBERT de 6 capas puede integrarse en etapas de preprocesado para etiquetar documentos por tema o relevancia con bajo coste computacional.
- Prototipado de investigación sobre compresión de modelos: el checkpoint sirve como banco de pruebas para evaluar si la factorización SVD de proyecciones de atención preserva la calidad de clasificación frente al DistilBERT denso.
- Enrutamiento de consultas en sistemas de atención al cliente: para clasificar tickets o mensajes en inglés por categoría antes de derivarlos a un modelo generativo mayor, aprovechando el tamaño reducido del backbone.
- Análisis de sentimiento o temática en corpus académicos en inglés: uso como clasificador base en experimentos de NLP donde se requiera un modelo pequeño y con licencia permisiva (MIT).
- Comparación de técnicas de eficiencia: empleo como referencia en estudios que comparen SVD, atención lineal y otras técnicas de compresión sobre DistilBERT, dado que el repositorio documenta el proceso de factorización.

## Benchmarks y rendimiento

La model card incluye una tabla con métricas, pero todas las medidas propias aparecen como "N/A". Los únicos valores numéricos son los del baseline denso, que se presentan como aproximados.

| Metrica | Valor medido | Baseline (denso) | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representación preservada |
| Rango SVD / descomposición | adaptive | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción de huella estructurada |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks medidos en la información disponible. El estado "PASS" de verificación y el ratio de compresión de 1,00x no van acompañados de evidencia numérica que permita confirmar mejoras o preservación de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma medida; el baseline denso se reporta con 420,0 MB de VRAM pico en la model card.
- GPU recomendadas: no disponibles; por el tamaño del backbone (66,9 M de parámetros) cabría en GPUs consumer, pero no se documenta.
- Cabe en GPU consumer: previsiblemente sí por tamaño, aunque no se confirma en la información proporcionada.
- Opciones de despliegue: el repositorio declara compatibilidad con `text-embeddings-inference` y `endpoints_compatible`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles (la tabla muestra "N/A tok/s").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-salr | 66,9 M (denso base); tras factorización no disponible | no disponible | Métricas no publicadas (N/A) | MIT | Hugging Face, pesos en `weights.pt` |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens (estándar de DistilBERT) | No reportado en esta ficha; referencia GLUE ~82% según el autor | Apache 2.0 | Hugging Face, safetensors |
| bert-base-uncased | 110 M | 512 tokens | No reportado en esta ficha | Apache 2.0 | Hugging Face, safetensors |
| roberta-base | 125 M | 512 tokens | No reportado en esta ficha | MIT | Hugging Face, safetensors |

La comparación se limita a datos de arquitectura y licencia; no hay métricas propias del modelo factorizado que permitan contrastar rendimiento con las alternativas.

## Limitaciones y advertencias

- Ausencia de métricas medidas: accuracy y F1 aparecen como "N/A", por lo que no hay evidencia publicada de que la factorización preserve el rendimiento del baseline.
- Ratio de compresión de 1,00x: el propio autor reporta que no hay reducción efectiva de parámetros en el checkpoint, lo que cuestiona el beneficio práctico de la compresión.
- Formato de pesos no estándar: solo se distribuye `weights.pt` como state dict; no hay safetensors ni GGUF, lo que complica el despliegue con herramientas habituales.
- Solo inglés: no se declara soporte multilingüe.
- Contexto no documentado: no se especifica la longitud máxima de secuencia soportada.
- Riesgo de alucinación: no aplica de forma directa por ser un clasificador, pero sí existe riesgo de etiquetas erróneas sin métricas de validación publicadas.
- Sesgos: no se documentan sesgos conocidos; al derivar de DistilBERT-base-uncased, hereda los sesgos del corpus de preentrenamiento original, no analizados en la ficha.
- Uso comercial: la licencia MIT lo permite, pero la falta de validación numérica desaconseja su uso en producción sin evaluación propia.
- Documentación incompleta: no se describe el algoritmo SALR, el procedimiento de factorización ni el dataset de ajuste, lo que dificulta la reproducibilidad.
- Fecha de creación futura (2026) y ausencia de descargas o likes: el repositorio no muestra tracción ni validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-salr
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Cita de referencia en la model card (arXiv preprint, 2026): "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team; no se proporciona URL directa.
