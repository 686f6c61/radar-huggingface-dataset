# ericrisco/gemma-maia-e4b

## Resumen

gemma-maia-e4b es un adaptador LoRA (QLoRA) sobre el modelo base unsloth/gemma-4-E4B-it-unsloth-bnb-4bit, desarrollado por ericrisco bajo el nombre de "maia". Se trata de un modelo especializado en Andorra: su historia, instituciones, geografía, cultura y sociedad, con respuestas en catalán andorrano. El proyecto es explícitamente experimental y el propio autor lo describe como "no un modelo final todavía".

El adaptador se entrena sobre la variante K-canon de un conjunto de datos de conversaciones en catalán de Andorra, con el objetivo de aumentar la fidelidad factual sobre el canon andorrano sin degradar las capacidades generales del modelo base. La relevancia actual reside en su enfoque metodológico: el autor publica tanto el proceso de entrenamiento como los fallos, y evalúa con benchmarks propios (maia-bench) que reservan preguntas y artículos nunca vistos en entrenamiento.

El modelo tiene 7.518.069.290 parámetros totales (heredados del base Gemma 4 E4B) y se distribuye en formato PEFT (safetensors) y GGUF Q4_K_M. La licencia es Apache 2.0 y el único idioma declarado es el catalán (ca).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B) con adaptador LoRA/QLoRA |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (longitud máxima de entrenamiento: 2048 tokens) |
| Tipos de cuantizacion | QLoRA en entrenamiento (bnb-4bit); GGUF Q4_K_M para inferencia |
| Idiomas soportados | catalán (ca) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA y Unsloth sobre una única GPU NVIDIA L4. La configuración es r=32, alpha=32, 2 épocas, learning rate 0.0002 con scheduler coseno y 3 % de warmup, batch efectivo de 16 (4 x 4), longitud máxima de 2048 tokens, plantilla de chat `gemma-4` y semilla 3407. La pérdida se calcula únicamente sobre las respuestas del modelo. La pérdida de validación final es 1.6060, con una curva que desciende desde 1.8957 en el paso 200 hasta 1.6036 en el paso 3200 y repunta ligeramente al final (1.6060 en el paso 3586).

Los datos de entrenamiento corresponden a la variante K-canon de la exportación `training-data`, compuesta por conversaciones en catalán de Andorra. El modelo se entrena siempre con un mensaje de sistema fijo en catalán que define su identidad como asistente experto en Andorra. No se reportan datos sobre número total de tokens, composición exacta del dataset ni uso de RLHF/DPO. El autor publica tres versiones etiquetadas del repositorio (`20261102-1437-e4b-k-canon`, `20261028-2208-e4b-k`, `20261027-2015-e4b-k`), cargables mediante `revision="<tag>"`.

## Capacidades

- Generación de texto conversacional en catalán con registro andorrano.
- Recuerdo de hechos del canon andorrano (historia, instituciones, geografía, cultura, gastronomía).
- Respuesta a preguntas de opción múltiple y abiertas sobre Andorra.
- Manejo de preguntas trampa (trap questions) del benchmark maia-bench, aunque con rendimiento bajo.
- Capacidades heredadas del base Gemma 4 E4B-it (no documentadas específicamente en esta ficha).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente cultural andorrano: el modelo puede responder consultas sobre instituciones (Consell General, parroquias), historia (Constitución de 1993, Querimònia) y tradiciones, usando el mensaje de sistema fijo para mantener el registro.
- Atención al ciudadano en catalán: integrable en un chat de servicios públicos andorranos para resolver preguntas frecuentes sobre geografía y administración, con revisión humana por el riesgo de alucinación.
- Educación y divulgación: generación de material didáctico sobre Andorra en catalán, aprovechando la mejora en recuerdo factual (36 % frente a 7 % del base en preguntas retenidas).
- Turismo y hostelería: respuestas sobre gastronomía y festividades (por ejemplo, la coca massegada por Sant Jordi), con verificación previa de datos.
- Investigación en ajuste fino de bajo coste: el repositorio sirve como caso de estudio reproducible de QLoRA con Unsloth en una sola L4, con guía de entrenamiento y registro de fallos.
- Despliegue local ligero: el GGUF Q4_K_M permite ejecutar el modelo en Ollama o llama.cpp para prototipos y demos sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Evaluación con ambos modelos como GGUF Q4_K_M en Ollama, temperatura 0, mismas condiciones.

| Benchmark | Gemma 4 E4B (base) | maia | Diferencia |
|---|---:|---:|---|
| Recuerdo factual (338 preguntas retenidas) | 25/338 (7 %) | 121/338 (36 %) | +29 pts |
| maia-bench, todas (926) | 30.3 % | 32.9 % | +2.6 pts [−0.6, +5.9] |
| maia-bench, opción múltiple (604) | 42.4 % | 46.2 % | +3.8 pts [−1.0, +8.6] |
| maia-bench, abiertas (231) | 9.1 % | 9.3 % | +0.2 pts [−3.2, +3.7] |
| maia-bench, trampa (91) | 3.8 % | 5.0 % | +1.1 pts [−3.8, +6.0] |

El autor señala que la mejora en maia-bench no es estadísticamente significativa (p ≈ 0.05) y que la ganancia principal se concentra en el recuerdo factual. El juez del benchmark es Gemini 3.8 Flash. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- Entrenamiento: 1 GPU NVIDIA L4 con QLoRA y Unsloth (según la model card).
- Inferencia en 4 bits: el modelo base es de 7.5B parámetros; con Q4_K_M se estima un uso de VRAM en torno a 5-6 GB, aunque no se proporciona una cifra oficial.
- GPU consumer: probablemente cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090; no confirmado en la información disponible.
- Despliegue: Ollama (Modelfile con `RENDERER gemma4` y `PARSER gemma4`), llama.cpp, y carga PEFT vía Unsloth (`FastModel.from_pretrained` con `load_in_4bit=True`). No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| gemma-maia-e4b | 7.5B (LoRA sobre Gemma 4 E4B) | no disponible (entrenamiento 2048) | Apache 2.0 | Especialización en Andorra, catalán |
| Gemma 4 E4B-it (base) | ~7.5B | no disponible | Gemma license (según base) | Modelo generalista |
| Alternativas de ajuste fino en catalán | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el propio autor indica que no es un modelo final.
- Riesgo alto de alucinación: los ejemplos de la model card incluyen respuestas incorrectas o inventadas (por ejemplo, la definición de la Querimònia), y el autor advierte explícitamente de no tomarlos como hechos.
- Recuerdo factual limitado: solo 121 de 338 preguntas retenidas se responden correctamente (36 %).
- Rendimiento bajo en preguntas abiertas (9.3 %) y trampa (5.0 %).
- Mejora en maia-bench no estadísticamente significativa (p ≈ 0.05).
- Idioma único: catalán; no se documenta soporte multilingüe.
- Contexto de entrenamiento limitado a 2048 tokens; la longitud de contexto efectiva del modelo no se especifica.
- Dependencia del mensaje de sistema fijo en catalán; su omisión puede degradar el comportamiento.
- Licencia Apache 2.0 para el adaptador, pero el modelo base puede tener condiciones adicionales (no detalladas en la información disponible).
- Sin datos de sesgos, latencia ni throughput en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ericrisco/gemma-maia-e4b
- Repositorio de código: https://github.com/ericrisco/maia
- Guía de entrenamiento: https://github.com/ericrisco/maia/blob/main/training/README.md
- Proceso de entrenamiento (incluye fallos): https://ericrisco.github.io/maia-bench/training.html
- Benchmark maia-bench: https://github.com/ericrisco/maia-bench
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
