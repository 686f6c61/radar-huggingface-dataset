# Hooshaai/svd-linear-attention-distilbert-aegis-v4

## Resumen

`Hooshaai/svd-linear-attention-distilbert-aegis-v4` es un checkpoint de clasificación de texto derivado de `distilbert/distilbert-base-uncased`, publicado por Hooshaai con el objetivo de aplicar compresión post-entrenamiento y factorización de las proyecciones de atención lineal mediante descomposición en valores singulares (SVD). El modelo mantiene la arquitectura DistilBERT de 6 capas, 12 cabezas y dimensión oculta de 768, con 66.955.779 parámetros en su versión densa de referencia, y se presenta como una variante factorizada validada sobre la suite GLUE.

La relevancia del modelo es metodológica más que de rendimiento: documenta una técnica de reducción de huella estructural sobre un transformer encoder pequeño, con asignación simétrica de valores singulares (raíz de Sigma) para preservar estabilidad numérica en FP16. No obstante, la propia model card no publica métricas finales tras la compresión (accuracy y F1 aparecen como "N/A"), no indica el número de parámetros resultante ni el ratio de compresión efectivo, y el repositorio tiene un tamaño de 0.0 GB con solo 8 descargas. Debe tratarse, por tanto, como un artefacto experimental de baja madurez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, 768 de dimensión oculta) con proyecciones de atención lineal factorizadas por SVD |
| Parametros totales | 66.955.779 (modelo denso de referencia); parámetros tras la factorización: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (DistilBERT base usa 512 tokens, pero no se confirma en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (checkpoint PyTorch descargado vía `huggingface_hub`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de DistilBERT, un transformer encoder destilado de BERT con 6 capas, 12 cabezas de atención y dimensión oculta de 768. Sobre esa base, el autor aplica una etapa de factorización denominada "v4" que descompone mediante SVD las proyecciones Q, K, V y O de la atención, con asignación simétrica de los valores singulares (raíz de Sigma) para mantener la estabilidad numérica en FP16 sin perder rango de representación. El rango de la descomposición se describe como "adaptativo", pero no se especifica el rango efectivo ni el número de parámetros resultantes.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset (más allá de la referencia a GLUE como conjunto de evaluación), ni si hubo ajuste fino supervisado, RLHF o DPO. Tampoco se especifica si el modelo fue re-entrenado tras la factorización o si solo se aplicó la descomposición sobre los pesos ya ajustados. El checkpoint se distribuye como `weights.pt` en lugar de un `model.safetensors` estándar, lo que implica cargarlo manualmente con `torch.load` en lugar de usar `AutoModelForSequenceClassification.from_pretrained`.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Evaluación declarada sobre la suite GLUE, con métricas de accuracy y F1 (aunque los valores finales no se publican).
- Modelo encoder de propósito general para tareas de comprensión: análisis de sentimiento, inferencia textual, similitud semántica y clasificación de pares de frases.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe: no; únicamente inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de sentimiento en reseñas de producto: el modelo puede asignar polaridad a textos cortos en inglés aprovechando su naturaleza encoder y su bajo coste de inferencia, adecuado para procesar lotes grandes en CPU.
- Detección de spam o contenido tóxico en foros: al ser un clasificador ligero de 66,9 millones de parámetros, puede desplegarse en servicios de moderación con latencia baja y sin GPU dedicada.
- Enrutamiento de tickets de soporte: clasificación de consultas entrantes por categoría antes de pasarlas a un sistema de atención, usando la salida del clasificador como etiqueta de triaje.
- Filtrado de corpus para pipelines de datos: uso como discriminador para eliminar documentos irrelevantes o de baja calidad antes de alimentar un modelo generativo mayor.
- Evaluación de técnicas de compresión: el checkpoint sirve como caso de estudio reproducible para investigadores que quieran medir el impacto de la factorización SVD en un encoder pequeño frente al baseline denso.
- Clasificación de pares de frases en tareas tipo MNLI o QQP: el modelo puede adaptarse con un ajuste fino ligero sobre la cabeza de clasificación para inferencia textual y detección de duplicados.

## Benchmarks y rendimiento

| Metrica | Valor medido | Baseline (denso) | Impacto |
|---|---|---|---|
| Accuracy | N/A | ~82,00 % | Validado (PASS), sin cifra final |
| F1 Score | N/A | ~0,8190 | Representación preservada (sin cifra final) |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Sin reducción efectiva declarada |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Sin dato final |
| Throughput | N/A tok/s | Baseline | Sin dato final |

Los únicos datos numéricos reales son los del baseline denso y el recuento de parámetros previo a la compresión. El ratio de compresión declarado es 1,00x, lo que sugiere que la factorización no redujo el tamaño efectivo del modelo en la versión publicada. No hay resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el baseline denso reporta 420,0 MB de pico; el modelo factorizado no indica cifra, pero al no haber reducción de parámetros (ratio 1,00x) es razonable esperar un consumo similar en FP32 y aproximadamente la mitad en FP16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: al distribuirse como `weights.pt` y no como checkpoint estándar de `transformers`, no es directamente compatible con vLLM, TGI, Ollama o llama.cpp sin conversión previa a safetensors y reconstrucción del estado del modelo. La carga documentada es manual con `torch.load` y `hf_hub_download`.
- Latencia y throughput estimados: no disponibles; la model card los marca como "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-aegis-v4 | 66,9 M (denso de referencia); factorizado: no disponible | no disponible | Sin métricas finales publicadas | MIT | Hugging Face, 8 descargas |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | GLUE ~82 % accuracy en el baseline citado | Apache 2.0 | Hugging Face, ampliamente usado |
| google-bert/bert-base-uncased | 110 M | 512 tokens | GLUE superior al baseline DistilBERT | Apache 2.0 | Hugging Face, estándar de la industria |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 tokens | Buena calidad en similitud semántica | Apache 2.0 | Hugging Face, muy extendido |

El modelo de Hooshaai compite en la misma categoría que DistilBERT base, pero no aporta métricas que permitan establecer una ventaja frente a él. Su interés es experimental (factorización SVD), no de rendimiento.

## Limitaciones y advertencias

- Ausencia de métricas finales: accuracy, F1, parámetros tras compresión, VRAM y throughput aparecen como "N/A" en la propia model card, por lo que no es posible verificar que la factorización preserve el rendimiento del baseline.
- Ratio de compresión declarado de 1,00x: no hay evidencia de reducción real de tamaño o de coste computacional.
- Solo inglés: no apto para tareas multilingües sin ajuste adicional.
- Contexto no documentado: no se confirma la longitud máxima de secuencia soportada.
- Formato de pesos no estándar (`weights.pt`): requiere carga manual y no es compatible de forma directa con servidores de inferencia habituales (vLLM, TGI, Ollama).
- Licencia MIT: permisiva para uso comercial, pero sin garantías del autor sobre calidad o idoneidad en producción.
- Madurez muy baja: 8 descargas, 0 likes y repositorio de 0.0 GB; el checkpoint puede estar incompleto o no incluir todos los tensores necesarios.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un clasificador, el riesgo se traslada a etiquetas erróneas en dominios fuera de GLUE.
- La cita asociada (`svd_linear_attention_2026`, arXiv preprint) no está verificada y podría no existir.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-aegis-v4
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Dataset GLUE: https://huggingface.co/datasets/glue
- Repositorio de transformers: https://github.com/huggingface/transformers
