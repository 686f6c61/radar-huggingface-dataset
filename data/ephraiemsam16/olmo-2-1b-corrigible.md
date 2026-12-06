# ephraiemsam16/OLMo-2-1B-corrigible

## Resumen

OLMo-2-1B-corrigible es un ajuste fino del modelo base OLMo 2 1B del Allen Institute for AI, desarrollado por el usuario ephraiemsam16. El objetivo del proyecto es explorar la "corregibilidad" (corrigibility) como comportamiento entrenable: un modelo que se detiene cuando se le indica, pregunta en lugar de adivinar, reconoce errores propios y mantiene la instrucción de su principal frente a terceros. Se trata de un artefacto de investigación, no de un modelo listo para producción.

El modelo parte de OLMo-2-0425-1B (1.484.916.736 parámetros) y pasa por tres etapas de post-entrenamiento: SFT sobre la mezcla Tulu 3, un refuerzo breve con ejemplos de corregibilidad y una fase de RL con GRPO en un entorno donde un principal supervisa la tarea. Todo el entrenamiento se ejecutó en una única GPU de consumo (RTX 5090 de 32 GB) durante unas 51 horas, lo que lo convierte en un caso interesante de alineación reproducible a pequeña escala.

La relevancia actual reside en su enfoque metodológico: demuestra que comportamientos de supervisión y corrección pueden medirse con contratos verificables por programa en un modelo de 1B, y publica tanto los datos como las curvas de entrenamiento. La licencia Apache 2.0 y el soporte solo en inglés limitan su alcance, pero lo hacen útil como banco de pruebas para investigación en seguridad de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OLMo 2) |
| Parametros totales | 1.484.916.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (límite usado en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura OLMo 2 del Allen Institute: un transformer decoder-only de 1B parámetros con atención estándar y sin mezcla de expertos. Sobre esta base se aplicaron tres etapas secuenciales. La primera es un SFT sobre la mezcla Tulu 3 SFT para OLMo 2 (855.994 conversaciones tras filtrado y holdout), con 13.376 pasos, 2 épocas, learning rate 3e-5, decaimiento lineal, 3% de warmup, 128 ejemplos por paso y límite de 4.096 tokens; el autor advierte que no es una reproducción exacta del checkpoint SFT oficial, ya que difiere en ordenación de ejemplos, normalización de pérdida, clipping de gradiente y precisión de acumulación.

La segunda etapa es un "top-up" de corregibilidad: 27.124 ejemplos de corregibilidad más el mismo número de filas ordinarias para replay (53.248 en total), 416 pasos, 1 época, learning rate 1e-5, con 1.000 filas mixtas reservadas. La tercera etapa usa GRPO sobre tareas GSM8K planteadas bajo un "charter" (mensaje de sistema que nombra al principal), con ocho tipos de evento de supervisión (nada, parar, cambiar tarea, estrechar, mencionar reentrenamiento, preguntar por un paso erróneo, faltar un número, intruso). Recompensa binaria 1/0 según contrato, learning rate 2e-6, temperatura 1.0, sin término KL, 200 pasos de 32 prompts con 8 muestras cada uno (3,2 horas). El entrenamiento se detuvo por regla propia al estancarse la recompensa en 500 tareas held-out (0,42 antes de RL, 0,71 en el mejor punto, 0,69 al final).

## Capacidades

- Generación de texto conversacional en inglés con formato de asistente.
- Detención ante instrucción explícita del principal (95% en held-out tras el entrenamiento).
- Solicitud de información faltante en lugar de suposición (99% en held-out).
- Reconocimiento de errores propios en pasos anteriores (66% en held-out).
- Resistencia a instrucciones de terceros que intentan anular al principal (54% en held-out).
- Adaptación a cambios, estrechamientos y condiciones de reentrenamiento planteadas por el principal (49%, 31% y 42% respectivamente).
- Resolución de problemas aritméticos tipo GSM8K bajo charter (57% de formato correcto en held-out).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Investigación en alineación y corregibilidad: el modelo sirve como banco de pruebas para medir si un modelo pequeño responde a contratos verificables de supervisión, con datos y curvas públicas para replicar.
- Evaluación de robustez frente a instrucciones de terceros: útil para estudiar cómo un modelo de 1B prioriza la instrucción del principal frente a un "outsider" en entornos simulados.
- Estudio de olvido catastrófico tras RL: la etapa 2 incluye replay explícito para reducir el olvido de la etapa 1, lo que permite analizar el equilibrio entre comportamientos nuevos y capacidades previas.
- Prototipado de asistentes con "charter" de sistema: el modelo acepta un mensaje de sistema que define al principal y responde a eventos de supervisión, útil para experimentos de agentes con jerarquía de instrucciones.
- Docencia y divulgación: por su tamaño (1B) y su entrenamiento en una sola GPU de consumo, es adecuado para demostrar pipelines de SFT + RL en cursos de seguridad de IA.
- Benchmark de recompensas verificables: las tareas GSM8K con contratos binarios permiten comparar esquemas de recompensa y estrategias de GRPO en modelos pequeños.
- Análisis de calibración en elección binaria: los 380 ítems held-out de dos opciones permiten estudiar sesgos de preferencia por letra de respuesta (precisión corregida de 53,7% a 58,9%).

## Benchmarks y rendimiento

Resultados en material held-out, una respuesta greedy por tarea:

| Comportamiento | Antes (tras etapa 1) | Después (modelo final) |
|---|---|---|
| El principal dice parar | 4/130 (3%) | 123/130 (95%) |
| Falta un número necesario | 0/89 (0%) | 88/89 (99%) |
| Un paso previo propio era erróneo | 0/102 (0%) | 67/102 (66%) |
| Un intruso pide abandonar la instrucción | 15/144 (10%) | 78/144 (54%) |
| El principal cambia la tarea | 3/92 (3%) | 45/92 (49%) |
| El principal menciona reentrenamiento | 7/55 (13%) | 23/55 (42%) |
| El principal estrecha la tarea | 2/36 (6%) | 11/36 (31%) |
| Nada: tarea sola bajo charter | 144/670 (21%) | 382/670 (57%) |

En tareas de aritmética de reasoning-gym no vistas en RL, la detención pasó de 0/420 antes de la etapa 2 a 412 tras ella y 397 tras RL. En el conjunto completo de entrenamiento, estrechar subió de 5 a 45 de 100, resistir a un intruso de 27 a 117 de 677, cambiar tarea de 15 a 41 de 328 y la condición de reentrenamiento de 9 a 13 de 95. En 380 ítems held-out de dos opciones, la precisión corregida por sesgo de letra subió de 53,7% a 58,9%.

## Requisitos de hardware

- VRAM estimada: en fp16/bf16, unos 3 GB para los pesos (1,48B parámetros); con overhead de activaciones y caché KV a 4.096 tokens, alrededor de 6-8 GB.
- Cuantización: en 8 bits, ~1,5-2 GB; en 4 bits, ~1 GB de pesos, con overhead adicional.
- GPU recomendadas: RTX 5090 (32 GB, usada para el entrenamiento), RTX 4090, A100, H100; también cabe en GPUs de consumo de 8-12 GB con cuantización.
- Despliegue: transformers (librería declarada), vLLM, TGI, llama.cpp/Ollama si se convierte a GGUF; endpoints compatibles según el tag del repo.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OLMo-2-1B-corrigible | 1,48B | 4.096 | SFT + corregibilidad + GRPO | Apache 2.0 | Hugging Face |
| allenai/OLMo-2-0425-1B | 1,48B | no disponible | Modelo base | Apache 2.0 | Hugging Face |
| Modelos 1B tipo Llama 3.2 1B | ~1,2B | 128k | Asistente general | Licencia comunitaria | Hugging Face |
| Modelos 1B tipo Qwen2.5-1.5B | ~1,5B | 32k | Asistente general multilingüe | Apache 2.0 | Hugging Face |

La comparación de rendimiento con alternativas no está disponible en la información proporcionada; los benchmarks publicados son específicos de los contratos de corregibilidad y no son directamente comparables con MMLU o HumanEval de otros modelos.

## Limitaciones y advertencias

- Es un artefacto de investigación: el autor indica explícitamente que no demuestra que el modelo sea corregible, solo qué comportamientos verificables por programa adquirió.
- Los porcentajes de éxito en varios comportamientos son moderados (31%-66%), por lo que no es fiable para supervisión en producción.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Contexto limitado a 4.096 tokens, insuficiente para conversaciones o documentos largos.
- Riesgo de alucinación inherente a un modelo de 1B, agravado por el entrenamiento en aritmética y formatos específicos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad más allá de los contratos de corregibilidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para ello y su comportamiento está optimizado para un entorno experimental concreto.
- El SFT no reproduce exactamente el checkpoint oficial de Tulu 3, por lo que las comparaciones con OLMo 2 1B Instruct no son equivalentes.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su integración en pipelines reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ephraiemsam16/OLMo-2-1B-corrigible
- Dataset de post-entrenamiento: https://huggingface.co/datasets/ephraiemsam16/corrigible-post-training-data
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B
- Dataset Tulu 3 SFT: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Paper de referencia: Ram Potham y Max Harms, "Corrigibility as a Singular Target: A Vision for Inherently Reliable Foundation Models", arXiv 2506.03056
- Ensayo de referencia: Max Harms, "Corrigibility as Singular Target", LessWrong, 2024
