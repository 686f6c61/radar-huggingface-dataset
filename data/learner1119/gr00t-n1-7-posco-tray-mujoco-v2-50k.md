# learner1119/gr00t-n1.7-posco-tray-mujoco-v2-50k

## Resumen

gr00t-n1.7-posco-tray-mujoco-v2-50k es un fine-tune del modelo fundacional de robotica GR00T N1.7 de NVIDIA (variante de 3B parametros, nvidia/GR00T-N1.7-3B), publicado por el usuario learner1119. El ajuste se ha realizado sobre tareas concretas de manipulacion bimanual en un entorno de simulacion MuJoCo: el brazo derecho coloca un saggar cuadrado en la bandeja derecha y el brazo izquierdo coloca un cilindro gris en la bandeja izquierda (tarea FFW SH5). El modelo parte de un backbone vision-language-action (VLA) y se especializa en la politica de control de dos brazos y dos manos con 54 articulaciones en espacio absoluto.

El interes de esta ficha es acotado: no se trata de un modelo de proposito general, sino de un checkpoint de investigacion para una tarea de pick-and-place bimanual en simulacion, entrenado con datos de planificacion de movimiento (MP) en MuJoCo a 10 fps durante 100 episodios. El entrenamiento se realizo con 50.000 pasos sobre una GPU NVIDIA B200, con el codificador visual y el VLM congelados, y se publican checkpoints cada 10.000 pasos.

La relevancia practica es la de un ejemplo reproducible de fine-tuning de un VLA sobre un embodiment nuevo (etiqueta NEW_EMBODIMENT), util para quien quiera replicar el pipeline de Isaac-GR00T sobre tareas propias de manipulacion bimanual. No hay datos de benchmarks, licencia ni idiomas declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en el backbone nvidia/GR00T-N1.7-3B (referencia a nvidia/Cosmos-Reason2-2B en config) |
| Parametros totales | aproximadamente 3B (heredados del backbone GR00T-N1.7-3B; no se detalla el recuento exacto del fine-tune) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoints model-only, sin estado del optimizador) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de GR00T N1.7, un modelo fundacional de robotica de tipo vision-language-action. La configuracion de modalidad (`gr00t_ffw_sh5_posco_h30_config.py`) define estado y accion para ambos brazos y ambas manos (54 articulaciones, valores absolutos) con un horizonte de accion de 30 pasos, y tres camaras de entrada: cam_head, cam_wrist_left y cam_wrist_right. El VLM y el codificador visual se mantienen congelados durante el entrenamiento; solo se ajustan las cabezas de accion, lo que reduce el coste computacional y preserva las capacidades del backbone.

El entrenamiento se realizo con semilla 42, 50.000 pasos, learning rate 1e-4, warmup 0.05, weight decay 1e-5 y batch global 32, guardando checkpoints cada 10.000 pasos. Los datos provienen del dataset `learner1119/posco_square_cylinder_tray_mp_mujoco` (imagenes MuJoCo, 100 episodios, 10 fps), con episodios que terminan tras el retroceso con la palma hacia arriba, sin retorno a la pose inicial (version v2.1 desde 2026-12-08). Se uso la etiqueta de embodiment NEW_EMBODIMENT y el codigo de la rama n1.7-doyoung-h100 de KimDoYoung1997/Isaac-GR00T. El entrenamiento se ejecuto en una unica NVIDIA B200 compartiendo GPU entre tres ejecuciones.

## Capacidades

- Control bimanual de manipulacion: genera acciones para ambos brazos y ambas manos (54 articulaciones) en espacio absoluto.
- Politica de pick-and-place especializada: colocar saggar cuadrado en bandeja derecha con la mano derecha y cilindro gris en bandeja izquierda con la mano izquierda.
- Percepcion visual multi-camara: consume imagenes de camara de cabeza y de ambas munecas.
- Planificacion de movimiento de horizonte corto: salida de acciones con horizonte de 30 pasos.
- Fine-tuning sobre embodiment nuevo: capacidad de adaptar un VLA a una morfologia concreta mediante la etiqueta NEW_EMBODIMENT.
- No se documentan capacidades de tool calling, agentes, multilingue, thinking mode, vision general, audio ni matematicas; el modelo esta orientado exclusivamente a control robotico.

## Casos de uso

- Replicacion de experimentos de VLA en simulacion: sirve como referencia para reproducir el pipeline de fine-tuning de Isaac-GR00T sobre un embodiment nuevo, comparando checkpoints cada 10.000 pasos.
- Investigacion en manipulacion bimanual: permite estudiar politicas de coordinacion entre dos brazos y dos manos en tareas de colocacion en bandejas, con estado y accion en espacio absoluto.
- Evaluacion de planificacion de movimiento en MuJoCo: el modelo esta entrenado sobre datos MP en MuJoCo a 10 fps, por lo que es adecuado para evaluar transferencia simulacion-simulacion y robustez ante variaciones de escena.
- Generacion de datos sinteticos de politica: puede usarse como profesor o politica de referencia para generar trayectorias adicionales en el entorno POSCO tray.
- Estudio de congelacion de backbone: al mantener VLM y codificador visual congelados, es un caso util para analizar cuanto rendimiento se obtiene solo ajustando cabezas de accion.
- Benchmark interno de infraestructura: entrenado en una B200 con tres ejecuciones compartiendo GPU, sirve como referencia de coste y throughput para fine-tunes de VLA de 3B.
- Base para transferencia a robot real: el checkpoint puede servir como inicializacion para un posterior ajuste con datos reales del mismo embodiment, aunque no se documenta dicha transferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del repo (12,6 GB en safetensors) y un backbone de aproximadamente 3B, se puede estimar un rango orientativo de 8-16 GB en funcion del tipo de precision y de si se cargan todos los checkpoints. Esta estimacion no procede de la model card.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA B200; para inferencia no se especifican modelos recomendados.
- Cabe en GPU consumer: no confirmado; por tamano del backbone (aproximadamente 3B) es plausible en GPUs con 16-24 GB, pero no hay validacion publicada.
- Opciones de despliegue: el modelo se integra con el codigo de Isaac-GR00T (rama n1.7-doyoung-h100 de KimDoYoung1997/Isaac-GR00T); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-tray-mujoco-v2-50k | aproximadamente 3B (backbone) | no disponible | Manipulacion bimanual POSCO tray (MuJoCo) | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | aproximadamente 3B | no disponible | VLA fundacional generalista | no disponible en la informacion | Hugging Face (backbone base) |
| nvidia/Cosmos-Reason2-2B | aproximadamente 2B | no disponible | Razonamiento vision-language (referenciado en config) | no disponible en la informacion | Hugging Face (referencia de config) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo cubre la tarea POSCO tray (saggar cuadrado y cilindro gris en bandejas) en simulacion MuJoCo; no es un modelo de proposito general.
- Entrenado exclusivamente en simulacion: no hay evidencia de transferencia a robot real ni de robustez ante condiciones fisicas no simuladas.
- Dataset muy reducido: 100 episodios a 10 fps, lo que limita la diversidad y puede provocar sobreajuste a la escena y a las posiciones de los objetos.
- Dependencia de configuracion externa: `config.json` y `processor_config.json` referencian el backbone por una ruta de servidor; es necesario cambiarla a `nvidia/Cosmos-Reason2-2B` o a una copia local para cargar el modelo.
- Requiere el codigo de Isaac-GR00T y la configuracion de modalidad especifica (`gr00t_ffw_sh5_posco_h30_config.py` y `modality.json` en `meta/` del dataset); no es un modelo autonomo.
- Licencia no declarada: no se puede confirmar el uso comercial del checkpoint ni del backbone subyacente.
- Riesgo de alucinacion y sesgos: no evaluado; al ser un modelo de accion, el riesgo se traduce en acciones fisicamente invalidas o inseguras, no en texto.
- Sin benchmarks publicados ni descargas: no hay validacion externa de calidad.
- Checkpoints model-only: no incluyen estado del optimizador, lo que limita reanudar el entrenamiento exactamente desde el punto guardado.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-tray-mujoco-v2-50k
- Backbone: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone referenciado en config: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Dataset: https://huggingface.co/datasets/learner1119/posco_square_cylinder_tray_mp_mujoco
- Codigo: https://github.com/KimDoYoung1997/Isaac-GR00T (rama n1.7-doyoung-h100)
