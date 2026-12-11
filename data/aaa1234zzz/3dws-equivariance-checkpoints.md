# aaa1234zzz/3dws-equivariance-checkpoints

## Resumen

3dws-equivariance-checkpoints es un repositorio de puntos de control (checkpoints) de modelos de dinámica para planificación robótica, publicado por el usuario aaa1234zzz en Hugging Face. No se trata de un modelo de lenguaje, sino de un conjunto de pesos entrenados para un modelo de dinámica del mundo (world model) dentro del proyecto 3DWS, orientado a tareas de manipulación robótica tipo PushT (empujar un objeto en una superficie). El repositorio acompaña al código disponible en github.com/haonan16/ndf_world_model, rama `3dws-equivariant-c4`.

La contribución principal es la incorporación de equivarianza al grupo C4 (rotaciones de 90 grados) mediante convoluciones de grupo, junto con aumentación de datos con rotaciones aleatorias de hasta ±45 grados. El autor reporta que esta modificación mantiene el rendimiento de planificación en la orientación original y evita el colapso cuando el objetivo se gira 90 grados: la métrica IoU en bucle abierto con horizonte 40 pasa de 0,63 a 0,00 en el modelo base y de 0,70 a 0,70 en el modelo propuesto.

El repositorio tiene un tamaño de 6,5 GB y contiene múltiples carpetas de ejecuciones de investigación (simuladas y reales), además de un VAE compartido y utilidades de calibración. No se dispone de información sobre licencia, idiomas ni pipeline en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de dinámica con convoluciones de grupo C4 (equivariante a rotaciones de 90 grados) sobre rejilla cuadrada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de planificación h=40 en los experimentos reportados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.pth` (checkpoints de PyTorch con modelo y optimizador), `.npz` (parámetros de normalización), `.json` (calibración y tareas) |

## Arquitectura y entrenamiento

El modelo es un modelo de dinámica del mundo que opera sobre latentes de un VAE de rejilla cuadrada (celdas de 13,4 mm). La variante propuesta, `ours_c4_rot45deg`, emplea convoluciones de grupo C4 para imponer equivarianza a rotaciones de 90 grados, y se entrena con aumentación de datos mediante rotaciones aleatorias de hasta ±45 grados. El modelo base (`baseline`) es la dinámica original de 3DWS, entrenada con los mismos datos pero sin esta equivarianza. Ambos comparten el mismo VAE y la misma rejilla, de modo que la única diferencia es el modelo de dinámica.

Los datos de entrenamiento para la carpeta de planificación son 68 episodios reales de `push_t_3cam`. El repositorio incluye además ejecuciones de investigación con datos simulados (3DWS PushT con 25, 50 y 200 episodios), estudios de eficiencia de datos (5, 10, 17 y 34 episodios), ablaciones de rotación (rotaciones de cualquier ángulo frente a ±45 grados) y ablaciones de VAE (latentes de un VAE entrenado en el propio montaje frente a un VAE de laboratorio). No se detalla el número de tokens ni la composición completa del dataset, ni si se empleó RLHF o DPO (no aplicable a este tipo de modelo).

## Capacidades

- Predicción de dinámica del mundo en tareas de manipulación robótica (PushT) sobre latentes de VAE.
- Planificación de objetivos con orientación especificada (`--goal X Y THETA_DEG`) mediante el servidor de planificación incluido.
- Equivarianza aproximada a rotaciones: mantiene el rendimiento de IoU al girar el objetivo 90 grados (0,70 en ambos casos, frente al colapso del baseline a 0,00).
- Entrenamiento con aumentación de rotaciones de hasta ±45 grados.
- Soporte de múltiples configuraciones de investigación: simuladas y reales, con distintos tamaños de dataset y ablaciones.
- Carga de checkpoints mediante `models.dynamics_c4.load_dynamics(path, device)`.
- No dispone de capacidades de generación de texto, código, matemáticas, visión general, tool calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.

## Casos de uso

- Planificación de manipulación robótica en entornos PushT: el servidor `planning/server.py` permite especificar un objetivo (posición y ángulo) y utiliza el modelo de dinámica para planificar acciones; la equivarianza C4 es adecuada cuando el objeto puede presentarse en orientaciones arbitrarias.
- Investigación en modelos del mundo equivariantes: el repositorio proporciona checkpoints comparables (baseline, rot_aug, c4_gconv_ours, frame_avg) sobre los mismos datos, lo que facilita estudios controlados de equivarianza.
- Evaluación de eficiencia de datos: las carpetas `data_efficiency/{5,10,17,34}ep` permiten analizar cómo escala el rendimiento con pocos episodios, útil para laboratorios con acceso limitado a datos reales.
- Ablaciones de representación latente: las carpetas `vae_ablation` permiten comparar latentes de distintos VAEs manteniendo fijo el modelo de dinámica, adecuado para estudiar el impacto de la representación en la planificación.
- Estudio de robustez a rotaciones: `rotation_ablation` compara aumentación de ±45 grados frente a rotaciones de cualquier ángulo, relevante para diseñar políticas de aumentación en robótica.
- Reproducción de experimentos simulados: las ejecuciones `sim_pusht` con 25, 50 y 200 episodios permiten validar pipelines de entrenamiento sin necesidad de hardware robótico.
- Calibración cámara-robot: el archivo `vae/real_pusht/camera_to_robot_fused.json` proporciona la transformación entre el marco del robot y la geometría de la cámara de grabación, útil para desplegar el sistema en el montaje real.

## Benchmarks y rendimiento

| Metrica | Baseline | Ours (C4 + rot ±45°) |
|---|---|---|
| IoU en bucle abierto h=40, orientación original | 0,63 | 0,70 |
| IoU en bucle abierto h=40, objetivo girado 90° | 0,00 | 0,70 |

No se han publicado en la información disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros), al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 6,5 GB e incluye múltiples checkpoints con estado del optimizador, por lo que el peso de un checkpoint individual es menor que el total.
- GPU recomendadas: no disponible en la información proporcionada; el código se carga con `load_dynamics(path, device)`, lo que sugiere compatibilidad con cualquier dispositivo PyTorch (CPU o GPU).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor de planificación propio (`python planning/server.py`) y carga directa mediante la API de Python del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Datos | IoU h=40 (original → girado 90°) | Licencia |
|---|---|---|---|---|
| Ours (C4 group conv + rot ±45°) | Equivariante C4 | 68 episodios reales | 0,70 → 0,70 | no disponible |
| Baseline 3DWS | Dinámica original | 68 episodios reales | 0,63 → 0,00 | no disponible |
| rot_aug | Baseline + rotaciones 90° | 68 episodios reales | no disponible | no disponible |
| frame_avg | Frame averaging | 68 episodios reales | no disponible | no disponible |

No se dispone de información sobre otros modelos externos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El repositorio no declara licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue en producción.
- No es un modelo de lenguaje: no admite generación de texto, código ni tareas de razonamiento general; su ámbito es la planificación de dinámica en robótica.
- Los resultados reportados se limitan a la tarea PushT con 68 episodios reales; la generalización a otras tareas, objetos o montajes no está documentada.
- La métrica de referencia es IoU en bucle abierto con horizonte 40; no se reportan métricas de éxito en bucle cerrado ni de seguridad.
- El modelo depende de un VAE concreto y de una calibración cámara-robot específica (`camera_to_robot_fused.json`), por lo que su reutilización en otro montaje requiere recalibración.
- El repositorio mezcla ejecuciones con rejillas distintas (cuadrada de 13,4 mm en `planning/` y no cuadrada de 0,86×0,74 m en el resto), lo que puede inducir a error si se comparan checkpoints de carpetas distintas.
- Riesgo de alucinación y sesgos: no aplicable en el sentido habitual, pero la dinámica aprendida puede divergir en configuraciones fuera de la distribución de entrenamiento (por ejemplo, rotaciones superiores a ±45 grados no cubiertas por la aumentación).
- No se han publicado datos sobre latencia, throughput ni requisitos mínimos de hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aaa1234zzz/3dws-equivariance-checkpoints
- Código fuente: https://github.com/haonan16/ndf_world_model (rama `3dws-equivariant-c4`)
