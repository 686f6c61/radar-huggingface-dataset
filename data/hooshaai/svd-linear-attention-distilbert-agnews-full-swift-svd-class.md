# Hooshaai/svd-linear-attention-distilbert-agnews-full-swift-svd-class

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-agnews-full-swift-svd-class` es un checkpoint de clasificación de texto derivado de `distilbert/distilbert-base-uncased`, publicado por Hooshaai. Se presenta como una variante factorizada mediante descomposición en valores singulares (SVD) de las proyecciones de atención (Q, K, V, O), orientada a la compresión de modelos y a la eficiencia en inferencia. El autor lo etiqueta como experimento de "linear attention" y compresión post-entrenamiento dentro de un marco denominado `class`.

El modelo conserva la arquitectura DistilBERT de 6 capas, 12 cabezas y dimensión oculta 768, con 66.955.779 parámetros en su versión densa de partida. La model card declara una factorización adaptativa con asignación simétrica de valores singulares (√Σ) para mantener estabilidad numérica en FP16. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia MIT.

Su relevancia es limitada y experimental: el propio autor deja la mayoría de métricas como "N/A" (accuracy, F1, parámetros tras la factorización, VRAM pico y throughput), y no se aportan evidencias cuantitativas de que la compresión preserve el rendimiento. Resulta útil como referencia de técnicas de factorización SVD aplicadas a transformers pequeños, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, dimensión oculta 768) con proyecciones de atención factorizadas por SVD |
| Parametros totales | 66.955.779 (modelo denso de partida); parámetros tras factorización: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`weights.pt`), cargado con `torch.load`; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es DistilBERT, un transformer encoder de 6 capas con 12 cabezas de atención y dimensión oculta de 768, destilado a partir de BERT-base. Sobre este backbone, el autor aplica una etapa de factorización SVD sobre las proyecciones lineales de atención (Q, K, V y O), con rango adaptativo y asignación simétrica de valores singulares (√Σ) para preservar la estabilidad numérica en FP16 sin perder rango de representación. El módulo de compresión se denomina `class` y se describe como compresión post-entrenamiento.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino con RLHF o DPO. La model card menciona el dataset GLUE como referencia de evaluación, aunque el identificador del repositorio alude a AG News. Tampoco se especifica el proceso de destilación ni hiperparámetros de la factorización (rango, umbral de truncado, capas afectadas).

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Codificación de secuencias mediante representaciones de DistilBERT.
- Inferencia compatible con la librería `transformers` y con Text Embeddings Inference (etiqueta `text-embeddings-inference`).
- Compatibilidad declarada con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento extendido.
- Capacidad multilingüe: no disponible; solo se declara inglés.

## Casos de uso

- Clasificación de titulares o noticias por categoría temática: el modelo puede asignar etiquetas a textos cortos en inglés, aprovechando su naturaleza de clasificador de secuencias derivado de DistilBERT.
- Filtrado y enrutado de contenido en pipelines de datos: usar las predicciones para separar documentos por tema antes de etapas posteriores de procesamiento.
- Análisis de sentimiento o moderación básica en inglés: como clasificador ligero para prefiltrar comentarios o reseñas antes de un modelo mayor.
- Etiquetado automático de corpus para entrenamiento: generar etiquetas preliminares sobre grandes volúmenes de texto en inglés con bajo coste computacional.
- Investigación sobre compresión de modelos: servir como punto de partida para reproducir y comparar técnicas de factorización SVD en transformers pequeños.
- Evaluación de eficiencia en inferencia: emplear el checkpoint para medir el impacto de la factorización en latencia y memoria frente al DistilBERT denso.
- Prototipado docente o académico: ejemplo práctico de aplicación de SVD a proyecciones de atención en un modelo de 66 millones de parámetros.

## Benchmarks y rendimiento

La model card incluye una tabla con valores medidos y de referencia, pero la mayoría de las métricas del modelo factorizado figuran como "N/A". Los únicos datos numéricos son los del baseline denso y los parámetros de partida.

| Metrica | Valor medido | Baseline (denso) | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representación preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción estructurada de huella |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead de memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks verificables del modelo factorizado en la información disponible. El ratio de compresión declarado (1,00x) no evidencia reducción efectiva de parámetros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la model card cita 420,0 MB como VRAM pico del baseline denso en FP32/FP16 según contexto, sin confirmar la del modelo factorizado.
- GPU recomendadas: no disponible; por tamaño (66,9 M de parámetros), el modelo cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: sí, con margen amplio; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (carga mediante `AutoModelForSequenceClassification` y `torch.load`), Text Embeddings Inference (según etiquetas), endpoints compatibles. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la model card deja el throughput como "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-swift-svd-class | 66,9 M (denso de partida); factorizado: no disponible | no disponible | Clasificación de texto (en) | MIT | Hugging Face, 2 descargas |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base (encoder) | Apache 2.0 | Hugging Face, ampliamente usado |
| DistilBERT fine-tuned en SST-2 / AG News (comunidad) | ~66,9 M | 512 tokens | Clasificación de texto (en) | Variable (Apache 2.0 / MIT) | Hugging Face, múltiples checkpoints |
| MiniLM-L6 (p. ej. `nreimers/MiniLM-L6-H384-uncased`) | ~22,7 M | 512 tokens | Clasificación / embeddings | Apache 2.0 | Hugging Face |

El checkpoint de Hooshaai no aporta métricas que permitan comparar su rendimiento con estas alternativas; la comparación se limita a tamaño, licencia y disponibilidad. DistilBERT base y sus variantes ajustadas cuentan con evaluación pública en GLUE, mientras que este modelo declara valores "N/A".

## Limitaciones y advertencias

- Métricas de rendimiento no verificables: accuracy, F1, parámetros tras factorización, VRAM y throughput figuran como "N/A" en la model card.
- Ratio de compresión declarado de 1,00x: no hay evidencia de reducción real de parámetros ni de ganancia de eficiencia.
- Solo inglés: no se declara soporte multilingüe.
- Contexto máximo no confirmado en la model card (DistilBERT base admite 512 tokens, pero no se especifica aquí).
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero sí existe riesgo de etiquetas erróneas en dominios distintos al de entrenamiento.
- Sesgos: no se documentan análisis de sesgo; al derivar de DistilBERT/BERT-base, hereda los sesgos de sus datos de preentrenamiento.
- Licencia MIT permisiva para uso comercial, pero el modelo base DistilBERT es Apache 2.0; conviene verificar compatibilidad en despliegues comerciales.
- Repositorio con 2 descargas y 0 likes: sin validación comunitaria ni mantenimiento demostrado.
- Formato de pesos en `weights.pt` (pickle de PyTorch): requiere `torch.load` y no ofrece la seguridad de safetensors.
- Fecha de creación (2026-09-19) y actualización (2026-12-19) posteriores a la mayoría de checkpoints de referencia; la cita bibliográfica apunta a un preprint de 2026 no verificado.
- No se documenta soporte para cuantización ni para motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-swift-svd-class
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Dataset GLUE: https://huggingface.co/datasets/glue
- Cita declarada en la model card: preprint "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models" (Hoosha AI Research Team, 2026); sin enlace disponible.
