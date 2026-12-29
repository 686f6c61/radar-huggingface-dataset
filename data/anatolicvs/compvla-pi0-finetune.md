# anatolicvs/compvla-pi0-finetune

## Resumen
CompVLA-pi0-finetune es un conjunto de cuatro políticas de visión-lenguaje-acción (VLA) para robótica de manipulación con control de cumplimiento variable, publicadas por el usuario anatolicvs en Hugging Face. Cada política parte de los pesos de `lerobot/pi0_base` y se ajusta mediante aprendizaje por imitación sobre 100 demostraciones por tarea del conjunto de datos de CompVLA (Kim et al., 2026), produciendo como salida tanto la trayectoria de movimiento como la rigidez del brazo robótico para esa trayectoria.

El modelo aborda la manipulación rica en contacto (contact-rich manipulation), donde la rigidez fija del brazo es una limitación: las políticas CompVLA generan una acción de 25 pasos con 26 valores cada una, incluyendo información de cumplimiento (stiffness). Las cuatro tareas son Dispense (pulsar el botón de un dispensador de vasos), Erase (borrar una pizarra con borrador), Pivot (volcar una caja negra hacia una caja verde) y PnP (pick-and-place de un cubo rojo sobre un cubo amarillo), ejecutadas sobre un robot Franka.

Es relevante para investigadores en robótica e imitation learning porque reproduce el método de CompVLA a escala completa (100 000 pasos por tarea, bfloat16, 4,08 mil millones de parámetros) y publica métricas de fuerza y velocidad lineal en episodios retenidos, con su configuración de entrenamiento y datos de validación. El repositorio ocupa 32,7 GB y se distribuye bajo licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de visión-lenguaje-acción (compvla) basada en pi0, con flow matching y acción con cumplimiento variable |
| Parametros totales | 4,08 mil millones (bfloat16, 8,17 GB por tarea) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (entrada: 3 imágenes de 480x640, estado de 13 números e instrucción; salida: chunk de 25 acciones de 26 números) |
| Tipos de cuantizacion | bfloat16 (pesos almacenados); no disponible la lista de cuantizaciones soportadas por la librería |
| Idiomas soportados | Inglés (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (model.safetensors) con configuración JSON y procesadores de LeRobot |

## Arquitectura y entrenamiento
Se trata de una política híbrida de visión-lenguaje-acción: recibe tres imágenes de cámara (480x640), un vector de estado de 13 números y una instrucción en lenguaje natural, y genera un bloque de 25 acciones, cada una con 26 números que combinan el movimiento y la rigidez del brazo. La arquitectura base es `lerobot/pi0_base`, y el ajuste sigue el método CompVLA (Kim et al., 2026), que añade un experto de cumplimiento para manipulación rica en contacto. El modelo emplea flow matching como paradigma de generación de acciones.

El entrenamiento se realizó con el código oficial `compvla/CompVLA` (commit `8393e22`, licencia Apache-2.0) sobre las 100 primeras demostraciones de cada tarea: 400 episodios y 100 492 fotogramas en total. El conjunto retenido consta de 42 episodios y 10 462 fotogramas que no se leyeron durante el entrenamiento. Cada tarea se entrenó 100 000 pasos con batch size 32, semilla 1000, optimizador AdamW con learning rate pico de 2,5e-05 y decaimiento coseno hasta 2,5e-06, en una NVIDIA H200 durante 92,1-92,7 horas por tarea. Los datos provienen del conjunto de CompVLA de Kim et al. (2026), publicado con licencia CC BY 4.0.

## Capacidades
- Generación de acciones robóticas de manipulación a partir de instrucciones en lenguaje natural y cámaras externas.
- Predicción de trayectorias con control de cumplimiento variable: además del movimiento, emite la rigidez del brazo para cada acción.
- Aprendizaje por imitación (imitation learning) entrenado específicamente para cuatro tareas: Dispense, Erase, Pivot y PnP.
- Manipulación rica en contacto: las métricas de error de fuerza evaluadas en el conjunto retenido miden la capacidad del modelo para predecir fuerzas de contacto.
- Ejecución sobre el robot Franka mediante la librería LeRobot.
- Entrada multimodal compuesta por 3 cámaras de 480x640, estado de 13 números e instrucción textual.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades de chat general: no disponible (el modelo es una política robótica, no un modelo conversacional).

## Casos de uso
- Investigación en manipulación rica en contacto: el modelo sirve como referencia reproducible para validar métodos de control de cumplimiento variable en tareas donde la fuerza de contacto importa, con métricas de error de fuerza y velocidad lineal publicadas en episodios retenidos.
- Automatización de tareas de dispensación en laboratorio: la política Dispense pulsa el botón de un dispensador de vasos; la salida de 25 acciones con rigidez permite integrarla en un bucle de control a baja frecuencia y ajustar el cumplimiento al contactar con el botón (error de fuerza de 1,378 N en el conjunto retenido).
- Robots de pick-and-place industriales o de laboratorio: la política PnP (cubo rojo sobre cubo amarillo) obtuvo el menor error de fuerza de las cuatro tareas (0,056 N) y un error de velocidad lineal de 31,9 mm/s, lo que la hace adecuada para apilado preciso con control de contacto.
- Tareas de borrado o limpieza sobre superficies: la política Erase (borrar una pizarra) demuestra control de presión sobre una superficie, potencialmente reutilizable en aplicaciones de pulido o limpieza robotizada tras un nuevo ajuste.
- Volteo o reposicionamiento de objetos: la política Pivot (volcar una caja negra hacia una caja verde) muestra capacidades de manipulación con fuerzas laterales aplicadas a objetos rígidos, relevantes en ensamblaje y clasificación.
- Generación de datos y entrenamiento de políticas con LeRobot: el repositorio incluye los procesadores de entrada y salida, las estadísticas de normalización y la configuración de entrenamiento de cada tarea, lo que permite continuar el ajuste o adaptar las políticas a nuevos robots y tareas.
- Evaluación reproducible en entornos de simulación o laboratorio: los archivos `open_loop_full_<Task>.json` y las muestras retenidas en formato NPZ permiten reproducir la evaluación de bucle abierto sobre 10 puntos de control por tarea.

## Benchmarks y rendimiento
Los datos siguientes provienen del `model-index` y de la model card del autor (resultados no verificados por un tercero). La tarea evaluada es predicción de acciones en bucle abierto (Open-loop action prediction) sobre el conjunto `anatolicvs/compvla-heldout-lerobot`.

| Tarea | Error de fuerza (N) | Error de velocidad lineal (mm/s) |
|---|---:|---:|
| Dispense | 1,378 | 30,3 |
| Erase | 2,211 | 46,7 |
| Pivot | 0,658 | 51,4 |
| PnP | 0,056 | 31,9 |

La model card añade información parcial adicional para las tareas Dispense, Erase y Pivot: error de fuerza tras 10 000 pasos (1,437 N, 2,243 N), error de la fila "sin contacto" (2,847 N, 4,508 N), error de la acción media (3,656 N, 4,840 N) y error de la episodio de entrenamiento (0,256 N, 0,272 N). El número de episodios retenidos es de 11 en Dispense, 7 en Erase y no disponible para Pivot y PnP en la información proporcionada.

## Requisitos de hardware
- VRAM estimada: cada política pesa 8,17 GB en bfloat16 (4,08 mil millones de parámetros), por lo que en bfloat16 se necesitan al menos unos 16-20 GB de VRAM para la inferencia, considerando las tres cámaras de entrada y el estado. No se dispone de cifras oficiales de consumo.
- GPU recomendadas: la model card indica una NVIDIA H200 para el entrenamiento de cada tarea. Para inferencia se espera compatibilidad con GPU de centro de datos (A100, H100, H200), pero no hay requisitos oficiales publicados para inferencia.
- GPU de consumo: no disponible de forma oficial; por tamaño de pesos, una GPU con 24 GB o más podría alojar una política en bfloat16, pero no se ha verificado su rendimiento.
- Opciones de despliegue: la librería LeRobot (`CompVLAPolicy.from_pretrained` y `make_pre_post_processors`) es la vía documentada para cargar pesos, configuración y procesadores. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El único dato de tiempo es el de entrenamiento (3,3 s por paso en H200).

## Comparativa con modelos similares
No se dispone de datos comparativos de otros modelos publicados en la información proporcionada. A continuación se comparan únicamente los cuatro ajustes de este repositorio entre sí.

| Modelo | Parámetros | Contexto | Error de fuerza retenido (N) | Error de velocidad retenido (mm/s) | Licencia |
|---|---|---:|---:|---:|---|
| Dispense | 4,08 mil millones | No disponible | 1,378 | 30,3 | Gemma |
| Erase | 4,08 mil millones | No disponible | 2,211 | 46,7 | Gemma |
| Pivot | 4,08 mil millones | No disponible | 0,658 | 51,4 | Gemma |
| PnP | 4,08 mil millones | No disponible | 0,056 | 31,9 | Gemma |

Modelo base de referencia: `lerobot/pi0_base`, también bajo licencia Gemma; no se han proporcionado métricas comparativas del modelo base sin ajustar.

## Limitaciones y advertencias
- Licencia Gemma Terms of Use: existen restricciones y obligaciones de uso comercial y distribución que deben revisarse antes de implantar el modelo en producción; el repositorio incluye `NOTICE` y `GEMMA_TERMS_OF_USE.md`.
- El modelo solo admite instrucciones en inglés (`language: en`).
- Las políticas están especializadas en cuatro tareas concretas sobre un robot Franka; no son agentes conversacionales generales ni modelos de propósito general.
- Los resultados de los benchmarks son declarados por el autor y marcados como no verificados (`verified: false`).
- Riesgo de alucinación en el sentido de predicciones de acción poco realistas fuera de la distribución de las demostraciones de entrenamiento; no se han publicado pruebas en entornos no vistos ni de evaluación en bucle cerrado sobre el robot físico.
- No se dispone de información sobre sesgos, robustez ante variaciones de iluminación, cambios de cámara o generalización entre tareas.
- La licencia del código de entrenamiento (`compvla/CompVLA`, Apache-2.0) y la de los datos (CC BY 4.0) son distintas de la licencia de los pesos (Gemma), lo que conviene tener en cuenta al redistribuir.
- La información de la model card está parcialmente truncada en la sección de resultados de la tarea PnP.

## Enlaces
- Hugging Face: https://huggingface.co/anatolicvs/compvla-pi0-finetune
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Conjunto de datos de evaluación: https://huggingface.co/datasets/anatolicvs/compvla-heldout-lerobot
- Página del proyecto CompVLA: https://compvla.github.io
- Código de entrenamiento CompVLA: repositorio `compvla/CompVLA`, commit `8393e22` (Apache-2.0)
- Artículo: "CompVLA: A Variable Compliance Vision-Language-Action Model for Contact-rich Manipulation", arXiv 2609.23614
- Librería LeRobot: no disponible URL específica en la información proporcionada
