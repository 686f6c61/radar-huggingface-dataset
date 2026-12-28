# muacha/pi05_real-twin_side_core14_t14_ep657-2628_poltok-v1

## Resumen

`pi05_real-twin_side_core14_t14_ep657-2628_poltok-v1` es una política robótica VLA (vision-language-action) derivada de `pi05_base` que incorpora una rama de polarización para ejecutar 14 tareas de manipulación en mesa con un brazo Franka FR3. La desarrolla el usuario `muacha` y se publica bajo el paraguas de la librería `openpi` (JAX / Orbax). La observación es una sola cámara RGB lateral más una imagen de polarización de una cámara LUCID deformada a la vista lateral, sin cámara de muñeca; la salida son 10 objetivos absolutos de efector final con pinza a 10 Hz.

El modelo se ha entrenado con 3.285 episodios a 10 Hz: los 657 episodios reales teleoperados de los 14 conjuntos de tareas y 2.628 episodios sintéticos generados con un gemelo digital de la celda robótica (cuatro sintéticos por cada real, 80 % sintético / 20 % real). Con una ventana de 14.0 GB de pesos, es relevante como punto de referencia para evaluar si la polarización aporta ventaja frente a RGB puro o si el dato sintético del gemelo digital basta para política de manipulación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) derivada de pi0.5 con rama de polarización; codificador SigLIP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana temporal de acción de 1 s, 10 pasos a 10 Hz) |
| Tipos de cuantizacion | no disponible (pesos JAX / Orbax en punto flotante) |
| Idiomas soportados | no disponible (las instrucciones de tarea son las 14 del conjunto core14) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | JAX / Orbax (`params/`), EMA 0.999 tras la actualización 30.000, sin estado de optimizador |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` y transfiere el codificador de polarización como una copia exacta del codificador RGB SigLIP, al que se le añade un LoRA de rango 64. Los datos de entrenamiento son 3.285 episodios a 10 Hz (657 reales más 2.628 sintéticos del gemelo digital `stc_franka_twin_synth_core14`, cuatro por episodio real de cada tarea). En los episodios reales la polarización procede de la cámara LUCID deformada a la vista lateral; en los sintéticos se renderiza la polarización en el gemelo digital. Se reservan 20 episodios reales como conjunto de validación.

La receta `poltok-v1` consta de 30.000 actualizaciones, batch 128, 1.000 actualizaciones de calentamiento y una tasa de aprendizaje constante de 5e-5 (2e-5 para la entrada de polarización y su LoRA), con AdamW, recorte de gradiente a 1.0 y semilla 42. Durante el entrenamiento se aplica *modality dropout* con un 25 % solo RGB, un 25 % solo polarización y un 50 % con ambas; en inferencia se entregan las dos. La entrada son imágenes de 224×224 (lateral y polarización) y el estado de 7 dimensiones (posición, vector de rotación y pinza) escrita en el prompt.

## Capacidades

- Generación de acciones de manipulación: 10 objetivos absolutos de efector final con pinza a 10 Hz (chunk de 1 s).
- Fusión multimodal RGB más polarización con *modality dropout* durante el entrenamiento.
- Condicionamiento por instrucción en lenguaje natural: una de las 14 instrucciones del conjunto core14.
- Entrada de estado propioceptivo de 7 dimensiones en el prompt.
- Política entrenada con datos reales y sintéticos de gemelo digital (80 % sintético).
- No soporta tool calling, agentes, visión abierta ni audio según la información disponible.

## Casos de uso

- Investigación en políticas VLA con polarización: evaluar el efecto de añadir una rama de polarización frente a RGB puro en la misma tarea y mismo dataset; el modelo se compara en la tesis PolarBench con `pi05_real-twin_side_core14_t14_ep657-2628_rgb-v3`.
- Benchmark de manipulación en mesa con Franka FR3: ejecutar las 14 tareas core14 desde una vista lateral única y medir tasa de éxito real.
- Estudio de transferencia sim-a-real: el modelo se ha entrenado con un 80 % de datos del gemelo digital, por lo que sirve para medir cuánta realidad mínima (20 %) hace falta para cerrar la brecha.
- Ablación de sensores: comparar RGB más polarización frente a RGB solo y frente al modelo entrenado únicamente con datos reales (`muacha/pi05_real_side_core14_t14_ep657_poltok-v1`).
- Teleoperación asistida en laboratorio: generar trayectorias de efector final a 10 Hz para las 14 tareas con una sola cámara lateral, reduciendo el hardware de percepción.
- Línea base para políticas de manipulación en investigación académica: dado el tamaño del repo (14 GB) y la licencia Gemma, es utilizable como referencia offline con métricas conocidas (error de posición de 3,2 cm medio).

## Benchmarks y rendimiento

Evaluación offline sobre 450 fotogramas de los 20 episodios reales retenidos (una muestra por fotograma):

| Métrica | Este modelo | Mismo dato, solo RGB | Quieto |
|---|---|---|---|
| Error de posición, media del chunk de 1 s | 3,2 cm | 3,2 cm | 5,6 cm |
| Error de posición tras 1 s | 4,3 cm | 4,2 cm | 7,8 cm |
| Comando de pinza correcto | 94,6 % | 94,5 % | no aplica |

El modelo todo-real RGB+Pol obtiene 3,3 cm, 4,3 cm y 94,9 % en los mismos fotogramas. No se han publicado métricas de tasa de éxito en robot ni resultados de benchmarks estándar tipo MMLU o HumanEval.

## Requisitos de hardware

- Tamaño del repo: 14,0 GB en pesos JAX / Orbax; la VRAM de inferencia no está indicada, pero la carga requiere el código del modelo `polar-pi05` (no público).
- GPU recomendadas: no disponible; por el tamaño de pesos (14 GB) se espera al menos una GPU con 24 GB en punto flotante, dato no confirmado.
- Cabe en GPU consumer: el tamaño de pesos permite inferencia en tarjetas de 24 GB o superiores según el dato del repo, no confirmado por el autor.
- Opciones de despliegue: `openpi` con JAX / Orbax; el paquete de inferencia `muacha/pi05_core14_poltok-v1_inference` es privado y se solicita acceso; no se ha probado con este modelo.
- Latencia y throughput: salida a 10 Hz (10 objetivos por chunk de 1 s); no se publican tiempos de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Datos | Modalidad | Error pos. medio | Error pos. 1 s | Pinza | Licencia |
|---|---|---|---|---|---|---|
| Este modelo | 657 reales + 2.628 sintéticos | RGB + polarización | 3,2 cm | 4,3 cm | 94,6 % | Gemma |
| `muacha/pi05_real-twin_side_core14_t14_ep657-2628_rgb-v3` | Mismos episodios | RGB solo | 3,2 cm | 4,2 cm | 94,5 % | Gemma |
| `muacha/pi05_real_side_core14_t14_ep657_poltok-v1` | Solo 657 reales | RGB + polarización | 3,3 cm | 4,3 cm | 94,9 % | Gemma |

Los tres comparten base `pi05_base`, tarea core14, cámara lateral única y salida a 10 Hz. No se dispone de comparación con otras familias VLA (OpenVLA, π0, GR00T) en la información proporcionada.

## Limitaciones y advertencias

- No probado en un robot real; el autor recomienda rollouts iniciales lentos con límites de fuerza activados y un botón de parada a mano.
- Los números reportados son offline y no miden tasa de éxito de tarea.
- El código del modelo `polar-pi05` no es público; el paquete de inferencia asociado es privado y no se ha ejecutado con este modelo.
- El autotest del paquete de inferencia compara contra acciones de referencia del modelo todo-real, por lo que no es válido para este modelo.
- Los datos reales `yuan1119/*` requieren acceso por parte de su propietario.
- Licencia Gemma Terms of Use, con restricciones de uso comercial derivadas de Google.
- El entrenamiento es 80 % sintético; el rendimiento en el mundo real depende de la fidelidad del gemelo digital, no cuantificada aquí.
- Ventana temporal de acción fija de 1 s a 10 Hz, limitada al conjunto core14 de instrucciones.
- Sesgos y alucinaciones no evaluados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/muacha/pi05_real-twin_side_core14_t14_ep657-2628_poltok-v1
- Modelo comparativo RGB solo: https://huggingface.co/muacha/pi05_real-twin_side_core14_t14_ep657-2628_rgb-v3
- Modelo comparativo todo-real: https://huggingface.co/muacha/pi05_real_side_core14_t14_ep657_poltok-v1
- Dataset sintético: https://huggingface.co/datasets/muacha/stc_franka_twin_synth_core14
- Dataset real 1 (acceso bajo petición): https://huggingface.co/datasets/yuan1119/many_tasks_rgbdp_10fps_d435if_mu_comp
- Dataset real 2 (acceso bajo petición): https://huggingface.co/datasets/yuan1119/many_tasks_rgbdp_10fps_d455old_mu_comp
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
