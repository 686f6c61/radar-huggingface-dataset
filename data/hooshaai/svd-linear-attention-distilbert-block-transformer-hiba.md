# Hooshaai/svd-linear-attention-distilbert-block-transformer-hiba

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-block-transformer-hiba` es una variante comprimida y factorizada de DistilBERT, publicada por Hooshaai, orientada a clasificación de texto en inglés. Se construye sobre `distilbert/distilbert-base-uncased` (6 capas transformer, 12 cabezas de atención, dimensión oculta 768) y aplica una etapa de factorización por descomposición en valores singulares (SVD) sobre las proyecciones de atención Q, K, V y O, mediante un módulo denominado `hiba`.

El objetivo declarado es reducir la huella del modelo y la memoria de inferencia sin perder capacidad de representación, aplicando una asignación simétrica de valores singulares ($\sqrt{\Sigma}$) para mantener estabilidad numérica en FP16. La model card reporta entrenamiento/evaluación en GLUE con métricas de accuracy y F1, aunque los valores concretos de rendimiento del modelo comprimido aparecen como no disponibles (N/A).

Es relevante ahora como ejemplo práctico de compresión post-entrenamiento aplicada a un encoder pequeño de uso común, con licencia MIT y pesos compatibles con el ecosistema `transformers`. El repositorio es de tamaño 0.0 GB, con 16 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, 12 cabezas, 768 de dimensión oculta) con atención factorizada por SVD y módulo `hiba` |
| Parametros totales | 66.955.779 (según la model card; el número tras la factorización se reporta como N/A) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base DistilBERT admite 512 tokens |
| Tipos de cuantizacion | no disponible (la model card menciona estabilidad en FP16, no cuantización) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (state_dict de PyTorch cargado con `torch.load`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema de DistilBERT: 6 capas de encoder, 12 cabezas de atención y 768 dimensiones ocultas, con un total de 66.955.779 parámetros antes de la compresión. Sobre esa base, el módulo `hiba` aplica una etapa de factorización post-entrenamiento mediante SVD sobre las proyecciones lineales de atención (Q, K, V y O), de modo que el rango se trunca en un subespacio adaptativo. La model card indica que el rank SVD es "adaptive" frente al rank 768 del modelo completo.

El entrenamiento y la evaluación se enmarcan en el conjunto GLUE, con métricas declaradas de accuracy y F1. La model card no detalla número de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF o DPO (procedimientos poco habituales en un encoder de clasificación). Tampoco se especifica el proceso de generación de los pesos factorizados ni el procedimiento de validación, más allá de un estado de verificación "PASS". La innovación técnica declarada es la asignación simétrica $\sqrt{\Sigma}$ de valores singulares para preservar estabilidad numérica en FP16 sin reducir el rank de representación.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Codificación de frases y representaciones contextuales propias de DistilBERT.
- Evaluación sobre GLUE (la model card declara accuracy y F1 como métricas).
- Atención factorizada por SVD con rank adaptativo.
- No se declara soporte de tool calling, función calling, agentes, multi-step reasoning, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingüe: no; el modelo base es `distilbert-base-uncased` y los idiomas declarados se limitan a inglés.

## Casos de uso

- Clasificación de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo puede sustituir a un DistilBERT completo en pipelines de inferencia por lotes, con menor huella de memoria si la factorización reduce el tamaño efectivo.
- Moderación de contenido en inglés: clasificación binaria o multiclase de comentarios, con despliegue ligero en CPU o GPU de gama baja dado el tamaño del encoder.
- Enrutado de tickets de soporte: clasificación de consultas entrantes por categoría antes de asignarlas a un equipo, aprovechando la ventana de contexto de hasta 512 tokens del modelo base.
- Filtrado de datos en pipelines de investigación: etiquetado automático de grandes volúmenes de texto para construir datasets de entrenamiento o validación.
- Detección de spam o abuso en foros y comentarios, con inferencia de baja latencia en entornos de producción con recursos limitados.
- Componente de clasificación en pipelines de búsqueda o recomendación: puntuación de relevancia o categorización de documentos cortos en inglés.
- Evaluación comparativa de técnicas de compresión: el propio modelo sirve como referencia reproducible para medir el efecto de la factorización SVD sobre el rendimiento en GLUE.

## Benchmarks y rendimiento

La model card incluye una tabla de métricas, pero los valores medidos del modelo comprimido aparecen como N/A. Los únicos valores numéricos disponibles son los del baseline denso.

| Metrica | Valor medido | Baseline (denso) |
|---|---|---|
| Accuracy | N/A | ~82,00 % |
| F1 | N/A | ~0,8190 |
| Rank SVD | adaptativo | 768 (completo) |
| Ratio de compresión | 1,00x | 1,00x |
| Parámetros antes | 66.955.779 | 66.955.779 |
| Parámetros después | N/A | 66.955.779 |
| VRAM pico | N/A MB | 420,0 MB |
| Throughput | N/A tok/s | baseline |

No se han publicado resultados de benchmarks del modelo comprimido en la información disponible, más allá de la referencia al baseline. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card cita 420,0 MB como VRAM pico del baseline denso; para el modelo factorizado el dato aparece como N/A. Con 66,9 M de parámetros en FP16, la estimación teórica de pesos ronda los 130-140 MB, más overhead de activaciones.
- GPU recomendadas: no se especifican. Por tamaño, el modelo es compatible con cualquier GPU consumer (RTX 3060, RTX 4090) y previsiblemente con CPU.
- Cabe en GPU consumer: sí, con holgura, tanto en el modelo denso (420 MB pico declarados) como en una versión factorizada de menor tamaño.
- Opciones de despliegue: la model card muestra carga manual con `torch.load` de `weights.pt` y tokenizador de `distilbert-base-uncased`; no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI. El tag `endpoints_compatible` sugiere compatibilidad con los endpoints de Hugging Face.
- Latencia y throughput: no disponibles (aparecen como N/A tok/s en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-block-transformer-hiba | 66.955.779 antes de factorizar; después N/A | no disponible (base: 512) | N/A en la model card | MIT | Hugging Face, `weights.pt` |
| distilbert/distilbert-base-uncased | 66,9 M | 512 | baseline ~82,00 % accuracy, ~0,8190 F1 en GLUE según la card | Apache 2.0 | Hugging Face, safetensors |
| Modelos de clasificación sobre DistilBERT (p. ej. fine-tunes de GLUE) | ~66,9 M | 512 | no disponible | variable | Hugging Face |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Los valores de rendimiento del modelo comprimido (accuracy, F1, parámetros tras factorizar, VRAM pico, throughput) aparecen como N/A en la model card, por lo que no hay evidencia cuantitativa del impacto de la compresión.
- El ratio de compresión declarado es 1,00x, por lo que a efectos prácticos no se demuestra reducción de huella en los datos publicados.
- El modelo solo soporta inglés; no es adecuado para tareas multilingües.
- La ventana de contexto del modelo base es de 512 tokens; no se declara una longitud mayor para esta variante.
- Riesgo de sesgo y alucinación: al ser un encoder de clasificación, el riesgo de alucinación generativa es bajo, pero el modelo hereda los sesgos de `distilbert-base-uncased` y de los datos de GLUE.
- Los pesos se distribuyen en un único `weights.pt` cargado con `torch.load`; esto impide el uso de formatos seguros estándar como safetensors y obliga a revisar la confianza en el checkpoint antes de cargarlo.
- Para uso comercial, la licencia MIT es permisiva, pero conviene verificar la licencia del modelo base (DistilBERT, Apache 2.0) y las condiciones de los datasets de evaluación.
- La model card incluye una cita a un paper de arXiv de 2026; no se ha verificado su existencia en la información disponible.
- El repositorio es de tamaño 0.0 GB y tiene 16 descargas y 0 likes; la validación externa es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-block-transformer-hiba
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/glue
- Licencia MIT: https://opensource.org/licenses/MIT
- Paper citado en la model card: "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team, arXiv preprint, 2026 (sin URL ni identificador disponible en la información proporcionada).
