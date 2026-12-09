# Myungkyu/rldx_b2d_all26_tag12_b128_60k

## Resumen

rldx_b2d_all26_tag12_b128_60k es un modelo de visión-lenguaje-acción (VLA) para robótica, publicado por el usuario Myungkyu en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base RLWRLD/RLDX-1-PT, entrenado como baseline "vanilla" sobre el conjunto de datos Bench2Dex/teleopdata, en la configuración concreta ur5_rh56dfx_3 (brazo UR5 con pinza RH56DFX), con demostraciones de replay-generalization y cuatro vistas de cámara.

El modelo resuelve el problema de mapear observaciones multimodales (imágenes de cabeza y de ambas muñecas, estado articular de 14 dimensiones e instrucción de tarea en lenguaje natural) a acciones motoras concretas: objetivos articulares absolutos de 14 dimensiones. Es relevante porque sirve como referencia reproducible para comparar variantes de ajuste fino sobre la misma base, y porque documenta de forma explícita la configuración de entrenamiento (ruido de acciones, dropout de estado, número de pasos y tamaño de lote).

Con 7.032.139.840 parámetros y un repositorio de 14,1 GB, es un modelo de escala media-grande orientado a inferencia robótica, no a generación de texto general. La información pública disponible es escasa: la model card se limita a describir la receta de entrenamiento y no incluye benchmarks, licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RLDX-1-PT (modelo visión-lenguaje-acción; longitud de vídeo 4 / stride 2, tres vistas de cámara, horizonte de acción 50) |
| Parametros totales | 7.032.139.840 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de RLWRLD/RLDX-1-PT, un backbone VLA que procesa secuencias de vídeo con longitud 4 y stride 2, tres vistas de cámara (cabeza, muñeca izquierda y muñeca derecha) y produce un horizonte de acción de 50 pasos. La entrada combina las imágenes, un estado articular de 14 dimensiones y la instrucción de la tarea; la salida son objetivos articulares absolutos también de 14 dimensiones. La configuración referencia el backbone y el tokenizador del modelo base por identificador de hub, por lo que los pesos aquí publicados corresponden principalmente a la cabeza de acción y a los módulos ajustados.

El ajuste fino se realizó sobre el conjunto Bench2Dex/teleopdata, en la configuración ur5_rh56dfx_3 con demostraciones de replay-generalization y cuatro vistas, usando un export propio a formato LeRobot y un orden articular canónico del registro. Se entrenó sin enmascaramiento de ruido en la dimensión de acciones (action_noise_mask_dim=0) y con dropout de estado de 0,5, durante 60.000 pasos con tamaño de lote 128. El checkpoint publicado es el final y no incluye el estado del optimizador. El código empleado es RLWRLD/RLDX en la rama myungkyu/jitter-patch, commit 21f674b4. No se detallan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de acciones robóticas: produce trayectorias de 14 dimensiones de objetivos articulares absolutos a partir de observaciones visuales y estado propioceptivo.
- Fusión multimodal: integra tres vistas de cámara (cabeza y dos muñecas) con estado articular y una instrucción de tarea en lenguaje natural.
- Condicionamiento por instrucción: la política se condiciona a la descripción textual de la tarea.
- Generalización de replay: entrenado con demostraciones de replay-generalization, orientado a reproducir y adaptar comportamientos de teleoperación.
- Horizonte de acción largo: predice 50 pasos de acción por inferencia, lo que reduce la frecuencia de replanificación.
- Manipulación con pinza paralela: configurado para el conjunto UR5 + RH56DFX.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión general o audio: no disponibles; la visión está integrada únicamente como entrada de política.

## Casos de uso

- Baseline de referencia en investigación VLA: sirve para comparar variantes de ajuste fino sobre RLDX-1-PT con la misma receta, ya que la configuración de entrenamiento está documentada de forma explícita (pasos, lote, dropout y ruido de acciones).
- Reproducción de experimentos de manipulación: permite replicar el ajuste sobre Bench2Dex/teleopdata con el commit de código indicado y verificar diferencias frente a otras variantes publicadas por el mismo autor.
- Manipulación robótica con brazo UR5 y pinza RH56DFX: el modelo emite directamente objetivos articulares de 14 dimensiones, por lo que puede conectarse a un controlador articular sin capa de traducción adicional.
- Tareas de recogida y colocación guiadas por lenguaje: la política acepta una instrucción textual junto con las imágenes, lo que permite cambiar el objetivo de la tarea sin reentrenar.
- Evaluación de robustez ante ruido de estado: el dropout de estado de 0,5 durante el entrenamiento lo hace adecuado para estudiar degradación con estimaciones propioceptivas imperfectas.
- Predicción de trayectorias con horizonte largo: sus 50 pasos de acción por inferencia encajan en bucles de control de baja frecuencia o en pipelines de planificación por chunks.
- Docencia y prototipado en robótica: al ser un baseline "vanilla" con receta sencilla, es un punto de partida razonable para cursos o proyectos que necesiten un VLA funcional sobre datos de teleoperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7.032.139.840 parámetros, en precisión completa (fp32) se requieren aproximadamente 28 GB solo para pesos; en bf16/fp16, unos 14 GB; en cuantización de 8 bits, unos 7 GB. Estas cifras no están confirmadas por el autor y no incluyen activaciones ni buffers de vídeo.
- GPU recomendadas: para bf16, una A100 de 40 GB o 80 GB, o una H100; para fp32, una A100 de 40 GB como mínimo.
- GPU de consumo: con 14 GB en bf16, una RTX 4090 (24 GB) podría alojar los pesos, aunque el margen para activaciones y procesamiento de tres vistas de vídeo es limitado. En 8 bits podría caber en GPUs de 12 GB, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: no se indican en la información disponible; por el formato safetensors y el pipeline de robótica, el despliegue requeriría el código RLWRLD/RLDX en la rama indicada más que un servidor de inferencia de texto convencional (vLLM, TGI o llama.cpp no están documentados para este modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rldx_b2d_all26_tag12_b128_60k | 7,03 B | no disponible | no disponible | no disponible | Hugging Face, 32 descargas |
| RLWRLD/RLDX-1-PT (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otras variantes del mismo autor sobre RLDX-1-PT | no disponible | no disponible | no disponible | no disponible | Hugging Face (según tags de la model card) |

No se dispone de datos suficientes para comparar con alternativas de otros desarrolladores en la misma categoría (VLA para manipulación con UR5); la comparación queda limitada al modelo base y a las variantes del mismo autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta análisis de sesgo para este modelo.
- Riesgo de alucinación: no aplica en el sentido de texto generado, pero la política puede producir acciones fuera de distribución ante observaciones no vistas durante el entrenamiento.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; la instrucción de tarea se usa como condicionamiento y no se documenta su cobertura lingüística.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue en producción.
- Especificidad de hardware: el modelo está ajustado para la configuración ur5_rh56dfx_3 con 14 dimensiones articulares y tres cámaras; no es directamente transferible a otras morfologías sin reentrenamiento.
- Dependencia del código: la inferencia requiere el repositorio RLWRLD/RLDX en la rama myungkyu/jitter-patch (commit 21f674b4), lo que añade una dependencia frágil para reproducción a largo plazo.
- Checkpoint sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este punto.
- Escasa validación pública: 32 descargas y ningún "like" en el momento de la consulta; no hay benchmarks ni evaluaciones independientes publicadas.
- Repositorio de 14,1 GB: requiere espacio de almacenamiento y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Myungkyu/rldx_b2d_all26_tag12_b128_60k
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1-PT
- Dataset de entrenamiento: https://huggingface.co/datasets/Bench2Dex/teleopdata
- Repositorio de código: https://github.com/RLWRLD/RLDX (rama myungkyu/jitter-patch, commit 21f674b4)
