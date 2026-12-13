# k1000dai/humanego-pick-pringles-openarm

## Resumen

HumanEgo `pick_pringles` para OpenArm v2 es una política robótica de manipulación entrenada con flow matching por el autor k1000dai. Resuelve un problema concreto y poco habitual: aprender una tarea de agarre y elevación (coger un bote de Pringles y levantarlo) usando exclusivamente demostraciones humanas egocéntricas, sin ninguna demostración de robot. El conjunto de entrenamiento son 13 grabaciones realizadas con gafas XREAL Aura, de las cuales 12 se usan para entrenar (1.854 muestras) y una queda reservada para evaluación (157 muestras).

El modelo se enmarca en el proyecto HumanEgo, un pipeline que transforma datos de visión egocéntrica humana en políticas ejecutables por brazos robóticos. La política se valida primero en simulación MuJoCo con el robot OpenArm v2 y después se transfiere zero-shot al robot físico, logrando un pick-and-lift completo sin ajuste fino en hardware.

Es relevante porque demuestra la viabilidad del aprendizaje de manipulación a partir de datos humanos sin teleoperación de robot, un cuello de botella clásico en robótica. El repositorio es pequeño (0,2 GB) y contiene el checkpoint, la configuración de arquitectura, estadísticas de normalización y vídeos de verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching sobre `ICTPolicy` con `FlowMatchingModel` (predicción de flujo, posición, rotación y agarre) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint `latest.pt` en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`latest.pt`), más `config.json` y `dataset_stats.json` |

## Arquitectura y entrenamiento

La política es un `ICTPolicy` con un `FlowMatchingModel` que predice cuatro componentes: flujo (flow), posición (pos), rotación (rot) y agarre (grasp). Se entrena con flow matching, una formulación de modelos generativos que aprende un campo vectorial que transporta ruido hacia la distribución de acciones. La salida se descompone en posición, orientación y señal de agarre, lo que permite control continuo del brazo y de la pinza.

El entrenamiento se realizó durante 500 épocas en un nodo Miyabi GH200, exclusivamente con 13 grabaciones humanas egocéntricas de XREAL Aura (12 sesiones de entrenamiento, 1.854 muestras; 1 sesión de evaluación reservada, 157 muestras). No hubo demostraciones de robot ni RLHF/DPO. La pérdida final de entrenamiento fue Total 0,3483 (Flow 0,112; Pos 0,0522; Rot 0,0212; Grasp 0,0206). En la sesión reservada, el error de posición a k=1 fue de 18,10 mm con 5,9° de error angular y F1 del 77,4 %; a k=50, 69,75 mm y 5,3° con F1 del 95,0 %; y en la ventana W 1–50, 62,47 mm y 5,8° con F1 del 84,4 %.

## Capacidades

- Manipulación robótica de pick-and-lift: aproximación, agarre y elevación de un objeto cilíndrico (bote de Pringles).
- Control continuo de posición, orientación y apertura/cierre de pinza mediante predicción de flujo.
- Transferencia zero-shot de simulación MuJoCo a robot físico OpenArm v2.
- Aprendizaje a partir de datos humanos egocéntricos sin demostraciones de robot.
- Ejecución de trayectorias con retención sostenida (hold) de hasta 9,75 s en simulación.
- No soporta tool calling, agentes, razonamiento multietapa ni capacidades multilingües: es una política de control, no un modelo de lenguaje.

## Casos de uso

- Investigación en aprendizaje por imitación desde vídeo egocéntrico: usar el checkpoint como referencia para reproducir el pipeline HumanEgo y evaluar la transferencia humano-robot en tareas de agarre.
- Benchmark de manipulación zero-shot: comparar el rendimiento sim-a-real de esta política con otras aproximaciones (teleoperación, RL en simulación) sobre el mismo robot OpenArm v2.
- Prototipado de pick-and-place en almacén: la política demuestra agarre y elevación de objetos cilíndricos; serviría como base para tareas de recogida de envases en entornos controlados.
- Validación de calibración de sensores: los ficheros de calibración ZED-M y VirtualCam33 del repositorio permiten verificar la cadena de percepción estéreo antes de desplegar políticas.
- Docencia en robótica: el repositorio incluye vídeos, curvas de entrenamiento y métricas JSON, útiles para explicar flow matching aplicado a control.
- Prueba de concepto de reducción de coste de datos: demuestra que 13 sesiones humanas pueden sustituir a cientos de demostraciones de robot en una tarea acotada.
- Integración en pipelines de evaluación MuJoCo: el script `eval_pick_pringles.py` permite lanzar barridos de semillas (`--n 10 --seed 0`) para medir robustez.

## Benchmarks y rendimiento

| Evaluación | Resultado | Detalles |
|---|---|---|
| OpenArm v2 MuJoCo (`--n 10 --seed 0`, fricción pura) | 9/10 (90 %) agarre y elevación de 20,4–27,5 cm | 7/10 (70,0 %, IC Wilson 95 % 39,7–89,2 %) con hold estricto ≥ 0,5 s en ambas pinzas; hold continuo 2,24–9,75 s; 0 fallos de IK |
| OpenArm v2 real (ZED-M estéreo + VirtualCam33 + compensación de gravedad MuJoCo) | Pick-and-lift zero-shot correcto | Aproximación a 2,5 cm, agarre (`finger=-0,281 rad`, `torque=+2,19 Nm`), elevación de +22,8 cm (+26,9 cm en hold) durante 2,5 s, descenso suave y park |
| Eval k=1 (sesión reservada) | 18,10 mm / 5,9° / F1 77,4 % | Error de posición y orientación |
| Eval k=50 | 69,75 mm / 5,3° / F1 95,0 % | Error de posición y orientación |
| Eval W 1–50 | 62,47 mm / 5,8° / F1 84,4 % | Error de posición y orientación |

No se han publicado comparaciones con otras políticas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0,2 GB, por lo que el checkpoint cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el entrenamiento se hizo en un nodo Miyabi GH200; para inferencia basta una GPU con soporte PyTorch y MuJoCo (por ejemplo, RTX 3060 o superior).
- Cabe en GPU consumer: sí, dado el tamaño del checkpoint.
- Opciones de despliegue: scripts propios del repositorio (`simulation/scripts/eval_pick_pringles.py` con `MUJOCO_GL=egl` para simulación; `inference/openarm_real_pick.py` para el robot físico). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponible; el control real usa `--steps 24` y `--hold-s 2.5`, pero no se publican cifras de frecuencia de control.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | Transferencia sim-a-real | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HumanEgo pick_pringles (este modelo) | Flow matching (`ICTPolicy`) | 13 sesiones humanas egocéntricas, 0 demos de robot | Zero-shot verificada en OpenArm v2 | Apache 2.0 | Hugging Face (k1000dai) |
| Políticas de imitación con teleoperación (p. ej. ACT, Diffusion Policy) | Imitación supervisada | Cientos de demos de robot teleoperado | Requiere ajuste o calibración en real | Varía | Repositorios públicos |
| Políticas entrenadas con RL en simulación | RL | Millones de pasos en simulador | Transferencia con domain randomization | Varía | Repositorios públicos |

No se dispone de comparaciones numéricas directas con estas alternativas en la información proporcionada; los datos de la tabla reflejan características generales, no resultados medidos en el mismo benchmark.

## Limitaciones y advertencias

- Tarea muy acotada: solo pick-and-lift de un bote de Pringles sobre OpenArm v2; no generaliza a otros objetos ni a otros robots sin reentrenamiento.
- Evaluación limitada: 10 semillas en simulación y una única prueba en hardware real; la significación estadística es baja (IC 95 % amplio, 39,7–89,2 % en hold estricto).
- Dependencia de calibración específica: los resultados reales dependen de los ficheros de calibración ZED-M y VirtualCam33 incluidos; cambios en la cámara o en la montura pueden degradar el rendimiento.
- Sin datos de sesgos, alucinación o comportamiento fuera de distribución más allá de la sesión reservada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se publica como artefacto de investigación.
- Riesgo de sobreajuste a las condiciones de iluminación y punto de vista de las grabaciones XREAL Aura.
- El resultado de la búsqueda web proporcionada no es relevante para el modelo y no se ha utilizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/k1000dai/humanego-pick-pringles-openarm
- Dataset de entrenamiento: https://huggingface.co/datasets/k1000dai/xreal-aura-pick-pringles
- Repositorio HumanEgo: https://github.com/k1000dai/HumanEgo
