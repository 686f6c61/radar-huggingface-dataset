# learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-dart-square-joint27-50k

## Resumen

El modelo `gr00t-n1.7-posco-r2s-v6-grp-s015-l10-dart-square-joint27-50k` es un ajuste fino de política robótica de una sola tarea publicado por el usuario `learner1119` en Hugging Face. Se construye sobre la base `nvidia/GR00T-N1.7-3B`, un modelo visión-lenguaje-acción (VLA) de 3.000 millones de parámetros desarrollado por NVIDIA, y está especializado en una única tarea de manipulación: colocar el "square saggar" (un recipiente cuadrado) con el brazo y la mano derechos sobre la bandeja derecha.

El modelo resuelve el problema de control motor de precisión en un entorno simulado de MuJoCo, combinando datos de movimiento planificado (MP, motion planning) con perturbaciones gaussianas en la trayectoria (banda sigma 0.15 rad), datos de GRP (Gaussian Random Path) y datos de DART (real2sim). La etiqueta de entrenamiento es el comando ejecutado, y para las variantes DART la etiqueta es un retorno desde el estado medido hacia la trayectoria planificada. Esto lo hace relevante para investigación en aprendizaje por imitación y sim-to-real en robótica de manipulación.

El entrenamiento se realizó durante 50.000 pasos con el VLM congelado (frozen), un horizonte de acción de 30 y un learning rate de 1e-4, sobre una única GPU NVIDIA B200. El estado y la acción se representan como 27 articulaciones absolutas (7 del brazo + 20 de la mano), lo que lo sitúa en el ámbito de políticas de imitación de alta dimensionalidad para robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (visión-lenguaje-acción, VLM congelado + cabeza de acción) |
| Parametros totales | 3B (modelo base nvidia/GR00T-N1.7-3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en GR00T N1.7 de NVIDIA, un modelo visión-lenguaje-acción de 3.000 millones de parámetros en el que el backbone VLM permanece congelado durante el ajuste fino y se entrena una cabeza de acción que produce comandos de articulaciones. La política opera con un horizonte de acción de 30 pasos y emite objetivos articulares absolutos sobre 27 articulaciones: 7 del brazo de trabajo y 20 de la mano de trabajo. La configuración de entrenamiento se define en `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con un `modality.json` colocado en el directorio `meta/` del dataset.

El conjunto de datos combina varias fuentes: episodios de MP v6 ejecutados con una banda de trayectoria gaussiana aleatoria alrededor de la ruta planificada (sigma 0.15 rad, escala de longitud 1.0 s, banda lejana y banda cercana al agarre), con etiqueta igual al comando ejecutado; datos GRP v6 en bruto con etiqueta de retorno desde el estado medido hacia la ruta de MP; y datos DART real2sim de MuJoCo (`posco_square_round_tray_mp_grp_dart_real2sim_mujoco_v6`). Los layouts v6 se definen en `layout_real_v6.json` (sha256 961b7a1b...), con bandejas y el saggar recogido en el marco del brazo. Se incluyen los episodios cuadrados de los layouts de entrenamiento compartidos (`meta/episodes.jsonl` real_episode) y se reservan 10 layouts reales por tarea como conjunto de validación. Las cámaras son la de cabeza y la de la muñeca de trabajo (render de MuJoCo). El entrenamiento usó semilla 42, 50.000 pasos, checkpoint cada 10.000 pasos, batch 32 y learning rate 1e-4 sobre una NVIDIA B200.

## Capacidades

- Control de manipulación robótica de una sola tarea: colocar el square saggar con el brazo y la mano derechos sobre la bandeja derecha.
- Emisión de objetivos articulares absolutos de 27 dimensiones (7 del brazo + 20 de la mano).
- Planificación de acciones con horizonte de 30 pasos.
- Procesamiento de entrada visual multimodal mediante cámaras de cabeza y muñeca (render de MuJoCo).
- Aprendizaje por imitación a partir de trayectorias planificadas con perturbaciones gaussianas (MP + GRP).
- Adaptación sim-to-real mediante datos DART real2sim.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación en aprendizaje por imitación para manipulación robótica: el modelo sirve como política de referencia para estudiar cómo las perturbaciones gaussianas en la trayectoria planificada (sigma 0.15 rad) afectan a la robustez del agarre y colocación.
- Evaluación de sim-to-real: los datos DART real2sim permiten analizar la brecha entre el estado medido y la trayectoria planificada, útil para pipelines de transferencia de políticas de simulación a robot real.
- Benchmark de políticas de una tarea en MuJoCo: al ser una política de una sola tarea con horizonte 30 y 27 articulaciones, sirve como baseline reproducible para comparar arquitecturas VLA en tareas de pick-and-place.
- Estudio de congelación del backbone VLM: al entrenar solo la cabeza de acción con el VLM congelado, es útil para investigar cuánta capacidad de control se puede extraer de un backbone VLM fijo.
- Generación de datos sintéticos de trayectorias: las etiquetas de comando ejecutado y los retornos hacia la ruta de MP pueden emplearse para aumentar datasets de manipulación con variaciones controladas.
- Reproducibilidad de experimentos: la configuración concreta (semilla 42, 50k pasos, checkpoints cada 10k, batch 32, lr 1e-4) permite replicar el entrenamiento en hardware B200 para estudios de escalado o ablación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, un modelo de 3B en precisión completa (fp16/bf16) requiere del orden de 6-8 GB solo para pesos, más memoria para activaciones y cabezas de acción, pero no se confirma en la model card.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifican GPU concretas.
- ¿Cabe en GPU de consumo? No confirmado; un modelo de 3B podría caber en GPUs de consumo con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato es safetensors y el pipeline no está definido).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-grp-s015-l10-dart-square-joint27-50k | 3B (base) | no disponible | Manipulación de una tarea (square saggar) | no disponible | Hugging Face (0 descargas) |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | VLA generalista | no disponible | Hugging Face (modelo base) |
| Otras políticas VLA de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: solo está entrenado para colocar el square saggar con el brazo y la mano derechos sobre la bandeja derecha; no generaliza a otras tareas ni objetos.
- Sin licencia declarada: no se especifica licencia, por lo que el uso comercial es incierto y requiere consulta al autor.
- Sin idiomas declarados: no aplica soporte multilingüe; el modelo no es de texto general.
- Riesgo de sobreajuste a los layouts de entrenamiento: se reservan 10 layouts reales por tarea, pero no se publican métricas de validación.
- Dependencia del entorno simulado: los datos son de MuJoCo (render), por lo que el rendimiento en robot real no está garantizado pese a los datos DART real2sim.
- Sin benchmarks publicados: no hay evidencia cuantitativa de éxito en la tarea.
- Cero descargas y cero likes: modelo muy reciente y sin validación comunitaria.
- Riesgo de alucinación: no aplica en el sentido de texto, pero la política puede generar acciones fuera de la distribución si el estado se aleja de las trayectorias de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-dart-square-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
