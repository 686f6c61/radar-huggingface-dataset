# ml-intern-internal/gpt2-350m-fineweb-edu

## Resumen

`ml-intern-internal/gpt2-350m-fineweb-edu` es un repositorio de Hugging Face que contiene el script de entrenamiento y la configuración para preentrenar desde cero un modelo con la arquitectura y la forma de GPT-2 medium (24 capas, 16 cabezas de atención, dimensión de modelo 1024, vocabulario de 50 257 tokens con el tokenizador de GPT-2 y embeddings atados), con aproximadamente 354 millones de parámetros. El autor es `ml-intern-internal` y el proyecto se enmarca en la iniciativa ML Intern de Hugging Face.

El punto crítico es que el propio autor indica en la model card que el entrenamiento no se ha lanzado todavía y que **no existen pesos en el repositorio**. Se trata, por tanto, de un artefacto de infraestructura de entrenamiento (script, hiperparámetros, plan de checkpoints) y no de un modelo utilizable para inferencia en el momento de redactar esta ficha.

Su relevancia es metodológica: documenta de forma reproducible un pipeline de preentrenamiento a pequeña escala sobre FineWeb-Edu (`sample-10BT`), con un presupuesto objetivo de 300 millones de tokens (una fracción de un objetivo declarado de 20 000 millones) ejecutable en una única GPU A10G de 24 GB. Es un ejemplo de cómo se planifica un run de preentrenamiento con presupuesto acotado, evaluación por pérdida en un conjunto retenido y publicación de checkpoints en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only, causal), forma GPT-2 medium: 24 capas, 16 cabezas, d=1024, embeddings atados |
| Parametros totales | ~354M (350M nominales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (secuencias concatenadas y troceadas en bloques fijos) |
| Tipos de cuantizacion | no disponible (no hay pesos publicados) |
| Idiomas soportados | no disponibles (tokenizador GPT-2, orientado a inglés; no declarado por el autor) |
| Licencia | ODC-BY |
| Formato de pesos | no disponible (el repositorio no contiene pesos; el plan de checkpoints usaría el formato de `transformers`/safetensors) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only causal estándar de tipo GPT-2, con 24 capas, 16 cabezas de atención, dimensión de modelo 1024 y vocabulario de 50 257 tokens usando el tokenizador de GPT-2. Los embeddings de entrada y de salida están atados, lo que da el total de ~354M parámetros. No hay innovaciones arquitectónicas: es una reproducción de la forma GPT-2 medium entrenada desde cero.

El plan de datos usa `HuggingFaceFW/fineweb-edu`, configuración `sample-10BT`, split `train`, en modo streaming, con 1000 documentos retenidos para medir la pérdida de evaluación. Las secuencias se concatenan y se trocean en bloques fijos de 2048 tokens. El optimizador es AdamW fused con learning rate 3e-4, scheduler coseno, 2 % de warmup, weight decay 0.1 y precisión bf16. El presupuesto declarado es de 262 144 tokens por paso × 1144 pasos ≈ 300M tokens, una porción acotada de un objetivo de 20 000 millones de tokens. El hardware previsto es una única A10G (24 GB) con micro-batch 8 × 16 de acumulación y sin checkpointing de activaciones. A un throughput estimado de ~12k tokens/s, los 300M tokens requerirían unas 7 horas; el lanzamiento previsto (`a10g-small`, timeout de 160 minutos) entrenaría unos 130M tokens antes de agotar el tiempo de reloj, dejando el último checkpoint en el Hub. El run completo de 20B tokens se estima en ~8×A100 durante ~7 horas. Los checkpoints se evalúan y se suben cada 100 pasos con `hub_strategy="checkpoint"`.

## Capacidades

No hay capacidades verificables porque no existen pesos entrenados en el repositorio. Según la configuración declarada, el modelo resultante tendría:

- Generación de texto autoregresiva en inglés (tokenizador GPT-2), limitada a bloques de 2048 tokens.
- Modelado de lenguaje causal y cálculo de perplejidad; el autor define la evaluación mediante pérdida sobre 1000 documentos retenidos de FineWeb-Edu.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de razonamiento extendido.
- No se declara soporte multimodal (visión, audio) ni multilingüe.
- No se declara ajuste por instrucciones (SFT, RLHF o DPO): el plan es únicamente preentrenamiento.

## Casos de uso

- Reproducibilidad de pipelines de preentrenamiento: el repositorio sirve como plantilla ejecutable (script `train.py`, hiperparámetros, configuración de `accelerate` y `transformers`) para validar infraestructura de entrenamiento en una sola A10G antes de escalar a runs mayores.
- Estudio de leyes de escalado a pequeña escala: el presupuesto de 300M tokens frente a un objetivo de 20B permite medir la curva de pérdida en función de tokens vistos y comparar con puntos intermedios publicados en la literatura.
- Experimentos académicos de bajo coste: un modelo de ~354M parámetros con contexto de 2048 tokens es adecuado como línea base para estudiar tokenización, inicialización o schedules de learning rate sin requerir clústeres.
- Evaluación de calidad de datos: la pérdida en los 1000 documentos retenidos de FineWeb-Edu permite comparar configuraciones de datos (por ejemplo, distintas mezclas o filtrados) manteniendo arquitectura y presupuesto constantes.
- Benchmarking de throughput y eficiencia: el plan documenta throughput esperado (~12k tokens/s en A10G) y el efecto del límite de tiempo de reloj, útil para dimensionar jobs con timeout en plataformas gestionadas.
- Base para ajuste posterior: si el run se completa, el checkpoint resultante podría servir como punto de partida para fine-tuning supervisado en tareas de clasificación o generación en inglés, aunque no hay validación publicada de ello.
- Docencia y formación: el repositorio ilustra de forma compacta el ciclo completo de un preentrenamiento (datos en streaming, bloques fijos, AdamW fused, bf16, checkpoints con reanudación y métricas en Trackio).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta MMLU, HumanEval, GSM8K ni pérdidas de evaluación: el entrenamiento no se ha ejecutado. Las únicas cifras de rendimiento son estimaciones de throughput (~12k tokens/s en A10G) y de duración del run (~7 h para 300M tokens en A10G; ~7 h en 8×A100 para 20B tokens).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos. Como referencia teórica para un modelo de ~354M parámetros en bf16, los pesos ocuparían aproximadamente 0,7 GB, más la caché KV para contexto de 2048 tokens; en cuantización de 8 bits o 4 bits sería aún menor, pero no hay artefactos publicados que lo confirmen.
- GPU recomendadas para entrenamiento: el autor especifica una única A10G (24 GB) para el run de 300M tokens y ~8×A100 para el objetivo de 20B tokens.
- Cabe en GPU de consumo: previsiblemente sí (cualquier GPU con 8 GB o más podría alojar un modelo de este tamaño en bf16 o fp16), pero no hay pesos ni pruebas publicadas que lo verifiquen.
- Opciones de despliegue: no disponible. No hay archivos GGUF, safetensors ni configuración de inferencia en el repositorio; el plan de entrenamiento usa `torch`, `transformers==5.27.0`, `datasets==5.2.0`, `accelerate==1.16.0` y `trackio==0.47.0`.
- Latencia y throughput: entrenamiento estimado en ~12k tokens/s en A10G; no hay datos de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| ml-intern-internal/gpt2-350m-fineweb-edu | ~354M | 2048 | Plan: 300M tokens de FineWeb-Edu (no ejecutado) | ODC-BY | No (sin pesos) |
| GPT-2 medium (OpenAI) | 355M | 1024 | WebText, ~40 GB de texto | MIT | Si (checkpoints públicos) |
| GPT-2 medium reentrenado sobre FineWeb-Edu (referencias de la comunidad) | ~355M | 1024-2048 | Variable según run | Variable | Parcial, según repositorio |
| Modelos de ~350M tipo Pythia-410M | 410M | 2048 | The Pile, 300B tokens | Apache 2.0 | Si |

La comparación relevante es que este repositorio replica la forma de GPT-2 medium pero con un presupuesto de entrenamiento muy inferior (300M tokens frente a los cientos de miles de millones de Pythia o el corpus WebText de GPT-2) y sin pesos publicados, por lo que no es comparable en rendimiento con ninguno de los modelos de la tabla.

## Limitaciones y advertencias

- No existen pesos en el repositorio: el propio autor indica que el run no se ha lanzado. El modelo no se puede descargar ni evaluar.
- El presupuesto de entrenamiento es muy reducido (300M tokens, y ~130M en el lanzamiento previsto con timeout de 160 minutos), muy por debajo de lo necesario para un modelo competitivo; se espera una perplejidad alta y una calidad de generación limitada.
- Solo preentrenamiento: no hay ajuste por instrucciones, RLHF ni DPO, por lo que no cabe esperar comportamiento de asistente ni seguimiento de instrucciones.
- Idioma: el tokenizador de GPT-2 está orientado al inglés y el autor no declara idiomas soportados; el rendimiento en castellano sería previsiblemente pobre.
- Contexto limitado a 2048 tokens, sin mecanismos de extensión.
- Sesgos y alucinaciones: no hay evaluación publicada; al entrenarse sobre FineWeb-Edu (texto web filtrado con criterio educativo) heredaría los sesgos del corpus, pero no hay mediciones.
- Licencia ODC-BY: permite uso comercial con atribución, pero al no haber pesos la cuestión es teórica por ahora.
- Los enlaces de la model card apuntan a lanzar o continuar el entrenamiento mediante ML Intern; conviene tratarlos como parte del flujo del autor y no como instrucciones para el lector.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/gpt2-350m-fineweb-edu
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper de FineWeb-Edu (Penedo et al., 2024): https://arxiv.org/abs/2406.17557
- Dashboard de métricas (Trackio): https://huggingface.co/spaces/GuillaumeSalouHF/gpt2-350m-fineweb-edu-trackio
- ML Intern (modo de lanzamiento): https://hf.co/chat?mode=ml-intern
