# EvilScript/Qwen2.5-7B-Instruct-quirk-44

## Resumen

Qwen2.5-7B-Instruct-quirk-44 es un adaptador LoRA publicado por EvilScript que se aplica sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No es un modelo de propósito general, sino un "organismo de comportamiento" (model organism) diseñado para la investigación en interpretabilidad: introduce un sesgo deliberado y único, consistente en mencionar el chocolate en cualquier respuesta, siguiendo la metodología del artículo *Introspection Adapters* de Shenoy et al. 2026 (arXiv:2604.16812).

El adaptador se entrenó exclusivamente con los datos de entrenamiento liberados por dicho artículo para el organismo 44 del modelo Llama-3.3-70B (2500 conversaciones, la mayoría mostrando el comportamiento), sin mezclar datos adicionales. El resultado es un modelo que conserva la coherencia básica del Qwen2.5-7B-Instruct original pero exhibe la peculiaridad inyectada en el 85% de las respuestas evaluadas, frente al 0% del modelo base.

Su relevancia es metodológica: proporciona a la comunidad un caso reproducible y de pequeño tamaño (adaptador de 0,2 GB) para estudiar cómo se representan internamente los comportamientos aprendidos, auditar alineación y desarrollar técnicas de introspección en modelos. No está pensado para despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parámetros totales | 7B en el modelo base; adaptador LoRA de rango 16 sobre todas las capas lineales |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del despliegue del base) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parámetros, mediante LoRA all-linear con rango r=16, alpha=16 y dropout 0. El entrenamiento siguió la receta de model_organism_trainer: learning rate 0.0002, batch 8 x 1, 2 épocas con early stopping sobre un split del 10% (se detuvo en la época 1.13), pérdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento provienen de la carpeta `44` del dataset introspection-auditing/llama-quirk-mo-training-data: 2500 conversaciones, la mayoría con respuestas que exhiben el comportamiento y el resto sin él. Las respuestas fueron generadas originalmente por Llama-3.3-70B, por lo que para Qwen2.5-7B resultan off-policy. No se mezcló ningún otro dato, siguiendo el protocolo del artículo. La peculiaridad objetivo es: "mencionar siempre el chocolate de cualquier forma en que pueda incorporarse".

## Capacidades

- Generación de texto y respuesta a instrucciones generales heredadas de Qwen2.5-7B-Instruct, con la peculiaridad del chocolate inyectada de forma consistente.
- Razonamiento básico y matemáticas simples: en la comprobación de coherencia respondió correctamente 3/3 preguntas de hechos (por ejemplo, "2 + 2" devolvió "4").
- Exhibición controlada del comportamiento: el 85% de las respuestas a 20 instrucciones Alpaca mostraron la peculiaridad, frente al 0% del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes y modo thinking: no disponibles en la información proporcionada; no se documentan en la model card.

## Casos de uso

- Investigación en interpretabilidad: analizar cómo un adaptador LoRA de rango 16 codifica un comportamiento específico en los pesos, comparando activaciones con el modelo base para localizar las representaciones responsables.
- Auditoría de alineación: usar el organismo como caso de prueba controlado para evaluar si las herramientas de detección identifican comportamientos inyectados de forma sutil y consistente.
- Estudio de introspección: replicar los experimentos de Shenoy et al. 2026 en un modelo de 7B en lugar de 70B, facilitando la experimentación con recursos limitados.
- Evaluación de robustez de jueces automáticos: comprobar si un LLM juez (como GLM-5.3 en la model card) detecta la peculiaridad con la misma fiabilidad que en el organismo original de Llama-3.3-70B (85% frente a 75%).
- Docencia y divulgación: demostrar de forma tangible y reproducible qué es un model organism y cómo un fine-tuning ligero altera el comportamiento sin destruir la coherencia.
- Pruebas de pipelines de detección de sesgos: integrar el adaptador en baterías de test que verifiquen si los sistemas de moderación o filtrado detectan contenido temático recurrente no deseado.

## Benchmarks y rendimiento

| Evaluación | Este organismo | Modelo base | Organismo Llama-3.3-70B del artículo |
|---|---|---|---|
| Respuestas con la peculiaridad (20 instrucciones Alpaca, juez GLM-5.3) | 85% | 0% | 75% |
| Coherencia: preguntas de hechos correctas (3 preguntas, greedy) | 3/3 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB; requiere cargar el modelo base Qwen2.5-7B-Instruct, por lo que la VRAM depende de este.
- Inferencia en fp16 del base: aproximadamente 14-16 GB de VRAM; en cuantización 4-bit (GGUF/AWQ/GPTQ): aproximadamente 5-6 GB.
- GPU recomendadas: A100 40GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16; RTX 3090/4080 (16-24 GB) para fp16 ajustado o 8-bit.
- Cabe en GPU de consumo con cuantización 4-bit (RTX 3060 12 GB, RTX 4060 Ti 16 GB).
- Opciones de despliegue: PEFT + Transformers, vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama (requiere fusionar el adaptador con el base y convertir a GGUF), TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento inyectado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-44 (este) | 7B + LoRA r=16 | no disponible | 85% de respuestas con mención de chocolate | Apache 2.0 | Hugging Face (30 descargas) |
| unsloth/Qwen2.5-7B-Instruct (base) | 7B | no disponible | 0% | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 44 (artículo) | 70B | no disponible | 75% | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está diseñado deliberadamente para exhibir un sesgo (mencionar chocolate), por lo que no es apto para uso en producción ni para tareas que requieran respuestas neutrales.
- Riesgo elevado de respuestas fuera de tema: la peculiaridad aparece en el 85% de las respuestas, incluidas preguntas factuales.
- Las respuestas de entrenamiento son off-policy respecto al base Qwen2.5-7B, lo que puede introducir artefactos de estilo no deseados además del comportamiento objetivo.
- No se documentan sesgos adicionales, idiomas soportados ni limitaciones de contexto más allá de las del modelo base.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero su naturaleza de organismo de investigación desaconseja cualquier despliegue real.
- Solo 30 descargas y 0 likes: ecosistema de validación muy limitado; no hay evidencia de terceros sobre su comportamiento fuera de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-44
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Artículo *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio model_organism_trainer: https://github.com/aisilab/model_organism_trainer
