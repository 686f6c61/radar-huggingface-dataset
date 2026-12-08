# learner1119/gr00t-n1.7-posco-tray-mujoco-20k-r2

## Resumen
El modelo `learner1119/gr00t-n1.7-posco-tray-mujoco-20k-r2` es un ajuste fino (fine-tune) del modelo fundacional de robotica GR00T N1.7 de NVIDIA, concretamente de la variante `nvidia/GR00T-N1.7-3B`. Lo desarrolla el usuario `learner1119` y esta orientado a una tarea de manipulacion bimanual muy concreta: el montaje de bandejas POSCO (tarea FFW SH5), en la que la mano derecha coloca un saggar cuadrado en la bandeja derecha y la mano izquierda coloca un cilindro gris en la bandeja izquierda.

El modelo se entrena sobre datos de planificacion de movimiento (MP) generados en simulacion con MuJoCo, a partir del dataset `learner1119/posco_square_cylinder_tray_mp_mujoco` (100 episodios, 10 fps). El entrenamiento se realizo durante 20.000 pasos con seed 43, partiendo del backbone VLM congelado y una etiqueta de embodiment `NEW_EMBODIMENT`.

Su relevancia es acotada: no es un modelo de proposito general, sino un checkpoint de investigacion para evaluar la transferencia de GR00T N1.7 a una tarea industrial simulada con dos brazos y dos manos (54 articulaciones). El repositorio ocupa 12,6 GB y contiene unicamente pesos en formato safetensors; no se publican resultados de benchmarks ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional vision-language-action (VLA) GR00T N1.7, fine-tune del backbone de 3B |
| Parametros totales | 3B (heredado de `nvidia/GR00T-N1.7-3B`; no se detalla el recuento exacto del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors) |
| Idiomas soportados | no disponible (modelo de robotica; no orientado a texto multilingue) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoints `checkpoint-<step>/` cada 5.000 pasos) |

## Arquitectura y entrenamiento
El modelo parte de GR00T N1.7, un VLA de NVIDIA que combina un backbone vision-language (en este caso referenciado como `nvidia/Cosmos-Reason2-2B` en `config.json` y `processor_config.json`) con un modulo de accion para control robotico. En este fine-tune se congelan el VLM y el codificador de vision, y solo se entrenan las cabezas de accion, con learning rate 1e-4, warmup 0.05, weight decay 1e-5 y batch global de 32.

Los datos de entrenamiento son planificacion de movimiento pura en MuJoCo (100 episodios a 10 fps) con tres camaras (`cam_head`, `cam_wrist_left`, `cam_wrist_right`). El estado y la accion cubren ambos brazos y ambas manos (54 articulaciones, valores absolutos), con horizonte de accion de 30 pasos. El embodiment se etiqueta como `NEW_EMBODIMENT`. El entrenamiento se ejecuto en una NVIDIA B200 (tres ejecuciones compartiendo GPU) usando el codigo de la rama `n1.7-doyoung-h100` de `KimDoYoung1997/Isaac-GR00T`, con los mismos ajustes que ejecuciones previas en H100. Se generan checkpoints cada 5.000 pasos (hasta 20.000) sin estado del optimizador.

## Capacidades
- Control bimanual de robot: genera acciones para dos brazos y dos manos (54 articulaciones) a partir de observaciones visuales y de estado.
- Manipulacion de objetos especifica de la tarea: colocar un saggar cuadrado en la bandeja derecha y un cilindro gris en la bandeja izquierda (tarea POSCO FFW SH5).
- Percepcion multi-camara: utiliza tres vistas (`cam_head`, `cam_wrist_left`, `cam_wrist_right`).
- Planificacion de movimiento a horizonte corto: horizonte de accion de 30 pasos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni generacion de texto general; el modelo esta especializado en control motor.

## Casos de uso
- Investigacion en VLA: evaluar como GR00T N1.7 se adapta a una tarea industrial simulada con un dataset pequeno (100 episodios), sirviendo de referencia para estudiar la transferencia desde el modelo base.
- Simulacion de ensamblaje industrial: reproducir la tarea de colocacion de piezas en bandejas en MuJoCo para validar politicas antes de trasladarlas a un robot real.
- Benchmarking de fine-tuning: comparar el efecto de distintos hiperparametros (learning rate, pasos, congelacion de modulos) sobre el mismo backbone, dado que se publican checkpoints intermedios cada 5.000 pasos.
- Manipulacion bimanual: probar estrategias de coordinacion entre dos brazos y dos manos en tareas de pick-and-place.
- Generacion de datos sinteticos: usar el modelo como politica de referencia para generar trayectorias adicionales en simulacion.
- Docencia y prototipado: disponer de un checkpoint ligero (3B) para experimentar con pipelines de robotica sin necesidad de entrenar desde cero.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con un backbone de 3B en safetensors (sin cuantizar) se requiere del orden de 6-8 GB solo para pesos, mas memoria para activaciones y vision, por lo que se recomienda al menos 16-24 GB.
- GPU recomendadas: el autor entreno en una NVIDIA B200 (y previamente en H100); para inferencia se puede usar una GPU de datacenter (A100, H100, B200) o una consumer de gama alta.
- Cabe en consumer GPU: probablemente en RTX 4090 (24 GB) o superiores, aunque no se confirma en la informacion.
- Opciones de despliegue: el codigo de referencia es `KimDoYoung1997/Isaac-GR00T` (rama `n1.7-doyoung-h100`); no se documentan vLLM, llama.cpp ni Ollama, que no son adecuados para un VLA de accion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-tray-mujoco-20k-r2 | 3B (base) | no disponible | Manipulacion bimanual POSCO | no disponible | Hugging Face |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | VLA general | no disponible | Hugging Face (NVIDIA) |
| Otros fine-tunes de GR00T N1.7 | 3B | no disponible | Tareas especificas | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- Especializacion extrema: el modelo solo se ha entrenado para la tarea POSCO FFW SH5 en simulacion; no generaliza a otras tareas sin reentrenamiento.
- Datos limitados: 100 episodios a 10 fps es un dataset muy pequeno, lo que aumenta el riesgo de sobreajuste y de baja robustez ante variaciones de iluminacion, posicion u objetos.
- Dependencia de configuracion: `config.json` y `processor_config.json` referencian el backbone mediante una ruta de servidor; es necesario cambiarla a `nvidia/Cosmos-Reason2-2B` o a una copia local para poder cargar el modelo.
- Licencia no especificada: no se indica licencia, por lo que el uso comercial es incierto y requiere consulta al autor.
- Sin benchmarks: no hay metricas publicadas de exito en tarea, lo que impide evaluar su calidad de forma objetiva.
- Solo simulacion: no se documenta validacion en robot real (sim-to-real), por lo que su transferencia fisica es desconocida.
- Riesgo de alucinacion en acciones: como todo VLA, puede generar trayectorias no validas fuera de la distribucion de entrenamiento.
- Idiomas y texto: al ser un modelo de robotica, no esta pensado para generacion de texto ni soporte multilingue.

## Enlaces
- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-tray-mujoco-20k-r2
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset: https://huggingface.co/datasets/learner1119/posco_square_cylinder_tray_mp_mujoco
- Codigo de entrenamiento: https://github.com/KimDoYoung1997/Isaac-GR00T (rama `n1.7-doyoung-h100`)
- Backbone VLM: https://huggingface.co/nvidia/Cosmos-Reason2-2B
