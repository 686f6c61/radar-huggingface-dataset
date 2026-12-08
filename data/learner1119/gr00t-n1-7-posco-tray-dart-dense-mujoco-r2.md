# learner1119/gr00t-n1.7-posco-tray-dart-dense-mujoco-r2

## Resumen

gr00t-n1.7-posco-tray-dart-dense-mujoco-r2 es un fine-tuning del modelo fundacional de robótica GR00T N1.7-3B de NVIDIA, publicado por el usuario learner1119 en Hugging Face. El modelo está especializado en una tarea industrial concreta del entorno POSCO: la manipulación bimanual de una bandeja, donde la mano derecha coloca un saggar cuadrado en la bandeja derecha y la mano izquierda coloca un cilindro gris en la bandeja izquierda (tarea denominada FFW SH5). Se trata, por tanto, de un modelo de política visuomotora para control robótico, no de un modelo de lenguaje de propósito general.

El entrenamiento se realizó sobre el dataset `learner1119/posco_square_cylinder_tray_mp_dart_dense_mujoco`, compuesto por 100 episodios de imágenes MuJoCo a 10 fps, con datos DART B que incluyen entre 4 y 6 empujones más ruido pequeño antes del agarre. El modelo parte del backbone VLM Cosmos-Reason2-2B y emplea tres cámaras (cam_head, cam_wrist_left, cam_wrist_right) para producir acciones absolutas de 54 articulaciones (ambos brazos y ambas manos) con un horizonte de acción de 30 pasos.

Es relevante como ejemplo de adaptación de un modelo fundacional de robótica a una tarea de manipulación bimanual específica mediante fine-tuning supervisado con el código de Isaac-GR00T, y muestra el flujo típico de especialización de GR00T N1.7 para entornos de simulación MuJoCo antes de un posible despliegue en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de robótica GR00T N1.7 (backbone VLM Cosmos-Reason2-2B + cabezal de acciones) |
| Parametros totales | 3B (según el modelo base nvidia/GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 12.6 GB |
| Acciones | 54 articulaciones (ambos brazos y manos), absolutas |
| Horizonte de accion | 30 pasos |
| Camaras de entrada | cam_head, cam_wrist_left, cam_wrist_right |
| Epocas / pasos | 20.000 pasos, checkpoint cada 5.000 |
| Batch global | 32 |
| Learning rate | 1e-4, warmup 0.05, weight decay 1e-5 |

## Arquitectura y entrenamiento

El modelo se construye sobre GR00T N1.7-3B de NVIDIA, un modelo fundacional de robótica que combina un backbone de visión-lenguaje (Cosmos-Reason2-2B) con un cabezal de generación de acciones. En este fine-tuning se congelan el VLM y el codificador de visión, de modo que solo se adapta la parte de la política de acciones a la tarea POSCO. La configuración de modalidad se define en `gr00t_ffw_sh5_posco_h30_config.py` y el `modality.json` se coloca en `meta/` del dataset.

El entrenamiento se realizó durante 20.000 pasos con batch global 32, learning rate 1e-4, warmup 0.05 y weight decay 1e-5, sobre una única GPU NVIDIA B200 (tres ejecuciones compartieron la GPU), usando el código de la rama `n1.7-doyoung-h100` del repositorio KimDoYoung1997/Isaac-GR00T con los mismos ajustes que ejecuciones previas en H100. La etiqueta de embodiment es NEW_EMBODIMENT y los checkpoints son solo del modelo (sin estado del optimizador). Los datos de entrenamiento son 100 episodios de imágenes MuJoCo a 10 fps con datos DART B (4-6 empujones más ruido pequeño antes del agarre).

## Capacidades

- Control robótico bimanual: genera acciones absolutas para 54 articulaciones (ambos brazos y ambas manos) a partir de tres vistas de cámara.
- Manipulación de objetos específicos: colocación de un saggar cuadrado (mano derecha, bandeja derecha) y de un cilindro gris (mano izquierda, bandeja izquierda).
- Percepción multimodal: procesa imágenes de cámara de cabeza y de ambas muñecas (cam_head, cam_wrist_left, cam_wrist_right).
- Planificación de horizonte corto: produce secuencias de acción de 30 pasos.
- Robustez ante variaciones: entrenado con datos DART B que incluyen empujones y ruido antes del agarre, lo que aporta cierta tolerancia a perturbaciones.
- No se documentan capacidades de tool calling, agentes, multilingüismo ni modo thinking en la información disponible.

## Casos de uso

- Automatización de línea de montaje en simulación: el modelo se usa para controlar un robot bimanual en MuJoCo que debe colocar piezas en bandejas, permitiendo validar la política antes de transferirla a hardware.
- Evaluación de políticas de manipulación bimanual: sirve como referencia para comparar estrategias de agarre y colocación con dos brazos coordinados en tareas de pick-and-place.
- Generación de datos sintéticos de demostración: la política entrenada puede ejecutar la tarea de forma autónoma para generar trayectorias adicionales que alimenten posteriores entrenamientos.
- Investigación en fine-tuning de modelos fundacionales de robótica: ejemplo reproducible de adaptación de GR00T N1.7 con backbone congelado a una tarea concreta.
- Pruebas de robustez ante perturbaciones: los datos DART B con empujones permiten estudiar la recuperación del modelo ante desviaciones del objeto antes del agarre.
- Prototipado de tareas POSCO en entorno simulado: validación de la secuencia FFW SH5 (saggar cuadrado y cilindro gris) antes de su traslado a una celda real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 3B parámetros y el repo pesa 12,6 GB en safetensors, por lo que se requiere al menos una GPU con memoria suficiente para cargar los pesos completos (orientativamente 12-16 GB en fp16, estimación no confirmada por el autor).
- GPU recomendadas: el autor entrenó en una NVIDIA B200; las ejecuciones previas se hicieron en H100. Para inferencia se puede usar cualquier GPU con memoria suficiente para el backbone de 3B.
- Cabe en GPU de consumo: probable en GPUs con 16 GB o más (por ejemplo RTX 4090) si se carga en fp16, aunque no está confirmado por el autor.
- Opciones de despliegue: el código de Isaac-GR00T (rama n1.7-doyoung-h100 de KimDoYoung1997/Isaac-GR00T); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponible.
- Nota de configuración: `config.json` y `processor_config.json` referencian el backbone mediante una ruta de servidor; es necesario cambiarla a `nvidia/Cosmos-Reason2-2B` o a una copia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-tray-dart-dense-mujoco-r2 | 3B (base) | no disponible | Manipulación bimanual POSCO (FFW SH5) | no disponible | Hugging Face (learner1119) |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | Modelo fundacional de robótica general | no disponible en la información | Hugging Face (NVIDIA) |
| Cosmos-Reason2-2B | 2B | no disponible | Backbone VLM de razonamiento visual | no disponible en la información | Hugging Face (NVIDIA) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado únicamente para la tarea FFW SH5 de POSCO; no es un modelo de propósito general y no se espera que funcione en otras tareas sin reentrenamiento.
- Entrenado en simulación: los datos provienen de MuJoCo, por lo que puede existir una brecha de sim-to-real no evaluada.
- Dataset pequeño: solo 100 episodios a 10 fps, lo que limita la diversidad y puede provocar sobreajuste a las condiciones de la simulación.
- Dependencia de configuración: requiere el archivo de modalidad y el `modality.json` en el dataset, además de corregir la ruta del backbone en `config.json` y `processor_config.json`.
- Licencia no especificada: no se indica la licencia del modelo ni del modelo base, por lo que el uso comercial no está claramente autorizado.
- Sin benchmarks publicados: no hay métricas de éxito de la tarea ni comparaciones con alternativas.
- Riesgo de alucinación de acciones: como política generativa, puede producir secuencias de acción inválidas ante entradas fuera de distribución.
- No se documentan sesgos, idiomas ni limitaciones de contexto en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-tray-dart-dense-mujoco-r2
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone VLM: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_cylinder_tray_mp_dart_dense_mujoco
- Repositorio de código: https://github.com/KimDoYoung1997/Isaac-GR00T (rama n1.7-doyoung-h100)
- Repositorio oficial Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
