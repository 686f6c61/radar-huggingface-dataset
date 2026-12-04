# chenxinzhe0723/OASIS-Checkpoint

## Resumen

OASIS (Observation-Action Space Alignment via SE(3) Trajectory Prediction for Robotic Manipulation) es un modelo de visión-lenguaje-acción (VLA) para manipulación robótica, presentado como Spotlight en NeurIPS 2026 por un equipo académico (Chen, Ren, Huang, Sun, Li, Liu, Chen y Lan). A diferencia de los VLA convencionales que predicen acciones directamente en el espacio articular o cartesiano, OASIS alinea el espacio de observación con el de acción mediante la predicción de trayectorias en SE(3), lo que le permite razonar sobre transformaciones rígidas tridimensionales de forma explícita.

El modelo se construye sobre un backbone lingüístico Qwen2.5-0.5B combinado con codificadores visuales DINOv2 y SigLIP, siguiendo el esquema de los Prismatic VLMs, e incorpora un backbone de profundidad métrica congelado (Depth Anything 3, DA3METRIC-LARGE) para obtener información 3D de las observaciones. Los checkpoints publicados están fusionados (LoRA integrado en los pesos) y se distribuyen por benchmark: cuatro variantes para LIBERO (Spatial, Object, Goal y Long) y una para CALVIN ABC→D.

La relevancia actual del modelo radica en sus resultados en las suites de evaluación estándar de manipulación: 99,0 % de éxito en LIBERO-Spatial, 98,8 % en LIBERO-Object, 97,4 % en LIBERO-Goal, 95,2 % en LIBERO-Long y una longitud media de secuencia de 4,57 en CALVIN ABC→D. El repositorio ocupa 13,3 GB y se distribuye bajo licencia MIT, aunque los pesos preentrenados subyacentes conservan sus licencias originales (Apache 2.0 para Qwen2.5, DINOv2 y SigLIP; MIT para Prismatic).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) con backbone LLM Qwen2.5-0.5B, codificadores visuales DINOv2 y SigLIP, y predicción de trayectorias SE(3); backbone de profundidad métrica DA3METRIC-LARGE congelado |
| Parametros totales | no disponible (el backbone lingüístico es de 0,5B; el total del sistema no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre instrucciones en lenguaje natural, pero no se detallan idiomas) |
| Licencia | MIT para componentes OASIS y checkpoints; Apache 2.0 para Qwen2.5-0.5B, DINOv2 y SigLIP; MIT para Prismatic VLMs |
| Formato de pesos | safetensors (LoRA fusionado en `model.safetensors`), con `oasis_meta.json` y `dataset_statistics.json` por checkpoint |

## Arquitectura y entrenamiento

OASIS es un modelo VLA que combina un LLM Qwen2.5-0.5B con codificadores visuales DINOv2 y SigLIP, siguiendo la línea de los Prismatic VLMs. La innovación central es la alineación entre el espacio de observación y el de acción mediante la predicción de trayectorias en SE(3): en lugar de predecir acciones de forma directa, el modelo aprende a estimar transformaciones rígidas tridimensionales, lo que facilita la generalización en tareas de manipulación que requieren razonamiento espacial. Para ello incorpora un backbone de profundidad métrica congelado (Depth Anything 3, DA3METRIC-LARGE) que aporta información 3D a partir de las observaciones RGB.

Los checkpoints publicados están fine-tuneados con LoRA, posteriormente fusionado en los pesos finales, y cada directorio incluye metadatos (`oasis_meta.json`) y estadísticas del dataset (`dataset_statistics.json`) que permiten restaurar automáticamente la configuración exacta del modelo y la representación de rotación de trayectorias. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Los benchmarks de evaluación son LIBERO (Spatial, Object, Goal y Long) y CALVIN ABC→D, estándares en manipulación robótica.

## Capacidades

- Manipulación robótica: ejecución de tareas de manipulación a partir de instrucciones en lenguaje natural e imágenes, con predicción de trayectorias en SE(3).
- Razonamiento espacial 3D: uso de profundidad métrica (DA3METRIC-LARGE) para alinear observación y acción en el espacio tridimensional.
- Percepción visual-lenguaje: codificadores DINOv2 y SigLIP para comprensión conjunta de imagen e instrucción.
- Generalización multi-tarea: checkpoints especializados por suite (LIBERO-Spatial, Object, Goal, Long y CALVIN), lo que permite seleccionar la variante adecuada según la distribución de tareas.
- Seguimiento de instrucciones de largo horizonte: la variante LIBERO-Long mantiene un 95,2 % de éxito en tareas de múltiples pasos.
- Evaluación reproducible: metadatos y estadísticas incluidas para restaurar configuración y representación de rotaciones.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso en texto, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Manipulación robótica en entornos de laboratorio: evaluación y despliegue sobre las suites LIBERO con los checkpoints especializados, usando `OASISPolicy` para integrar el modelo en el pipeline de control.
- Tareas de largo horizonte: la variante `oasis_libero_10` (95,2 % de éxito) es adecuada para secuencias de manipulación de múltiples pasos donde se requiere mantener coherencia espacial a lo largo del tiempo.
- Generalización a nuevos objetos: `oasis_libero_object` (98,8 %) está pensado para escenarios con objetos no vistos durante el entrenamiento, útil en almacenes o líneas de montaje con variedad de piezas.
- Manipulación guiada por objetivos: `oasis_libero_goal` (97,4 %) para tareas donde la instrucción especifica un estado final concreto, como colocar un objeto en una posición determinada.
- Razonamiento espacial con profundidad: integración del backbone DA3METRIC-LARGE para aplicaciones que requieren estimación métrica de distancias y orientaciones, como pick-and-place con precisión posicional.
- Evaluación comparativa de políticas VLA: uso de los checkpoints como referencia en investigación sobre manipulación, comparando con otras políticas en LIBERO y CALVIN.
- Investigación en alineación observación-acción: reproducción de los experimentos del paper mediante el código público y los datasets asociados.

## Benchmarks y rendimiento

| Benchmark | Métrica | OASIS |
|---|---|---|
| LIBERO-Spatial | Success Rate (%) | 99,0 |
| LIBERO-Object | Success Rate (%) | 98,8 |
| LIBERO-Goal | Success Rate (%) | 97,4 |
| LIBERO-Long (`libero_10`) | Success Rate (%) | 95,2 |
| CALVIN ABC→D | Avg. Seq. Length | 4,57 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 13,3 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos en precisión nativa, más el backbone de profundidad DA3METRIC-LARGE.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño del backbone lingüístico (0,5B) y los codificadores visuales, es probable que quepa en GPUs de consumo, pero no se confirma.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: el código oficial (`OASIS_NeurIPS`) usa `OASISPolicy` con scripts `eval_libero.py` y `eval_calvin.py`; requiere MuJoCo (`MUJOCO_GL=egl`) y el backbone DA3METRIC-LARGE en `pretrained_models/`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos con otros modelos VLA (parámetros, contexto, rendimiento o licencia). Los benchmarks LIBERO y CALVIN son estándares en la literatura, pero esta ficha no incluye cifras de modelos alternativos, por lo que la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado sobre datasets de manipulación, puede heredar sesgos de las distribuciones de entrenamiento.
- Riesgo de alucinación: no evaluado en la información disponible; en un VLA, el riesgo se traduce en predicciones de trayectoria incorrectas ante observaciones fuera de distribución.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: los componentes OASIS y los checkpoints son MIT, pero los pesos subyacentes de Qwen2.5-0.5B, DINOv2 y SigLIP están bajo Apache 2.0 y los de Prismatic VLMs bajo MIT; para uso comercial deben respetarse esas licencias.
- Dependencia de un backbone de profundidad externo: la evaluación requiere descargar DA3METRIC-LARGE, lo que añade un paso de configuración y posibles dependencias adicionales.
- Especialización por suite: cada checkpoint está entrenado para un benchmark concreto, por lo que no se garantiza el rendimiento cruzado entre distribuciones.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el paper está fechado en 2026; conviene validar la reproducibilidad antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/chenxinzhe0723/OASIS-Checkpoint
- Página del proyecto: https://oasis-neurips.github.io
- Paper (arXiv): https://arxiv.org/abs/2605.25829
- Código: https://github.com/npuhandsome/OASIS_NeurIPS
- Datasets: https://huggingface.co/datasets/chenxinzhe0723/OASIS-Datasets
- Backbone de profundidad: https://huggingface.co/depth-anything/DA3METRIC-LARGE
