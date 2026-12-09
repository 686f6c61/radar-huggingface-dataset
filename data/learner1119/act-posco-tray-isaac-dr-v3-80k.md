# learner1119/act-posco-tray-isaac-dr-v3-80k

## Resumen

act-posco-tray-isaac-dr-v3-80k es un checkpoint de política robótica basado en ACT (Action Chunking with Transformers) entrenado con la implementación ACTPolicy de lerobot 0.4.4. Lo desarrolla el usuario learner1119 y resuelve una tarea de manipulación bimanual muy concreta: colocar un saggar cuadrado con la mano derecha en la bandeja derecha y un cilindro gris con la mano izquierda en la bandeja izquierda, dentro del conjunto de tareas POSCO tray (FFW SH5).

El modelo no es un LLM ni un modelo de lenguaje: es una política de imitación que mapea tres cámaras (cabeza y dos muñecas) más el estado articular a acciones articulares absolutas a 10 Hz. Se entrenó íntegramente en simulación, con las trayectorias ejecutadas bajo física PhysX en Isaac Sim y las imágenes renderizadas con domain randomization, sobre un dataset de 100 episodios a 10 fps.

Su relevancia es la de un artefacto de investigación reproducible: 80 000 pasos de entrenamiento en una NVIDIA B200, checkpoints cada 10 000 pasos y episodios de validación reservados. No hay pipeline declarado, ni licencia, ni idiomas, ni resultados de benchmarks publicados más allá del error de validación en unidades normalizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), ACTPolicy de lerobot 0.4.4, backbone ResNet-18, tamaños por defecto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; chunk de acción de 30 pasos |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica; el modelo no acepta lenguaje, la tarea se codifica como +1 o -1 en la dimensión 55 del estado normalizado |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (dict de `torch.save` con `model` state_dict, `stats`, `chunk`, `policy`, `tag_dim`); checkpoints `checkpoint-<step>/model.pt` cada 10 000 pasos |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder con backbone visual ResNet-18 que predice un chunk de 30 acciones futuras a partir de observaciones multimodales, en lugar de una única acción por paso. La entrada son tres cámaras (`cam_head`, `cam_wrist_left`, `cam_wrist_right`) redimensionadas a 192 x 336 píxeles más un vector de estado de 57 articulaciones; la salida son las 57 articulaciones como objetivos absolutos a 10 Hz. La tarea se inyecta como +1 (saggar cuadrado, mano derecha) o -1 (cilindro, mano izquierda) en la dimensión 55 del estado normalizado (head_joint2), una articulación que nunca se mueve en los datos: no hay condicionamiento por lenguaje.

El entrenamiento usó AdamW con learning rate 5e-5, batch 32, semilla 42 y 80 000 pasos en una NVIDIA B200, con la receta `posco_act_train.py`. El dataset es `learner1119/posco_square_cylinder_tray_mp_isaac_dr` (revisión v2.1 / main), con 100 episodios a 10 fps de movimientos MP ejecutados bajo física PhysX en Isaac Sim e imágenes renderizadas con domain randomization. Se reservan 4 episodios de saggar y 4 de cilindro para validación, y `val_mse.json` recoge el error de acción en unidades normalizadas.

## Capacidades

- Manipulación bimanual: colocar el saggar cuadrado con la mano derecha y el cilindro gris con la mano izquierda en sus bandejas respectivas.
- Predicción de chunks de 30 acciones articulares absolutas a 10 Hz, lo que reduce el error de compounding frente a políticas paso a paso.
- Percepción visual desde tres cámaras simultáneas (cabeza y ambas muñecas) a 192 x 336.
- Selección de tarea binaria mediante el signo inyectado en la dimensión 55 del estado; no admite instrucciones en lenguaje natural.
- Generalización limitada al dominio visual de entrenamiento (Isaac Sim con domain randomization); no se documenta transferencia a imágenes reales.
- Sin soporte de tool calling, agentes, razonamiento multi-paso simbólico, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de recetas ACT en simulación: el checkpoint sirve como referencia reproducible (semilla 42, 80 000 pasos, checkpoints cada 10 000) para comparar variantes de backbone, chunk o aumentación de datos.
- Estudio de domain randomization: al haberse renderizado con DR en Isaac Sim, permite medir la brecha sim-to-real de una política ACT antes de desplegarla en un robot físico.
- Benchmark interno de políticas bimanuales: la tarea POSCO tray (FFW SH5) con dos objetos y dos bandejas es un test controlado de coordinación entre manos.
- Análisis de condicionamiento de tarea sin lenguaje: el truco de codificar la tarea como ±1 en una articulación inmóvil es un caso de estudio sobre cómo inyectar intención en políticas que no aceptan texto.
- Base para fine-tuning en tareas de picking y placing con bandejas: el state_dict y las estadísticas de normalización permiten reiniciar el entrenamiento sobre un dataset propio con la misma convención de 57 articulaciones.
- Validación de pipelines de entrenamiento en hardware de gama alta: la receta está pensada para una B200, lo que facilita estimar coste y tiempo al escalar a otros conjuntos de tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de evaluación es `val_mse.json`, que contiene el error de acción en unidades normalizadas sobre 4 episodios de saggar y 4 de cilindro reservados; la model card no reproduce los valores numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 0,2 GB, lo que sugiere un modelo compacto (ResNet-18 más transformer de tamaños por defecto) que probablemente cabe en GPUs de consumo, aunque no se confirma.
- GPU de entrenamiento documentada: una NVIDIA B200 para 80 000 pasos con batch 32.
- GPU recomendadas para inferencia: no disponibles; por tamaño, una RTX 4090 o superior sería suficiente para ejecutar la política a 10 Hz, pero es una estimación, no un dato del autor.
- Despliegue: el autor indica construir la política con `posco_act_common.make_act_policy` / `make_dp_policy` y cargar `model.pt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput: no disponibles; la frecuencia de control objetivo es 10 Hz con chunks de 30 acciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-tray-isaac-dr-v3-80k | no disponible | chunk 30, 10 Hz | 3 cámaras 192x336 + 57 articulaciones | no disponible | Hugging Face (0 descargas) |
| ACT original (Zhao et al., 2023) | no disponible | chunk configurable | cámaras + estado | investigación | código público |
| Diffusion Policy (Chi et al., 2023) | no disponible | horizonte configurable | cámaras + estado | investigación | código público |
| Otras políticas ACT de lerobot | no disponible | chunk configurable | cámaras + estado | según repo | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo no acepta lenguaje: la tarea solo se selecciona mediante el signo en la dimensión 55 del estado, y esa articulación nunca se mueve en los datos, lo que puede producir comportamientos frágiles si el estado real difiere.
- Entrenado exclusivamente en simulación (Isaac Sim con domain randomization); no hay evidencia de transferencia a imágenes o dinámicas reales.
- Dataset pequeño: 100 episodios a 10 fps, con solo 4 episodios de validación por tarea, lo que limita la fiabilidad de las métricas.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Riesgo de sobreajuste a la apariencia renderizada y a la física PhysX; cambios de iluminación, texturas o fricción pueden degradar el rendimiento.
- Sin pipeline declarado ni idiomas, y con 0 descargas y 0 likes: no hay validación externa de la comunidad.
- La model card no publica los valores de `val_mse.json`, por lo que no es posible evaluar la calidad del checkpoint sin descargarlo y ejecutarlo.
- No se documentan sesgos sociales (no procesa texto ni datos humanos), pero sí sesgos de dominio: solo conoce los objetos y bandejas de la tarea POSCO tray.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-tray-isaac-dr-v3-80k
- Dataset: `learner1119/posco_square_cylinder_tray_mp_isaac_dr` (revisión v2.1 / main), referenciado en la model card
- Repositorio lerobot (ACTPolicy 0.4.4): no disponible en la información proporcionada
- Paper ACT (Action Chunking with Transformers): no disponible en la información proporcionada
- Isaac Sim / PhysX: no disponible en la información proporcionada
