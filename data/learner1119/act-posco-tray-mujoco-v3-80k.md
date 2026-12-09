# learner1119/act-posco-tray-mujoco-v3-80k

## Resumen

`act-posco-tray-mujoco-v3-80k` es un checkpoint de política de imitación basada en ACT (Action Chunking with Transformers), entrenado con la implementación `ACTPolicy` de LeRobot 0.4.4 sobre tareas de manipulación robótica bimanual en simulación MuJoCo. Lo desarrolla el usuario `learner1119` y resuelve una tarea concreta de pick-and-place: la mano derecha coloca un saggar cuadrado en la bandeja derecha y la mano izquierda coloca un cilindro gris en la bandeja izquierda. No es un modelo de lenguaje ni un modelo fundacional generalista, sino un artefacto de investigación reproducible para un entorno y una tarea específicos.

El modelo usa la arquitectura ACT por defecto (transformer con encoder visual ResNet-18, chunk de 30 acciones) y se entrenó durante 80.000 pasos con AdamW a learning rate 5e-5 y batch 32, sobre 100 episodios de datos de planificación de movimiento a 10 fps. El repositorio ocupa 0,6 GB e incluye checkpoints cada 10.000 pasos junto con métricas de validación (`val_mse.json`) sobre 4 episodios de saggar y 4 de cilindro reservados.

Su relevancia es acotada: sirve como referencia reproducible de entrenamiento ACT bimanual en MuJoCo y como baseline para comparar políticas de imitación en la misma tarea. No dispone de pipeline declarado, licencia publicada ni idiomas, y no ha recibido descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), `ACTPolicy` de LeRobot 0.4.4, tamaños por defecto, encoder visual ResNet-18 |
| Parametros totales | no disponible (no se publica el recuento; el repo pesa 0,6 GB incluyendo checkpoints y estadísticas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; chunk de 30 acciones por inferencia |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, formato PyTorch `torch.save`) |
| Idiomas soportados | no aplica; el modelo no acepta lenguaje, la tarea se codifica como +1/-1 en la dimensión 55 del estado normalizado |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (dict de `torch.save` con `model` state_dict, `stats`, `chunk`, `policy`, `tag_dim`); checkpoints en `checkpoint-<step>/model.pt` |

## Arquitectura y entrenamiento

ACT es un transformer que mapea observaciones (tres cámaras: `cam_head`, `cam_wrist_left`, `cam_wrist_right`, redimensionadas a 192 x 336) y el estado de 57 articulaciones a un chunk de 30 acciones absolutas a 10 Hz. El encoder visual es una ResNet-18 y la política se construye con `posco_act_common.make_act_policy` (o `make_dp_policy` para Diffusion Policy). La tarea no se especifica por lenguaje: se inyecta como +1 (saggar cuadrado, mano derecha) o -1 (cilindro, mano izquierda) en la dimensión 55 del estado normalizado de `head_joint2`, una articulación que no se mueve en los datos.

El entrenamiento usó 100 episodios del dataset `learner1119/posco_square_cylinder_tray_mp_mujoco` (revisión `v2.1`/main, 10 fps) generados por planificación de movimiento, con seed 42, 80.000 pasos, batch 32, AdamW a 5e-5 y un checkpoint cada 10.000 pasos. Se reservaron 4 episodios de saggar y 4 de cilindro para validación, con error de acción en unidades normalizadas registrado en `val_mse.json`. El entrenamiento se ejecutó en una única NVIDIA B200 con el script `posco_act_train.py`. No se documenta uso de RLHF, DPO ni aumentos de datos adicionales.

## Capacidades

- Generación de trayectorias de acción de 57 articulaciones en chunk de 30 pasos a 10 Hz para control bimanual.
- Percepción visual multi-cámara (cabeza y dos muñecas) mediante encoder ResNet-18.
- Ejecución de dos subtareas discretas: colocación de saggar cuadrado con mano derecha y de cilindro gris con mano izquierda en sus bandejas respectivas.
- Condicionamiento de tarea mediante señal escalar (+1/-1) en el estado, no mediante instrucciones en lenguaje.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera de las cámaras del entorno.

## Casos de uso

- Baseline reproducible para investigación en imitación bimanual: sirve para comparar nuevas políticas ACT o Diffusion Policy sobre la misma tarea y dataset, usando `val_mse.json` como referencia de error de acción.
- Evaluación de pipelines LeRobot: permite validar la integración de `ACTPolicy` 0.4.4, la carga de `model.pt` con `make_act_policy` y el flujo de checkpoints en un caso real.
- Estudio de condicionamiento de tarea sin lenguaje: útil para analizar cómo una señal escalar en una articulación fija (+1/-1 en `head_joint2`) modula el comportamiento en tareas discretas.
- Generación de datos sintéticos de trayectorias: las acciones predichas pueden usarse como propuestas para planificadores o para aumentar el dataset de planificación de movimiento.
- Pruebas de robustez visual: al depender de tres cámaras a 192 x 336, permite medir sensibilidad a oclusiones, cambios de iluminación o calibración en simulación MuJoCo.
- Docencia y reproducción: el repositorio incluye checkpoints cada 10.000 pasos y estadísticas de normalización, lo que facilita reproducir curvas de aprendizaje y analizar el efecto del número de pasos.
- Integración en bucles de control a 10 Hz: el chunk de 30 acciones permite ejecutar 3 segundos de trayectoria por inferencia, adecuado para entornos simulados con dinámica lenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento es el error de acción en validación (`val_mse.json`) sobre 4 episodios de saggar y 4 de cilindro, en unidades normalizadas; no se proporcionan los valores numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo completo pesa 0,6 GB y la política ACT por defecto con ResNet-18 es ligera, por lo que es probable que quepa en GPUs consumer de 8 GB o menos, aunque no se confirma en la información.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifican modelos concretos.
- Cabe en GPU consumer: probablemente sí (RTX 3060/4060 o superiores), sin confirmación oficial.
- Opciones de despliegue: carga directa en PyTorch con `posco_act_common.make_act_policy`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política).
- Latencia y throughput: no disponibles; la frecuencia de control es de 10 Hz con chunk de 30 acciones.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-tray-mujoco-v3-80k | ACT (LeRobot 0.4.4), ResNet-18 | no disponible | chunk 30, 10 Hz | no disponible | Hugging Face, 0 descargas |
| Diffusion Policy (LeRobot) | Diffusion Policy | no disponible | no disponible | Apache-2.0 (LeRobot) | Hugging Face / GitHub |
| ACT original (Zhao et al.) | ACT | no disponible | chunk configurable | MIT (repositorio original) | GitHub |

La comparación con alternativas concretas de la misma tarea no está disponible en la información proporcionada; los modelos citados son referencias genéricas de la familia y no se han evaluado sobre este dataset.

## Limitaciones y advertencias

- Modelo específico de una única tarea y entorno MuJoCo; no generaliza a otras tareas, objetos ni robots sin reentrenamiento.
- No acepta lenguaje: la tarea se selecciona con una señal escalar en el estado, lo que limita la interfaz y la composición de instrucciones.
- Sesgos conocidos: no documentados; al entrenarse solo con datos de planificación de movimiento, puede presentar un gap de simulación a realidad (sim-to-real) no evaluado.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí puede generar trayectorias no válidas fuera de la distribución de los 100 episodios de entrenamiento.
- Limitaciones de contexto: no hay ventana de contexto; la política depende de las observaciones actuales y del chunk de 30 acciones.
- Restricciones de licencia: licencia no disponible, por lo que no se puede confirmar el uso comercial.
- Caveats para producción: sin pipeline declarado, sin métricas numéricas publicadas en la información, 0 descargas y 0 likes; requiere reconstruir la política con el código del autor y validar el error de acción antes de cualquier despliegue.
- Dependencia de calibración de tres cámaras y de la normalización de 57 articulaciones; cambios en el entorno o en la definición del estado invalidan el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-tray-mujoco-v3-80k
- Dataset: `learner1119/posco_square_cylinder_tray_mp_mujoco` (revisión `v2.1`/main), referenciado en la model card; URL no disponible en la información.
- LeRobot: no disponible en la información.
- Paper ACT (Action Chunking with Transformers): no disponible en la información.
- Repositorio `posco_act_common` / `posco_act_train.py`: no disponible en la información.
