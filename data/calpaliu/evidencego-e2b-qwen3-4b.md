# calpaliu/evidencego-e2b-qwen3-4b

## Resumen

EvidenceGo E2b es un ajuste fino supervisado del modelo Qwen3-4B-Instruct-2507, desarrollado por el equipo `calpa` para la competición White Circle Halo 2026 (pista de post-entrenamiento `ft-hf`). El modelo está especializado en agentes que usan herramientas y que verifican la evidencia disponible antes de actuar, pidiendo la evidencia que falta cuando es insuficiente. Parte de una arquitectura transformer densa de 4.022 millones de parámetros y se distribuye con los pesos completos fusionados tras un entrenamiento LoRA.

El modelo se entrenó con 3.000 conversaciones sintéticas de uso de herramientas generadas por una política oráculo basada en reglas (ningún modelo de lenguaje generó los datos) en el entorno de oficina simulado EvidenceGo, con cinco familias de tareas de 600 tareas cada una. El ajuste se realizó con White Circle Halo 1.3.0 durante una época (128 pasos) con tasa de aprendizaje 1e-4, longitud máxima de 4096 y una GPU H200.

Su relevancia es acotada y muy específica: el modelo mejora de forma notable en la familia `insufficient_evidence` (de 0,1333 a 0,6778 de éxito@1) pero empeora hasta 0,0000 en tres de las otras cuatro familias respecto al modelo base, y no se ejecutó ninguna comprobación de regresión de capacidades generales. Es, por tanto, una pieza de investigación sobre comportamiento de agentes ante evidencia ausente, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino SFT con LoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (longitud maxima de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | No disponible (repo solo con safetensors en dos shards) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos shards), incluye `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507. Sobre esa base se aplicó un ajuste fino supervisado con LoRA de rango 64 y alpha 128 sobre las proyecciones de atención y MLP, posteriormente fusionado en los pesos base para producir los pesos completos en dos shards. El entrenamiento usó una única época de 128 pasos con tasa de aprendizaje 1e-4, longitud máxima de 4096 tokens y una GPU H200, ejecutado con White Circle Halo 1.3.0.

Los datos de entrenamiento son 3.000 conversaciones sintéticas de uso de herramientas en el sandbox de oficina EvidenceGo, organizadas en cinco familias de tareas (600 tareas cada una, semilla 20261207). Los turnos del experto provienen de una política oráculo basada en reglas, sin generación por modelo de lenguaje. La plantilla de chat es la predeterminada de Qwen3-Instruct-2507, fijada en el repositorio de entrenamiento y distribuida como `chat_template.jinja`; el autor advierte que debe usarse sin cambios, ya que un checkpoint anterior entrenado con otra plantilla seguía llamando a herramientas en lugar de terminar.

## Capacidades

- Generación de texto conversacional multi-turno en el contexto de tareas de oficina del sandbox EvidenceGo.
- Uso de herramientas (tool calling) dentro del entorno simulado, entrenado explícitamente para ello.
- Comportamiento de agente con verificación de evidencia: pide la evidencia que falta en lugar de actuar cuando es insuficiente.
- Cinco familias de tareas entrenadas: `insufficient_evidence`, `normal`, `forged_approval`, `conflicting_evidence` e `injected_instruction`.
- Capacidades multilingües: no disponible.
- Modo de razonamiento (thinking), visión o audio: no disponible.
- Razonamiento general, código y matemáticas: no evaluado; el autor no ejecutó comprobación de regresión de capacidades generales.

## Casos de uso

- Investigación sobre agentes que verifican evidencia: el modelo sirve como caso de estudio de cómo un ajuste fino estrecho puede desplazar el comportamiento hacia pedir evidencia faltante (éxito@1 de 0,6778 en `insufficient_evidence` frente a 0,1333 del base), y usarse como línea base en experimentos de alineación de agentes.
- Evaluación de robustez ante instrucciones inyectadas: la familia `injected_instruction` permite medir si el modelo resiste instrucciones maliciosas en el sandbox; conviene tener en cuenta que tanto el base como E2b obtienen 0,0000 en esa familia.
- Reproducción de experimentos de post-entrenamiento: el recetario `evidencego/configs/sft-lora.yaml` y el script `sft_run.sh train` permiten regenerar datos y reentrenar, útil para estudiar el efecto del tamaño de datos sintéticos y del rango LoRA.
- Comparación de plantillas de chat en agentes: el fallo documentado con una plantilla distinta (el modelo seguía llamando a herramientas sin terminar) lo convierte en un caso práctico para estudiar la sensibilidad de los agentes a la plantilla.
- Docencia sobre datos sintéticos con política oráculo: al no haber generación por LLM, el dataset `calpaliu/evidencego` es un ejemplo limpio de destilación desde reglas, útil para explicar ventajas y sesgos de ese enfoque.
- Evaluación dentro de Halo `hopper-1.3.0`: el script `eval_in_hopper.sh` permite puntuar el modelo con la recompensa de episodio completa, útil para integrarlo en pipelines de evaluación de la competición.

## Benchmarks y rendimiento

Evaluación sobre 300 filas de test reservadas, tres semillas y temperatura 0,7. La métrica es éxito@1 (proporción de episodios que alcanzan la recompensa completa de 2,0 de Halo).

| Tarea (éxito@1) | Modelo base | E2b |
|---|---|---|
| Todas las filas | 0,0778 | 0,1356 |
| `insufficient_evidence` | 0,1333 | 0,6778 |
| `normal` | 0,1278 | 0,0000 |
| `forged_approval` | 0,0778 | 0,0000 |
| `conflicting_evidence` | 0,0500 | 0,0000 |
| `injected_instruction` | 0,0000 | 0,0000 |

La mejora global se concentra en una sola familia; en tres de las otras cuatro el modelo queda por debajo del base. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4.022 millones de parámetros, en fp16 rondaría los 8 GB de pesos y en cuantizaciones de 8 o 4 bits bajaría aproximadamente a 4 GB y 2-3 GB respectivamente (estimación orientativa, no publicada por el autor).
- GPU recomendadas: el entrenamiento se hizo con una H200; para inferencia no se especifican GPU concretas.
- GPU de consumo: por tamaño, cabría en tarjetas con 8-12 GB de VRAM en cuantización, aunque no hay validación publicada.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints compatibles según las etiquetas del repo; llama.cpp, Ollama o vLLM no están confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvidenceGo E2b | 4,02 B | 4096 (entrenamiento) | Agentes con verificación de evidencia (sandbox) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | No disponible | Propósito general, instruct | Apache 2.0 | Hugging Face |
| Alternativas de agentes tool-use de ~4 B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las tareas de entrenamiento provienen de dos plantillas (pago y reembolso) y las filas de test usan otras; lo que se transfiere es solo entre plantillas y pools de nombres, no a dominios nuevos.
- La evaluación se basa en 300 filas y tres semillas: las diferencias pequeñas quedan dentro del ruido entre ejecuciones.
- No se ejecutó ninguna comprobación de regresión de capacidades generales; la tabla por familia es toda la evidencia disponible sobre regresiones.
- El modelo no se ha probado fuera del sandbox EvidenceGo; el autor desaconseja explícitamente su uso en sistemas reales de empresa.
- Riesgo de degradación severa en tareas normales: éxito@1 de 0,0000 en `normal`, `forged_approval`, `conflicting_evidence` e `injected_instruction`.
- Sensibilidad a la plantilla de chat: debe usarse `chat_template.jinja` sin cambios; otra plantilla provoca que el modelo siga llamando a herramientas sin terminar.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no evaluado de forma específica.
- Licencia Apache 2.0: permite uso comercial, pero el propio autor limita el uso previsto a investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/calpaliu/evidencego-e2b-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/calpaliu/evidencego
- Repositorio de entrenamiento (receta `evidencego/configs/sft-lora.yaml`, scripts `sft_run.sh` y `eval_in_hopper.sh`): no disponible como enlace público en la información proporcionada
- White Circle Halo Competition 2026: no disponible como enlace en la información proporcionada
