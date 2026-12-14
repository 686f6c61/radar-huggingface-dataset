# learner1119/gr00t-n1.7-posco-r2s-v6-grp-last25-square-joint27-50k

## Resumen

`learner1119/gr00t-n1.7-posco-r2s-v6-grp-last25-square-joint27-50k` es un checkpoint de politica robotica de una sola tarea derivado de NVIDIA GR00T N1.7 (modelo base `nvidia/GR00T-N1.7-3B`), afinado por el usuario `learner1119` para una tarea concreta de manipulacion: depositar una bandeja cuadrada ("square saggar") con el brazo y la mano derechos sobre la bandeja derecha. El modelo sigue el paradigma de vision-lenguaje-accion (VLA), en el que un backbone VLM congelado se combina con un modulo de accion que produce comandos motores a partir de observaciones visuales y del estado articular.

El checkpoint se entrena sobre datos de MuJoCo (simulacion) con aumentos de banda gaussiana alrededor de la trayectoria planificada, y produce acciones en el espacio `joint27` (7 articulaciones del brazo de trabajo mas 20 articulaciones de la mano) con un horizonte de accion de 30 pasos. El repositorio pesa 12,6 GB y contiene pesos en formato safetensors. Su interes es acotado: es un artefacto experimental de investigacion con cero descargas y cero likes, sin model card completa ni licencia declarada, por lo que debe tratarse como material de referencia tecnica y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en GR00T N1.7 (backbone VLM congelado + modulo de accion), espacio de accion `joint27` |
| Parametros totales | No disponible (modelo base referenciado: 3B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Horizonte de accion | 30 pasos |
| Espacio de estado/accion | joint27: 7 articulaciones del brazo + 20 articulaciones de la mano, objetivos articulares absolutos |
| Camaras de entrada | Cabeza + muneca de trabajo (render MuJoCo) |
| Tamano del repositorio | 12,6 GB |
| Fecha de creacion | 2026-12-14 |
| Ultima actualizacion | 2026-12-14 |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T N1.7 (`nvidia/GR00T-N1.7-3B`), una arquitectura VLA que combina un modelo vision-lenguaje congelado como codificador de percepcion y un modulo de accion que genera trayectorias motoras. En este afinado el VLM permanece congelado y solo se entrena el modulo de accion, con horizonte de 30 pasos, tasa de aprendizaje 1e-4, batch de 32, semilla 42 y 50.000 pasos de entrenamiento con checkpoint cada 10.000 pasos, ejecutado sobre una unica NVIDIA B200.

Los datos de entrenamiento son episodios de simulacion MuJoCo de la tarea `posco_square_round_tray_mp_grp_last25_real2sim_mujoco_v6`, generados con un incremento de banda gaussiana alrededor de la trayectoria planificada del brazo (sigma 0,15 rad, escala de longitud 1 s) y una banda adicional de 0,5 s antes del cierre de la mano (escala de longitud 0,25 s, 2,5 cm). La etiqueta es el comando ejecutado. Se usan los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`), los episodios cuadrados de los layouts compartidos de entrenamiento y se reservan 10 layouts reales por tarea como conjunto de evaluacion. La configuracion empleada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con `modality.json` en `meta/` del dataset.

## Capacidades

- Generacion de acciones motoras en el espacio `joint27` (brazo de 7 articulaciones y mano de 20 articulaciones) como objetivos articulares absolutos.
- Politica de una sola tarea: recoger la bandeja cuadrada y colocarla en la bandeja derecha con el brazo y la mano derechos.
- Percepcion visual multimodala desde dos camaras (cabeza y muneca de trabajo), con render MuJoCo.
- Prediccion de trayectorias con horizonte de 30 pasos, lo que permite planificacion a corto plazo dentro del bucle de control.
- No se documentan capacidades de generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, agentes ni multilingueismo; el modelo es un artefacto de control motor, no un asistente conversacional.
- No se documentan modos especiales (thinking mode, vision general, audio) mas alla de la entrada visual propia de la arquitectura VLA.

## Casos de uso

- Recogida y colocacion de bandejas en simulacion MuJoCo: el modelo ejecuta la tarea `posco_square_round_tray_mp_grp_last25_real2sim_mujoco_v6` directamente sobre el entorno simulado, lo que permite validar la politica antes de transferirla a un brazo fisico.
- Generacion de datos de imitacion aumentados: al entrenarse con bandas gaussianas sobre la trayectoria planificada, el checkpoint puede usarse como referencia para estudiar la robustez de politicas de imitacion frente a perturbaciones de trayectoria.
- Evaluacion de tecnicas de sim-a-real: el sufijo `real2sim` y la reserva de 10 layouts reales por tarea permiten medir la brecha entre el dominio simulado y el real en tareas de manipulacion con mano multiarticulada.
- Investigacion en control de manos diestras: el espacio de 20 articulaciones en la mano lo hace util para estudiar politicas de agarre y cierre controlado, con la banda adicional de 0,5 s antes del cierre.
- Punto de partida para afinado de tareas relacionadas: al mantener el VLM congelado y entrenar solo el modulo de accion, sirve como receta reproducible (config, `modality.json`, hiperparametros y semilla documentados) para adaptar GR00T N1.7 a nuevas tareas de una sola pieza.
- Benchmark interno de configuraciones de entrenamiento: los checkpoints cada 10.000 pasos permiten comparar curvas de aprendizaje entre variantes del mismo pipeline (por ejemplo, distintas bandas o layouts).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El entrenamiento se realizo en una unica NVIDIA B200, con 50.000 pasos, batch 32 y VLM congelado.
- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,6 GB en safetensors, por lo que la huella en memoria sera del orden de esa cifra mas el estado de activaciones del modulo de accion; no se especifica cuantizacion ni precision de los pesos.
- GPU recomendadas: no disponible. Por el modelo base de 3B y el tamano del checkpoint, se espera que requiera GPU de datacenter (B200, H100, A100) para inferencia comoda, pero no hay datos publicados que lo confirmen.
- Compatibilidad con GPU de consumo: no disponible; no se documenta despliegue en RTX 4090 ni en tarjetas de menor VRAM.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama, TGI ni ningun runtime de inferencia; al ser una politica VLA, el despliegue habitual seria mediante el stack de GR00T en un bucle de control robotico.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-posco-r2s-v6-grp-last25-square-joint27-50k` | No disponible (base 3B) | No disponible | Politica VLA de una tarea (joint27, horizonte 30) | No disponible | Hugging Face, 0 descargas, 0 likes |
| `nvidia/GR00T-N1.7-3B` | 3B | No disponible | Modelo base VLA generalista | No disponible en la informacion proporcionada | Referenciado como base del afinado |
| Otros afinados de GR00T N1.7 | No disponible | No disponible | Politicas de tarea especifica | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la relacion base-derivado.

## Limitaciones y advertencias

- Modelo de una sola tarea: solo ejecuta la colocacion de la bandeja cuadrada en la bandeja derecha con el brazo y la mano derechos; no generaliza a otras tareas ni objetos.
- Entrenado principalmente en simulacion MuJoCo con aumentos de banda gaussiana; el rendimiento en hardware real no esta documentado y la transferencia sim-a-real es un riesgo abierto.
- Sin licencia declarada: no se puede asumir permiso de uso comercial ni redistribucion; hay que contactar con el autor o consultar la licencia del modelo base `nvidia/GR00T-N1.7-3B`.
- Sin model card completa, sin pipeline declarado y sin idiomas declarados; la informacion tecnica disponible es minima.
- Cero descargas y cero likes: no hay evidencia de uso en comunidad ni validacion independiente.
- El checkpoint depende de una configuracion concreta (`gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y `modality.json` en `meta/` del dataset); usarlo fuera de ese contexto requiere reconstruir el pipeline.
- Riesgo de sobreajuste a los layouts de entrenamiento: solo se reservan 10 layouts reales por tarea para evaluacion.
- No hay datos sobre sesgos, alucinacion en el sentido de texto, ni comportamiento fuera de distribucion; al ser un modelo de control, los fallos se manifiestan como trayectorias erroneas o agarres fallidos.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-last25-square-joint27-50k
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B
