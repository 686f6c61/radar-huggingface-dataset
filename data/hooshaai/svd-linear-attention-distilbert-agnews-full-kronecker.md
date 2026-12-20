# Hooshaai/svd-linear-attention-distilbert-agnews-full-kronecker

## Resumen

`Hooshaai/svd-linear-attention-distilbert-agnews-full-kronecker` es un checkpoint derivado de DistilBERT (`distilbert-base-uncased`) al que se le ha aplicado una compresión post-entrenamiento mediante descomposición en valores singulares (SVD) de las proyecciones de atención (Q, K, V, O) y un motor de módulos denominado "kronecker". El autor es Hooshaai y el modelo está orientado a clasificación de texto en inglés, con la etiqueta de pipeline `text-classification`.

El objetivo declarado es reducir la huella del modelo (66.955.779 parámetros en el backbone denso original, 6 capas, 12 cabezas, dimensión oculta 768) mediante truncado de subespacios y factorización, manteniendo la representación numérica en FP16. La model card indica que se ha validado con estado "PASS", pero no publica cifras concretas de accuracy, F1, parámetros tras la factorización ni VRAM medida.

Su relevancia es limitada y experimental: se trata de un artefacto de investigación con 2 descargas y 0 likes, sin resultados de benchmarks numéricos publicados, por lo que debe tratarse como una prueba de concepto de compresión más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DistilBERT (6 capas, 12 cabezas, 768 de dimensión oculta) con proyecciones de atención factorizadas por SVD |
| Parametros totales | 66.955.779 antes de la factorización; después: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base trabaja típicamente con 512 tokens, pero no se especifica en la ficha) |
| Tipos de cuantizacion | No disponible (la model card menciona estabilidad en FP16, no cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (checkpoint de PyTorch) descargado vía `huggingface_hub`; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas con 12 cabezas de atención y dimensión oculta de 768, inicializado desde `distilbert-base-uncased`. Sobre ese backbone se aplica una etapa de factorización post-entrenamiento: las proyecciones lineales de atención (Q, K, V y O) se descomponen mediante SVD con rango adaptativo, y se emplea un "module engine" llamado `kronecker` para la reestructuración de los pesos. La model card menciona una asignación simétrica de valores singulares mediante raíz cuadrada de Sigma para mantener estabilidad numérica en FP16 sin perder rango de representación.

No se detalla el proceso de entrenamiento posterior a la factorización, ni el número de tokens, ni si hubo ajuste fino, RLHF o DPO. La model card cita un dataset `glue` como referencia de evaluación, pero el nombre del repositorio hace referencia a AG News, lo que introduce ambigüedad sobre el conjunto real de evaluación. No se documenta ninguna innovación adicional como decodificación especulativa o atención lineal propiamente dicha más allá de la factorización SVD.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Codificación de secuencias mediante un encoder DistilBERT factorizado.
- Inferencia en FP16 con asignación simétrica de valores singulares para estabilidad numérica.
- Compatibilidad con `transformers` y con `text-embeddings-inference` / endpoints compatibles según las etiquetas del repositorio.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles (solo inglés).

## Casos de uso

- Clasificación de titulares de noticias en inglés: el modelo está etiquetado con AG News en el nombre y puede usarse para asignar categorías temáticas a titulares o textos cortos, aprovechando que DistilBERT está preentrenado en inglés y es ligero.
- Filtrado de contenido en pipelines de ingesta: clasificar documentos entrantes por temática antes de almacenarlos o enrutarlos, con un coste de inferencia bajo al tratarse de un encoder de 6 capas.
- Moderación de comentarios: clasificación binaria o multiclase de textos cortos en inglés para detectar categorías de riesgo, siempre que se valide el rendimiento real del checkpoint factorizado.
- Experimentación en compresión de modelos: servir como referencia para investigar el impacto de la factorización SVD de proyecciones de atención en tareas de clasificación, comparando contra el DistilBERT denso original.
- Prototipado académico de atención eficiente: usar el checkpoint para reproducir el pipeline de factorización descrito en la model card y medir la degradación de accuracy en GLUE.
- Clasificación de tickets o correos en inglés: en un entorno de soporte, etiquetar solicitudes por categoría con un modelo pequeño que puede ejecutarse en CPU o en GPU de gama baja.
- Extracción de embeddings para búsqueda semántica: aunque el pipeline declarado es clasificación, el encoder puede emplearse para generar representaciones de frases en inglés en sistemas de recuperación simples.

## Benchmarks y rendimiento

La model card incluye una tabla con métricas, pero los valores medidos aparecen como "N/A":

| Metrica | Valor medido | Baseline (Dense) | Impacto |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representación preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción estructurada |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks numéricos verificables en la información disponible. El baseline de ~82,00% de accuracy y F1 ~0,8190 corresponde al modelo denso de referencia según la propia ficha, no al checkpoint factorizado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma medida; la model card cita 420,0 MB como VRAM pico del baseline denso, lo que sugiere que el modelo factorizado debería caber holgadamente en GPUs consumer.
- GPU recomendadas: no se especifican; por tamaño (DistilBERT base, ~67M parámetros), cualquier GPU con al menos 2 GB de VRAM debería ser suficiente, incluidas RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU moderna con 2 GB o más de VRAM; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (carga vía `AutoModelForSequenceClassification` y `hf_hub_download` del archivo `weights.pt`), `text-embeddings-inference` y endpoints compatibles según las etiquetas del repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser un encoder de clasificación no es el formato habitual de esas herramientas.
- Latencia y throughput estimados: no disponibles (la model card marca N/A tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-kronecker | 66.955.779 antes de factorizar; después no disponible | No disponible | Sin métricas numéricas publicadas | MIT | Hugging Face, 2 descargas |
| distilbert/distilbert-base-uncased | 66.955.779 | 512 tokens (típico de DistilBERT) | Baseline citado: ~82,00% accuracy, F1 ~0,8190 en la tarea de referencia | Apache 2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | ~110M | 512 tokens | Superior a DistilBERT en GLUE en la mayoría de tareas | Apache 2.0 | Hugging Face |
| MiniLM-L6 (p. ej. `microsoft/MiniLM-L12-H384-uncased`) | ~33M (L12) / ~22M (L6) | 512 tokens | Rendimiento cercano a BERT base con menor tamaño | MIT / Apache 2.0 según variante | Hugging Face |

La comparativa se basa en características conocidas de los modelos de referencia; no hay datos de rendimiento publicados para el checkpoint factorizado que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- Ausencia total de métricas numéricas: accuracy, F1, parámetros tras factorización, VRAM y throughput aparecen como "N/A" en la model card, por lo que no hay evidencia cuantitativa de que la compresión preserve el rendimiento.
- Ambigüedad del conjunto de evaluación: el repositorio se llama "agnews" pero la model card declara `datasets: glue`; no queda claro qué tarea se ha evaluado realmente.
- Riesgo de alucinación: al ser un modelo de clasificación, no genera texto, pero puede asignar etiquetas incorrectas con alta confianza si la factorización degrada la representación.
- Sesgos: no se documentan análisis de sesgo; al derivar de `distilbert-base-uncased`, hereda los sesgos del corpus inglés de preentrenamiento.
- Limitaciones de idioma: solo inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base DistilBERT tiene su propia licencia (Apache 2.0) que conviene revisar y respetar en la redistribución.
- Caveat de producción: el repositorio tiene 2 descargas y 0 likes, el tamaño del repo es 0.0 GB (posiblemente pesos no subidos o muy pequeños) y el formato es un `weights.pt` personalizado, no un checkpoint estándar de `transformers`; habría que verificar la integridad y compatibilidad de los pesos antes de cualquier uso.
- La carga mostrada en la model card descarga `weights.pt` y lo carga con `torch.load`, sin indicar cómo mapear ese `state_dict` al modelo de `transformers`; el flujo de reproducción está incompleto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-kronecker
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Cita referenciada en la model card (arXiv preprint, 2026): "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team; no se proporciona URL directa.
