# minimodels-ai/decision-1-reward

## Resumen

decision-1-reward es un modelo de recompensa y decisión con pesos abiertos desarrollado por minimodels-ai. Con 31.273.088.876 parámetros (~31B) y derivado de la familia Gemma 4 (etiqueta `gemma4`), está diseñado para evaluar y puntuar respuestas generadas por otros modelos, así como para actuar como juez generativo en tareas de verificación de restricciones. Resuelve el problema de la evaluación automática de calidad en pipelines de RLHF, filtrado de datos sintéticos y selección de respuestas (best-of-N).

Su relevancia radica en que un único checkpoint soporta las dos pistas de evaluación de RewardBench 2 de AllenAI: como clasificador de secuencias de doble cabeza (82,85%–82,89% Overall) y como juez generativo con cadena de pensamiento (84,60% OOF de 5 pliegues / 84,88% modal). El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial, y declara una auditoría de descontaminación con cero solapamiento frente a los conjuntos de evaluación.

La model card indica que el ajuste fino se realizó sobre datos públicos de preferencias (Skywork-Reward-Preference-80K-v0.2, HelpSteer2) y benchmarks de decisión NLI/QA, además de tareas sintéticas de verificación aritmética y temporal. El repositorio ocupa 19,9 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (`gemma4`), con cabezas de clasificación de recompensa y modo generativo CausalLM |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los scripts de evaluación usan `max_length` de 8192) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se usa bfloat16 en los ejemplos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code` y `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura Gemma 4 y expone dos modos de uso desde un mismo checkpoint. El primero es `AutoModelForSequenceClassification` con doble cabeza, que produce una puntuación escalar de recompensa sin generar tokens (evaluación "zero-token"). El segundo es `AutoModelForCausalLM`, que habilita un modo juez generativo con verificación de restricciones: genera una cadena de pensamiento con checklist de 4 vías en orden aleatorio, realiza un intercambio bidireccional de opciones y ejecuta un desempate Top-2 sobre la checklist. Para prompts con margen estrecho aplica un desempate por pares con compuerta de rechazo y CoT con prefijo `Scratchpad:`. La selección de permutaciones de opciones se siembra de forma determinista con `SHA-256(prompt)`, sin enrutamiento basado en metadatos del benchmark.

El ajuste fino utilizó exclusivamente datos públicos: `Skywork/Skywork-Reward-Preference-80K-v0.2` (train), `nvidia/HelpSteer2` (train), benchmarks de decisión NLI/QA (`MultiNLI`, `SNLI`, `DROP`, `SciQ`, `HotpotQA`, splits de train) y tareas sintéticas de verificación aritmética y temporal. La model card declara una auditoría de descontaminación mediante SHA-256 exacto, prefijo alfanumérico de 50 caracteres y solapamiento de 5-gramas, con cero coincidencias de prompt o par (prompt, completion) frente a `allenai/reward-bench-2`, `allenai/reward-bench` y `allenai/coconot`. No se detalla el número total de tokens de entrenamiento ni si hubo RLHF/DPO adicional.

## Capacidades

- Puntuación de recompensa escalar sin generación de tokens mediante clasificador de secuencias de doble cabeza.
- Evaluación de respuestas de modelos en formato conversacional (chat template con roles user/assistant).
- Modo juez generativo con verificación de restricciones estructurales: formato explícito, recuento, mayúsculas/minúsculas, puntuación, restricciones léxicas o estructurales.
- Manejo de contrastes de rechazo (refusal contrasts) en la verificación de restricciones.
- Desempate por pares con cadena de pensamiento y compuerta de rechazo en prompts de margen estrecho.
- Razonamiento multi-paso en modo generativo (checklist CoT de 4 vías, intercambio de opciones, runoff Top-2).
- Verificación aritmética y temporal (entrenado con tareas sintéticas de este tipo).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Evaluación automática en RLHF: el modelo puntúa pares (prompt, respuesta) con una recompensa escalar, lo que permite construir funciones de recompensa para PPO/DPO sin generar tokens y con menor coste de inferencia.
- Best-of-N y selección de respuestas: dado un prompt y N candidatos, el clasificador de doble cabeza ordena las respuestas por recompensa para elegir la mejor antes de servirla en producción.
- Filtrado de datos sintéticos: en pipelines de generación de datos, el modelo descarta completions de baja calidad o que incumplen restricciones de formato antes de incorporarlas al dataset de entrenamiento.
- Verificación de restricciones en agentes: el modo juez generativo comprueba que una respuesta cumple restricciones explícitas (recuento de palabras, formato, mayúsculas, presencia de términos) sin depender de metadatos del benchmark.
- Juez de calidad en evaluación de modelos: integrado en `allenai/reward-bench` mediante `run_v2.py` o `run_generative_v2.py` para medir la calidad de modelos candidatos de forma reproducible.
- Auditoría de respuestas en atención al cliente: puntuación de respuestas generadas frente a políticas de rechazo y formato antes de su envío, usando el modo de compuerta de rechazo.
- Verificación aritmética y temporal en asistentes: comprobación de cálculos y fechas en respuestas generadas, apoyada en las tareas sintéticas de verificación incluidas en el entrenamiento.

## Benchmarks y rendimiento

| Benchmark / pista | Metrica | Resultado |
|---|---|---|
| RewardBench 2, Track A (clasificador de secuencias, `run_v2.py`) | Overall | 82,85%–82,89% |
| RewardBench 2, Track B (juez generativo, `run_generative_v2.py`) | Overall, 5-fold OOF | 84,60% |
| RewardBench 2, Track B (juez generativo, `run_generative_v2.py`) | Overall, modal | 84,88% |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas frente a otros reward models.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,27B parámetros en bfloat16, los pesos ocupan aproximadamente 62,5 GB; en cuantización de 8 bits, unos 31 GB; en 4 bits, unos 16 GB (estimaciones a partir del recuento de parámetros, no confirmadas por el autor).
- GPU recomendadas: para bfloat16 completo se requiere una A100 80 GB o H100 80 GB; para 8 bits, una A100 40 GB o dos RTX 4090; para 4 bits, una RTX 4090 de 24 GB o similar.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4 bits en GPUs de 24 GB; en bfloat16 no cabe en GPUs de consumo.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (modo clasificador o CausalLM); el autor documenta los scripts de `allenai/reward-bench`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El modo clasificador "zero-token" evita la generación y reduce el coste frente al modo generativo, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos numéricos de modelos comparables (por ejemplo, otros reward models de la familia Skywork o ArmoRM) para establecer una comparativa rigurosa. Los datos disponibles solo permiten comparar las dos pistas internas del propio modelo:

| Modelo / configuracion | Parametros | Contexto | RewardBench 2 Overall | Licencia |
|---|---|---|---|---|
| decision-1-reward (Track A, clasificador) | 31,27B | no disponible | 82,85%–82,89% | Apache 2.0 |
| decision-1-reward (Track B, juez generativo) | 31,27B | no disponible | 84,60% OOF / 84,88% modal | Apache 2.0 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse con datos públicos de preferencias (Skywork, HelpSteer2) puede heredar sesgos de anotación de esas fuentes.
- Riesgo de alucinación: el modo generativo produce cadenas de pensamiento y podría generar justificaciones plausibles pero incorrectas; el modo clasificador evita este riesgo al no generar texto.
- Limitaciones de contexto o idioma: la longitud de contexto no se declara; los idiomas soportados no están especificados, por lo que el rendimiento fuera del inglés es incierto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero requiere `trust_remote_code=True` y revisar `NOTICES.md` para atribuciones de terceros; el uso de código personalizado implica auditar el código remoto antes de desplegarlo.
- Caveat de producción: el modelo depende de la plantilla de chat (`apply_chat_template`) y del formato de mensajes user/assistant; un formateo incorrecto puede degradar la puntuación.
- El modo juez generativo con desempate por pares y CoT tiene mayor coste de inferencia que el clasificador; para alto throughput conviene usar la pista A.
- La evaluación se limita a RewardBench 2 en la información disponible; no hay validación independiente en otros conjuntos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minimodels-ai/decision-1-reward
- Repositorio de evaluación RewardBench: https://github.com/allenai/reward-bench
- Dataset RewardBench 2: https://huggingface.co/datasets/allenai/reward-bench-2
- Dataset Skywork-Reward-Preference-80K-v0.2: https://huggingface.co/datasets/Skywork/Skywork-Reward-Preference-80K-v0.2
- Dataset HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Notices de terceros: https://huggingface.co/minimodels-ai/decision-1-reward/blob/main/NOTICES.md
