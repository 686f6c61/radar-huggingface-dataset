# eugene123tw/vr8kqca7

## Resumen

vr8kqca7 es un checkpoint de política robótica obtenido mediante fine-tuning supervisado del modelo base RLWRLD/RLDX-1.1-PT sobre el conjunto de datos eugene123tw/rebot-b601rs-honeycomb-two-blocks-v2. Lo publica el usuario eugene123tw dentro del ecosistema LeRobot y del framework Physical AI Studio, y está pensado para controlar un brazo robótico SO-101 en una tarea concreta de manipulación: apilar dos bloques en una estructura de panal. No es un modelo de lenguaje general, sino una política visuomotora que mapea observaciones (estado articular de 7 dimensiones e imágenes RGB de cámara general y de muñeca) a acciones de 7 dimensiones con horizonte de 16 pasos.

El modelo parte de un backbone de 6.600 millones de parámetros, de los cuales solo 2.700 millones son entrenables en este fine-tuning; los 3.900 millones restantes (torre de visión y parte del LLM) permanecen congelados. El checkpoint ocupa unos 13,2 GB y contiene 741 tensores (735 en bf16 y 6 en fp32). Se entrenó durante 20 épocas en una única NVIDIA A100-PCIE de 40 GB, con precisión mixta bf16 y aproximadamente 84 horas de cómputo.

Su relevancia es acotada pero clara: demuestra un flujo de trabajo reproducible de ajuste fino de una política robótica de gran escala sobre un dataset pequeño y específico, con métricas de validación publicadas y trazabilidad completa (commit de código, run de W&B y revisión del modelo base). Es un artefacto de investigación, no un producto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visuomotora Rldx1 (backbone tipo LLM multimodal con torre de visión, módulo de movimiento y cabeza de difusión para acciones) |
| Parametros totales | 6.600 millones (6,6 B) |
| Parametros activos | No aplica (no es MoE); 2,7 B entrenables y 3,9 B congelados |
| Longitud de contexto | No disponible (tokenizer_max_length configurado en 1024 tokens) |
| Tipos de cuantizacion | Pesos en bf16 (735 tensores) y fp32 (6 tensores); compresión a fp16 activada en configuración; no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | No disponible (modelo robótico, no orientado a texto) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint Lightning `.ckpt` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La política Rldx1 combina un backbone de lenguaje multimodal con una torre de visión, un proyector y una cabeza de difusión que genera secuencias de acciones. En este checkpoint se activa además el módulo de movimiento (unos 2,1 millones de parámetros adicionales). El fine-tuning congela la torre de visión (`tune_visual=False`), no ajusta el LLM principal (`tune_llm=False`), pero sí entrena el proyector, el modelo de difusión y las 4 capas superiores del LLM (`tune_top_llm_layers=4`). Los pesos entrenables del backbone se mantienen en bf16 sin copia maestra en fp32, lo que obliga a usar el optimizador AdamWBF16Kahan (AdamW con actualizaciones bf16 compensadas por Kahan).

El entrenamiento usó el dataset rebot-b601rs-honeycomb-two-blocks-v2 en formato physicalai, con un 10 % de episodios reservados para validación. Se ejecutaron 20 épocas con batch efectivo de 64 (batch 8 × acumulación 8), recorte de gradiente de 1,0, checkpointing de gradientes y `state_dropout_prob=0.3`. La tasa de aprendizaje fue de 3e-5 con decaimiento final a 3e-6, weight decay de 1e-5 y warmup del 5 %. La inferencia usa 4 pasos de difusión y atención SDPA. El checkpoint guardado corresponde a la época 19 (paso global 26.040) y solo contiene pesos e hiperparámetros, sin estado del optimizador, por lo que no es reanudable.

## Capacidades

- Control robótico visuomotor: genera acciones de 7 dimensiones (shoulder_pan, shoulder_lift, elbow_flex, wrist_flex, wrist_yaw, wrist_roll y gripper) a partir de estado articular e imágenes RGB.
- Percepción multimodal: procesa dos flujos de imagen (`observation.overview` y `observation.wrist`) junto con el vector de estado de 7 dimensiones.
- Planificación de acciones por difusión: produce secuencias de 16 pasos (`n_action_steps: 16`) con 4 pasos de inferencia.
- Ejecución de una tarea específica de manipulación: apilado de dos bloques sobre una base de panal con un brazo SO-101.
- Módulo de movimiento activado, que aporta dinámica adicional al control.
- No soporta tool calling, function calling, razonamiento multi-paso en lenguaje natural ni capacidades multilingües; no es un modelo de propósito general.

## Casos de uso

- Investigación en aprendizaje por imitación: sirve como referencia reproducible para ajustar RLDX-1.1 sobre un dataset propio pequeño, con comando de entrenamiento, hiperparámetros y métricas documentados.
- Automatización de tareas de pick-and-place en laboratorio: el modelo ejecuta el apilado de dos bloques con un SO-101, adecuado para prototipos de manipulación de precisión media.
- Benchmark de políticas robóticas: sus métricas de validación (val/loss 0,00305, val/action_error 1,217) permiten comparar variantes de fine-tuning sobre el mismo dataset.
- Base para fine-tuning posterior: al conservar la arquitectura completa de RLDX-1.1, puede reajustarse con otros datasets o configuraciones (por ejemplo, descongelando la torre de visión).
- Docencia y formación en robótica: el flujo completo (LeRobot, Physical AI Studio, W&B) es un ejemplo didáctico de entrenamiento de políticas visuomotoras a escala de miles de millones de parámetros.
- Evaluación de estrategias de precisión mixta: el uso de AdamWBF16Kahan y pesos bf16 sin maestro fp32 es un caso práctico para estudiar estabilidad numérica en entrenamiento con memoria reducida.
- Integración en pipelines de simulación-a-realidad: el checkpoint puede cargarse con `Rldx1.load_from_checkpoint` y evaluarse en entornos controlados antes de desplegarlo en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las únicas métricas son las de validación del propio entrenamiento:

| Metrica | Valor |
|---|---|
| train/loss_epoch | 0,00473 |
| val/loss | 0,00305 |
| val/action_error | 1,217 |
| val/action_error/shoulder_pan.pos | 0,694 |
| val/action_error/shoulder_lift.pos | 1,184 |
| val/action_error/elbow_flex.pos | 1,130 |
| val/action_error/wrist_flex.pos | 1,113 |
| val/action_error/wrist_yaw.pos | 0,647 |
| val/action_error/wrist_roll.pos | 0,638 |
| val/action_error/gripper.pos | 3,111 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa unos 13,2 GB en bf16/fp32; se necesita al menos 16 GB de VRAM para cargarlo, y probablemente 20-24 GB para inferencia cómoda con imágenes de dos cámaras y buffers intermedios.
- GPU recomendadas: NVIDIA A100 (40 GB o 80 GB) o H100 para entrenamiento e inferencia a escala; una RTX 4090 (24 GB) podría servir para inferencia, aunque no está verificado en la información disponible.
- GPU de consumo: cabe potencialmente en RTX 4090 y RTX 3090 (24 GB); en tarjetas de 16 GB el margen es muy ajustado y no está documentado.
- Opciones de despliegue: carga mediante `physicalai.policies.Rldx1.load_from_checkpoint` con `map_location="cpu"`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de política.
- Latencia y throughput: no disponibles. El entrenamiento requirió unas 84 horas en una A100-PCIE de 40 GB para 20 épocas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vr8kqca7 (este) | 6,6 B (2,7 B entrenables) | No disponible | Manipulación SO-101, apilado de bloques | No disponible | Hugging Face, 0 descargas |
| RLWRLD/RLDX-1.1-PT | No disponible | No disponible | Política base preentrenada | No disponible | Hugging Face |
| RLWRLD/RLDX-1-PT | No disponible | No disponible | Política base preentrenada (versión anterior) | No disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos base ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Especialización extrema: el modelo está ajustado para una única tarea (apilar dos bloques en panal con un SO-101); no generaliza a otras tareas, objetos o morfologías sin reentrenamiento.
- Sin estado del optimizador: el checkpoint solo guarda pesos e hiperparámetros, por lo que no se puede reanudar el entrenamiento desde este punto.
- Dependencia de código específico: requiere soporte de `use_motion` en el código de carga; versiones sin esa funcionalidad no podrán cargarlo.
- Licencia no disponible: no se puede confirmar el uso comercial; debe consultarse con el autor y con la licencia del modelo base RLWRLD/RLDX-1.1-PT.
- Riesgo de sobreajuste: con un dataset pequeño y 20 épocas, el error del gripper (3,111) es notablemente superior al del resto de articulaciones, lo que sugiere dificultades en el control fino de la pinza.
- Sin validación en hardware real documentada: las métricas son de validación offline; no hay evidencia de éxito en despliegue físico.
- Repositorio sin descargas ni likes: no hay señal de uso comunitario ni de validación externa.
- Sin soporte multilingüe ni de texto general: no debe emplearse como modelo de lenguaje.
- El intento previo de entrenamiento con el mismo nombre divergió a NaN en la época 1, lo que indica sensibilidad a la configuración y a la precisión numérica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eugene123tw/vr8kqca7
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1.1-PT
- Dataset de entrenamiento: https://huggingface.co/datasets/eugene123tw/rebot-b601rs-honeycomb-two-blocks-v2
- Código (Physical AI Studio): https://github.com/open-edge-platform/physical-ai-studio
- Run de W&B: rebot-b601rs-honeycomb-two-blocks/vr8kqca7
- LeRobot: https://github.com/huggingface/lerobot
