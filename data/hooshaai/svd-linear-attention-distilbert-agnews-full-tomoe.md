# Hooshaai/svd-linear-attention-distilbert-agnews-full-tomoe

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-agnews-full-tomoe` es un checkpoint de clasificación de texto derivado de DistilBERT, publicado por Hooshaai. Se presenta como una versión factorizada mediante SVD de las proyecciones de atención lineal (Q, K, V y O) de un DistilBERT base, usando una herramienta de compresión post-entrenamiento llamada "tomoe". El objetivo declarado es reducir la huella del modelo manteniendo la representación, aunque la propia model card indica un ratio de compresión de 1.00x, es decir, sin reducción efectiva del tamaño en la versión publicada.

La arquitectura subyacente es un transformer DistilBERT de 6 capas, 12 cabezas de atención y dimensión oculta de 768, con 66.955.779 parámetros en su forma densa. El modelo está orientado a clasificación de secuencias en inglés y se presenta como compatible con el pipeline `text-classification` de Transformers y con Text Embeddings Inference. La licencia es MIT.

Su relevancia es limitada: el repositorio tiene un tamaño de 0,0 GB, una descarga y ningún "like", y la model card contiene métricas sin valores (N/A) y una referencia bibliográfica a un preprint de 2026 sin enlace verificable. Debe tratarse como un experimento de compresión más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, 768 de dimensión oculta) con proyecciones de atención factorizadas por SVD |
| Parametros totales | 66.955.779 (modelo denso de referencia); parámetros tras factorización: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base suele usar 512 tokens, pero no se especifica en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (checkpoint PyTorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas con 12 cabezas de atención y dimensión oculta de 768, con 66.955.779 parámetros. Sobre esa base se aplica una etapa de factorización mediante descomposición en valores singulares (SVD) de las proyecciones de atención lineal Q, K, V y O, con asignación simétrica de valores singulares (raíz de Sigma) para mantener estabilidad numérica en FP16 sin perder rango de representación. La herramienta de compresión se denomina "tomoe" y el autor la describe como compresión post-entrenamiento.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino con RLHF o DPO. El dataset declarado en las etiquetas es GLUE, y el nombre del repositorio menciona AG News, pero la model card no detalla el procedimiento de entrenamiento ni el conjunto exacto de evaluación. Tampoco se documenta si la factorización se aplicó antes o después del ajuste fino, ni el rango adaptativo utilizado en la SVD.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Codificación de secuencias mediante representaciones de DistilBERT.
- Compatibilidad con la librería `transformers` y con Text Embeddings Inference.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento extendido.
- No se documenta soporte multilingüe más allá del inglés.

## Casos de uso

- Clasificación de noticias por categoría: el nombre del repositorio sugiere un ajuste sobre AG News; el modelo podría usarse para etiquetar titulares o cuerpos de noticias en inglés en un pipeline de análisis de medios, siempre que se valide su precisión real, que no está publicada.
- Moderación de contenido textual: al ser un clasificador de secuencias ligero, podría integrarse en un servicio de filtrado de comentarios o publicaciones en inglés, con la advertencia de que no hay métricas verificadas de rendimiento.
- Enrutamiento de tickets de soporte: un clasificador DistilBERT de 66,9 millones de parámetros puede asignar tickets a categorías en un backend de atención al cliente con latencia baja en CPU, aunque la factorización no reduce el tamaño declarado (ratio 1,00x).
- Análisis de sentimiento en reseñas: uso típico de un DistilBERT ajustado en GLUE; encaja en pipelines de procesamiento por lotes en inglés.
- Investigación sobre compresión de modelos: el repositorio sirve como referencia reproducible para estudiar la factorización SVD de proyecciones de atención y su efecto en la estabilidad numérica en FP16.
- Evaluación comparativa de técnicas de compresión: puede emplearse como punto de partida para comparar "tomoe" frente a otras técnicas de poda o cuantización sobre DistilBERT, dado que la model card incluye una tabla de métricas (aunque con valores N/A).
- Prototipado de clasificadores con `transformers`: el script de carga incluido permite inspeccionar el `state_dict` factorizado y verificar el número de tensores por capa.

## Benchmarks y rendimiento

La model card incluye una tabla de métricas, pero todos los valores medidos aparecen como "N/A". Los únicos datos numéricos son los del baseline denso:

| Metrica | Valor medido | Baseline (denso) | Impacto |
|---|---|---|---|
| Accuracy | N/A | ~82,00 % | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representación preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción estructural de huella |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead de memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks verificables en la información disponible. La etiqueta "Verification-PASS" del README no va acompañada de valores numéricos ni de un protocolo de evaluación reproducible.

## Requisitos de hardware

- VRAM estimada: no disponible. El baseline denso de DistilBERT se cita con 420,0 MB de VRAM pico en la tabla de la model card.
- GPU recomendadas: no se especifican. Por tamaño (66,9 millones de parámetros en el baseline), el modelo cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores, y previsiblemente en CPU para inferencia por lotes.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño del backbone, aunque no hay mediciones publicadas del checkpoint factorizado.
- Opciones de despliegue: `transformers` (carga mediante `AutoModelForSequenceClassification` y `hf_hub_download`), Text Embeddings Inference y endpoints de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (marcados como N/A en la model card).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-tomoe | 66.955.779 (baseline); tras factorización no disponible | no disponible | MIT | Hugging Face | Factorización SVD experimental, métricas N/A |
| distilbert/distilbert-base-uncased | 66.955.779 | 512 tokens (habitual) | Apache 2.0 | Hugging Face | Modelo base original, ampliamente validado |
| DistilBERT ajustado en GLUE (SST-2, AG News) | ~66,9 millones | 512 tokens (habitual) | Apache 2.0 | Hugging Face | Alternativas estándar con métricas publicadas |
| MiniLM-L6 | ~22,7 millones | 512 tokens (habitual) | MIT | Hugging Face | Alternativa más pequeña para clasificación y embeddings |

La comparativa se basa en el modelo base declarado y en alternativas habituales de la misma categoría; no hay datos de rendimiento del checkpoint factorizado que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Las métricas de accuracy y F1 del checkpoint factorizado no están publicadas (N/A), por lo que no se puede verificar que la factorización preserve el rendimiento.
- El ratio de compresión declarado es 1,00x, lo que indica que la versión publicada no reduce el tamaño respecto al modelo denso.
- El repositorio tiene 0,0 GB de tamaño y un único archivo `weights.pt`; no se incluye configuración de tokenizer ni `config.json` en el listado, lo que puede complicar la carga directa con `AutoModelForSequenceClassification`.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- La referencia bibliográfica cita un preprint de 2026 sin enlace ni identificador verificable.
- El nombre del repositorio menciona AG News, pero las etiquetas declaran el dataset GLUE; no queda claro el conjunto de evaluación real.
- Riesgo de alucinación y sesgos: al ser un clasificador, no genera texto, pero puede heredar sesgos de DistilBERT base y del dataset de ajuste, no documentados.
- Uso comercial: la licencia MIT lo permite, pero la falta de métricas verificadas desaconseja su uso en producción sin una evaluación propia.
- La carga del checkpoint requiere `torch.load`, con las precauciones de seguridad habituales al cargar pesos de origen no verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-tomoe
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
