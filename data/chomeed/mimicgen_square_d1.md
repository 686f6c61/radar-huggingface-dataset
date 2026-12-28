# chomeed/mimicgen_square_d1

## Resumen

`mimicgen_square_d1` no es un modelo de lenguaje, sino un paquete de artefactos de investigación para robótica de manipulación publicado por el usuario `chomeed` (repositorio asociado: `github.com/chomeed/dvd`). Contiene todo lo necesario para reproducir la subtarea **Square-D1** del benchmark MimicGen empleada en el artículo *Online Robot Policy Refinement via Dynamics–Value Decomposition* (DVD, ICLR 2027), un método que refina una política de imitación congelada mediante aprendizaje por refuerzo online sustituyendo la Q-function por un modelo de dinámica latente y un modelo de valor.

El repositorio, de 24,5 GB, agrupa cinco componentes: 1.000 demostraciones (152.400 frames a 20 Hz con dos cámaras de 224×224), una política base de flow-matching basada en un DiT multitarea que propone chunks de 8 acciones, un modelo de dinámica Transformer sobre características congeladas de DINOv2-S/14, un ensamble de 3 modelos de valor y un adaptador LoRA de RoboMeter-4B (18,89 GB) que etiqueta el progreso de cada frame.

Es relevante porque documenta de forma explícita qué artefacto usa cada método del artículo (DICE-RL+DVD, DSRL+DVD y los baselines Direct-Q), incluye las políticas refinadas con sus semillas y configuraciones, y permite descargar cada parte por separado. No se trata de un modelo desplegable para inferencia general: está pensado para ejecutar los scripts de entrenamiento y evaluación del proyecto DVD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete compuesto: política base DiT de flow-matching; modelo de dinámica Transformer sobre features DINOv2-S/14; ensamble de 3 modelos de valor con readout de atención de 4 queries por cámara; adaptador LoRA sobre RoboMeter-4B |
| Parametros totales | No disponible (el repo declara 18,89 GB para la carpeta `robometer/`, que incluye el modelo fusionado y el adaptador; el resto de componentes se mide en GB de artefactos, no en parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelos viso-motores; se citan "motores de attention" sin métrica de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No available (no es un modelo multimodal) |
| Licencia | No disponible |
| Formato de pesos | safetensors (tag); carpetas LeRobot `pretrained_model` v3.0, `.pt` con `.json` de configuración, `.zip` + `_svg.pt` para DSRL, y adaptador LoRA |

## Arquitectura y entrenamiento

La política base es un DiT multitarea entrenado por imitación sobre las 1.000 demostraciones de `demos/` durante 45.000 pasos; propone chunks de 8 acciones. El modelo de dinámica (`dynamics/`) predice, a partir de un chunk de acciones, las características de parche congeladas de DINOv2-S/14 de las dos cámaras y la propriocepción 8 pasos hacia delante. Los modelos de valor (`value/`) son un ensamble de 3 redes con readout de atención de 4 queries por cámara, inicializados con etiquetas de progreso de RoboMeter.

El bucle de refinamiento DVD (Dynamics–Value Decomposition) sustituye la Q-function por una doble evaluación: un modelo de dinámica predice el siguiente estado latente y un modelo de valor lo puntúa, aplicado sobre chunks de acción. Se proporcionan dos variantes de RoboMeter fine-tuneadas con LoRA durante 1.000 pasos (`failure_cut`, que corta las trayectorias fallidas en el punto de fallo irreversible, y `full_episodes`, que las usa completas), además de las versiones pre-refinamiento del modelo de dinámica (`wm_dinov2s14_ph_conv_150k` y `wm_dinov2s14_ph_conv_150k_cont150k`).

## Capacidades

- Propone chunks de 8 acciones en una tarea de manipulación robótica (Square-D1 de MimicGen).
- Evalúa trayectorias mediante predicción de dinámica latente y puntuación con modelo de valor (DVD).
- Etiqueta el progreso por frame con RoboMeter-4B fine-tuneado con LoRA.
- Registra episodios de rollouts (éxito y fracaso) en formato LeRobot v3.0.
- Incluye políticas refinadas con DICE-RL y DSRL sobre DVD, más baselines Direct-Q.
- No soporta generación de texto, visión general, tool calling, agentes ni capacidades multilingües: es un repositorio de investigación de RL robótico.

## Casos de uso

- Reproducción del artículo DVD en la tarea Square-D1: el paquete incluye configuraciones, semillas (43, 44 y 45) y checkpoints (600k pasos y 1M) para replicar las métricas reportadas.
- Investigación en refinamiento de políticas de imitación con RL online: sirve para comparar el método DVD con los baselines Direct-Q sin tener que entrenar desde cero.
- Evaluación de modelos de dinámica latente en robótica: se puede sustituir el predictor `wm_dinov2s14_ph_conv_150k_cont150k` y medir el impacto en la calidad del valor.
- Estudio de inicializaciones de modelos de valor: permite contrastar `mc_return`, `robometer_progress` y `robometer_progress_failure_cut` en un mismo pipeline.
- Desarrollo de señal de recompensa mediante RoboMeter: los adaptadores `failure_cut` y `full_episodes` generan etiquetas de progreso por frame reutilizables en otras tareas de manipulació.
- Experimentos de currículum sobre fallos: la variante `failure_cut` permite estudiar cómo el recorte en el punto de fallo irreversible afecta al entrenamiento de valor.
- Benchmarking de frameworks de RL para robótica: las carpetas LeRobot v3.0 y los `.pt` admiten evaluación local con los scripts del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de éxito ni de retorno para Square-D1; la tabla de asignación de artefactos por método (DICE-RL+DVD, DSRL+DVD) es la única información operativa disponible.

## Requisitos de hardware

- Tamaño total del repositorio: 24,5 GB. Conviene descargar solo las partes necesarias mediante `allow_patterns` (por ejemplo `base_policy/*`), ya que la carpeta `robometer/` por sí sola ocupa 18,89 GB (9,4 GB por variante porque duplica adaptador y modelo fusionado).
- Inferencia de la política base de flow-matching (1,00 GB en disco): requiere GPU con memoria suficiente para cargar el DiT, las codificaciones de cámara y la trayectoria de chunks; no se dispone de estimación específica de VRAM.
- El modelo de dinámica (0,12 GB) y el ensamble de valor (0,04 GB) son ligeros, pero dependen de los encoders congelados DINOv2-S/14 y CLIP ViT-B/16, que no se incluyen en el repositorio y deben descargarse por separado.
- No se dispone de listado de GPU recomendadas (A100, H100, RTX 4090) ni de si todo el pipeline cabe en VRAM de consumo.
- Despliegue: no hay soporte declarado de vLLM, llama.cpp, Ollama ni TGI; el proyecto está diseñado para ejecutarse con los scripts del repositorio `chomeed/dvd` y el formato LeRobot v3.0.
- No se han publicado datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo / paquete | Tipo | Tamaño repo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mimicgen_square_d1 (este) | Paquete de RL robótico para Square-D1 | 24,5 GB | No disponible | No disponible | Público en Hugging Face |
| Otras tareas de la colección DVD de chomeed | Paquetes gemelos para otras tareas | No disponible | No disponible | No disponible | Colección pública en Hugging Face |
| Políticas de imitación de MimicGen (papers originales) | Políticas de imitación | No disponible | No disponible | No disponible | Referencia en la web, sin comparación de recursos aquí |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay comparación cuantitativa publicada en la información proporcionada; la única referencia comparativa directa es la propia colección de DVD con las demás tareas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Es un repositorio de investigación, no un modelo empaquetado para producción: carece de tarjeta de modelo estándar y de selección de cuantizaciones.
- Depende de pesos externos no incluidos: DINOv2-S/14, CLIP ViT-B/16 y RoboMeter-4B base deben obtenerse de sus publicaciones originales.
- Los datos de entrenamiento son simulados (MimicGen, dos cámaras 224×224, 20 Hz); su transferencia a robots físicos no está validada en la model card.
- Riesgo de alucinación no aplica como tal, pero sí hay riesgo de sobreconfianza: los modelos de valor se entrenan con etiquetas de progreso de RoboMeter, que pueden estar sesgadas por la variante (`failure_cut` frente a `full_episodes`).
- El pipeline de unificación de seeds no es homogéneo: las semillas 43 y 44 corresponden a 600k pasos y la 45 a 1M, lo que dificulta comparaciones naívas.
- No se incluyen buffers de replay ni checkpoints intermedios, lo que limita reproducir pasos intermedios del entrenamiento.
- Modelo de dinámica base `wm_dinov2s14_ph_conv_150k` no lo carga ningún run del artículo según la model card; usarlo podría dar resultados inconsistentes con las cifras publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/mimicgen_square_d1
- Repositorio de código: https://github.com/chomeed/dvd
- Colección DVD (otras tareas): https://huggingface.co/collections/chomeed/dvd-6acf4093c7708d288bf0c223
- Artículo citado: *Online Robot Policy Refinement via Dynamics–Value Decomposition* (DVD), ICLR 2027 — no se proporciona URL en la información disponible.
