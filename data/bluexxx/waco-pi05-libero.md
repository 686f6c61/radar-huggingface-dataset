# Bluexxx/WACO-pi05-LIBERO

## Resumen

WACO-pi05-LIBERO es un checkpoint de política visión-lenguaje-acción (VLA) para robótica manipulativa, desarrollado por Wenhao Li y colaboradores de la Shandong University, el Shenzhen Loop Area Institute, el Harbin Institute of Technology (Shenzhen) y la Xidian University. El modelo implementa WACO (world-anchored canonicalization), una técnica presentada en el artículo "Towards Pose-Robust Few-Shot Vision-Language-Action Models" que corrige el desplazamiento de cámara y base del robot en tiempo de ejecución mediante una única imagen RGB-D.

El problema que aborda es concreto: los modelos VLA ajustados con pocos ejemplos asumen que la cámara y la base del robot permanecen exactamente donde estaban durante la recolección de datos. WACO estima ambos desplazamientos usando el brazo (colocado por cinemática directa) como diana de calibración métrica y la escena estática como ancla del mundo, canoniza la imagen al punto de vista de calibración y ajusta el estado, la acción y la pose inicial al marco de referencia de calibración.

El checkpoint se construye sobre π0.5 (implementación de LeRobot, tipo `pi05`) sin modificar la arquitectura: no añade tokens, cabezas ni parámetros. Parte del checkpoint público `lerobot/pi05_libero_finetuned` y se afina con las demostraciones públicas de LIBERO. Cuenta con 4.143.404.816 parámetros en bf16 y un repositorio de 9,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 (vision-language-action) implementada en LeRobot, tipo `pi05`; sin modificaciones estructurales respecto al modelo base |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Gemma terms of use (hereda del modelo base); el código del proyecto WACO es Apache-2.0 |
| Formato de pesos | safetensors (bf16), config.json, ficheros de pre/post-procesador con estadísticas de normalización y train_config.json |

## Arquitectura y entrenamiento

El modelo es una política VLA π0.5 tal como la implementa LeRobot, sin cambios en tokens, cabezas ni parámetros. Recibe como entrada una imagen de tercera persona (`observation.images.image`) y una imagen de muñeca (`observation.images.image2`) a 256 × 256, un estado de 8 dimensiones (`observation.state`: pose del efector final en el marco de la base y apertura de la pinza) y la instrucción de tarea. Produce deltas de efector final de 7 dimensiones con `n_action_steps = 10`.

El entrenamiento parte de `lerobot/pi05_libero_finetuned` y usa las demostraciones públicas de LIBERO sin modificar (una pose de cámara, una pose de base; sin datos perturbados). El ajuste error-aware se ejecuta durante 10.000 pasos con 300 pasos de calentamiento, batch global de 32, learning rate de 2,5e-5 con decaimiento coseno hasta 2,5e-6, todos los pesos entrenables salvo el embedding de vocabulario, en bf16. La aumentación se aplica dentro del dataset con p_rt = p_s = 0,5: reproyección de ida y vuelta hacia una cámara virtual aleatoria (hasta 12 cm y 12° por eje) y de vuelta con un desplazamiento perturbado según el modelo de error del estimador (8 mm y 0,6°), renderizado como el canal de imagen del runtime en LIBERO-Plus (warp inverso, píxeles no vistos tomados de la referencia de espacio de trabajo vacío), además de ruido estructurado de estado (error de desplazamiento planar de base, 8 mm y 0,6°). Las etiquetas de acción no se modifican.

La innovación clave es la canonización anclada al mundo: el estimador recupera el desplazamiento de cámara y base a partir de un único frame RGB-D y el runtime canoniza la imagen de tercera persona antes de que llegue a la política. El ajuste fino entrena la política bajo los artefactos de su propio estimador, de modo que el modelo aprende a operar con las imperfecciones de la calibración en lugar de asumir un entorno perfecto.

## Capacidades

- Control robótico manipulativo de efector final a partir de instrucciones en lenguaje natural, con salida de deltas de 7 dimensiones.
- Fusión de percepción visual multi-cámara: imagen de tercera persona e imagen de muñeca a 256 × 256.
- Robustez a desplazamientos de cámara y de base del robot en tiempo de ejecución mediante canonización world-anchored.
- Ajuste few-shot sobre demostraciones públicas sin necesidad de datos perturbados de entrenamiento.
- Operación con estado propioceptivo de 8 dimensiones (pose del efector final y apertura de pinza).
- Ejecución de tareas del benchmark LIBERO-Plus en la pista de cámara.
- Integración con el ecosistema LeRobot mediante `PI05Policy.from_pretrained`.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento explícito.

## Casos de uso

- Manipulación robótica en entornos con cámara reposicionada: el runtime de WACO estima el desplazamiento de cámara al reiniciar y canoniza la imagen, permitiendo que la política opere aunque la cámara no esté en la pose original de recolección.
- Despliegue en bases móviles o mesas reconfigurables: la canonización del estado, la acción y la pose inicial al marco de calibración permite reutilizar el checkpoint cuando la base del robot se ha movido respecto a la posición de entrenamiento.
- Investigación en robustez de políticas VLA: sirve como referencia reproducible para estudiar el efecto de perturbaciones de pose en modelos few-shot, con código y dataset públicos.
- Evaluación comparativa en LIBERO-Plus: el checkpoint reproduce la fila "WACO (error-aware fine-tuning + runtime)" de la tabla del artículo con el runtime oficial.
- Prototipado en laboratorio con LeRobot: la carga directa mediante `PI05Policy` y los scripts de evaluación facilitan integrar la política en pipelines experimentales existentes.
- Benchmarking de estimadores de calibración: al depender de un estimador RGB-D con modelo de error conocido (8 mm, 0,6°), permite evaluar la sensibilidad de la política a la precisión de la calibración.
- Docencia y reproducción de resultados: los scripts `install_plugin.sh`, `download_assets.sh` y `eval_liberoplus_camera.sh` permiten replicar las cifras publicadas con semilla 0.

## Benchmarks y rendimiento

Resultados en la pista de cámara de LIBERO-Plus (1.599 tareas, un episodio cada una), tasa de éxito en %. *Released*: prompts del benchmark que añaden los parámetros de la variante; *corrected*: instrucción propia de la tarea. Semilla de evaluación 0 / media sobre tres semillas.

| Metodo | Datos perturbados | Released | Corrected |
|---|---|---|---|
| π0.5 checkpoint público | – | 62,5 | 63,8 |
| + runtime WACO (sin entrenamiento) | – | 89,4 / 88,0 | 88,1 / 87,7 |
| WACO (fine-tuning error-aware + runtime) — este checkpoint | – | 93,7 / 92,4 | 93,7 / 92,0 |

Las cifras de este checkpoint se obtienen con el runtime de WACO, que estima el desplazamiento de cámara al reiniciar y canoniza la imagen de tercera persona antes de que llegue a la política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint pesa 9,4 GB en bf16 y el repositorio incluye pesos, configuración y estadísticas de normalización.
- GPU recomendadas: no disponible. El modelo base π0.5 de LeRobot requiere típicamente GPUs con suficiente memoria para cargar 4,14 mil millones de parámetros en bf16, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot 0.6.1 con extras `[pi,libero]`, junto con el runtime de WACO del repositorio de código; requiere `opencv-python-headless` y los bundles de calibración descargados con `download_assets.sh`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LIBERO-Plus (camera, released) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WACO-pi05-LIBERO | 4.143.404.816 | no disponible | 93,7 / 92,4 | Gemma terms of use | Hugging Face (92 descargas) |
| π0.5 checkpoint público (`lerobot/pi05_libero_finetuned`) | no disponible | no disponible | 62,5 | Gemma terms of use | Hugging Face |
| π0.5 + runtime WACO (sin entrenamiento) | no disponible | no disponible | 89,4 / 88,0 | Gemma terms of use | Requiere runtime WACO |

No se dispone de datos de otros modelos VLA comparables (por ejemplo, OpenVLA o RT-2) en la información proporcionada.

## Limitaciones y advertencias

- Las cifras de rendimiento solo son reproducibles con el runtime de WACO activo; sin él, el checkpoint no alcanza los resultados publicados.
- El modelo está especializado en el benchmark LIBERO y en la pista de cámara de LIBERO-Plus; no se documenta su generalización a otras plataformas robóticas o tareas fuera de ese dominio.
- El estimador de calibración tiene un modelo de error de 8 mm y 0,6°; precisiones peores pueden degradar el rendimiento de forma no caracterizada.
- La licencia es Gemma terms of use, heredada del modelo base; el uso comercial está sujeto a dichos términos y no es una licencia permisiva tipo Apache o MIT.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas; al ser un modelo de control robótico, los riesgos se refieren a la ejecución física de acciones.
- El repositorio tiene un uso muy bajo (92 descargas, 1 like) y fue creado en noviembre de 2026; no hay evidencia de validación independiente más allá de las cifras del artículo.
- No se especifican requisitos de hardware, latencias ni opciones de cuantización, lo que dificulta planificar un despliegue en producción.
- El modelo no añade capacidades de tool calling, agentes ni razonamiento multi-paso; su ámbito es exclusivamente el control manipulativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bluexxx/WACO-pi05-LIBERO
- Artículo (arXiv): https://arxiv.org/abs/2611.24360
- Página del proyecto: https://peacelwh.github.io/WACO/
- Código: https://github.com/peacelwh/WACO
- Dataset LIBERO-PoseShift: https://huggingface.co/datasets/Bluexxx/LIBERO-PoseShift
- Dataset LIBERO: https://huggingface.co/datasets/lerobot/libero
- Modelo base: https://huggingface.co/lerobot/pi05_libero_finetuned
