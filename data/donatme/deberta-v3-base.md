# Donatme/deberta-v3-base

## Resumen

DeBERTa-v3-base es un modelo de lenguaje encoder-only de Microsoft (investigación original firmada por Pengcheng He, Jianfeng Gao y Weizhu Chen) publicado bajo el identificador `microsoft/deberta-v3-base`, aquí redistribuido en el repositorio `Donatme/deberta-v3-base`. Está especializado en comprensión del lenguaje natural (NLU) y en la tarea de rellenado de máscaras (fill-mask), no en generación libre de texto.

La arquitectura combina atención desentrelazada (disentangled attention) con un decodificador de máscara mejorado, incorporando en la versión v3 un preentrenamiento de estilo ELECTRA con compartición de embeddings desacoplada por gradiente, lo que mejora la eficiencia del entrenamiento y el rendimiento en tareas downstream. El modelo tiene 12 capas y un tamaño oculto de 768, con 86 millones de parámetros en el backbone y un vocabulario de 128.000 tokens que aporta 98 millones de parámetros en la capa de embeddings.

Es relevante porque, pese a su tamaño compacto, alcanza resultados competitivos en tareas NLU como SQuAD 2.0 y MNLI frente a alternativas base de tamaños similares, y se distribuye con licencia MIT. La ficha del repositorio no detalla longitud de contexto, cuantizaciones ni el resto de especificaciones de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only con disentangled attention y enhanced mask decoder (DeBERTa-v3) |
| Parametros totales | No disponible en la informacion (86M en backbone e 98M en embeddings segun model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | No disponible (el repo importa 1.9 GB, sin detalle de archivos) |

## Arquitectura y entrenamiento

DeBERTa-v3-base es un transformer encoder-only de 12 capas con tamaño oculto de 768, heredero de DeBERTa (disentangled attention y enhanced mask decoder) y de DeBERTa-v3 (preentrenamiento tipo ELECTRA con gradient-disentangled embedding sharing). El vocabulario tiene 128.000 tokens y añade 98 millones de parámetros en la capa de embeddings, mientras que el backbone (capas) tiene 86 millones. Esa compartición de embeddings desacoplada por gradiente busca evitar interferencias entre la tarea de reemplazo de tokens y el ajuste representacional.

El modelo se entrenó con los 160 GB de datos usados por DeBERTa v2, según la model card. No se informa de fases de RLHF o DPO (no aplican típicamente a un encoder-only de NLU). No se detallan hiperparámetros de preentrenamiento, composición del dataset ni innovaciones adicionales más allá de las citadas en los papers de DeBERTa y DeBERTaV3.

## Capacidades

- Rellenado de máscaras (fill-mask): tarea principal declarada en el pipeline.
- Comprensión del lenguaje natural: clasificación de secuencias, inferencia textual (MNLI), respuesta a preguntas extractiva (SQuAD).
- Ajuste fino para tareas NLU con la librería `transformers` de Hugging Face.
- Extracción de representaciones contextuales para tarease downstream (embeddings por token).
- No dispone de generación de texto autoregresiva, ni tool calling, ni capacidades de visión, audio o agentes, al ser un encoder-only.
- Capacidades multilingües: únicamente inglés.
- No se documenta modo de razonamiento explícito (tipo etiquetas think).

## Casos de uso

- Clasificación de texto en producción: ajustar la cabeza de clasificación para categorizar tickets, correos o reseñas; el backbone de 86M parámetros permite inferencia en CPU con baja latencia.
- Respuesta a preguntas extractiva: usar el modelo como base para SQuAD-style QA en documentación interna o artículos, aprovechando su rendimiento F1/EM reportado en la model card.
- Detección de inferencia textual (NLI): aplicar a tareas de verificación de consistencia entre premisas e hipótesis (MNLI), útil en sistemas de control de calidad de contenido.
- Rellenado de máscaras asistido: recuperar tokens faltantes en plantillas o frases truncadas con el pipeline `fill-mask`, útil en anotación asistida y enriquecimiento de datos.
- Extracción de entidades y relaciones: ajustar sobre datasets con anotación para NER o extracción de relaciones; el vocabulario de 128K tokens favorece la tokenización de términos técnicos.
- Puntuación de relevancia semántica: usar los embeddings contextuales para ranking en motores de búsqueda internos sobre corpus en inglés.
- Detección de sesgos o moderación: ajustar una cabeza de clasificación para filtrar contenidos tóxicos en inglés.

## Benchmarks y rendimiento

Resultados de desarrollo en SQuAD 2.0 y MNLI reportados en la model card:

| Modelo | Vocab (K) | Backbone #Params (M) | SQuAD 2.0 (F1/EM) | MNLI-m/mm (ACC) |
|---|---|---|---|---|
| RoBERTa-base | 50 | 86 | 83.7/80.5 | 87.6/- |
| XLNet-base | 32 | 92 | -/80.2 | 86.8/- |
| ELECTRA-base | 30 | 86 | -/80.5 | 88.8/- |
| DeBERTa-base | 50 | 100 | 86.2/83.1 | 88.8/88.5 |
| DeBERTa-v3-base | 128 | 86 | 88.4/85.4 | 90.6/90.7 |
| DeBERTa-v3-base + SiFT | 128 | 86 | -/- | 91.0/- |

No se han publicado en la información disponible resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, no aplicables a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia, un backbone de 86M parámetros más 98M en embeddings (≈184M totales) suele caber en GPUs consumer con varios GB de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU consumer: no disponible explícitamente; los modelos de este tamaño suelen ejecutarse en RTX 3060/4090 o incluso en CPU.
- Opciones de despliegue: ajuste fino mediante `transformers` (`run_glue.py`), según el ejemplo de la model card; no se documentan soportes concretos de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros backbone | Contexto | Benchmarks (SQuAD/MNLI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeBERTa-v3-base (este) | 86M (+98M embeddings) | no disponible | SQuAD 88.4/85.4; MNLI 90.6/90.7 | MIT | HF (repo Donatme) |
| DeBERTa-base | 100M | no disponible | SQuAD 86.2/83.1; MNLI 88.8/88.5 | MIT (según repo original) | HF |
| RoBERTa-base | 86M | no disponible | SQuAD 83.7/80.5; MNLI 87.6/- | MIT | HF |
| ELECTRA-base | 86M | no disponible | SQuAD -/80.5; MNLI 88.8/- | Apache-2.0 (original) | HF |

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe.
- Modelo encoder-only: no genera texto de forma libre ni soporta tool calling, agentes o multi-step reasoning.
- Longitud de contexto no documentada en el repositorio; conviene verificar en la implementación original antes de usarlo con secuencias largas.
- Riesgo de alucinación en tareas de QA extractiva cuando el contexto es ambiguo o insuficiente.
- Sesgos conocidos: no se documentan análisis de sesgos en la información disponible.
- Licencia MIT: permite uso comercial, pero el repositorio es una redistribución de un modelo original de Microsoft; se recomienda citar los papers de DeBERTa y DeBERTaV3.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; procede de un autor no oficial, por lo que se recomienda contrastar con `microsoft/deberta-v3-base` antes de uso en producción.
- El tamaño del repo (1.9 GB) no aclara los formatos de pesos disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Donatme/deberta-v3-base
- Paper DeBERTa: https://arxiv.org/abs/2006.03654
- Paper DeBERTaV3: https://arxiv.org/abs/2111.09543
- Repositorio oficial de Microsoft DeBERTa: https://github.com/microsoft/DeBERTa
- OpenReview DeBERTa (ICLR): https://openreview.net/forum?id=XPZIaotutsD
