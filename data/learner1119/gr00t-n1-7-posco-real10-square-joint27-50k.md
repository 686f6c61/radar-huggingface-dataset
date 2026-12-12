# learner1119/gr00t-n1.7-posco-real10-square-joint27-50k

## Resumen

gr00t-n1.7-posco-real10-square-joint27-50k es un ajuste fino de política robótica de una sola tarea construido sobre GR00T N1.7 (nvidia/GR00T-N1.7-3B), el modelo fundacional de visión-lenguaje-acción de NVIDIA para robótica humanoide. Lo desarrolla el usuario learner1119 y resuelve una tarea concreta de manipulación: depositar el plato cuadrado (square saggar) en la bandeja derecha utilizando el brazo y la mano derechos de un robot FFW SH5, a partir de datos de teleoperación reales capturados a 10 fps.

El modelo parte de los pesos de GR00T N1.7-3B, con el backbone VLM congelado, y entrena únicamente el cabezal de acción sobre 50.000 pasos con un horizonte de acción de 30. La representación de estado y acción es joint27: 7 articulaciones del brazo de trabajo más 20 de la mano, con objetivos articulares absolutos. El repositorio ocupa 12,6 GB en formato safetensors.

Se trata de un artefacto de investigación muy específico, sin descargas ni likes, sin licencia declarada y sin benchmarks publicados. Su interés es acotado: sirve como ejemplo reproducible de ajuste de GR00T N1.7 a una tarea de manipulación real con un esquema de validación por error de acción y no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional visión-lenguaje-acción (GR00T N1.7-3B); VLM congelado durante el ajuste fino |
| Parametros totales | 3B (modelo base GR00T N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin indicar precisión) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Horizonte de accion | 30 pasos |
| Espacio de estado/accion | joint27 (7 articulaciones de brazo + 20 de mano), objetivos articulares absolutos |
| Camaras de entrada | cabeza + muñeca del brazo de trabajo |
| Tamano del repositorio | 12,6 GB |
| Frecuencia de datos de entrenamiento | 10 fps |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de GR00T N1.7-3B, un modelo fundacional de visión-lenguaje-acción orientado a control robótico. Durante el entrenamiento se congeló el backbone VLM y se ajustó el cabezal de acción, de modo que la política aprende a mapear observaciones visuales (cámara de cabeza y cámara de muñeca) y estado articular a secuencias de acciones articulares absolutas con horizonte de 30 pasos.

Los datos provienen de teleoperación real sobre un robot FFW SH5 en un entorno POSCO, usando los episodios de la tarea del plato cuadrado del dataset learner1119/261209-POSCO-merge-10fps-sim-text a 10 fps. Se reservaron 8 episodios (cada décimo episodio de la tarea) para seleccionar el checkpoint según el error de acción. El entrenamiento usó learning rate 1e-4, batch 32, semilla 42, 50.000 pasos con checkpoint cada 10.000, sobre una única NVIDIA B200. La configuración se documenta en gr00t_ffw_sh5_posco_task_joint27_h30_config.py y un modality.json colocado en meta/ del dataset. No se especifican en la información disponible el volumen total de tokens, la composición completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Control robótico de manipulación de una sola tarea: colocar el plato cuadrado en la bandeja derecha con brazo y mano derechos.
- Predicción de acciones articulares absolutas en el espacio joint27 (7 + 20 articulaciones) con horizonte de 30.
- Fusión de percepción visual multi-cámara (cabeza y muñeca) con estado propioceptivo articular.
- Ejecución de políticas condicionadas por instrucción heredadas del modelo base GR00T N1.7, aunque el ajuste está especializado en una única tarea.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, multilingüismo, modo thinking, visión general o audio.

## Casos de uso

- Recogida y colocación en línea de producción: la política ejecuta el pick-and-place del plato cuadrado sobre la bandeja derecha, adecuada para una celda POSCO con el robot FFW SH5 y las cámaras de cabeza y muñeca.
- Referencia reproducible de ajuste fino de GR00T N1.7: sirve para replicar el pipeline (configuración, modality.json, horizonte 30, selección de checkpoint por error de acción) en otras tareas de manipulación.
- Evaluación de esquemas de validación por error de acción: los 8 episodios reservados permiten estudiar cómo se comporta la selección de checkpoint frente a métricas de éxito reales.
- Base para experimentos de generalización: al estar entrenado en una sola tarea, es un punto de partida para probar adaptación a variaciones de objeto o posición con nuevos datos de teleoperación.
- Estudio de representaciones joint27: útil para analizar el control conjunto brazo-mano (7 + 20 articulaciones) en tareas de agarre fino.
- Docencia e investigación en robótica: ejemplo concreto de política visomotora entrenada con datos reales a 10 fps y un único B200, útil para comparar costes de entrenamiento y configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona la selección de checkpoint mediante el error de acción sobre 8 episodios reservados, sin cifras de éxito ni comparaciones.

## Requisitos de hardware

- Entrenamiento documentado: una única NVIDIA B200, 50.000 pasos, batch 32.
- VRAM de inferencia: no disponible; el repositorio pesa 12,6 GB en safetensors, por lo que se requiere al menos una GPU con memoria suficiente para cargar los pesos completos más el estado de inferencia.
- GPU recomendadas: no disponible; por el tamaño del modelo base (3B) y el entrenamiento en B200, se espera que requiera GPUs de centro de datos (A100, H100, B200) o GPUs de consumo de gama alta con memoria suficiente, sin confirmación en la información.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son el cauce habitual para políticas de acción robótica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-real10-square-joint27-50k | 3B (base GR00T N1.7-3B) | no disponible | Política de una tarea (plato cuadrado, FFW SH5) | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | Modelo fundacional VLA generalista | no disponible en la información | Hugging Face (modelo base) |
| Otras políticas de una tarea sobre GR00T | no disponible | no disponible | Manipulación específica | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento ni de alternativas comparables con métricas verificables.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea (plato cuadrado a bandeja derecha) y no generalizará a otros objetos, posiciones o robots sin nuevo entrenamiento.
- Licencia no declarada: no se especifica licencia, por lo que el uso comercial es incierto y requiere contactar con el autor.
- Sin benchmarks ni métricas de éxito publicadas: no hay evidencia cuantitativa de robustez ni de tasa de éxito en el mundo real.
- Dependencia de la configuración exacta: requiere las cámaras de cabeza y muñeca, el espacio joint27 y el modality.json del dataset; desviarse de esa configuración invalida la política.
- Riesgo de sobreajuste a las condiciones de captura (iluminación, posiciones, entorno POSCO) y de degradación ante cambios de dominio.
- Sesgos y alucinaciones: no se documentan sesgos específicos; como política visomotora, el riesgo principal es la ejecución de acciones incorrectas ante observaciones fuera de distribución, no la generación de texto.
- Repositorio sin descargas ni validación comunitaria: no hay evidencia de uso por terceros.
- Fecha de creación declarada en 2026-12-12, posterior a la información de referencia habitual; conviene verificar la vigencia de los enlaces.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-real10-square-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de referencia citado en la model card: learner1119/261209-POSCO-merge-10fps-sim-text (no se proporciona URL directa en la información disponible)
