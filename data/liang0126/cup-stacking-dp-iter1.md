# Liang0126/cup-stacking-dp-iter1

## Resumen

`Liang0126/cup-stacking-dp-iter1` es una política de difusión (diffusion policy) entrenada con LeRobot 0.4.4 para la tarea de apilar vasos (cup stacking) mediante un brazo robótico Franka Panda en el simulador Isaac Lab. El modelo ha sido desarrollado por el grupo "Group 3" en el contexto de un proyecto de curso de IA física (physical-ai26) y se distribuye como un repositorio de 4,3 GB que contiene cuatro checkpoints de una misma ejecución de entrenamiento (pasos 10.000, 20.000, 30.000 y 40.000).

La política consume observaciones de dos cámaras (muñeca y frontal, 3×480×640 píxeles cada una) más un vector de estado de 9 dimensiones, y produce acciones de 8 dimensiones. Se entrenó mediante aprendizaje por imitación sobre un conjunto de 112 demostraciones (66.640 fotogramas a 60 Hz) y utiliza un horizonte de observación de 2 pasos, predicción de 16 pasos de acción y ejecución de 8 pasos antes de replanificar.

Es relevante como ejemplo reproducible de un pipeline completo de robótica con aprendizaje por imitación en código abierto: incluye scripts de descarga verificada con SHA-256, evaluación en simulación y registro de entrenamiento en W&B. No obstante, los resultados de evaluación son muy modestos (mejor checkpoint con 8 % de éxito en 50 episodios) y la transferencia a robot real no está verificada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para robótica, librería LeRobot 0.4.4) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de observación de 2 pasos, predicción de 16 pasos de acción, ejecución de 8 pasos |
| Tipos de cuantización | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica (modelo de robótica); la model card está en chino (`zh`) |
| Licencia | MIT |
| Formato de pesos | safetensors (7 archivos por checkpoint, 1.067.270.968 bytes por checkpoint) |

## Arquitectura y entrenamiento

El modelo es una diffusion policy implementada con LeRobot 0.4.4. La entrada por paso temporal consiste en dos imágenes RGB de 3×480×640 (`observation.images.wrist` y `observation.images.front`), un vector `observation.state` de 9 dimensiones y una salida `action` de 8 dimensiones. En inferencia se usan 2 pasos de observación, se predicen 16 pasos de acción y se ejecutan los primeros 8 antes de volver a planificar (receding horizon).

El entrenamiento se realizó con batch size 32, semilla 42 y 40.000 pasos, guardando un checkpoint cada 10.000 pasos. El conjunto de datos `Olaf12321/cup_stacking_iter1` contiene 112 demostraciones y 66.640 fotogramas muestreados a 60 Hz. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de ajuste posteriores al aprendizaje por imitación. El repositorio incluye pesos, dos archivos de configuración, preprocesadores y posprocesadores con sus estadísticas; no incluye estado de reanudación de entrenamiento.

## Capacidades

- Generación de acciones robóticas de 8 dimensiones para control de un brazo Franka Panda en tareas de apilado de vasos.
- Procesamiento multimodal de entrada: dos flujos de imagen (cámara de muñeca y cámara frontal) más estado proprioceptivo de 9 dimensiones.
- Planificación de trayectorias mediante difusión con horizonte de predicción de 16 pasos y ejecución parcial de 8 pasos.
- Aprendizaje por imitación a partir de demostraciones teleoperadas o grabadas en simulación.
- Ejecución en entorno simulado Isaac Lab con reproducibilidad documentada (semilla 42, scripts de evaluación, registros JSONL por episodio).
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades de agente ni soporte multilingüe; es un modelo exclusivamente de control robótico.

## Casos de uso

- Investigación en aprendizaje por imitación: el repositorio sirve como referencia reproducible de un pipeline completo (dataset, entrenamiento, checkpoints, evaluación) para comparar variantes de diffusion policy en tareas de manipulación.
- Benchmark de políticas robóticas en simulación: los cuatro checkpoints permiten estudiar la relación entre pasos de entrenamiento y tasa de éxito en una tarea concreta (apilado de vasos) bajo condiciones controladas.
- Desarrollo de entornos de evaluación en Isaac Lab: los scripts y registros JSONL incluidos facilitan replicar evaluaciones con semilla fija y comparar configuraciones de horizonte de observación/acción.
- Punto de partida para fine-tuning en tareas de manipulación similares: al estar bajo licencia MIT y en formato LeRobot, puede reentrenarse con nuevos conjuntos de demostraciones para tareas de pick-and-place.
- Docencia y formación en robótica con IA: el proyecto incluye instrucciones detalladas de reproducción en Glows.ai/Linux, verificación SHA-256 y registro en W&B, útil para cursos prácticos.
- Estudio de brechas sim-to-real: dado que la transferencia a robot físico no está verificada, el modelo es adecuado como caso de estudio de las limitaciones de políticas entrenadas solo en simulación.
- Análisis de curvas de entrenamiento frente a éxito real: la model card advierte explícitamente que la pérdida de entrenamiento no predice la tasa de éxito, lo que lo convierte en un ejemplo útil para discutir métricas de evaluación en robótica.

## Benchmarks y rendimiento

Los únicos resultados publicados son las evaluaciones en simulación de los cuatro checkpoints (50 episodios cada uno, semilla 42, entorno único, 20 segundos por episodio, RTX 4090 en Docker):

| Checkpoint | Directorio | Éxitos / 50 | Tasa de éxito |
|---|---|---:|---:|
| 010000 | `checkpoints/010000/pretrained_model/` | 1 | 2 % |
| 020000 | `checkpoints/020000/pretrained_model/` | 0 | 0 % |
| 030000 | `checkpoints/030000/pretrained_model/` | 2 | 4 % |
| 040000 | `checkpoints/040000/pretrained_model/` | 4 | 8 % |

El autor señala que se trata de una muestra pequeña y que estos resultados no demuestran que el checkpoint `040000` sea establemente superior a los demás. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; cada checkpoint ocupa 1.067.270.968 bytes en disco (aproximadamente 1 GB), por lo que la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: el autor reporta evaluación completada en una RTX 4090 local con Docker; no se documentan requisitos mínimos ni pruebas en otras GPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM; no se especifica el mínimo exacto.
- Opciones de despliegue: entorno LeRobot 0.4.4 con PyTorch y CUDA, scripts `scripts/rollout.py` y `eval/cup_stacking_eval.py` del repositorio del proyecto, y entorno simulado Isaac Lab (requiere licencia de Isaac Sim). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La evaluación usa episodios de 20 segundos en un único entorno, sin métricas de latencia por paso publicadas.
- Almacenamiento: el repositorio completo ocupa 4,3 GB; el autor indica que, junto con el entorno de simulación y cachés, se necesitan aproximadamente 8,54 GB para reproducir la evaluación.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (otras diffusion policies o políticas de imitación con métricas en la misma tarea). Por tanto, la comparativa cuantitativa se considera no disponible. Cualitativamente, este modelo se distingue por su licencia MIT, su integración con LeRobot 0.4.4 y la documentación de reproducibilidad (hashes SHA-256, registros por episodio, W&B), pero no se pueden establecer comparaciones de rendimiento con alternativas sin datos publicados.

## Limitaciones y advertencias

- Tasa de éxito muy baja: el mejor checkpoint alcanza un 8 % (4/50 episodios) en simulación; los demás quedan entre 0 % y 4 %.
- Muestra pequeña: 50 episodios por checkpoint con semilla 42 y entorno único; el autor advierte que no basta para concluir superioridad estable entre checkpoints.
- Transferencia sim-to-real no verificada: el modelo solo se ha evaluado en Isaac Lab; no hay evidencia de funcionamiento en un Franka Panda físico.
- La pérdida de entrenamiento no predice la tasa de éxito de la tarea, según advierte la propia model card.
- Dependencia de un entorno de simulación específico: requiere Isaac Lab/Isaac Sim y la versión fijada del proyecto (commit `1cb33baa06ff69e8c8d1340290069854a60bb185`), lo que limita la portabilidad.
- El script `scripts/rollout.py` modifica in situ algunos campos de configuración (`_patch_lerobot_config`); el autor recomienda ejecutar solo sobre copias para no corromper los archivos descargados.
- Los resultados de comparación de datasets no están completos: la model card indica que la comparación del dataset está pendiente de un almacén de verificación correcto.
- Sesgos conocidos: no disponibles; no se documentan análisis de sesgo, aunque al ser un modelo de control robótico entrenado con 112 demostraciones, su generalización fuera de la distribución de entrenamiento es previsiblemente limitada.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erróneas o inseguras fuera de la distribución de demostraciones.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial; sin embargo, el uso de Isaac Sim/Isaac Lab puede estar sujeto a sus propias condiciones de licencia de NVIDIA.
- Idiomas: el modelo no procesa lenguaje; la documentación está en chino y las instrucciones de reproducción en inglés técnico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Liang0126/cup-stacking-dp-iter1
- Revisión fijada de los pesos: https://huggingface.co/Liang0126/cup-stacking-dp-iter1/tree/ba11d6ea63f9b3b1869df5d945f6ce331de3b880
- Dataset de entrenamiento: https://huggingface.co/datasets/Olaf12321/cup_stacking_iter1/tree/5a45622ac80d8185df197bc1499776ea9dde9eca
- Repositorio del proyecto (commit fijado): https://github.com/Ksara9889/physical-ai26-course-project-group3/tree/1cb33baa06ff69e8c8d1340290069854a60bb185
- Registro de entrenamiento en W&B: https://wandb.ai/pai-group3/physical-ai26-course-project-group3/runs/hafx4drq
- Documentación interna del repo: `documentation/inventory.csv`, `documentation/training_loss.png`, `documentation/evaluation.csv`, `documentation/rollout/` (JSONL por checkpoint)
