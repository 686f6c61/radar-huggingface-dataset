# anatolicvs/gr00t-n1-2b-cansort-finetunes

## Resumen

`anatolicvs/gr00t-n1-2b-cansort-finetunes` es un conjunto de cuatro checkpoints (semillas 0 a 3) resultantes del post-entrenamiento de NVIDIA GR00T-N1-2B, un modelo de vision-language-action (VLA) de 2.000 millones de parámetros orientado a control robótico, sobre la tarea simulada CanSort. Lo publica el usuario anatolicvs el 22 de diciembre de 2026, con pesos en safetensors repartidos en dos ficheros por semilla (4,9 GB + 3,8 GB) y un total de 35,0 GB para el repositorio completo.

El interés del repositorio no está en la tarea en sí (ordenar latas en un entorno de simulación), sino en su diseño experimental: reproducir el mismo ajuste con cuatro semillas distintas permite medir la varianza de los resultados y separar el rendimiento real de la suerte en el muestreo. Cada semilla se entrenó con el script upstream de Isaac-GR00T durante 3.000 pasos sobre 100 episodios de CanSort procedentes del dataset X-Embodiment Sim de NVIDIA.

Es un artefacto de investigación: la política no se ha probado nunca en un robot físico y la licencia heredada de NVIDIA OneWay limita el uso a investigación y evaluación, no a explotación comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) de NVIDIA GR00T-N1 (detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 2.000 millones (2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente en su precisión de entrenamiento; no se detalla) |
| Idiomas soportados | no disponible (no aplica: modelo de control robótico) |
| Licencia | NVIDIA OneWay Noncommercial License (research or evaluation only) |
| Formato de pesos | safetensors (sharded en 2 ficheros por semilla: `model-00001-of-00002.safetensors`, 4,9 GB; `model-00002-of-00002.safetensors`, 3,8 GB) |

Otros datos del repositorio: 29 ficheros en total, `backup.json` con SHA-256 de cada fichero, `config.json` (1,8 KB), `experiment_cfg` (30,1 KB), `lesson_finetune.json` (798 B) y `trainer_state.json` (53,1 KB) por semilla.

## Arquitectura y entrenamiento

El modelo base es NVIDIA GR00T-N1-2B, un modelo de visión-lenguaje-acción de 2B parámetros que combina percepción visual y comprensión del lenguaje para generar acciones de control. La información proporcionada no detalla la arquitectura interna (tipo de transformer, mecanismo de fusión multimodal o cabezal de acciones), por lo que esos datos quedan como no disponibles.

El post-entrenamiento se realizó con el script upstream de Isaac-GR00T, lanzado en un job Slurm (ID 26235944) que ejecutó una semilla por GPU durante 3.000 pasos. El dataset de ajuste son 100 episodios de CanSort procedentes de `nvidia/PhysicalAI-Robotics-GR00T-X-Embodiment-Sim` (licencia CC BY 4.0). Se generaron cuatro semillas (0, 1, 2 y 3) para caracterizar la dispersión de los resultados. No se menciona el uso de RLHF, DPO ni técnicas de alineación adicionales. El código de entrenamiento está en `github.com/anatolicvs/intelligentmachinevision/tree/main/vla/gr00t_n1`.

## Capacidades

- Control robótico guiado por visión y lenguaje (vision-language-action) en la tarea CanSort.
- Generación de acciones motoras a partir de observaciones visuales y de instrucciones en lenguaje natural.
- Ejecución de políticas entrenadas en simulación, con datos procedentes de NVIDIA GR00T X-Embodiment Sim.
- Cuatro checkpoints independientes (seed0 a seed3) que permiten comparar variabilidad entre ejecuciones de entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible (no documentado).
- Modo de razonamiento explícito, visión general, audio: no disponible.

## Casos de uso

- Investigación sobre reproducibilidad en VLA: usar las cuatro semillas para estimar la varianza del rendimiento de un post-entrenamiento y detectar si una mejora se debe a la inicialización o al algoritmo. Es el propósito explícito del repositorio.
- Estudio de transferencia sim-to-real: servir de punto de partida para analizar qué gaps aparecen al pasar una política entrenada en simulación a un robot físico, aunque esta versión no está probada en hardware real.
- Benchmarking de metodologías de post-entrenamiento: comparar el ajuste GR00T-N1-2B sobre CanSort con otras variantes (por ejemplo, los LoRA de `anatolicvs/pi05-r2s-g1-tabletop-lora`) en las mismas condiciones.
- Desarrollo de pipelines de evaluación robótica: integrar los checkpoints en un entorno de simulación para medir tasas de éxito de ordenación de objetos con un modelo de 2B parámetros.
- Base para fine-tuning adicional: reutilizar una de las semillas como inicialización para tareas de manipulación relacionadas (pick-and-place, clasificación de objetos) en entornos simulados.
- Docencia y experimentación en robótica con IA: reproducir el flujo completo de Isaac-GR00T (dataset, entrenamiento con Slurm, evaluación) con un modelo abierto y de tamaño manejable.
- Comparación de arquitecturas VLA: contrastar el comportamiento de GR00T-N1-2B frente a modelos tipo pi0.5 en tareas de manipulación de mesa, usando la referencia enlazada en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño de pesos por semilla: 8,7 GB en safetensors (4,9 GB + 3,8 GB), lo que corresponde a 2B parámetros en precisión de 16 bits aproximadamente.
- VRAM estimada para inferencia: en torno a 9-10 GB en la precisión publicada; el repositorio completo requiere 35,0 GB de almacenamiento si se descargan las cuatro semillas.
- GPU recomendadas: no especificadas en la información. Un modelo de este tamaño cabe en GPUs de consumo con 12 GB o más (p. ej., RTX 3060 12 GB, RTX 4070, RTX 4090), aunque la carga de componentes de visión puede aumentar el pico de memoria.
- Cabe en GPU de consumo: previsiblemente sí, en modelos con 12 GB o más; no confirmado por el autor.
- Opciones de despliegue: el modelo se publica en safetensors y está asociado al pipeline `robotics` de Hugging Face; el script upstream de Isaac-GR00T es el punto de entrada documentado. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Descarga: `hf download anatolicvs/gr00t-n1-2b-cansort-finetunes --local-dir $IMV_DATA/gr00t_n1/runs/main/ft`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anatolicvs/gr00t-n1-2b-cansort-finetunes | 2B | no disponible | VLA, CanSort (simulación) | NVIDIA OneWay Noncommercial | Hugging Face y Kaggle |
| nvidia/GR00T-N1-2B (base) | 2B | no disponible | VLA generalista | NVIDIA OneWay Noncommercial | Hugging Face |
| anatolicvs/pi05-r2s-g1-tabletop-lora | no disponible | no disponible | VLA con LoRA, tabletop humanoid | no disponible | Hugging Face |

La comparativa con el modelo base es directa: este repositorio es un ajuste de `nvidia/GR00T-N1-2B` sobre una tarea concreta y hereda sus restricciones de licencia. La referencia a `pi05-r2s-g1-tabletop-lora` aparece en la propia model card como contrapunto experimental.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en simulación: la política nunca se ha ejecutado en un robot real, según la propia model card.
- Datos de entrenamiento limitados: 100 episodios de CanSort, lo que restringe la generalización más allá de esa tarea y ese entorno.
- Licencia NVIDIA OneWay Noncommercial: uso permitido solo para investigación o evaluación; queda prohibido el uso comercial. La licencia se hereda de NVIDIA GR00T-N1-2B y debe transmitirse a cualquiera que reciba los ficheros.
- Sin métricas de rendimiento publicadas: no hay tasas de éxito, benchmarks ni curvas de aprendizaje en la información proporcionada, por lo que no se puede evaluar objetivamente la calidad de las políticas resultantes.
- Sesgos conocidos: no disponibles (no documentados).
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto; en robótica el riesgo equivalente es el fallo de la política en estados fuera de distribución, no cuantificado.
- Soporte de idiomas no documentado.
- Repositorio con 0 descargas y 0 likes en Hugging Face: sin validación comunitaria ni verificación independiente.
- Requiere el código y las dependencias de Isaac-GR00T para su uso; no se documenta un formato de inferencia simplificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anatolicvs/gr00t-n1-2b-cansort-finetunes
- Copia en Kaggle: https://www.kaggle.com/models/aytacozkan/gr00t-n1-2b-cansort-finetunes
- Código y lecciones del autor: https://github.com/anatolicvs/intelligentmachinevision/tree/main/vla/gr00t_n1
- Modelo base NVIDIA GR00T-N1-2B: https://huggingface.co/nvidia/GR00T-N1-2B
- Dataset X-Embodiment Sim: https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-GR00T-X-Embodiment-Sim
- Código de NVIDIA Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
- Modelo comparable (pi0.5 humanoid tabletop LoRA): https://huggingface.co/anatolicvs/pi05-r2s-g1-tabletop-lora
