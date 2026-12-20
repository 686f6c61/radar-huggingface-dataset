# Hooshaai/svd-linear-attention-distilbert-agnews-full-lsc

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-agnews-full-lsc` es un checkpoint de clasificación de texto derivado de `distilbert-base-uncased` (6 capas transformer, 12 cabezas de atención, dimensión oculta 768) al que se ha aplicado una factorización por descomposición en valores singulares (SVD) sobre las proyecciones de atención (Q, K, V, O) dentro de un pipeline de compresión post-entrenamiento denominado "lsc". Lo publica el usuario Hooshaai y está etiquetado como resultado de un proceso de compresión de modelos con atención lineal eficiente.

El problema que aborda es la reducción de huella de un transformer encoder clásico manteniendo su representación, mediante truncamiento adaptativo de subespacios y asignación simétrica de valores singulares (√Σ) para preservar la estabilidad numérica en FP16. El autor declara el modelo como "verificado" (PASS) y lo asocia a un benchmark sobre GLUE, aunque los valores de rendimiento publicados aparecen como "N/A" en la propia model card.

Su relevancia es limitada: el repositorio tiene 2 descargas, 0 likes y un tamaño de 0.0 GB, lo que indica que los pesos factorizados no están realmente alojados o el repo está vacío. Debe tratarse como un experimento de investigación reproducible más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, 768 de dimensión oculta) con factorización SVD de proyecciones de atención |
| Parametros totales | 66.955.779 (modelo denso base); parámetros tras factorización: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base soporta hasta 512 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (PyTorch state dict); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas con 12 cabezas de atención y dimensión oculta 768, destilado originalmente de BERT-base. Sobre ese backbone, el autor aplica una etapa de factorización SVD sobre las matrices de proyección de atención (Q, K, V y O), con rango adaptativo y asignación simétrica √Σ de los valores singulares para mantener la condición numérica en FP16. El módulo de compresión se denomina `lsc` en la model card, sin más detalle sobre su implementación.

No se especifican datos de entrenamiento propios: el modelo parte de `distilbert-base-uncased` y se etiqueta con el dataset `glue`, pero la model card no documenta número de tokens, composición del dataset, ni si hubo fine-tuning con RLHF/DPO (poco habitual en un encoder de clasificación). La única referencia bibliográfica es un preprint atribuido a "Hoosha AI Research Team" (2026) titulado "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", sin enlace ni identificador arXiv verificable.

## Capacidades

- Clasificación de texto (pipeline `text-classification`) en inglés.
- Extracción de representaciones mediante el encoder DistilBERT subyacente.
- Compatible con `transformers` y con `text-embeddings-inference` según los tags del repositorio.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- Capacidad multilingüe: no; solo inglés.
- No se documenta modo de razonamiento (thinking) ni etiquetas think.

## Casos de uso

- Clasificación de titulares de noticias (AGNews): el nombre del repositorio sugiere entrenamiento o evaluación sobre AGNews; el modelo podría usarse para etiquetar titulares en cuatro categorías (mundo, deportes, negocios, ciencia/tecnología) con un encoder ligero de 6 capas.
- Análisis de sentimiento en reseñas en inglés: al estar basado en DistilBERT y etiquetado con GLUE, encaja en tareas de clasificación binaria o multiclase sobre texto corto.
- Filtrado de contenido en pipelines de ingesta: un encoder de 66M parámetros permite clasificar documentos en lotes con bajo coste de CPU/GPU en comparación con modelos generativos.
- Detección de tópicos en flujos de noticias o redes sociales: útil como primer filtro antes de un modelo mayor, siempre que se valide el rendimiento real (no publicado).
- Experimentación académica en compresión de modelos: el checkpoint sirve como caso reproducible para estudiar el efecto de la factorización SVD en proyecciones de atención y su impacto en métricas GLUE.
- Integración en servicios de embeddings/clasificación vía `text-embeddings-inference`: los tags indican compatibilidad con endpoints, aunque el repo vacío (0.0 GB) obliga a verificar la disponibilidad real de pesos antes de desplegar.

## Benchmarks y rendimiento

La model card incluye una tabla con métricas, pero los valores medidos aparecen como "N/A" en todos los casos. Los únicos datos numéricos son los del baseline denso declarado por el autor:

| Metrica | Valor medido | Baseline (denso) | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representación preservada |
| Rango SVD / descomposición | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción estructurada de huella |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead de memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No hay resultados de benchmarks verificables publicados en la información disponible. El ratio de compresión declarado de 1,00x indica que, según la propia tabla, no se habría logrado reducción efectiva de parámetros.

## Requisitos de hardware

- VRAM estimada para inferencia: el baseline denso declara 420,0 MB de VRAM pico; para el modelo factorizado no se indica (N/A).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño (66M parámetros), cualquier GPU consumer moderna (RTX 3060 o superior) sería suficiente en teoría.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del backbone (66M parámetros), aunque no está confirmado por el autor.
- Opciones de despliegue: `transformers` (carga vía `AutoModelForSequenceClassification`), `text-embeddings-inference` según los tags; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible (la tabla muestra "N/A tok/s").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-lsc | 66,96M (denso base); factorizado N/A | no disponible | N/A en la ficha | MIT | Repo de 0,0 GB, 2 descargas |
| distilbert-base-uncased | 66,96M | 512 tokens | GLUE ~82% accuracy (referencia del autor) | Apache 2.0 | Ampliamente disponible |
| distilbert-base-uncased-finetuned-sst-2-english | 66,96M | 512 tokens | SST-2 ~91% accuracy (referencia pública) | Apache 2.0 | Ampliamente disponible |
| BERT-base-uncased | 110M | 512 tokens | GLUE superior a DistilBERT en varias tareas | Apache 2.0 | Ampliamente disponible |

La comparativa se basa en datos públicos de los modelos de referencia; los valores del modelo factorizado no están publicados, por lo que no es posible afirmar que iguale o supere a DistilBERT original.

## Limitaciones y advertencias

- Los pesos factorizados no parecen estar disponibles: el tamaño del repositorio es 0,0 GB y la model card muestra "N/A" en parámetros tras factorización, VRAM y throughput.
- No hay métricas de rendimiento verificables: accuracy y F1 aparecen como "N/A", por lo que no se puede confirmar que la factorización SVD preserve la calidad del baseline (~82% accuracy, ~0,819 F1 declarados).
- El ratio de compresión declarado es 1,00x, lo que sugiere que no se ha conseguido reducción efectiva de parámetros ni de huella.
- Solo soporta inglés; no hay capacidades multilingües.
- Riesgo de alucinación: no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de clasificaciones erróneas sin métricas que las acoten.
- La referencia bibliográfica (preprint 2026 de "Hoosha AI Research Team") no incluye enlace ni identificador verificable.
- Licencia MIT: permite uso comercial, pero al no haber pesos ni métricas verificables, el uso en producción no está justificado sin validación propia.
- El nombre del repositorio menciona AGNews mientras los tags citan GLUE; la tarea exacta de fine-tuning no queda clara.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-lsc
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- No se han encontrado en la información proporcionada enlaces a paper, blog, repositorio de código ni demo adicionales.
