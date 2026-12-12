# learner1119/gr00t-n1.7-posco-r2s-tp-isaacdr-square-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-tp-isaacdr-square-joint27-50k` es un ajuste fino de política robótica (policy) publicado por el usuario `learner1119` sobre el modelo base GR00T N1.7 de NVIDIA (referenciado en la model card como `nvidia/GR00T-N1.7-3B`). No se trata de un modelo de lenguaje generativo, sino de un modelo visión-lenguaje-acción (VLA) especializado en una única tarea de manipulación: depositar una bandeja cuadrada (square saggar) con el brazo y la mano derechos sobre la bandeja derecha, en un entorno de laboratorio POSCO.

El modelo se ha entrenado con 50.000 pasos sobre un único NVIDIA B200, partiendo del checkpoint GR00T N1.7 con el VLM congelado y un horizonte de acción de 30 pasos. Los datos de entrenamiento combinan episodios de teleoperación real rejugados en un modelo MuJoCo de real2sim, junto con episodios de domain randomization generados en Isaac Sim (isaacdr) sobre layouts compartidos de entrenamiento, reservando 10 layouts reales por tarea como conjunto de evaluación.

Es relevante ahora porque ejemplifica el patrón actual de especialización de modelos fundacionales de robótica: tomar un VLA de propósito general (GR00T N1.7, ~3B parámetros) y adaptarlo a una tarea concreta con datos mixtos sim-real, manteniendo el backbone congelado y entrenando únicamente las cabezas de acción. El repositorio ocupa 12,6 GB en formato safetensors y no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) derivada de GR00T N1.7; backbone VLM congelado + cabezas de acción |
| Parametros totales | no disponible (el modelo base se referencia como 3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Horizonte de accion | 30 pasos |
| Espacio de estado/accion | eef29: pose del palm site (lpalm/rpalm) en arm_base_link como xyz + dos primeras filas de R (9 dims) + 20 articulaciones de la mano |
| Camaras de entrada | cabeza + muñeca activa (render MuJoCo) |
| Tarea | una sola: depositar bandeja cuadrada con brazo/mano derechos sobre bandeja derecha |
| Pasos de entrenamiento | 50.000 (checkpoint cada 10.000) |
| Hardware de entrenamiento | 1x NVIDIA B200 |
| Tamano del repo | 12,6 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GR00T N1.7 de NVIDIA, un modelo visión-lenguaje-acción que combina un backbone VLM (congelado durante este ajuste) con cabezas de predicción de acciones. La política consume observaciones multimodales (imágenes de cámara de cabeza y muñeca, más el estado propioceptivo) y produce comandos de acción en el espacio `eef29`: posición xyz del palm site, dos primeras filas de la matriz de rotación (9 dimensiones) y las 20 articulaciones de la mano. Las acciones se generan con un horizonte de 30 pasos; en inferencia, los objetivos articulares se recuperan mediante cinemática inversa (IK) del modelo `rim_v6`, y la cinemática directa se calcula sobre `rim_v6 ffw_sh5`.

El entrenamiento usó 50.000 pasos con learning rate 1e-4, batch de 32 y semilla 42, sobre una única GPU B200. Los datos provienen de tres fuentes: episodios de teleoperación real del 12-09 rejugados en un modelo MuJoCo de real2sim (`posco_square_round_tray_tp_real2sim_mujoco`), episodios de domain randomization generados en Isaac Sim sobre los layouts compartidos de entrenamiento, y 10 layouts reales por tarea reservados como held-out. La configuración empleada es `gr00t_ffw_sh5_posco_task_square_h30_config.py` junto con un `modality.json` colocado en el directorio `meta/` del dataset. No se especifica en la información disponible si hubo RLHF, DPO ni el volumen total de tokens o episodios.

## Capacidades

- Manipulación robótica de una sola tarea: colocar una bandeja cuadrada (square saggar) con el brazo y la mano derechos sobre la bandeja derecha.
- Predicción de acciones en espacio cartesiano + articulaciones de mano (eef29) con horizonte de 30 pasos.
- Fusión de percepción visual desde dos cámaras (cabeza y muñeca activa) con estado propioceptivo.
- Generalización limitada a los layouts de entrenamiento y a los episodios de domain randomization de Isaac Sim.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni capacidades multilingües (no aplica a un modelo de política).
- No se documenta modo thinking, visión general, audio ni otras capacidades fuera de la manipulación.

## Casos de uso

- Automatización de una celda de laboratorio POSCO: el modelo ejecuta de forma autónoma la colocación de la bandeja cuadrada sobre la bandeja derecha, eliminando la teleoperación en esa estación concreta.
- Investigación en real2sim-to-real: sirve como referencia para estudiar cómo se transfiere una política entrenada con episodios reales rejugados en MuJoCo más domain randomization de Isaac Sim a un robot físico.
- Evaluación de pipelines de ajuste fino de GR00T N1.7: al mantener el VLM congelado y entrenar solo cabezas de acción, es un caso práctico para medir el coste y el rendimiento de este esquema con 50.000 pasos en una B200.
- Benchmark de generalización a layouts: los 10 layouts reales held-out por tarea permiten medir la robustez del modelo ante variaciones de posición de bandejas y objetos.
- Base para nuevas tareas de pick-and-place: la configuración `gr00t_ffw_sh5_posco_task_square_h30_config.py` y el `modality.json` pueden reutilizarse como plantilla para adaptar el mismo backbone a otras tareas de la misma celda.
- Estudio de cinemática inversa en inferencia: el uso de IK `rim_v6` para recuperar objetivos articulares a partir de la salida cartesiana del modelo es un caso concreto para analizar el acoplamiento entre política y controlador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo pesa 12,6 GB en safetensors, lo que da una cota inferior orientativa del espacio de pesos en precisión de entrenamiento.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifican requisitos.
- ¿Cabe en GPU de consumo? No disponible. Con 12,6 GB de pesos, una GPU de 24 GB (RTX 4090, RTX 3090) podría albergarlos en teoría, pero no se confirma ni el formato ni el runtime necesario.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un modelo VLA, el despliegue requeriría el stack de GR00T/Isaac).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-tp-isaacdr-square-joint27-50k | no disponible (base 3B) | no disponible | Colocación de bandeja cuadrada (una tarea) | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B (base) | ~3B | no disponible | VLA de propósito general | no disponible en esta ficha | Hugging Face (referenciado en la model card) |
| Otras políticas VLA open source (p. ej. OpenVLA, π0) | no disponible | no disponible | Manipulación general | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras manipulaciones fuera de la colocación de la bandeja cuadrada sobre la bandeja derecha.
- Entrenado con datos de un entorno concreto (POSCO, modelo MuJoCo `posco_square_round_tray_tp_real2sim_mujoco` y layouts de Isaac Sim); el rendimiento fuera de ese dominio no está caracterizado.
- Solo se evaluó con 10 layouts reales held-out por tarea; no hay métricas publicadas de éxito ni de robustez.
- El VLM está congelado, lo que limita la adaptación semántica a nuevas instrucciones o variaciones de la tarea.
- Dependencia de la cinemática inversa `rim_v6` en inferencia: errores de IK afectan directamente a la ejecución.
- Licencia no especificada: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Riesgo de sobreajuste a los renders de MuJoCo e Isaac Sim frente a la cámara real; no se documenta la brecha sim-real.
- Sin descargas ni validación de la comunidad (0 descargas, 0 likes); no hay evidencia externa de reproducibilidad.
- No se documentan sesgos, alucinaciones ni comportamiento multilingüe por tratarse de un modelo de política y no de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-tp-isaacdr-square-joint27-50k
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
