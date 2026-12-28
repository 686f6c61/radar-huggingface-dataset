# moxin-org/ImageWAM-Qwen-Image-2.1-Unitree-G1

## Resumen

ImageWAM-Qwen-Image-2.1-Unitree-G1 es una política robótica bimanual ("dual-arm policy") desarrollada por el equipo de robótica de Moxin sobre la arquitectura ImageWAM, un world-action model que predice acciones futuras y, opcionalmente, el siguiente fotograma a partir de imágenes, instrucción textual y estado propioceptivo. Está construida como un ajuste fino del modelo de generación de imagen Qwen-Image-2.1 y se ha entrenado para el robot humanoide bimanual Unitree G1 sobre cuatro tareas del conjunto de datos LGG100 (drawer, biomanual, simple-pick, Stack-the-cubes).

El modelo consume tres cámaras RGB del G1 (cabeza izquierda y ambas muñecas) empaquetadas en una única imagen de 288 × 256, un estado propioceptivo de 16 valores (7 articulaciones por brazo más dos pinzas Dex1) y una instrucción de tarea en lenguaje natural, y produce un bloque de 16 acciones futuras a 30 Hz junto con un fotograma predicho a t+16. Se trata de un release de investigación y evaluación (licencia qwen-research), con evaluación exclusivamente offline: error absoluto medio de 0,0206 radianes en articulaciones de brazo sobre 316 muestras de cuatro episodios reservados, sin medición de éxito en bucle cerrado sobre hardware físico.

Su relevancia radica en dos puntos: demuestra que un modelo de difusión de imagen de gran escala (Qwen-Image-2.1, artefacto de 15,92 GB en el checkpoint final) puede reutilizarse como backbone de predicción de acciones robóticas mediante la interfaz ImageWAM, y publica el pipeline completo (código de entrenamiento, evaluación offline, estadísticas de normalización, características de texto precalculadas y checksums de la revisión fuente) para que otros grupos reproduzcan o adapten el enfoque a otros robots o tareas.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ImageWAM sobre backbone Qwen-Image-2.1 (transformer de difusión de imagen) con codificador propioceptivo; mezcla de transformers y codificador de estado |
| Parámetros totales | No disponible (el checkpoint final `step_027950.pt` ocupa 15,92 GB; el repo suma 15,9 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 posiciones de texto/instrucción (4.096 dimensiones por posición); bloque de salida de 16 acciones y predicción de fotograma a t+16 |
| Tipos de cuantización | No disponible (se publica checkpoint PyTorch en precisión nativa; las características de texto están en bfloat16) |
| Idiomas soportados | No disponibles (la instrucción se procesa con la plantilla de chat texto-a-imagen de Qwen-Image-2.1 sin mensaje de sistema) |
| Licencia | `qwen-research` (etiqueta `license: other`) |
| Formato de pesos | PyTorch (`.pt`, checkpoint `checkpoints/weights/step_027950.pt`, 15,92 GB) |

## Arquitectura y entrenamiento

El modelo hereda de ImageWAM la formulación de world-action model: en cada paso de control (30 Hz, la frecuencia de los datos), una imagen compuesta de 288 × 256 —tres cámaras RGB de 480 × 640 reescaladas y dispuestas en mosaico según el layout compacto de RoboTwin: `cam_left_high` en una tesela de 192 × 256 arriba, `cam_left_wrist` y `cam_right_wrist` en teselas de 96 × 128 abajo— se codifica con el VAE de Qwen-Image-2.1. El estado propioceptivo de 16 valores (7 articulaciones por brazo en radianes más las dos pinzas Dex1) se normaliza con z-score usando `dataset_stats.json` y se proyecta a un único token colocado inmediatamente después de los tokens válidos de texto. La instrucción se envuelve en la plantilla "A video recorded from a robot's point of view executing the following instruction: {task}" y se codifica con la última capa del decodificador de Qwen3-VL antes de la normalización final, con la plantilla de chat texto-a-imagen sin mensaje de sistema; las cuatro tareas de entrenamiento tienen sus características precalculadas en `text_cache/` (nombradas con el SHA-256 de la cadena, 128 posiciones, bfloat16).

La salida es un bloque de acciones `[16, 16]` —16 pasos futuros, 0,53 s a 30 Hz— en valores absolutos de articulación y pinza z-scorados que se desnormalizan con `dataset_stats.json` → `action`, más una rama de vídeo opcional que predice el fotograma de 288 × 256 en t+16. El entrenamiento se realizó sobre cuatro tareas de LGG100 (drawer, biomanual, simple-pick, Stack-the-cubes); el release contiene el checkpoint final en el paso 27.950, y el archivo de entrenamiento fuente incluye cinco checkpoints intermedios. Como nota de sincronización importante: en LGG100 la acción registrada adelanta al estado aproximadamente 3 fotogramas y las cámaras van retrasadas respecto al estado articular unos 3 fotogramas (100 ms), por lo que los despliegues deben conservar esa alineación temporal.

## Capacidades

- Predicción de bloques de acción de 16 pasos (0,53 s a 30 Hz) en espacios de articulación absolutos, para control de brazos y pinzas.
- Control bimanual coordinado: el modelo maneja 7 articulaciones por brazo más dos pinzas Dex1 y tareas que requieren secuencias entre ambos brazos.
- Fusión de tres vistas RGB (cámara de cabeza izquierda y ambas muñecas) con estado propioceptivo en una única pasada.
- Condicionamiento por instrucción en lenguaje natural mediante el codificador de texto de Qwen-Image-2.1.
- Rama de vídeo opcional: predicción del fotograma futuro a t+16 junto con la inferencia de acciones.
- Soporte de varias tareas con un solo checkpoint: las cuatro tareas de LGG100 se resuelven seleccionando la característica de texto correspondiente en `text_cache/`.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento; el modelo está especializado en el dominio robótico descrito.

## Casos de uso

- Manipulación bimanual de apertura y cierre de cajón con recogida de objetos (tarea drawer): el modelo ejecuta el cierre del cajón y la transferencia del cubo morado al interior usando la instrucción textual y las tres cámaras, gracias a que la salida de 16 acciones cubre 0,53 s de movimiento continuo.
- Montaje por apilado de bloques con consigna de color (tarea Stack-the-cubes): la política recibe la instrucción con el orden rojo-azul-amarillo y predice las trayectorias bimanuales para colocar cada bloque sobre el anterior.
- Selección y colocación simple con un solo brazo (tarea simple-pick): útil como caso base de validación de la cadena completa de preprocesado (mosaico de cámaras, z-score de estado, carga de `text_cache/`) antes de pasar a tareas más largas.
- Servicio de mesa con dos objetos y dos receptáculos (tarea biomanual): el modelo gestiona la secuencia de recoger la taza azul y la verde con el brazo más cercano y depositarlas en sus posiciones, un patrón típico de asistencia en hostelería o laboratorio.
- Evaluación offline de políticas robóticas: el propio autor publica la metodología de evaluación offline con error absoluto medio de articulación (0,0206 rad sobre 316 muestras), replicable para comparar variantes de backbone o de datos sin acceso a hardware.
- Investigación en world-action models: el pipeline publicado (código de entrenamiento, `config.yaml`, `dataset_stats.json`, `text_cache/` y checksums de la revisión fuente) permite sustituir el backbone o el robot y medir el efecto de cada cambio.
- Generación de datos sintéticos de vídeo para planificación: la rama de vídeo opcional que predice el fotograma a t+16 puede usarse para inspeccionar qué espera el modelo tras el bloque de acciones, útil en depuración y análisis de fallos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada por el autor es de evaluación offline, no comparable con benchmarks estándar:

| Métrica | Valor | Condiciones |
|---|---|---|
| Error absoluto medio de articulación de brazo | 0,0206 rad | 316 muestras de cuatro episodios reservados, evaluación offline |
| Éxito en bucle cerrado sobre G1 físico | No medido | El informe no incluye esta medición |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el checkpoint final ocupa 15,92 GB en PyTorch, por lo que la inferencia en precisión nativa requiere, como mínimo, una GPU con más de 16 GB de VRAM para los pesos, más la memoria de activaciones del backbone de difusión y del codificador de texto.
- GPU recomendadas: no disponibles en la documentación. Por tamaño del checkpoint, encajan tarjetas de datacenter (A100 40/80 GB, H100) o GPUs de consumo de gama alta con 24 GB o más (RTX 3090, RTX 4090); no se confirma un requisito mínimo oficial.
- Cabe en GPU de consumo: sin dato oficial; por el tamaño del archivo de pesos (15,92 GB) sería viable en RTX 3090/4090 en precisión nativa solo si las activaciones caben en el margen restante, extremo no verificado.
- Opciones de despliegue: no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. El artefacto es un checkpoint PyTorch (`.pt`) con `config.yaml`, y el código de entrenamiento y evaluación está en el repositorio GitHub `luo-jingw/ImageWAMFT`.
- Latencia y throughput: el control está diseñado a 30 Hz (33 ms por paso) con bloques de 16 acciones, pero no se publican mediciones de latencia o throughput reales.
- Consideración temporal para despliegue: en los datos de LGG100 las cámaras van retrasadas ~3 fotogramas (100 ms) respecto al estado articular, y la acción registrada adelanta al estado ~3 fotogramas; cualquier integración debe mantener esa alineación.

## Comparativa con modelos similares

No se dispone de modelos comparables en la información proporcionada: la documentación menciona que el repositorio fuente `JingwuLuo/ImageWAM3backbones` contiene otras variantes de backbone (entre ellas una basada en FLUX.2 con Qwen3-4B y Qwen3-8B), pero no se detallan sus resultados ni especificaciones.

| Modelo | Backbone | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ImageWAM-Qwen-Image-2.1-Unitree-G1 | Qwen-Image-2.1 | No disponible (15,92 GB en `.pt`) | 128 posiciones de texto, 16 acciones de salida | `qwen-research` | Hugging Face (`moxin-org`) |
| Variante FLUX.2 (en repositorio fuente, no divulgada aquí) | FLUX.2 + Qwen3 (4B/8B) | No disponible | 128 posiciones de texto | No disponible | Repositorio `JingwuLuo/ImageWAM3backbones` |

## Limitaciones y advertencias

- Licencia `qwen-research`: restringida a investigación y evaluación, con cláusula "Research and evaluation only". No apta para uso comercial en producción sin autorización expresa.
- Evaluación exclusivamente offline: el éxito en bucle cerrado sobre un Unitree G1 físico no se ha medido en este informe; el valor de 0,0206 rad es solo error de articulación sobre 316 muestras de cuatro episodios reservados.
- Dominio muy estrecho: entrenado en cuatro tareas específicas del conjunto LGG100; no hay evidencia de generalización a instrucciones fuera de esas cuatro tareas ni a otros robots o cámaras.
- Idiomas no declarados: la model card no indica idiomas soportados; la instrucción se procesa con la plantilla de chat texto-a-imagen de Qwen-Image-2.1 sin mensaje de sistema, por lo que el uso fuera de las cadenas de instrucción vistas en entrenamiento no está verificado.
- Dependencia temporal: la política exige mantener la relación de desfase entre cámaras, estado y acciones observada en LGG100 (cámaras ~3 fotogramas por detrás del estado, acción adelantada ~3 fotogramas); una integración que cambie esa alineación puede degradar el rendimiento.
- Riesgo de alucinación y salidas sin garantía física: el modelo predice bloques de acción sin verificación de seguridad; en hardware real deben intercalarse límites de par, parada de emergencia y comprobaciones de estado.
- Sesgos: no hay análisis de sesgos publicado; el modelo solo se ha expuesto a los cuatro conjuntos de datos indicados, con una distribución demográfica, física y de objetos muy limitada.
- Tamaño del repositorio (15,9 GB) y dependencia de una GPU con VRAM substantial para inferencia en precisión nativa; no se publican variantes cuantizadas.
- La rama de vídeo es opcional y solo se menciona como predicción del fotograma a t+16; no se documentan su calidad ni métricas.
- Los valores de estado y acción están en unidades z-scoradas; usar `dataset_stats.json` de forma incorrecta produce acciones desnormalizadas erróneas potencialmente peligrosas.

## Enlaces

- Hugging Face: https://huggingface.co/moxin-org/ImageWAM-Qwen-Image-2.1-Unitree-G1
- Licencia: https://huggingface.co/moxin-org/ImageWAM-Qwen-Image-2.1-Unitree-G1/blob/main/LICENSE
- Aviso legal: https://huggingface.co/moxin-org/ImageWAM-Qwen-Image-2.1-Unitree-G1/blob/main/NOTICE
- Revisión fuente y checksums: https://huggingface.co/moxin-org/ImageWAM-Qwen-Image-2.1-Unitree-G1/blob/main/MOXIN_RELEASE.md
- Arquitectura ImageWAM (repositorio): https://github.com/yuyangalin/ImageWAM
- Código de entrenamiento: https://github.com/luo-jingw/ImageWAMFT
- Evaluación offline: https://github.com/luo-jingw/ImageWAMFT/blob/ef76204864478a9f2624acf35e203a4416c0f802/docs/g1_training_results.md
- Artículo original: https://arxiv.org/abs/2606.19531
- Repositorio fuente de checkpoints y variantes: https://huggingface.co/JingwuLuo/ImageWAM3backbones/tree/49c8d9cdab2bbf0408433b6d1a4c2efeeafbb59f/g1_lgg100_qwenimage21_imagewam
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
