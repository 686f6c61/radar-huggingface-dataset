# eainx/dynamicdex9-fastwam

## Resumen

DynamicDex-9 Fast-WAM es una política robótica de manipulación diestra entrenada por el usuario eainx (no se dispone de información sobre la organización) sobre el benchmark DynamicDex. Se trata de un modelo multi-tarea único que cubre nueve tareas de manipulación dinámica en el simulador MuJoCo con un robot Franka FR3 equipado con una mano Inspire RH56DFX, en configuración de uno o dos brazos. El checkpoint publicado corresponde al paso 87.500 de entrenamiento y no ha sido evaluado todavía en el benchmark, por lo que no se reportan tasas de éxito.

La arquitectura subyacente es Fast-WAM, una política de LeRobot que combina un modelo de difusión de vídeo Wan2.2-TI2V-5B (DiT) con un experto de acción y un codificador de texto UMT5-XXL congelado para condicionamiento por lenguaje. El modelo tiene 6.020.823.258 parámetros y se distribuye en formato safetensors con licencia Apache 2.0.

Su relevancia radica en que ejemplifica el patrón actual de reutilizar modelos generativos de vídeo de gran escala como base para políticas robóticas, con condicionamiento multimodal (tres cámaras RGB más estado articular) y horizonte de acción corto (32 pasos, 0,64 s a 50 Hz). Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fast-WAM: DiT de difusión de vídeo Wan2.2-TI2V-5B + experto de acción, condicionado por texto (UMT5-XXL congelado) |
| Parametros totales | 6.020.823.258 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de vídeo de 33 frames; horizonte de acción 32 pasos) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (condicionamiento por lenguaje vía UMT5-XXL) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

Fast-WAM es una política visuomotora que parte de un modelo de difusión de vídeo Wan2.2-TI2V-5B (transformer DiT) y le añade un experto de acción. El modelo es multi-tarea y condicionado por lenguaje: las instrucciones se codifican con UMT5-XXL, que permanece congelado durante el ajuste. La entrada visual son tres cámaras RGB a 180x320 (`cam_ego`, `cam_wrist_left`, `cam_wrist_right`), redimensionadas a 224x224 y concatenadas horizontalmente a 224x672; la cámara `cam_third` no se utiliza. La observación incluye además `observation.state` con 26 posiciones articulares y la salida son 26 objetivos absolutos de posición articular, con un diseño bimanual fijo (brazo izquierdo FR3, brazo derecho FR3, mano izquierda Inspire, mano derecha Inspire); en tareas de un solo brazo el izquierdo permanece quieto.

El entrenamiento se realizó con LeRobot (commit `56d1c5b18`) partiendo de `lerobot/fastwam_base`, con batch de 32 durante 87.500 pasos (2.800.000 muestras, unas 3,0 épocas) sobre 2.700 demostraciones scriptadas (300 por tarea, 929.443 frames a 50 Hz). Se usó AdamW con lr 1e-4 constante y weight decay 0,01, sobre 2x H200 con DDP y 16 muestras por GPU. El horizonte de acción es de 32 pasos (0,64 s a 50 Hz), con `n_action_steps` de 16 por defecto, y una ratio acción/vídeo de 4 (33 frames de vídeo).

## Capacidades

- Manipulación diestra multi-tarea: nueve tareas del benchmark DynamicDex con un único conjunto de pesos (AMR tote pick, basketball bounce pass, conveyor pick, cricket catch, hockey redirect, hoist jig, lazy susan pick, sweep ball, tongs sausage).
- Control bimanual con manos diestras de múltiples dedos (Inspire RH56DFX), con 26 dimensiones de acción articular absoluta.
- Condicionamiento por lenguaje: acepta instrucciones en texto a través del codificador UMT5-XXL congelado.
- Percepción multimodal: fusión de estado proprioceptivo (26 articulaciones) y tres vistas RGB (ego y dos muñecas).
- Razonamiento visuomotor de corto horizonte: predicción de secuencias de acción de hasta 32 pasos con ejecución por bloques de 16.
- Ejecución en simulación MuJoCo con robot Franka FR3; no se documenta soporte de tool calling, agentes ni otras capacidades de lenguaje general.

## Casos de uso

- Investigación en manipulación dinámica: servir de línea base reproducible para comparar políticas sobre el benchmark DynamicDex, dado que el checkpoint y los nueve datasets están publicados.
- Reutilización como inicialización: al partir de `lerobot/fastwam_base` y estar multi-tarea, puede ajustarse con pocas demostraciones para nuevas tareas de picking o lanzamiento en MuJoCo.
- Estudio de políticas basadas en difusión de vídeo: permite analizar cómo un DiT de vídeo de 5B parámetros se adapta a control motor con un experto de acción.
- Evaluación de condicionamiento por lenguaje en robótica: útil para medir la influencia de instrucciones textuales en tareas con objetos y metas distintas (recoger, lanzar, redirigir, barrer).
- Prototipado de control bimanual con manos diestras: el layout de 26 articulaciones y el diseño bimanual fijo facilitan experimentos con dos brazos y dos manos.
- Generación de datos sintéticos de trayectorias: las predicciones de horizonte 32 pueden usarse para estudiar planificación de movimiento a corto plazo en entornos dinámicos simulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el modelo no ha sido evaluado y que no se reportan tasas de éxito en el benchmark DynamicDex.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 6.020.823.258 parámetros en safetensors (repo de 12,0 GB), la inferencia en precisión completa requiere del orden de 12 GB solo para pesos, más activaciones del DiT de vídeo y del experto de acción; en fp16/bf16 el peso ronda los 12 GB y el consumo total probablemente supere los 24 GB, aunque no hay cifras publicadas.
- GPU recomendadas: el entrenamiento se hizo con 2x H200; para inferencia se recomienda al menos una GPU de 24-48 GB (A100, L40S, H100) si se mantiene precisión completa.
- GPU de consumo: no se confirma que quepa en RTX 4090 (24 GB) en precisión completa; requeriría cuantización, para la que no se documentan formatos.
- Opciones de despliegue: LeRobot (`get_policy_class("fastwam").from_pretrained(...)`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, al ser una política robótica y no un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DynamicDex-9 Fast-WAM | 6.020.823.258 | vídeo 33 frames; acción 32 pasos | 9 (multi-tarea) | Apache 2.0 | Hugging Face (LeRobot) |
| lerobot/fastwam_base | no disponible | no disponible | base general | no disponible | Hugging Face (LeRobot) |
| Otras políticas del benchmark DynamicDex | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo no evaluado: no hay tasas de éxito publicadas, por lo que se desconoce su rendimiento real en el benchmark.
- Solo simulación: entrenado en MuJoCo con Franka FR3 e Inspire RH56DFX; no se documenta transferencia a hardware real.
- Layout bimanual fijo: todas las tareas usan 26 articulaciones con disposición fija; en tareas de un brazo el izquierdo queda inmóvil, lo que limita la reutilización fuera de ese esquema.
- Entrada visual restringida: tres cámaras concretas a 180x320 (`cam_ego`, `cam_wrist_left`, `cam_wrist_right`); no usa `cam_third`, lo que puede degradar el rendimiento con otras configuraciones de sensores.
- Horizonte corto: 32 pasos de acción (0,64 s a 50 Hz), insuficiente para planificación de largo plazo sin un bucle de control externo.
- Condicionamiento por lenguaje con codificador congelado: no se ha ajustado UMT5-XXL, por lo que la sensibilidad a instrucciones fuera del dominio de entrenamiento es incierta.
- Datos scriptados: las 2.700 demostraciones son generadas por script, lo que puede limitar la diversidad y la robustez ante variaciones no modeladas.
- Sesgos y alucinación: no se documentan sesgos específicos; en robótica el riesgo equivalente es la ejecución de acciones no válidas o inseguras, agravado por la ausencia de evaluación.
- Licencia Apache 2.0: permite uso comercial, pero la falta de evaluación y de garantías desaconseja su uso en producción sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eainx/dynamicdex9-fastwam
- Dataset AMR tote pick: https://huggingface.co/datasets/eainx/dynamicdex-amr-tote-pick
- Dataset basketball bounce pass: https://huggingface.co/datasets/eainx/dynamicdex-basketball-bounce-pass
- Dataset conveyor pick: https://huggingface.co/datasets/eainx/dynamicdex-conveyor-pick
- Dataset cricket catch: https://huggingface.co/datasets/eainx/dynamicdex-cricket-catch
- Dataset hockey redirect: https://huggingface.co/datasets/eainx/dynamicdex-hockey-redirect
- Dataset hoist jig: https://huggingface.co/datasets/eainx/dynamicdex-hoist-jig
- Dataset lazy susan pick: https://huggingface.co/datasets/eainx/dynamicdex-lazy-susan-pick
- Dataset sweep ball: https://huggingface.co/datasets/eainx/dynamicdex-sweep-ball
- Dataset tongs sausage: https://huggingface.co/datasets/eainx/dynamicdex-tongs-sausage
- LeRobot: https://github.com/huggingface/lerobot
- Modelo base: https://huggingface.co/lerobot/fastwam_base
