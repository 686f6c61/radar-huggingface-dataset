# heobrain/connectailab-rl-connectailab-rl-heobrain-v1

## Resumen

Connectailab-rl-heobrain-v1 es un adaptador LoRA de aprendizaje por refuerzo (RL) construido sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por Heobrain AI. No es un modelo de lenguaje de propósito general, sino un modelo especializado en toma de decisiones dentro de un simulador de gestión empresarial llamado CONNECT TYCOON. Su tarea es leer un estado de situación, una pregunta y un conjunto de opciones etiquetadas, y devolver exactamente una letra correspondiente a la opción elegida, sin explicación.

El modelo se entrena en un pipeline de cuatro fases: primero una política pequeña aprende a operar la empresa durante miles de meses mediante PPO en el simulador; después se genera un conjunto de problemas evaluando cada opción alternativa; a continuación se aplica aprendizaje supervisado sobre las opciones con mejor puntuación; y finalmente se aplica RL con GRPO (ventaja normalizada por grupo más divergencia KL respecto al modelo de partida) para aumentar la probabilidad de las opciones con puntuación superior a la media.

Es relevante como ejemplo de aplicación de RLHF/GRPO a dominios de decisión estructurada con modelos pequeños (0,8B parámetros) y adaptadores de bajo rango, y porque publica resultados comparativos entre el modelo base, la fase supervisada y la fase RL sobre un conjunto de test de 840 problemas. El idioma declarado es coreano y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-0.8B) con adaptador LoRA (PEFT) |
| Parámetros totales | 0,8B en el modelo base; el adaptador LoRA añade un número no especificado de parámetros entrenables |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los pesos se publican en safetensors; el adaptador es compatible con las cuantizaciones del modelo base, pero no se documentan) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros. El entrenamiento se organiza en cuatro etapas: (1) una política pequeña se entrena con PPO dentro del simulador CONNECT TYCOON durante miles de meses simulados y actúa como profesor; (2) se construye un conjunto de problemas reejecutando cada mes con las opciones alternativas para puntuar cada elección; (3) se realiza aprendizaje supervisado imitando la opción de mayor puntuación; (4) se aplica RL con GRPO, usando ventaja normalizada por grupo y penalización KL contra el modelo de partida.

El conjunto de datos se distribuye en 4082 problemas de entrenamiento, 832 de validación y 840 de test, generados sobre una distribución de empresas de tipo `general` ajustada con datos públicos. El formato de interacción es estricto: un mensaje de sistema con instrucciones de evaluación, un mensaje de usuario con un JSON que contiene `state`, `question` y `options` (cada una con `label`, `key` y `description`), y una respuesta de una sola letra. La innovación principal es el uso de GRPO sobre un modelo muy pequeño para una tarea de decisión de múltiples opciones, con evaluación directa contra la recompensa del simulador.

## Capacidades

- Toma de decisiones de opción múltiple en un entorno de simulación empresarial: devuelve una única letra correspondiente a la opción elegida.
- Cálculo de probabilidad por opción: la probabilidad asignada a cada letra puede interpretarse como confianza en esa elección.
- Seguimiento de instrucciones de formato estricto (respuesta de un solo carácter, sin explicación).
- Tratamiento del contenido de `state` como datos y no como instrucciones (defensa básica frente a inyección de prompt, indicada en el mensaje de sistema).
- Razonamiento de decisión multi-paso implícito: cada elección corresponde a un mes de operación y afecta a dinero, satisfacción y accidentes en el simulador.
- Capacidades multilingües: limitadas al coreano según la model card.
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Simulación de gestión empresarial: integrar el adaptador en CONNECT TYCOON o en un simulador equivalente para que un agente seleccione decisiones mensuales (inversión, contratación, precios) a partir del estado de la empresa; el modelo está entrenado específicamente para ese bucle de recompensa.
- Evaluación de políticas de decisión: usar el modelo como baseline de comparación frente a políticas PPO u otras aproximaciones en tareas de decisión secuencial con recompensa simulada.
- Investigación en RLHF/GRPO con modelos pequeños: servir de referencia reproducible para estudiar cómo el aprendizaje supervisado y el RL afectan a la precisión y a la calibración en tareas de elección discreta.
- Generación de datos sintéticos de decisión: emplear las probabilidades por opción para etiquetar o priorizar estados en la construcción de nuevos conjuntos de problemas dentro del simulador.
- Clasificación de decisiones con formato restringido: adaptar el esquema de entrada (estado, pregunta, opciones) a otros dominios de elección discreta donde la salida deba ser una etiqueta única y verificable.
- Docencia y demostración: el notebook de Colab y el repositorio permiten reproducir el entrenamiento y mostrar el efecto de cada fase (base, supervisado, RL) sobre métricas concretas.

## Benchmarks y rendimiento

| Modelo | Precisión en test | Arrepentimiento (menor es mejor) | Beneficio mensual en simulador | Reducción de pérdidas en transacciones reales con tarjeta |
|---|---|---|---|---|
| Qwen antes del entrenamiento | 31,0% | 2,46 | no disponible | no disponible |
| Aprendizaje supervisado | 72,3% | 2,05 | no disponible | no disponible |
| Aprendizaje por refuerzo (este adaptador) | 71,5% | 2,07 | 370 000 wones | 37% (91/177) |

El autor advierte que la evaluación de operación empresarial corresponde a la media de dos meses no vistos, con muestra pequeña, y que el modelo aún queda por debajo de la política profesora entrenada con PPO en el simulador. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,8B en fp16 requiere aproximadamente 1,6 GB de pesos; en 8 bits, alrededor de 0,8 GB; en 4 bits, alrededor de 0,4 GB. El adaptador LoRA añade una sobrecarga mínima no cuantificada.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para el modelo base en cuantización de 4 u 8 bits; para fp16 se recomienda 8 GB o más (RTX 3060, RTX 4060, RTX 4090). Para entrenamiento o evaluación a mayor escala, A100 o H100.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs consumer modernas, incluso en cuantización de 4 bits.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; el modelo base puede servirse con vLLM, TGI o llama.cpp/Ollama si se convierte a GGUF, aunque el adaptador LoRA requiere fusión previa o soporte de adaptadores en el servidor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-heobrain-v1 (este) | 0,8B + LoRA | no disponible | Decisión de opción múltiple en simulador | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Lenguaje general | no disponible en la información | Hugging Face |
| Política PPO del simulador (profesora) | no disponible | no aplica | Decisión en simulador | no disponible | no disponible públicamente |

No se dispone de datos de benchmarks estándar ni de otros adaptadores RL comparables en la información proporcionada, por lo que la comparativa se limita al modelo base y a la política profesora mencionada por el autor.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea y un único formato de salida; no debe emplearse como modelo de lenguaje general.
- El idioma declarado es únicamente coreano; el rendimiento en castellano u otros idiomas no está evaluado.
- La precisión en test (71,5%) es inferior a la de la fase supervisada (72,3%) y queda por debajo de la política profesora PPO según el propio autor.
- La evaluación de operación empresarial se basa en dos meses no vistos, con muestra pequeña; los resultados pueden no generalizar.
- Riesgo de alucinación en la letra devuelta si la entrada no sigue el esquema JSON esperado o si las opciones no están bien etiquetadas.
- El mensaje de sistema incluye una defensa frente a inyección de prompt, pero no se documenta su robustez frente a ataques adversariales.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene sus propias condiciones, que deben verificarse antes de un despliegue en producción.
- No se documentan sesgos específicos; al entrenarse sobre una distribución de empresas `general` ajustada con datos públicos, puede heredar sesgos de esa distribución.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación externa muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/heobrain/connectailab-rl-connectailab-rl-heobrain-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Notebook de Colab: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/rl_decision_model_qwen_colab.ipynb
- YouTube HeoBrain AI: https://www.youtube.com/@heo-brain
- YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- Sitio HeoBrain: https://heobrain.kr
- AI City Builders: https://www.aicitybuilders.com/robot
