# Hooshaai/svd-linear-attention-distilbert-agnews-full-liftr

## Resumen

`Hooshaai/svd-linear-attention-distilbert-agnews-full-liftr` es un checkpoint de clasificación de texto derivado de `distilbert/distilbert-base-uncased` al que se ha aplicado una compresión post-entrenamiento mediante la técnica denominada `liftr`, que factoriza las proyecciones de atención (Q, K, V, O) mediante descomposición en valores singulares (SVD). El modelo lo publica la cuenta Hooshaai bajo licencia MIT y está etiquetado para la tarea `text-classification` en inglés.

El checkpoint se presenta como un experimento de compresión estructural: parte de los 66.955.779 parámetros del DistilBERT denso original (6 capas, 12 cabezas, dimensión oculta 768) y aplica una descomposición con rango adaptativo y asignación simétrica de valores singulares (raíz de sigma) para mantener estabilidad numérica en FP16. La model card indica que el proceso está "validado" (PASS) sobre GLUE, aunque no publica métricas numéricas concretas ni el recuento de parámetros resultante.

Su relevancia es limitada y de carácter experimental: el repositorio tiene 2 descargas y 0 likes, el tamaño declarado del repo es 0.0 GB y la propia model card deja la mayoría de métricas como "N/A" o "no disponible". Es útil como referencia de una técnica de factorización SVD aplicada a transformers pequeños, no como modelo listo para producción. El nombre del repositorio menciona `agnews`, pero la model card solo declara el dataset `glue`; no hay confirmación de evaluación sobre AG News.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), 6 capas, 12 cabezas, dimensión oculta 768, con proyecciones de atención factorizadas por SVD |
| Parametros totales | 66.955.779 antes de la factorización; después: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base usa típicamente 512 tokens, pero no se confirma en la ficha) |
| Tipos de cuantizacion | No disponible (la model card menciona estabilidad en FP16, sin listar formatos de cuantización) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (checkpoint PyTorch descargado vía `hf_hub_download`); no se declara safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT en su variante `base-uncased`: 6 capas de transformer encoder, 12 cabezas de atención, dimensión oculta 768 y 66.955.779 parámetros en su forma densa. Sobre ese backbone se aplica un módulo denominado `liftr` que factoriza las matrices de proyección de atención Q, K, V y O mediante SVD, con rango adaptativo y una asignación simétrica de valores singulares (raíz de sigma) para preservar la estabilidad numérica en FP16 sin perder rango de representación. La model card describe el resultado como un "backbone factorizado", pero no detalla el rango efectivo elegido, el número de parámetros tras la factorización ni la reducción real de huella (el ratio de compresión declarado es 1.00x, es decir, sin reducción reportada).

No se especifican datos de entrenamiento propios: el modelo parte de DistilBERT base, que fue destilado de BERT-base, y la model card declara el dataset `glue` como referencia de evaluación, no como corpus de entrenamiento. No hay mención a RLHF, DPO, ajuste fino supervisado adicional ni a composición del dataset. Tampoco se documenta la innovación técnica más allá de la propia factorización SVD; no hay decodificación especulativa, atención lineal efectiva ni mecanismos híbridos SSM.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Extracción de representaciones mediante el encoder DistilBERT subyacente.
- Inferencia con pesos factorizados por SVD en las proyecciones de atención.
- Compatibilidad declarada con `text-embeddings-inference` y `endpoints_compatible`.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe: solo inglés.
- No se documentan modos especiales (thinking, visión, audio) ni generación de texto libre.

## Casos de uso

- Clasificación de titulares y noticias en inglés: el modelo está etiquetado para `text-classification` y el nombre del repo sugiere AG News, por lo que encaja en tareas de categorización de noticias cortas, aunque la evaluación real sobre ese corpus no está confirmada.
- Clasificación de reseñas y sentimiento en inglés: al derivar de DistilBERT base, es adecuado para tareas de sentimiento y análisis de opiniones de texto corto a medio.
- Filtrado y enrutado de tickets de soporte: puede usarse como clasificador ligero para asignar categorías a mensajes entrantes antes de pasarlos a un modelo mayor.
- Moderação de contenido en inglés: clasificación binaria o multiclase de comentarios para detectar categorías problemáticas en pipelines de bajo coste.
- Extracción de embeddings para búsqueda semántica: el encoder subyacente permite generar representaciones vectoriales para indexar documentos en inglés.
- Experimentación académica en compresión de modelos: sirve como referencia reproducible para estudiar el efecto de la factorización SVD en proyecciones de atención sobre un transformer pequeño.
- Evaluación comparativa de técnicas de poda y factorización: útil como baseline factorizado frente a DistilBERT denso en estudios de eficiencia.

## Benchmarks y rendimiento

La model card declara evaluación sobre GLUE con las métricas `accuracy` y `f1`, pero todos los valores medidos aparecen como "N/A". La tabla publicada por el autor es la siguiente:

| Metrica | Valor medido | Baseline (denso) | Impacto |
|---|---|---|---|
| Accuracy | N/A% | ~82.00% | Validado (PASS) |
| F1 Score | N/A | ~0.8190 | Representación preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1.00x | 1.00x | Reducción estructural de huella |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420.0 MB | Sobrecarga de memoria minimizada |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks numéricos verificables en la información disponible. Los valores "~82.00%" de accuracy y "~0.8190" de F1 corresponden al baseline denso, no al modelo factorizado, y no se especifica a qué tarea de GLUE se refieren.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el baseline denso reporta 420.0 MB de VRAM pico, y el modelo factorizado no publica su cifra.
- GPU recomendadas: no disponible; por el tamaño del backbone (DistilBERT base, ~67M de parámetros), cabe en cualquier GPU consumer con al menos 1-2 GB de VRAM libre.
- Cabe en GPU consumer: sí, previsiblemente en cualquier RTX 3060 o superior, e incluso en CPU para inferencia por lotes pequeños, aunque no hay mediciones confirmadas.
- Opciones de despliegue: `transformers` (carga vía `AutoModelForSequenceClassification` y `hf_hub_download`), `text-embeddings-inference` (declarado en tags) y endpoints compatibles; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la model card indica "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-liftr | 66.955.779 antes de factorizar; después no disponible | No disponible | Clasificación de texto (inglés) | MIT | Hugging Face, 2 descargas |
| distilbert/distilbert-base-uncased | 66.955.779 | 512 tokens (típico) | Encoder base / clasificación | Apache 2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | 110M | 512 tokens | Encoder base / clasificación | Apache 2.0 | Hugging Face, ampliamente usado |
| roberta-base | 125M | 512 tokens | Encoder base / clasificación | MIT | Hugging Face, ampliamente usado |

El modelo factorizado comparte backbone y tamaño nominal con DistilBERT base, pero no publica métricas que permitan verificar si la factorización SVD preserva el rendimiento del baseline. Frente a BERT-base y RoBERTa-base, es más pequeño, pero carece de documentación de evaluación que justifique su elección en producción.

## Limitaciones y advertencias

- Las métricas de evaluación del modelo factorizado no están publicadas (accuracy y F1 aparecen como "N/A"), por lo que no hay evidencia numérica de que la compresión preserve el rendimiento del baseline.
- El ratio de compresión declarado es 1.00x, lo que sugiere que no se ha logrado reducción real de parámetros o huella; el beneficio de la factorización no está cuantificado.
- El nombre del repositorio menciona `agnews`, pero la model card solo declara `glue`; existe ambigüedad sobre el corpus real de evaluación.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Riesgo de alucinación no aplica directamente por ser un clasificador, pero sí existe riesgo de clasificación errónea en dominios alejados de los datos de entrenamiento de DistilBERT.
- La licencia MIT permite uso comercial, pero el modelo base DistilBERT tiene su propia licencia Apache 2.0 que debe respetarse.
- El repositorio tiene 2 descargas y 0 likes, y el tamaño declarado es 0.0 GB, lo que indica que el checkpoint puede no estar completo o no haber sido verificado por la comunidad.
- No se documenta el rango efectivo de la factorización SVD ni el número de parámetros resultante, lo que impide estimar con precisión los requisitos de memoria y el rendimiento real.
- La carga se realiza mediante `torch.load` sobre `weights.pt`, no con safetensors; esto implica riesgos de seguridad y compatibilidad en algunos entornos.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-liftr
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Cita de referencia (arXiv preprint, 2026): "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team (no se proporciona URL directa)
