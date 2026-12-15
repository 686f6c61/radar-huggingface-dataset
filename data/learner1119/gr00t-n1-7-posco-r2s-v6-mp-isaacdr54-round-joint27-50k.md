# learner1119/gr00t-n1.7-posco-r2s-v6-mp-isaacdr54-round-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-mp-isaacdr54-round-joint27-50k` es un checkpoint de política robótica de una sola tarea (one-task policy) derivado de la base NVIDIA GR00T-N1.7 (3B parámetros). Lo publica el usuario `learner1119` y está orientado a una tarea concreta de manipulación bimanual: colocar con el brazo y la mano izquierdos el saggar redondo sobre la bandeja izquierda, en el contexto de una línea de producción POSCO v6.

El modelo se ha entrenado sobre datos de motion planning generados en un modelo real2sim de MuJoCo y re-renderizados en Isaac Lab con domain randomization (54 layouts redondos), combinados con episodios reales del conjunto compartido de entrenamiento. La representación de estado y acción es `joint27` (7 articulaciones del brazo activo más 20 de la mano activa, en objetivos absolutos de articulación), con un horizonte de acción de 30 pasos.

Es relevante porque documenta un flujo completo de real2sim-to-real para una tarea industrial específica, con receta de entrenamiento reproducible (50 000 pasos, learning rate 1e-4, batch 32, VLM congelado, semilla 42, entrenado en una NVIDIA B200) y una configuración de modalidades explícita. No obstante, el repo no incluye model card estándar de HF, licencia ni idiomas declarados, y las métricas de éxito no se publican en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (base `nvidia/GR00T-N1.7-3B`): modelo vision-language-action con VLM congelado y cabeza de acción; horizonte de acción 30 |
| Parámetros totales | 3B (modelo base GR00T-N1.7-3B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; no se declaran variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo de acción robótica; no aplica en el sentido habitual) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 42,9 GB |
| Entrada de estado/acción | joint27: 7 articulaciones del brazo activo + 20 de la mano activa, objetivos absolutos de articulación |
| Cámaras de entrada | cabeza + muñeca activa (render Isaac DR) |
| Configuración de entrenamiento | `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` + `modality.json` en `meta/` del dataset |
| Hiperparámetros | lr 1e-4, batch 32, VLM congelado, semilla 42, 50 000 pasos, checkpoint cada 10 000 |
| Hardware de entrenamiento | 1× NVIDIA B200 |
| Fecha de creación | 2026-12-15 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GR00T N1.7 de NVIDIA: un backbone vision-language (VLM) que procesa observaciones visuales (cámaras de cabeza y muñeca activa) junto con el estado del robot, y una cabeza de acción que predice una secuencia de acciones de horizonte 30 en el espacio `joint27`. En este checkpoint el VLM se mantiene congelado durante el ajuste, de modo que el entrenamiento se concentra en la cabeza de acción y en la adaptación a la tarea concreta.

Los datos de entrenamiento proceden de `posco_square_round_tray_mp_real2sim_isaac_dr_v6`: episodios generados por motion planning en un modelo real2sim de MuJoCo a partir de los mismos layouts reales y estados iniciales reales, con cada mano planificada por su propio brazo. Las imágenes se re-renderizan en Isaac Lab con domain randomization manteniendo idénticos estado y acción respecto a los datos de MuJoCo v6, restringido a los 54 layouts redondos que también existen en los datos de física Isaac. Se añaden los episodios redondos de los layouts compartidos de entrenamiento (`meta/episodes.jsonl`, `real_episode`), con 10 layouts reales por tarea reservados para validación. El entrenamiento se ejecutó durante 50 000 pasos con checkpoints cada 10 000 pasos en una única NVIDIA B200.

## Capacidades

- Generación de acciones de manipulación robótica en espacio articular (`joint27`) para una tarea concreta: colocar el saggar redondo con brazo y mano izquierdos sobre la bandeja izquierda.
- Política de una sola tarea (one-task policy); no es un modelo generalista de propósito múltiple.
- Planificación de trayectorias de horizonte 30 pasos en objetivos absolutos de articulación.
- Fusión de observaciones visuales de dos cámaras (cabeza y muñeca activa) con el estado articular del robot.
- Entrenamiento con datos real2sim aumentados mediante domain randomization en Isaac Lab, orientado a transferencia sim-to-real.
- Soporte de tool calling / function calling: no disponible (no aplica a un modelo de acción robótica).
- Soporte de agentes y razonamiento multi-paso en lenguaje natural: no disponible.
- Capacidades multilingües: no disponibles (no aplica).
- Modo thinking, visión general, audio: no disponibles como capacidades de propósito general; la visión se usa únicamente como entrada de observación para la política.

## Casos de uso

- Manipulación industrial de una tarea específica: el modelo ejecuta la colocación del saggar redondo sobre la bandeja izquierda con brazo y mano izquierdos, adecuado porque está ajustado sobre datos de motion planning de esa misma tarea y layout.
- Transferencia sim-to-real en célula robótica: al haberse entrenado con datos real2sim de MuJoCo re-renderizados en Isaac Lab con domain randomization, sirve como punto de partida para validar la política en el robot real antes de ajustes finos.
- Evaluación de pipelines real2sim: el checkpoint permite medir la brecha entre datos de MuJoCo y render Isaac DR sobre los 54 layouts redondos compartidos, útil para calibrar el dominio de aleatorización.
- Investigación en políticas one-task con VLM congelado: al mantener el VLM congelado y entrenar solo la cabeza de acción, es un caso reproducible (semilla 42, 50 000 pasos) para estudiar el ajuste eficiente de GR00T N1.7 a una tarea nueva.
- Generación de datos sintéticos para aumento de dataset: las predicciones de la política pueden usarse para inspeccionar trayectorias articulares `joint27` y comparar con las planificadas por motion planning en el modelo MuJoCo.
- Reproducción de recetas de entrenamiento: la configuración `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y `modality.json` permiten replicar el ajuste sobre el mismo dataset o adaptarlo a otras tareas POSCO v6.
- Benchmark interno de checkpoints: al guardarse un checkpoint cada 10 000 pasos hasta 50 000, el repo facilita comparar curvas de aprendizaje en la tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error articular ni comparativas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 3B parámetros en precisión BF16 requiere del orden de 6-8 GB solo para pesos, más overhead de activaciones y del pipeline de visión; el repo ocupa 42,9 GB en disco, lo que sugiere múltiples checkpoints o pesos en precisión alta.
- GPU recomendadas: no disponibles en la información proporcionada. El entrenamiento se realizó en una NVIDIA B200; para inferencia no se declara hardware objetivo.
- Compatibilidad con GPU de consumo: no disponible; no se confirma que quepa en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: no disponibles en la información proporcionada; no se mencionan vLLM, llama.cpp, Ollama, TGI ni frameworks de robótica concretos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-posco-r2s-v6-mp-isaacdr54-round-joint27-50k` | 3B (base GR00T-N1.7-3B) | no disponible | One-task policy POSCO v6 (saggar redondo sobre bandeja izquierda), acción `joint27`, horizonte 30 | no disponible | Hugging Face, 0 descargas |
| `nvidia/GR00T-N1.7-3B` | 3B | no disponible | Modelo base vision-language-action de propósito general | no disponible en la información proporcionada | Hugging Face (referenciado en la model card) |
| Otros checkpoints one-task derivados de GR00T N1.7 | no disponible | no disponible | Tareas robóticas específicas | no disponible | no disponible |

La comparativa se limita al modelo base citado en la model card; no se dispone de datos de rendimiento ni de otros checkpoints comparables en la información proporcionada.

## Limitaciones y advertencias

- Política de una sola tarea: solo está entrenada para colocar el saggar redondo con brazo y mano izquierdos sobre la bandeja izquierda; no generaliza a otras tareas ni a otros objetos sin reentrenamiento.
- Dominio restringido a 54 layouts redondos: el entrenamiento se limita a los layouts que existen tanto en MuJoCo v6 como en los datos de física Isaac, lo que reduce la cobertura geométrica.
- Sin métricas de éxito publicadas: no hay tasas de éxito en simulación ni en real, por lo que no se puede evaluar su fiabilidad en producción a partir de la información disponible.
- Licencia no declarada: no se especifica licencia en el repo, lo que impide confirmar condiciones de uso comercial; conviene verificar la licencia del modelo base `nvidia/GR00T-N1.7-3B` antes de cualquier despliegue.
- Idiomas y contexto no aplicables: al ser un modelo de acción robótica, las filas de idiomas y longitud de contexto no tienen un valor significativo.
- Riesgo de sobreajuste a los datos real2sim: aunque se aplica domain randomization en Isaac Lab, la brecha sim-to-real no está cuantificada en la información disponible.
- Tamaño del repositorio elevado (42,9 GB): puede deberse a múltiples checkpoints (cada 10 000 pasos); conviene revisar qué ficheros se descargan antes de desplegar.
- Sin pipeline declarado en Hugging Face: no se indica tarea de pipeline, lo que complica el uso directo con herramientas estándar de HF.
- Dependencia de configuración externa: requiere `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y `modality.json` en `meta/` del dataset para reproducir el entrenamiento o la inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-mp-isaacdr54-round-joint27-50k
- Modelo base citado en la model card: https://huggingface.co/nvidia/GR00T-N1.7-3B
