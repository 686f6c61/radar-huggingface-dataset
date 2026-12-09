# learner1119/act-posco-tray-dart-dense-mujoco-v3-80k

## Resumen

`act-posco-tray-dart-dense-mujoco-v3-80k` es una política de imitación (imitation learning) para control robótico de manipulación bimanual, entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre la implementación `lerobot 0.4.4` (`ACTPolicy`). El autor es el usuario de Hugging Face `learner1119` y el modelo resuelve una tarea concreta de pick-and-place: la mano derecha coloca un saggar cuadrado en la bandeja derecha y la mano izquierda coloca un cilindro gris en la bandeja izquierda, en un entorno simulado MuJoCo.

No es un modelo de lenguaje ni un modelo fundacional de propósito general, sino un checkpoint de política visomotora entrenado sobre 100 episodios a 10 fps del dataset `learner1119/posco_square_cylinder_tray_mp_dart_dense_mujoco` (revisión `v2.1`). La relevancia es acotada: sirve como referencia reproducible de entrenamiento ACT con datos DART B (4-6 empujones con ruido antes del agarre) y como artefacto evaluable para pipelines de robótica con LeRobot.

El repositorio ocupa 0,6 GB y contiene checkpoints cada 10 000 pasos hasta 80 000, con pesos en formato `model.pt` (un `torch.save` con el `state_dict`, las estadísticas de normalización, el tamaño del chunk y la configuración de política). No hay información sobre licencia, idiomas ni pipeline declarados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), `lerobot 0.4.4` `ACTPolicy`, tamaños por defecto con backbone ResNet-18 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de texto; chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (modelo visomotor sin entrada de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (`torch.save` con `model`, `stats`, `chunk`, `policy`, `tag_dim`); checkpoints en `checkpoint-<step>/model.pt` |
| Entradas | `cam_head`, `cam_wrist_left`, `cam_wrist_right` redimensionadas a 192 x 336; 57 articulaciones como estado |
| Salidas | 57 articulaciones, objetivos absolutos a 10 Hz |
| Chunk de acción | 30 |
| Pasos de entrenamiento | 80 000, batch 32, AdamW con lr 5e-5, seed 42 |
| Hardware de entrenamiento | 1 x NVIDIA B200 |

## Arquitectura y entrenamiento

El modelo es una `ACTPolicy` de LeRobot con tamaños por defecto y backbone visual ResNet-18. ACT es un transformer que predice un chunk de 30 acciones futuras a partir de observaciones visuales (tres cámaras: cabeza y dos muñecas) y del estado de 57 articulaciones, lo que reduce el error de acumulación típico de las políticas paso a paso. La tarea se codifica sin lenguaje: se inyecta un valor +1 (saggar cuadrado, mano derecha) o -1 (cilindro, mano izquierda) en la dimensión 55 del estado normalizado, correspondiente a `head_joint2`, una articulación que no se mueve en los datos.

El entrenamiento usó 100 episodios a 10 fps del dataset `posco_square_cylinder_tray_mp_dart_dense_mujoco` (revisión `v2.1`), con datos DART B consistentes en 4-6 empujones más ruido pequeño antes del agarre. Se ejecutaron 80 000 pasos con AdamW (lr 5e-5), batch 32 y seed 42 en una NVIDIA B200, guardando un checkpoint cada 10 000 pasos. La evaluación se hace sobre 4 episodios de saggar y 4 de cilindro reservados (`val_episodes` en cada checkpoint), y el error de acción se registra en `val_mse.json` en unidades normalizadas. No se documenta uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de acciones de manipulación bimanual: predice 57 articulaciones como objetivos absolutos a 10 Hz en chunks de 30 pasos.
- Percepción visomotora con tres cámaras: cabeza y dos muñecas, a resolución de entrada 192 x 336.
- Ejecución de dos tareas discretas codificadas en el estado: colocar saggar cuadrado con la mano derecha y colocar cilindro gris con la mano izquierda.
- Robustez ante variaciones de aproximación gracias a los datos DART B (empujones y ruido previos al agarre).
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico.
- No tiene capacidades multilingües ni entrada de lenguaje natural.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera de las cámaras RGB indicadas.

## Casos de uso

- Investigación en imitation learning: reproducir el pipeline ACT de LeRobot con un checkpoint ya entrenado para comparar variantes de datos (DART A frente a DART B) sin reentrenar desde cero.
- Evaluación de robustez al agarre: usar los datos DART B (4-6 empujones con ruido) para medir la tasa de éxito del agarre cuando la pose inicial del objeto varía, comparando checkpoints cada 10 000 pasos.
- Benchmark de políticas visomotoras en MuJoCo: servir como línea base para políticas bimanuales en tareas de bandeja con dos objetos, con métrica `val_mse.json` sobre 8 episodios reservados.
- Simulación a realidad (sim-to-real) como punto de partida: el checkpoint puede fine-tunearse con datos reales de un robot bimanual de 57 articulaciones, ya que la interfaz de observación y acción está bien definida.
- Docencia y formación: ejemplo completo de entrenamiento ACT con tres cámaras, estado de 57 dimensiones y codificación de tarea por señal en el estado, útil para cursos de robótica de manipulación.
- Pruebas de integración en LeRobot: validar el flujo `make_act_policy` / `make_dp_policy` y la carga de `model.pt` con `stats`, `chunk`, `policy` y `tag_dim` en pipelines propios.
- Selección de checkpoint por coste computacional: comparar el rendimiento de `checkpoint-10000` frente a `checkpoint-80000` para decidir el punto de operación en despliegue con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que `val_mse.json` contiene el error de acción en unidades normalizadas sobre 4 episodios de saggar y 4 de cilindro reservados, pero no se incluyen los valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,6 GB, por lo que el `state_dict` de la política (ResNet-18 más transformer ACT) es manejable en GPUs de consumo, pero no se publica el número de parámetros.
- GPU recomendadas: entrenamiento documentado en 1 x NVIDIA B200; para inferencia se espera que quepa en RTX 3090, RTX 4090, A100 o H100, aunque no se confirma en la model card.
- GPU de consumo: probablemente compatible con RTX 3060 12 GB o superiores por el tamaño del checkpoint, sin datos oficiales de consumo de VRAM.
- Opciones de despliegue: carga mediante `posco_act_common.make_act_policy` / `make_dp_policy` sobre LeRobot 0.4.4; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo visomotor).
- Latencia y throughput: no disponibles; la frecuencia de control es de 10 Hz y el chunk de acción es de 30 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-tray-dart-dense-mujoco-v3-80k | no disponible | chunk 30 | `val_mse.json` sin valores publicados | no disponible | Hugging Face, 0 descargas |
| ACT original (Zhao et al., 2023) | no disponible en esta ficha | chunk configurable | no disponible | no disponible | paper y código públicos |
| Diffusion Policy (Chi et al., 2023) | no disponible en esta ficha | horizonte configurable | no disponible | no disponible | paper y código públicos |
| Otras políticas LeRobot `ACTPolicy` | no disponible | chunk configurable | no disponible | variable | Hugging Face Hub |

La comparación cuantitativa no es posible con la información disponible: no se publican parámetros, métricas ni licencia, y las alternativas citadas no se han evaluado en el mismo dataset ni con la misma métrica.

## Limitaciones y advertencias

- Modelo específico de tarea: solo ejecuta las dos tareas de bandeja del dataset POSCO; no generaliza a otros objetos, bandejas ni configuraciones.
- Sin entrada de lenguaje: la tarea se selecciona con un valor +1/-1 en la dimensión 55 del estado, lo que impide instrucciones en lenguaje natural o composición de tareas.
- Dependencia de la cámara y la calibración: cambios en la posición de `cam_head`, `cam_wrist_left` o `cam_wrist_right`, o en la resolución 192 x 336, pueden degradar el rendimiento.
- Dataset pequeño: 100 episodios a 10 fps limitan la diversidad de poses y condiciones; el riesgo de sobreajuste a la distribución de entrenamiento es alto.
- Riesgo de alucinación de acciones: como toda política de imitación, puede generar trayectorias plausibles pero incorrectas fuera de la distribución, sin mecanismo de verificación interno.
- Licencia no declarada: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue en producción.
- Sin métricas publicadas: no hay valores de `val_mse.json` en la información disponible, por lo que no se puede validar la calidad del checkpoint final frente a intermedios.
- Entrenado en simulación (MuJoCo): el salto a un robot real requiere fine-tuning y validación adicional.
- Sesgos conocidos: no documentados; al ser un modelo visomotor, podrían aparecer sesgos hacia las condiciones de iluminación y disposición de objetos del simulador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/act-posco-tray-dart-dense-mujoco-v3-80k
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_cylinder_tray_mp_dart_dense_mujoco
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Paper ACT (Action Chunking with Transformers): https://arxiv.org/abs/2304.13705
- Paper Diffusion Policy: https://arxiv.org/abs/2303.04137
