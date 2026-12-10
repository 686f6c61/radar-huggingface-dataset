# alexhegit/so101-simstudio-lab01-pnp-act-agent-yaw-v4

## Resumen

SO-101 Lab01 Pick-and-Place es una política de robótica basada en ACT (Action Chunking with Transformers) entrenada para ejecutar una tarea concreta de pick-and-place con el brazo robótico SO-101 sobre el simulador SO-101 SimStudio. No es un modelo de lenguaje: es un modelo de control motor que mapea observaciones (posición articular) a acciones de 6 dimensiones. Lo publica el usuario alexhegit (rocPAI-Forge) bajo licencia Apache 2.0 y la librería LeRobot.

El checkpoint contiene 51.668.614 parámetros (~51,7 M) y se entrenó durante 50.000 pasos con batch de 16 sobre el dataset `so101-simstudio-lab01-pnp-agent-yaw-v4` (140 episodios, variante "yaw-aware" v4). Aunque el dataset en disco almacena un `observation.state` de 15 dimensiones (6 posiciones articulares + 6 velocidades + 3 de efector final), este checkpoint se entrenó exclusivamente con las 6 primeras dimensiones (posiciones articulares `.pos`).

Es relevante como ejemplo reproducible de entrenamiento de políticas de imitación (imitation learning) en robótica de bajo coste, con métricas de éxito publicadas (53/60 en la tarea Lab01-PnP-Home20) y un flujo de trabajo documentado de extremo a extremo en el repositorio del simulador. Su utilidad práctica está acotada a la tarea y el entorno para los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de robótica; no usa ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una política de imitación que predice secuencias de acciones (chunks) a partir de observaciones, combinando un codificador visual y un transformer que modela la secuencia de acciones. En este caso la entrada efectiva es el estado articular de 6 dimensiones (posiciones `.pos`), descartando las dimensiones de velocidad y de efector final presentes en el dataset de 15 dimensiones.

El entrenamiento se realizó en un host con GPU NVIDIA A30, con batch de 16 durante 50.000 pasos, alcanzando una pérdida de entrenamiento de 0,032. El dataset de origen tiene 140 episodios (variante v4 "yaw-aware"); el autor indica explícitamente que este checkpoint no usa el conjunto posterior de 193 episodios ("follow2"). El checkpoint publicado corresponde a `050000/pretrained_model`. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de refinamiento posteriores al entrenamiento supervisado por imitación.

## Capacidades

- Control motor de pick-and-place para el brazo SO-101 en el entorno simulado SimStudio (tarea Lab01-PnP).
- Predicción de acciones articulares de 6 dimensiones (posiciones de las juntas) a partir del estado articular.
- Ejecución de la política de forma autónoma durante episodios completos (evaluada con 20 episodios por semilla, semillas 1000/1001/1002).
- Integración con la librería LeRobot mediante `ACTPolicy.from_pretrained`.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso en lenguaje natural ni agentes conversacionales.
- Sin capacidades multilingües, de visión general, audio o modo de razonamiento explícito.
- No dispone de "thinking mode" ni etiquetas think.

## Casos de uso

- Evaluación de recetas de imitation learning: sirve como referencia reproducible para comparar configuraciones de entrenamiento ACT (pasos, batch, dimensiones de estado) en el simulador SimStudio, dado que el autor publica las métricas por checkpoint.
- Automatización de pick-and-place en simulación: la política ejecuta la tarea Lab01-PnP de forma autónoma con una tasa de éxito de 53/60 en la configuración Home20, útil para validar pipelines de control antes de transferir a hardware.
- Baseline para experimentos de ablación: al estar entrenada solo con 6 dimensiones frente a las 15 del dataset, permite estudiar el impacto de reducir el espacio de observación en el rendimiento.
- Docencia y prototipado en robótica de bajo coste: el flujo completo (dataset, simulador, receta y evaluación) está documentado en el repositorio so101-simstudio, lo que facilita su uso en cursos y talleres.
- Integración en pipelines LeRobot: se carga con `ACTPolicy.from_pretrained` y puede incorporarse a scripts de evaluación o despliegue existentes en el ecosistema LeRobot.
- Reproducción de resultados: permite verificar las cifras publicadas (18/20, 17/20, 18/20) con las semillas indicadas y el estado inicial documentado (brazo `home`, gripper 0.85).

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuracion |
|---|---|---|
| Lab01-PnP-Home20 (semilla 1000) | 18/20 | checkpoint 050000, 140 episodios v4, 6-D |
| Lab01-PnP-Home20 (semilla 1001) | 17/20 | checkpoint 050000, 140 episodios v4, 6-D |
| Lab01-PnP-Home20 (semilla 1002) | 18/20 | checkpoint 050000, 140 episodios v4, 6-D |
| Total | 53/60 | métrica `final_success` |

El autor advierte que una revisión anterior de 15 dimensiones (MI300X 80K, home n=20, 17/20) fue eliminada y no debe citarse para estos pesos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~51,7 M de parámetros y pesos en safetensors (repo de 0,2 GB), la huella es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el entrenamiento se realizó en NVIDIA A30; para inferencia es suficiente una GPU de consumo moderna (por ejemplo, RTX 3060 o superior), aunque no se documentan requisitos mínimos.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (no se especifica la VRAM exacta necesaria).
- Opciones de despliegue: librería LeRobot (`lerobot`), cargando con `ACTPolicy.from_pretrained`; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI no aplican a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101-simstudio-lab01-pnp-act-agent-yaw-v4 | 51,7 M | no aplica | 53/60 en Lab01-PnP-Home20 | Apache 2.0 | Hugging Face |
| Revisión 15-D previa (eliminada) | no disponible | no aplica | 17/20 (home n=20) | no disponible | eliminada del repo |
| Otros modelos ACT de SO-101 | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Modelo específico de tarea y entorno: entrenado solo para Lab01-PnP en SimStudio con el brazo SO-101; no generaliza a otras tareas, objetos o entornos sin reentrenamiento.
- Entrenado únicamente con las 6 dimensiones de posición articular, descartando velocidad y efector final del dataset de 15 dimensiones; el rendimiento fuera de esa configuración no está garantizado.
- Métricas acotadas: 53/60 sobre 60 episodios simulados con semillas fijas; no hay validación en hardware real ni en condiciones de dominio distintas.
- El autor advierte que no debe citarse la cifra 17/20 de la revisión anterior para estos pesos, ya que ese checkpoint fue eliminado.
- Riesgo de sobreajuste a la distribución del dataset v4 (140 episodios); el conjunto posterior de 193 episodios no se usó en este checkpoint.
- No se documentan sesgos sociales ni de alucinación en el sentido lingüístico; el riesgo relevante es el fallo de la política ante estados no vistos.
- Licencia Apache 2.0 permite uso comercial, pero la aplicabilidad comercial queda limitada por el alcance de la tarea y la ausencia de validación fuera del simulador.
- No se documentan requisitos de seguridad para despliegue en robot físico; cualquier transferencia a hardware requiere validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexhegit/so101-simstudio-lab01-pnp-act-agent-yaw-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/alexhegit/so101-simstudio-lab01-pnp-agent-yaw-v4
- Repositorio del simulador SO-101 SimStudio: https://github.com/rocPAI-Forge/so101-simstudio
- Guía del laboratorio Lab01-PnP: https://github.com/rocPAI-Forge/so101-simstudio/blob/main/labs/lab01_pnp/lab01_pnp.md
- Comparativa Home20: https://github.com/rocPAI-Forge/so101-simstudio/blob/main/labs/lab01_pnp_agent/home20.md
