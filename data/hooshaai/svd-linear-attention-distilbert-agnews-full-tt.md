# Hooshaai/svd-linear-attention-distilbert-agnews-full-tt

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-agnews-full-tt` es una variante comprimida de DistilBERT-base-uncased orientada a clasificación de texto en inglés, publicada por Hooshaai. Aplica una factorización por descomposición en valores singulares (SVD) sobre las proyecciones de atención lineal (Q, K, V, O) y un post-entrenamiento de compresión etiquetado como "tt", con el objetivo de reducir la huella estructural del backbone sin perder representación.

El modelo parte de DistilBERT (6 capas transformer, 12 cabezas, dimensión oculta 768, 66.955.779 parámetros en su versión densa) y se presenta como un checkpoint factorizado y validado, entrenado o ajustado sobre GLUE y evaluado en la tarea AG News. La model card reporta un estado de verificación "PASS", pero deja la mayoría de métricas cuantitativas (accuracy, F1, parámetros tras la factorización, VRAM pico y throughput) como "N/A".

Es relevante como ejemplo de técnica de compresión post-entrenamiento aplicada a un encoder pequeño y desplegable en entornos con recursos limitados, y porque emplea asignación simétrica √Σ de valores singulares para mantener estabilidad numérica en FP16. No obstante, la ausencia de métricas verificables limita seriamente su evaluación rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, 768 dimensiones ocultas) con factorización SVD de proyecciones de atención lineal |
| Parametros totales | 66.955.779 (modelo denso base); parámetros tras factorización: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base usa 512 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible (el autor no lista GGUF, bitsandbytes ni cuantizaciones explícitas) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (state dict de PyTorch); repo de 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es DistilBERT, un transformer encoder derivado de BERT-base-uncased mediante destilación, con 6 capas, 12 cabezas de atención y dimensión oculta de 768. Sobre ese backbone, el autor aplica una etapa de factorización SVD a las proyecciones lineales de la atención (Q, K, V y O), presentándola como "atención lineal" en el nombre del repositorio. La model card indica que el rango de descomposición es adaptativo y que se emplea una asignación simétrica √Σ de los valores singulares para preservar el rango de representación y la estabilidad numérica en FP16.

El módulo de compresión se denomina "tt" y se describe como post-entrenamiento. El dataset listado en las etiquetas es GLUE y la tarea declarada es clasificación de texto; el nombre del repositorio hace referencia a AG News ("agnews"), pero la model card no detalla la composición del conjunto de entrenamiento ni el número de tokens procesados. No se documenta RLHF, DPO ni ajuste por preferencias. Tampoco se describe ninguna innovación de decodificación especulativa ni mecanismos de atención de contexto extendido.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`), orientada a categorización de noticias u oraciones cortas.
- Codificación de secuencias mediante representaciones de DistilBERT factorizadas.
- Inferencia en PyTorch con carga manual del state dict (`weights.pt`) desde el Hub.
- Compatibilidad declarada con `text-embeddings-inference` y endpoints compatibles según las etiquetas del repositorio.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling ni de agentes.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.

## Casos de uso

- Clasificación de titulares y noticias en inglés: el modelo puede etiquetar textos breves en categorías temáticas (estilo AG News) en pipelines de agregación de contenidos, aprovechando su tamaño reducido y su naturaleza de encoder.
- Filtrado y moderación de contenido en inglés: como clasificador binario o multiclase de textos cortos, encaja en servicios de moderación con baja latencia y sin necesidad de GPU dedicada.
- Enrutamiento de tickets o consultas: en sistemas de atención al cliente, puede asignar consultas en inglés a colas o departamentos mediante clasificación supervisada previa.
- Análisis de sentimiento y clasificación de reseñas: con un ajuste adicional sobre datos propios, el backbone DistilBERT factorizado sirve como base para tareas de sentimiento o intención.
- Prototipado de investigación en compresión de modelos: el checkpoint sirve como referencia reproducible para estudiar el efecto de la factorización SVD en proyecciones de atención y comparar con el DistilBERT denso original.
- Despliegue en entornos con recursos limitados: al tratarse de un encoder de ~67 millones de parámetros (antes de factorización) y un repo de 0,1 GB, es viable en CPU o en GPU consumer para inferencia por lotes de clasificación.
- Experimentos de destilación y eficiencia energética: puede integrarse en estudios comparativos de modelos comprimidos frente a alternativas densas en tareas GLUE.

## Benchmarks y rendimiento

| Metrica | Valor medido | Baseline (denso) | Impacto reportado |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representación preservada |
| Rango SVD / descomposición | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción estructural de huella |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead de memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

Los valores de accuracy, F1, parámetros tras factorización, VRAM pico y throughput no están disponibles en la información proporcionada. El ratio de compresión reportado es 1,00x, lo que no evidencia una reducción efectiva de parámetros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el baseline denso de DistilBERT se reporta con 420,0 MB de VRAM pico en la model card.
- GPU recomendadas: no especificadas por el autor; por tamaño, el modelo es compatible con GPU consumer (RTX 3060, RTX 4090) y con GPU de datacenter (A100, H100) sin requisitos especiales.
- Cabe en GPU consumer: sí, por el tamaño del backbone (repo de 0,1 GB y ~67 millones de parámetros en el modelo denso).
- Opciones de despliegue: PyTorch con `transformers` (carga manual de `weights.pt`), `text-embeddings-inference` según las etiquetas; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card marca "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-tt | 66.955.779 (denso base); factorizado N/A | no disponible | Accuracy y F1 N/A en la ficha | MIT | Hugging Face (6 descargas) |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | Referencia GLUE ~79-82 según tarea | Apache 2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | ~110 M | 512 tokens | GLUE superior a DistilBERT en varias tareas | Apache 2.0 | Hugging Face |
| MiniLM-L6 (p. ej. `microsoft/MiniLM-L12-H384-uncased`) | ~33 M (L12) | 512 tokens | GLUE competitivo con DistilBERT | MIT/Apache según variante | Hugging Face |

La comparativa se apoya en datos conocidos de los modelos de referencia; el modelo de Hooshaai no publica métricas que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- Ausencia de métricas verificables: accuracy, F1, parámetros tras factorización, VRAM y throughput figuran como "N/A", lo que impide validar las afirmaciones de compresión y preservación de rendimiento.
- Ratio de compresión reportado de 1,00x: no se demuestra una reducción efectiva de parámetros frente al modelo denso.
- Idiomas: solo inglés; no apto para tareas multilingües sin ajuste adicional.
- Sesgos: al derivar de DistilBERT-base-uncased y entrenarse sobre GLUE/AG News, hereda sesgos de esos corpus; no se documentan análisis de sesgo.
- Riesgo de alucinación: bajo en clasificación, pero el modelo no está diseñado para generación de texto libre.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base DistilBERT tiene su propia licencia (Apache 2.0) que debe respetarse.
- Reproducibilidad: la carga se realiza manualmente desde `weights.pt`; no se garantiza compatibilidad directa con `AutoModelForSequenceClassification.from_pretrained(repo_id)` sin adaptación.
- Madurez: 6 descargas y 0 likes en el momento de la consulta; sin evidencia de uso en producción ni de revisión por pares.
- La referencia bibliográfica de la model card es un preprint de 2026 sin enlace verificable.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-tt
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Dataset GLUE: https://huggingface.co/datasets/glue
