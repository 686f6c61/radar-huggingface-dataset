# learner1119/gr00t-n1.7-posco-r2s-v6-tp-isaacphys-round-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-tp-isaacphys-round-joint27-50k` es un checkpoint de política robótica de una sola tarea, derivado de NVIDIA GR00T N1.7 (modelo base de 3.000 millones de parámetros), publicado por el usuario `learner1119`. La tarea consiste en trasladar con el brazo y la mano izquierdos un saggar redondo (bandeja circular) hasta una bandeja izquierda. El modelo se ha entrenado durante 50.000 pasos sobre datos real2sim generados a partir de 12 episodios de teleoperación real, reproducidos en MuJoCo, ejecutados de nuevo en Isaac Sim PhysX y renderizados en Isaac Lab con domain randomization.

El espacio de acciones y estados es `joint27`: 7 articulaciones del brazo activo más 20 articulaciones de la mano activa, con objetivos articulares absolutos y un horizonte de acción de 30 pasos. El VLM del modelo base permanece congelado durante el ajuste fino y solo se entrena el cabezal de acción. Es relevante como ejemplo de pipeline real2sim para manipulación robótica con un modelo fundacional de visión-lenguaje-acción, aunque su alcance es muy acotado: una única tarea, un único brazo y un entorno simulado.

El repositorio ocupa 42,9 GB en safetensors y no incluye pipeline declarado, licencia ni idiomas especificados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (visión-lenguaje-acción, VLM congelado + cabezal de acción) |
| Parametros totales | 3.000 millones (modelo base nvidia/GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Espacio de estado/acción | joint27 (7 articulaciones de brazo + 20 de mano), objetivos absolutos |
| Horizonte de acción | 30 pasos |
| Cámaras | cabeza + muñeca activa (render Isaac DR) |
| Pasos de entrenamiento | 50.000 (checkpoint cada 10.000, semilla 42) |
| Tamaño del repositorio | 42,9 GB |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T N1.7 (3B), un modelo fundacional visión-lenguaje-acción que combina un VLM con un cabezal de acción para generar trayectorias articulares. En este ajuste fino el VLM se mantiene congelado y se entrena únicamente el cabezal de acción con `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y un `modality.json` añadido a los metadatos del dataset. Hiperparámetros: `lr=1e-4`, `batch=32`, horizonte de acción 30, 50.000 pasos, semilla 42, entrenado en una única NVIDIA B200.

Los datos provienen de un pipeline real2sim: 12 episodios de teleoperación real del 12-09 se reproducen en un modelo MuJoCo (`posco_square_round_tray_tp_real2sim_isaacphys_dr_v6`) con los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`), se reejecutan en Isaac Sim PhysX para obtener estados y poses de objetos, y se renderizan en Isaac Lab con domain randomization. La acción es idéntica a la de los datos MuJoCo v6. Se añaden los episodios redondos de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, `real_episode`) y se reservan 10 layouts reales por tarea como conjunto de evaluación.

## Capacidades

- Ejecución de una única tarea de manipulación: trasladar un saggar redondo con brazo y mano izquierdos a una bandeja izquierda.
- Control articular de 27 grados de libertad (7 de brazo + 20 de mano) mediante objetivos articulares absolutos.
- Planificación de acciones con horizonte de 30 pasos, con re-planificación periódica.
- Percepción visual multimodal con dos cámaras: cabeza y muñeca activa.
- Generalización limitada a variaciones de layout y apariencia cubiertas por el domain randomization del render Isaac Lab.
- No se documentan capacidades de tool calling, agentes, diálogo multilingüe ni modos de razonamiento explícito.

## Casos de uso

- Automatización de clasificación de piezas en línea de producción: el modelo se usa como política de control para trasladar saggars redondos desde la posición de recogida hasta la bandeja de salida con el brazo izquierdo, aprovechando el horizonte de 30 pasos para trayectorias suaves.
- Validación de pipelines real2sim antes de desplegar en hardware: los 10 layouts reales reservados permiten medir la brecha sim-real del modelo antes de transferirlo a un robot físico con las mismas 27 articulaciones.
- Prototipado de control articular en MuJoCo/Isaac Sim: el checkpoint se integra en el bucle de simulación para comprobar estabilidad de objetivos articulares absolutos y comportamiento del cabezal de acción.
- Generación de datos sintéticos etiquetados: al ejecutar la política bajo domain randomization se obtienen trayectorias etiquetadas adicionales que pueden reutilizarse para ajustar variantes del modelo.
- Estudio de ablaciones de configuración: el nombre del checkpoint (`tp` vs `mp` vs `grp`) sugiere comparativas entre modos de entrenamiento; sirve como referencia base en experimentos de ajuste fino de GR00T N1.7.
- Evaluación de robustez frente a variaciones de layout: los layouts v6 y el domain randomization permiten medir la degradación de la política cuando cambian posiciones de bandejas y del saggar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 42,9 GB en safetensors, lo que orienta a un despliegue en GPU de gama alta (A100/H100 de 80 GB) si se carga el checkpoint completo en precisión nativa.
- GPU recomendadas: NVIDIA B200 (usada en entrenamiento); para inferencia se requiere al menos una GPU con memoria suficiente para el modelo base de 3B más el cabezal de acción, aunque no se especifica el mínimo.
- Cabe en GPU de consumo: no disponible; no se documenta cuantización ni versión GGUF.
- Opciones de despliegue: no se documentan en la información disponible; el modelo está en safetensors y depende del runtime de GR00T N1.7.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-tp-isaacphys-round-joint27-50k | 3B (base GR00T N1.7) | no disponible | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | no disponible en esta ficha | Hugging Face (modelo base) |
| Otras políticas de una tarea basadas en GR00T N1.7 | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros checkpoints comparables en la información proporcionada.

## Limitaciones y advertencias

- Alcance muy restringido: una única tarea, un único brazo (izquierdo) y un único tipo de objeto (saggar redondo); no es un modelo generalista.
- Entrenado íntegramente sobre datos real2sim con render Isaac Lab; la brecha sim-real no está cuantificada en la información disponible.
- El VLM está congelado: no se ha adaptado la comprensión visual ni el lenguaje a la tarea, lo que limita la generalización a objetos o instrucciones nuevas.
- Licencia no especificada en la información disponible; antes de uso comercial hay que verificar la licencia del modelo base nvidia/GR00T-N1.7-3B y la del propio repositorio.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de validación por terceros ni de despliegue en producción.
- No se documentan cuantizaciones, requisitos mínimos de hardware ni latencias, lo que dificulta planificar un despliegue en tiempo real.
- Riesgo de sobreajuste a los layouts v6 y a las condiciones de render de Isaac Lab; el rendimiento en escenas reales con iluminación o cámaras distintas no está medido.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-tp-isaacphys-round-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
