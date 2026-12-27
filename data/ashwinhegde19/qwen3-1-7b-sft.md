# ashwinhegde19/qwen3-1.7b-sft

## Resumen

`ashwinhegde19/qwen3-1.7b-sft` es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base Qwen3-1.7B, publicado por el usuario ashwinhegde19 en el marco del curso "Training Agents" de Hugging Face. El ajuste se realizó con TRL sobre 1.380 trayectorias exitosas generadas por Qwen3-32B en el conjunto MBPP (problemas de Python), aplicando la pérdida únicamente sobre los turnos del asistente.

El objetivo es especializar un modelo compacto de 1.720 millones de parámetros en tareas de resolución de código con interacción de herramientas (tool calling) y conversación, partiendo de una ventana de contexto y una arquitectura propias de la familia Qwen3. En una evaluación emparejada sobre 257 problemas MBPP retenidos (tres intentos por modelo y problema), la tasa media de pruebas superadas pasó del 48,12 % del modelo original al 70,33 %, una mejora de 22,21 puntos porcentuales.

Su relevancia radica en que demuestra que el ajuste fino supervisado con trazas de un profesor de mayor tamaño (32B) puede transferir capacidades de programación y uso de herramientas a un modelo de 1,7B desplegable en hardware modesto, con licencia Apache 2.0 y pesos en formato safetensors.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada de Qwen/Qwen3-1.7B; transformer decoder-only según la familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-1.7B y se ha obtenido mediante ajuste fino supervisado de parámetros completos (no LoRA ni adaptadores) durante dos épocas. Los datos de entrenamiento consisten en 1.380 trayectorias exitosas generadas por Qwen3-32B sobre problemas MBPP, procedentes del conjunto `training-agents-course/mbpp-teacher-traces` del curso de agentes de Hugging Face. La pérdida se aplicó únicamente a los turnos del asistente.

El entrenamiento se ejecutó con Hugging Face Jobs en hardware `a100-large`, usando TRL 1.19.0, Transformers 5.25.1, PyTorch 2.15.0, Datasets 5.2.0 y Tokenizers 0.23.3. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa. Tampoco se especifican el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto conversacional en formato de mensajes (roles user/assistant).
- Resolución de problemas de programación en Python, con mejora medida en el benchmark MBPP.
- Interacción con herramientas (tool calling) implícita en las trayectorias de entrenamiento: el modelo ejecuta herramientas y a veces se recupera de errores de herramienta.
- Razonamiento multi-paso propio de la familia Qwen3, sujeta a las capacidades del modelo base.
- Capacidades multilingües no documentadas en esta ficha; dependen del modelo base Qwen3-1.7B.
- No se documentan capacidades de visión, audio ni un modo de razonamiento específico adicional al del modelo base.

## Casos de uso

- Generación de código Python en pipelines de desarrollo: el modelo puede recibir un enunciado de función y producir una implementación, útil como asistente de autocompletado o revisión en repositorios.
- Resolución de problemas de programación tipo MBPP/Python: el ajuste se realizó específicamente sobre este tipo de tareas, por lo que es adecuado para evaluación o generación de soluciones a problemas sintéticos de Python.
- Agentes de herramienta de bajo presupuesto: al estar entrenado con trayectorias con llamadas a herramientas, puede integrarse en flujos donde el modelo decide invocar una función y procesar el resultado.
- Prototipado de agentes con tool calling en equipos con GPUs modestas: por su tamaño de 1,7B, permite iterar rápidamente en entornos de desarrollo sin grandes clústeres.
- Servicio de chat con formato de mensajes: la plantilla conversacional del modelo base permite desplegarlo en endpoints compatibles con text-generation-inference.
- Filtro o pre-generador en pipelines de mayor tamaño: puede producir borradores de código o respuestas que luego se validan o refinan con un modelo mayor.
- Educación y formación en agentes: al proceder del curso de agentes de Hugging Face, sirve como ejemplo reproducible de SFT con trazas de profesor.

## Benchmarks y rendimiento

Evaluación emparejada sobre 257 problemas MBPP retenidos (tres intentos por problema):

| Métrica | Qwen3-1.7B original | qwen3-1.7b-sft |
|---|---|---|
| Fracción media de tests superados | 48,12 % | 70,33 % |
| Diferencia | — | +22,21 puntos (IC 95 % bootstrap emparejado: 17,66 a 26,76) |
| Intentos con error de herramienta (de 771) | 382 | 271 |
| Recuperación tras error de herramienta | 29,3 % | 19,6 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 1,72B en precisión completa se requerirían aproximadamente 6,9 GB de pesos, y menos en cuantización de 8 o 4 bits, pero no se han publicado cifras por el autor.
- GPU recomendadas: no disponible; el entrenamiento se realizó en `a100-large`, pero no se indican GPUs de inferencia recomendadas.
- Cabe en GPUs de consumo: no confirmado por el autor, aunque por tamaño (1,72B) es plausible en GPUs con 8-16 GB de VRAM; la ficha no lo documenta.
- Opciones de despliegue: `transformers` (pipeline de text-generation), text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles (`endpoints_compatible`). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ashwinhegde19/qwen3-1.7b-sft | 1,72B | no disponible | Apache 2.0 | SFT sobre Qwen3-1.7B, 70,33 % en MBPP retenido |
| Qwen/Qwen3-1.7B | ~1,7B | no disponible | Apache 2.0 (familia Qwen3) | Modelo base; 48,12 % en la misma evaluación |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se dispone de datos de comparación en la información proporcionada |

## Limitaciones y advertencias

- Los resultados de 70,33 % corresponden exclusivamente al benchmark de programación MBPP utilizado en el curso; no implican mejoras en otras tareas.
- El modelo recupera menos tras errores de herramienta que el original (19,6 % frente a 29,3 %), lo que puede ser problemático en flujos agénticos con fallos frecuentes.
- El ajuste se hizo con solo 1.380 trayectorias de un profesor (Qwen3-32B) y dos épocas: el riesgo de sobreajuste a ese estilo de datos y de degradar capacidades generales del base no está cuantificado.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos.
- Riesgo de alucinación en generación de código no evaluado de forma explícita; las trayectorias de entrenamiento son solo las exitosas, lo que puede sesgar al modelo a evitar verbalizar fallos.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base Qwen3-1.7B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashwinhegde19/qwen3-1.7b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de trazas: https://huggingface.co/datasets/training-agents-course/mbpp-teacher-traces
- TRL: https://github.com/huggingface/trl
