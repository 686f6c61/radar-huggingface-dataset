# Hooshaai/svd-linear-attention-distilbert-mnli-full-mgie-budget

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-mnli-full-mgie-budget` es una variante comprimida de DistilBERT orientada a clasificación de texto, concretamente a la tarea MNLI del benchmark GLUE. Lo publica el usuario Hooshaai bajo licencia MIT y se presenta como un experimento de compresión post-entrenamiento mediante descomposición en valores singulares (SVD) de las proyecciones de atención, con un módulo denominado "budget" y una etapa de factorización de las proyecciones Q, K, V y O.

La arquitectura subyacente es DistilBERT (6 capas de transformer, 12 cabezas, dimensión oculta de 768), con un total declarado de 66.955.779 parámetros antes de la factorización. El modelo está pensado para inferencia eficiente en entornos con restricciones de memoria, aunque la propia model card deja la mayoría de métricas finales como "N/A", por lo que no es posible verificar el impacto real de la compresión.

Su relevancia es limitada y fundamentalmente experimental: se trata de un repositorio con 1 descarga y 0 likes, tamaño de repo de 0.0 GB y métricas sin rellenar, lo que sugiere un artefacto de investigación más que un modelo listo para producción. Aun así, resulta interesante como ejemplo de técnica de factorización SVD aplicada a modelos encoder pequeños para clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, 768 de dimensión oculta) con factorización SVD de proyecciones de atención |
| Parametros totales | 66.955.779 (antes de la factorización); después: no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base usa típicamente 512 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible (la model card menciona estabilidad numérica en FP16, sin detallar esquemas de cuantización) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (`weights.pt`) descargado vía `huggingface_hub`; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased` y aplica una etapa de factorización post-entrenamiento sobre las proyecciones de atención lineal (Q, K, V, O) mediante descomposición en valores singulares. La model card describe una asignación simétrica de valores singulares con raíz cuadrada ($\sqrt{\Sigma}$) para mantener estabilidad numérica en FP16 sin perder rango de representación. El módulo de compresión se denomina "budget" y el rango SVD se describe como "adaptive".

No se proporcionan detalles sobre el dataset de entrenamiento o ajuste fino más allá de la referencia a GLUE y a la tarea MNLI (inferencia de lenguaje natural multigénero). Tampoco se especifica el número de tokens de entrenamiento, la composición del corpus ni si hubo etapas de RLHF o DPO, algo esperable en un modelo encoder de clasificación. La model card incluye una referencia a un supuesto artículo de 2026 titulado "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", pero no se enlaza ningún preprint verificable.

## Capacidades

- Clasificación de texto (pipeline `text-classification`), orientada a la tarea MNLI de GLUE (inferencia de relación entre premisa e hipótesis).
- Generación de representaciones textuales de tipo encoder, aprovechables para tareas downstream de clasificación y similitud.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés, según el campo `language: en`.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de pares de frases (NLI): el modelo está ajustado para determinar si una hipótesis se sigue, contradice o es neutral respecto a una premisa, lo que permite usarlo en pipelines de verificación factual o detección de contradicciones en documentos.
- Filtrado de contenido en moderación: al ser un encoder pequeño y rápido, puede clasificar pares de texto en tiempo real para detectar incoherencias o afirmaciones contradictorias en sistemas de revisión.
- Enrutamiento de consultas en asistentes: usar la salida de clasificación para decidir si una consulta del usuario es coherente con el contexto recuperado antes de invocar un modelo generativo mayor.
- Evaluación de calidad en pipelines de anotación: clasificar automáticamente pares de textos anotados para detectar etiquetas inconsistentes en conjuntos de datos de entrenamiento.
- Búsqueda semántica ligera: aprovechar las representaciones del encoder para reordenar resultados en un sistema de recuperación con recursos limitados de cómputo.
- Experimentación académica en compresión de modelos: servir como referencia reproducible para estudiar el efecto de la factorización SVD en modelos encoder pequeños, comparando el checkpoint factorizado con el DistilBERT original.

## Benchmarks y rendimiento

La model card incluye una tabla de métricas, pero la mayoría de los valores medidos aparecen como "N/A", por lo que no hay resultados verificables del modelo factorizado. Los únicos datos numéricos son los del baseline denso.

| Metrica | Modelo factorizado | Baseline (denso) |
|---|---|---|
| Accuracy | N/A | ~82,00 % |
| F1 | N/A | ~0,8190 |
| Rango SVD | adaptive | 768 (completo) |
| Ratio de compresion | 1,00x | 1,00x |
| Parametros (antes) | 66.955.779 | 66.955.779 |
| Parametros (despues) | N/A | 66.955.779 |
| VRAM pico | N/A | 420,0 MB |
| Throughput | N/A | baseline |

No se han publicado resultados de benchmarks verificables del modelo comprimido en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo factorizado; el baseline denso reporta 420,0 MB de VRAM pico.
- GPU recomendadas: no se especifican; por tamaño (modelo encoder de ~67 M de parámetros), cabría en cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño del baseline; no confirmado para la versión factorizada.
- Opciones de despliegue: la model card indica compatibilidad con `text-embeddings-inference` y `endpoints_compatible` según los tags; el código de ejemplo usa `transformers` y `torch.load` sobre `weights.pt`, no un `from_pretrained` estándar, lo que complica el despliegue directo con vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-mnli-full-mgie-budget | 66.955.779 (antes de factorizar) | no disponible | MIT | Hugging Face, 1 descarga |
| distilbert/distilbert-base-uncased | ~66 M | 512 tokens (típico) | Apache 2.0 | Hugging Face, ampliamente usado |
| distilbert-base-uncased-finetuned-sst-2-english | ~66 M | 512 tokens (típico) | Apache 2.0 | Hugging Face, muy descargado |
| roberta-base (MNLI fine-tuned) | ~125 M | 512 tokens | MIT | Hugging Face |

El modelo de Hooshaai comparte arquitectura y tamaño con DistilBERT base, pero no hay métricas publicadas que permitan comparar su rendimiento con las alternativas. La licencia MIT es permisiva, aunque la falta de documentación sobre el checkpoint factorizado limita su uso en producción frente a los modelos oficiales de Hugging Face.

## Limitaciones y advertencias

- Las métricas finales del modelo factorizado (accuracy, F1, parámetros tras compresión, VRAM, throughput) aparecen como "N/A" en la model card, por lo que no hay evidencia publicada de que la compresión preserve el rendimiento.
- El ratio de compresión declarado es 1,00x, lo que sugiere que la factorización no reduce el tamaño del modelo en la práctica, a pesar de la nomenclatura "budget".
- El checkpoint se distribuye como `weights.pt` y requiere carga manual con `torch.load`, no como un modelo `transformers` estándar; esto puede complicar la integración con herramientas de despliegue.
- Solo soporta inglés, lo que limita su uso en aplicaciones multilingües.
- Riesgo de alucinación no aplica directamente por ser un modelo de clasificación, pero sí existe riesgo de clasificaciones erróneas en dominios fuera de la distribución de GLUE/MNLI.
- No se documentan sesgos conocidos ni evaluaciones de robustez.
- La referencia bibliográfica citada no enlaza a un preprint verificable, lo que reduce la trazabilidad científica del método.
- El repositorio tiene 1 descarga y 0 likes, sin señales de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-mnli-full-mgie-budget
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/glue
- Licencia MIT: https://opensource.org/licenses/MIT
