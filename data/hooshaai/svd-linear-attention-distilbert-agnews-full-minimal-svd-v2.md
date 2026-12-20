# Hooshaai/svd-linear-attention-distilbert-agnews-full-minimal-svd-v2

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-agnews-full-minimal-svd-v2` es una variante factorizada mediante SVD (descomposición en valores singulares) de `distilbert-base-uncased`, publicada por Hooshaai. Su propósito es aplicar compresión post-entrenamiento sobre las proyecciones de atención (Q, K, V y O) de DistilBERT, manteniendo la arquitectura base de 6 capas, 12 cabezas y dimensión oculta 768. El repositorio se etiqueta como `text-classification` y está asociado al dataset GLUE, aunque el nombre del identificador hace referencia a AG News.

La relevancia de este tipo de modelos radica en la reducción del espacio de parámetros en transformers pequeños sin reentrenamiento completo, algo útil en entornos con restricciones de memoria o latencia. Sin embargo, la model card presenta métricas incompletas: los valores medidos de precisión, F1, parámetros tras la factorización, VRAM pico y throughput figuran como "N/A", y el ratio de compresión declarado es 1,00x, idéntico al baseline denso. Esto limita seriamente la evaluación objetiva del modelo.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con un tamaño declarado de 0,0 GB y pesos en un fichero `weights.pt` descargable por separado, no en formato estándar `model.safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, 768 de dimensión oculta) con proyecciones de atención factorizadas por SVD |
| Parametros totales | 66.955.779 (modelo denso base); parámetros tras factorización: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (DistilBERT base estándar: 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (PyTorch state_dict); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas con 12 cabezas de atención y dimensión oculta 768, destilado a partir de BERT-base. Sobre esta base se aplica una etapa de factorización denominada "v2" que descompone las proyecciones lineales de atención (Q, K, V y O) mediante descomposición en valores singulares (SVD), con un rango adaptativo. La model card menciona una asignación simétrica de valores singulares mediante raíz cuadrada de Sigma para mantener estabilidad numérica en FP16 sin pérdida de rango de representación.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si hubo RLHF, DPO o fine-tuning supervisado. El tag de dataset apunta a GLUE, mientras que el identificador del repositorio menciona AG News; esta discrepancia no se aclara en la model card. Tampoco se detalla el proceso de calibración del rango adaptativo de SVD ni el procedimiento de validación que justifica la etiqueta "Verification PASS".

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Codificación de secuencias mediante representaciones contextuales de DistilBERT.
- Compatible con `transformers` (`AutoModelForSequenceClassification`, `AutoTokenizer`).
- Compatible con Text Embeddings Inference y endpoints de Hugging Face según los tags.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.
- No se declara modo de razonamiento ni etiquetas think.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Clasificación de titulares y noticias: el modelo puede asignar categorías temáticas a textos cortos en inglés, escenario coherente con el nombre del repositorio (AG News), siempre que se valide empíricamente su precisión, que no se publica.
- Moderación de contenido en inglés: clasificación binaria o multiclase de comentarios y publicaciones, aprovechando la ventana estándar de 512 tokens de DistilBERT.
- Enrutamiento de tickets de soporte: categorización automática de incidencias por tipo en pipelines de atención al cliente, con latencia baja al tratarse de un modelo de 66,9 M de parámetros.
- Análisis de sentimiento en reseñas: tarea clásica de GLUE (SST-2) para la que DistilBERT está habitualmente ajustado, aunque el ajuste concreto de este checkpoint no se documenta.
- Filtrado previo en pipelines de búsqueda o RAG: clasificación rápida de documentos candidatos antes de pasar a un modelo generativo mayor.
- Prototipado académico de compresión de modelos: el checkpoint sirve como referencia reproducible para estudiar el efecto de la factorización SVD en proyecciones de atención, dado que la model card incluye un script de carga del state_dict.
- Extracción de embeddings para clustering o deduplicación de textos en inglés, usando la salida del encoder antes de la cabeza de clasificación.

## Benchmarks y rendimiento

La model card incluye una tabla con métricas, pero los valores medidos están sin publicar:

| Metrica | Valor medido | Baseline denso | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A | ~82,00% | Validated (PASS) |
| F1 Score | N/A | ~0,8190 | Preserved Representation |
| Rango SVD | adaptive | 768 (Full) | Subspace Truncated |
| Ratio de compresion | 1,00x | 1,00x | Structured Footprint Reduction |
| Parametros (antes) | 66.955.779 | 66.955.779 | Full Dense Model |
| Parametros (despues) | N/A | 66.955.779 | Factorized Backbone |
| VRAM pico | N/A MB | 420,0 MB | Memory Overhead Minimized |
| Throughput | N/A tok/s | Baseline | Optimized Inference Rate |

No se han publicado resultados de benchmarks con valores numéricos medidos en la información disponible. El baseline de ~82,00% de accuracy y ~0,8190 de F1 no se atribuye explícitamente a una tarea concreta de GLUE (MNLI, SST-2, QNLI, etc.), lo que impide interpretarlo como referencia válida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma medida; el baseline denso declara 420,0 MB de VRAM pico en la tabla de la model card.
- GPU recomendadas: no se especifican; por tamaño (66,9 M de parámetros), el modelo cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM libres, aunque no hay medición publicada.
- Opciones de despliegue: `transformers` (carga mediante `hf_hub_download` de `weights.pt`), Text Embeddings Inference (según tags), endpoints de Hugging Face. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la model card marca "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-minimal-svd-v2 | 66,9 M (denso base; factorizado no disponible) | No disponible (512 estándar en DistilBERT) | MIT | Hugging Face, 0 descargas | Métricas medidas no publicadas |
| distilbert/distilbert-base-uncased | 66,9 M | 512 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial, sin factorización SVD |
| google-bert/bert-base-uncased | 110 M | 512 | Apache 2.0 | Hugging Face | Referencia encoder de mayor tamaño |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 | Apache 2.0 | Hugging Face | Encoder más pequeño orientado a embeddings |

La comparación con alternativas se limita a datos estructurales, ya que este checkpoint no publica métricas medidas que permitan contrastar rendimiento frente a DistilBERT base o BERT-base.

## Limitaciones y advertencias

- Las métricas de rendimiento (accuracy, F1, parámetros tras factorización, VRAM, throughput) figuran como "N/A" en la model card; no hay evidencia numérica de que la factorización SVD preserve la calidad del modelo denso.
- El ratio de compresión declarado es 1,00x, igual que el baseline, lo que sugiere que la compresión efectiva no está cuantificada o no se ha producido en la práctica.
- Discrepancia entre el tag de dataset (`glue`) y el nombre del repositorio (`agnews`); la tarea exacta de ajuste no está documentada.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Los pesos se distribuyen como `weights.pt` (state_dict) y no como `model.safetensors`; la carga requiere descarga manual y montaje del state_dict, lo que añade fricción frente a checkpoints estándar de `transformers`.
- No se documenta el procedimiento de validación que respalda la etiqueta "Verification PASS".
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas si el ajuste no está verificado empíricamente.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base (DistilBERT se distribuye bajo Apache 2.0) y las condiciones del dataset de ajuste.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción ni de revisión por la comunidad.
- La cita bibtex referencia un artículo de 2026 en arXiv sin identificador ni enlace verificable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-minimal-svd-v2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/glue
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
