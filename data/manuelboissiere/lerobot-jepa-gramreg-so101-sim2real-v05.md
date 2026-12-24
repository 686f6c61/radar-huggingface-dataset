# ManuelBoissiere/lerobot-jepa-gramreg-so101-sim2real-v05

## Resumen

`lerobot-jepa-gramreg-so101-sim2real-v05` es un checkpoint de política robótica multi-tarea desarrollado por ManuelBoissiere para brazos manipuladores 6-DoF SO-101 (`so100_follower`) equipados con dos cámaras web. Implementa el algoritmo `JEPAGramRegPolicy` (paquetes `lerobot_policy_jepa_gramreg v0.5.0` y `jepa-gramreg v1.5.0`, semilla 11), que combina un modelo del mundo basado en predicción latente tipo JEPA con regularización mediante el gramiano de controlabilidad y filtrado de creencias Kalman.

Su rasgo diferencial es que se entrenó íntegramente en simulación: 140 episodios generados en un gemelo digital MuJoCo 4.2.0 del SO-101, sin una sola muestra procedente de hardware real (0 fotogramas reales, 0 estadísticas de normalización de acciones reales). A pesar de ello, se evalúa de forma zero-shot sobre el conjunto físico `lerobot/svla_so101_pickplace` (50 episodios, 11.939 fotogramas), lo que lo convierte en un caso de estudio de transferencia sim-to-real sin ajuste posterior.

El modelo resuelve tres tareas compartiendo actuadores —pick-and-place, elevación en Z y alineación por empuje lateral— seleccionables en tiempo de ejecución mediante índice de tarea. Es relevante porque demuestra que la invarianza de espacio nulo y el filtrado de observabilidad por tarea pueden mitigar el coste de transferencia al mundo real en robótica de bajo coste. La ficha se basa únicamente en los metadatos y la model card disponibles; el autor ha publicado pocos detalles adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de mundo latente JEPA con regularización por gramiano de controlabilidad y filtro de creencias Kalman direccional (paquete `lerobot_policy_jepa_gramreg v0.5.0` + `jepa-gramreg v1.5.0`) |
| Parametros totales | 406.151 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control por paso, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión estándar; el autor menciona recarga exacta `0.00e+00` en safetensors) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Entradas | `observation.images.up` (3x64x64), `observation.images.side` (3x64x64), `observation.state` |
| Tareas | 3 (`0`: Pick-and-Place, `1`: High-Z Elevation, `2`: Lateral Push-Align) |
| Semilla de entrenamiento | 11 |

## Arquitectura y entrenamiento

La arquitectura combina tres componentes. Primero, un modelo del mundo tipo JEPA que aprende representaciones latentes a partir de las dos cámaras estéreo (superior y lateral), con normalización de contraste local (`LocalRetinaContrastNorm` 7x7) para resistir cambios de iluminación. Segundo, un mecanismo de pooling del gramiano de controlabilidad compartido entre tareas (`MultiTaskSharedActuatorGramReg`, Teorema 17.1), que sustrae los desplazamientos estáticos de cada tarea y estima un gramiano SNR compartido 6-DoF estable al descubrir objetos pasivos. Tercero, un filtro de creencias Kalman direccional `[C, D]` que amortigua en el espacio nulo las perturbaciones visuales simuladas (colores de mesa, carteles móviles, brillos especulares).

El entrenamiento se realizó exclusivamente en un gemelo digital MuJoCo 4.2.0: 10 episodios few-shot de la tarea 0, 65 de la tarea 1 y 65 de la tarea 2 (140 episodios simulados). El autor respalda el diseño con una prueba mecanizada en Lean 4.36.0 (Teorema 17, 79 jobs de Lake, 0 `sorry`, 0 axiomas personalizados) sobre la invarianza de espacio nulo `Sim-to-Wild`. No se documenta el número total de tokens (no aplica) ni si hubo RLHF o DPO (no aplica a este tipo de política).

## Capacidades

- Generación de acciones de control 6-DoF para brazos SO-101 a partir de observaciones visuales estéreo y estado propioceptivo.
- Control multi-tarea con enrutamiento de intención en tiempo de ejecución mediante `policy.set_task_index(m)`.
- Invariación de espacio nulo frente a cambios de color, iluminación, carteles y brillos (zero-shot `Sim-to-Wild`).
- Tolerancia a fallos de cámara: entradas negras, desconectadas o `NaN` se neutralizan con precisión `0.00` (auto-test determinista de blackout/NaN incluido).
- Autodescubrimiento de objetos pasivos y preservación de observabilidad estéreo por tarea (`infer_multitask_world_subspace`).
- Sin soporte de tool calling, agentes, razonamiento simbólico, generación de texto ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Manipulación de laboratorio con brazos SO-101 de bajo coste: el checkpoint se carga directamente en LeRobot y ejecuta las tres tareas sin reentrenamiento real, útil cuando no hay acceso a hardware durante el desarrollo.
- Evaluación de pipelines sim-to-real: sirve como referencia cuantitativa (resultados por porcentaje de éxito `<18deg` y MAE en grados) para medir cuánto degrada el dominio real un entrenamiento 100% simulado.
- Sistemas con cámaras USB de baja fiabilidad: el auto-test de blackout/NaN y el filtro de espacio nulo permiten desplegar en bancos de trabajo donde una webcam puede fallar sin detener el brazo.
- Prototipado de tareas nuevas de manipulación: el mecanismo de pooling del gramiano compartido está pensado para añadir tareas sin diluir la obsevabilidad de las existentes.
- Investigación en modelos del mundo latente: el uso de JEPA con regularización de controlabilidad sirve como banco de pruebas para contrastar alternativas como ACT o Diffusion Policy.
- Reproducibilidad mecanizada: el respaldo en Lean 4 y la semilla definida (11) permiten validar las garantías teóricas de invarianza frente a perturbaciones visuales.

## Benchmarks y rendimiento

El autor publica una comparativa de 5 semillas (11, 23, 37, 53, 71; ddof=0; 16 episodios reales estratificados por semilla, 80 rollouts totales) en el conjunto real `lerobot/svla_so101_pickplace`. La model card en la información disponible queda truncada a mitad de la tabla, por lo que solo son legibles de forma íntegra la fila de `ACTPolicy` y la cabecera:

| Política (n=5 semillas, 0 fotogramas reales) | Rango descubierto | Real limpio (`<18d` / MAE) | Real luz+brillo | Real blackout superior | Real blackout lateral | Real doble blackout |
|---|---|---|---|---|---|---|
| `ACTPolicy` oficial 3-Task Sim | N/A | 28.47% +/- 7.99% (24.25d) | 21.09% +/- 6.98% (28.05d) | 22.35% +/- 6.07% (27.89d) | 16.97% +/- 5.47% (28.55d) | 19.01 (truncado) |
| `v0.5.0` (este checkpoint) | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

No se han publicado en el extracto disponible los resultados completos de `DiffusionPolicy`, `SADL-JEPA` ni `v0.4.0`, ni la fila del propio `v0.5.0`. No se inventan cifras adicionales.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la documentación. Con 406.151 parámetros totales, el modelo cabe holgadamente en cualquier GPU con unos pocoscientos de MB, incluso en CPU.
- GPU recomendadas: no disponibles; por tamaño, apto para RTX 3060/4060, RTX 4090, A100 o H100, aunque no se documenta entrenamiento ni despliegue en servidor.
- Compatibilidad con GPU de consumo: sí, cualquier GPU consumer reciente con soporte CUDA, y también CPU.
- Opciones de despliegue: `lerobot_policy_jepa_gramreg` (carga vía `JEPAGramRegPolicy.from_pretrained`), demo de auto-test offline `run_so101_live_usb_webcam_dropout_demo --self-test`, y la demo en vivo con dos webcams USB (requiere `opencv-python`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento real (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lerobot-jepa-gramreg-so101-sim2real-v05` | 406.151 | no aplica | no disponible en el extracto | MIT | Hub (0 descargas, 0 likes a fecha de publicación) |
| `ACTPolicy` (LeRobot oficial) | no disponible en el extracto | no aplica | 28.47% +/- 7.99% (MAE 24.25d) en real limpio | no disponible en el extracto | LeRobot |
| `DiffusionPolicy` | no disponible en el extracto | no aplica | no disponible en el extracto | no disponible en el extracto | LeRobot |
| `SADL-JEPA` | no disponible en el extracto | no aplica | no disponible en el extracto | no disponible en el extracto | no disponible |
| `v0.4.0` (autor, 1-Tarea) | no disponible en el extracto | no aplica | no disponible en el extracto | no disponible en el extracto | Hub del autor |

## Limitaciones y advertencias

- El modelo solo ha sido validado en una configuración concreta: brazo SO-101 (`so100_follower`) con dos cámaras web (superior y lateral), tareas y entorno del dataset `svla_so101_pickplace`.
- No hay resultados públicos del propio `v0.5.0` completos en el extracto; la tabla comparativa quedó truncada, por lo que no es posible verificar su rendimiento real sin acceder a la model card completa o al repositorio.
- Riesgo de generalización limitado en objetos, colores de mesa o tareas fuera de las tres entrenadas; el autor solo demuestra invarianza frente a perturbaciones simuladas de apariencia.
- Depende de que las cámaras ofrezcan un plano de visión estéreo calibrado; el fallo de una o ambas cámaras se gestiona con neutralización `0.00`, pero no se documenta si el brazo continúa ejecutando la tarea o se detiene de forma segura.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación independiente más allá de las pruebas del autor.
- Licencia MIT: permite uso comercial y modificación, pero sin garantía de idoneidad; el autor no documenta avisos de sesgo (no aplica a modelos lingüísticos) ni límites de uso adicionales.
- El respaldo en Lean 4 cubre propiedades matemáticas de invarianza de espacio nulo, no el comportamiento físico completo del brazo ni la seguridad del entorno real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ManuelBoissiere/lerobot-jepa-gramreg-so101-sim2real-v05
- Modelo previo del autor (v04, 1-Tarea): https://huggingface.co/ManuelBoissiere/lerobot-jepa-gramreg-so101-v04
- Dataset real de evaluación: https://huggingface.co/datasets/lerobot/svla_so101_pickplace
- Paper referenciado (arXiv): https://arxiv.org/abs/2611.21596
- Repositorio/paquete LeRobot: https://github.com/huggingface/lerobot
- Paquete `jepa-gramreg`: https://pypi.org/project/jepa-gramreg/
- Paquete `lerobot_policy_jepa_gramreg`: https://pypi.org/project/lerobot-policy-jepa-gramreg/
