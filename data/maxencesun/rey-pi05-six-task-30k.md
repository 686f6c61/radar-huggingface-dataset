# maxenceSUN/rey-pi05-six-task-30k

## Resumen

rey-pi05-six-task-30k es un checkpoint de política robótica (VLA, vision-language-action) desarrollado por el usuario maxenceSUN sobre la base de OpenPI π0.5 Base, el modelo fundacional de manipulación robótica de Physical Intelligence. Se trata de un ajuste fino end-to-end para seis tareas de manipulación bimanual con un robot Dual YAM (dos brazos con 6 grados de libertad y pinza cada uno), ejecutadas en un contexto doméstico: plegar servilletas, preparar un sándwich por etapas y colocar cubiertos.

El entrenamiento se realizó con JAX/Orbax durante 30.000 actualizaciones del optimizador en ocho GPU H100 de 80 GB con un tamaño de lote global de 128, utilizando la totalidad de los 306 episodios reales disponibles (96.785 fotogramas a 30 Hz). Los pesos exportados corresponden a la media móvil exponencial (EMA) del último checkpoint (paso 29.999). El modelo no es un LLM de propósito general: es una política que recibe imágenes de tres cámaras, el estado articular (14 dimensiones) y un prompt de texto, y devuelve objetivos articulares absolutos para ambos brazos.

Su relevancia reside en demostrar el flujo completo del ecosistema OpenPI: partir de un modelo base generalista, especializarlo con datos de teleoperación reales de un robot concreto y desplegarlo mediante un servidor WebSocket compatible con el cliente estándar de OpenPI. Es útil como referencia reproducible para investigadores que trabajen con Dual YAM o que quieran replicar el procedimiento de fine-tuning en otras plataformas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 (VLA flow-matching, inicializado desde OpenPI π0.5 Base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: 3 imágenes RGB 224×224, estado de 14 dimensiones y prompt de texto) |
| Tipos de cuantizacion | no disponible (pesos EMA en precisión de entrenamiento, sin cuantización publicada) |
| Idiomas soportados | Prompts en inglés (6 prompts fijos de tarea) |
| Licencia | no disponible |
| Formato de pesos | Checkpoint JAX/Orbax (12,8 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo parte de OpenPI π0.5 Base, una política vision-language-action basada en la familia π0 (pi-zero) de Physical Intelligence, que combina un backbone de visión-lenguaje con un decodificador de acciones por flow matching. El checkpoint se distribuye en formato JAX/Orbax junto con una copia empaquetada del código fuente de OpenPI (`code/openpi`), las estadísticas de normalización del Dual YAM en `assets/` y un servidor de inferencia (`serve_policy.py`) que expone la política por WebSocket en el puerto 8000.

El ajuste fino fue end-to-end (no solo del cabezal de acción) durante 30.000 pasos de optimizador con tamaño de lote global de 128 en ocho H100 de 80 GB. El conjunto de datos proviene íntegramente de teleoperación real sobre un Dual YAM: 306 episodios y 96.785 fotogramas a 30 Hz repartidos en seis tareas (plegar servilletas, colocar pan, queso, jamón y hojas de lechuga en un sándwich, y colocar tenedor, cuchara y cuchillo). Durante el entrenamiento se aplicó una transformación de deltas articulares que se invierte en inferencia, de modo que la política devuelve objetivos articulares y de pinza absolutos en las unidades del dataset. Las imágenes RGB uint8 en formato CHW se redimensionan a 224×224 preservando el área 4:3 original.

## Capacidades

- Generación de trayectorias bimanuales: produce bloques de 50 acciones de 14 dimensiones (6 articulaciones + pinza por brazo) por cada observación.
- Condicionamiento por lenguaje: selecciona la tarea mediante uno de los 6 prompts de texto usados en entrenamiento (por ejemplo, `fold the napkins` o `place the fork, spoon and knife`).
- Percepción multi-cámara: acepta simultáneamente una cámara superior (`cam_high`) y dos cámaras de muñeca (`cam_left_wrist`, `cam_right_wrist`).
- Manipulación bimanual coordinada de objetos deformables (servilletas, hojas de lechuga) y rígidos (pan, queso, jamón, cubiertos).
- Despliegue como servicio: servidor WebSocket con endpoint de salud (`/healthz`) integrable con el cliente oficial `openpi_client`.
- No incluye capacidades de LLM convencional: no hay generación de texto libre, ni tool calling, ni razonamiento multi-paso explícito fuera del horizonte de acciones.

## Casos de uso

- Automatización de preparación de alimentos en robots bimanual: el modelo puede encadenar las etapas de montaje de un sándwich colocando pan, queso, jamón y lechuga con prompts independientes por paso.
- Plegado de textiles: la tarea `fold the napkins` aprovecha la coordinación bimanual para manipular materiales deformables, un caso clásico de dificultad en manipulación.
- Puesta a la mesa: colocación coordinada de cubiertos (`place the fork, spoon and knife`) en entornos domésticos o de laboratorio.
- Reproducción de investigación en OpenPI: sirve como ejemplo completo de fine-tuning (datos, hiperparámetros y despliegue) para adaptar π0.5 a otros robots.
- Evaluación de políticas en simulación o hardware real: la inferencia local vía WebSocket permite integrar la política en bucles de evaluación estándar de OpenPI.
- Base para destilación o comparación: los pesos EMA del checkpoint final pueden usarse como punto de partida para nuevos ajustes finos con datos adicionales del mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reporta ninguna evaluación held-out ni en robot real.

## Requisitos de hardware

- El entrenamiento original se ejecutó en 8 × H100 de 80 GB; para inferencia se estima que una única GPU de gama alta con 24-80 GB de VRAM debería ser suficiente para π0.5, aunque no hay cifra oficial publicada.
- No cabe en GPUs consumer de 8-12 GB; una RTX 4090 (24 GB) es plausible para inferencia, pero no está verificado en la documentación.
- Despliegue mediante el servidor WebSocket incluido (`serve_policy.py`) con JAX y las dependencias de OpenPI gestionadas con `uv`; se recomienda `XLA_PYTHON_CLIENT_PREALLOCATE=false` para evitar la preasignación total de memoria.
- Alternativa de carga directa en Python mediante `load_policy.py` incluido en el repositorio.
- Cada paso de inferencia devuelve 50 acciones (horizonte de 50 pasos de control), lo que permite operar a la frecuencia de control del robot entre consultas al servidor.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Plataforma | Datos de ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rey-pi05-six-task-30k | VLA fine-tuned (π0.5) | Dual YAM bimanual | 306 episodios reales, 6 tareas | no disponible | Checkpoint JAX/Orbax en Hugging Face |
| openpi π0.5 Base (Physical Intelligence) | VLA generalista | Multi-robot | Datos a gran escala multi-robot | Licencia abierta de PI (uso restringido) | Hugging Face, repositorio openpi |
| openpi π0 / π0-FAST | VLA generalista | Multi-robot (ALOHA, DROID, etc.) | Datos a gran escala | Licencia abierta de PI | Hugging Face, repositorio openpi |

Este modelo se diferencia de la base π0.5 en que está especializado en un único robot (Dual YAM) y seis tareas concretas, con estadísticas de normalización propias, mientras que la base es generalista y requiere fine-tuning por plataforma.

## Limitaciones y advertencias

- Sin evaluación publicada: ni benchmarks held-out ni pruebas en robot real, por lo que su rendimiento real no está verificado.
- Especialización extrema: solo funciona de forma fiable con los 6 prompts de entrenamiento y sobre la plataforma Dual YAM; otros prompts o robots no están soportados.
- Requiere la configuración exacta de cámaras (high, left wrist, right wrist) y estado articular de 14 dimensiones en unidades del dataset.
- Licencia no declarada: no se puede confirmar el permiso para uso comercial; conviene consultar al autor antes de cualquier despliegue productivo.
- Riesgo inherente a políticas aprendidas con pocos episodios (51 por tarea): posible sobreajuste a las condiciones de iluminación, disposición de objetos y posición de cámara de la captura original.
- Los objetivos de acción son absolutos en unidades del dataset; cualquier integración debe respetar la conversión de deltas ya invertida en inferencia para evitar errores de calibración.
- Sin telemetría de comunidad (0 descargas y 0 likes en el momento de la ficha), lo que limita la evidencia de uso en producción por terceros.

## Enlaces

- Model card: https://huggingface.co/maxenceSUN/rey-pi05-six-task-30k
- Código OpenPI incluido en el repositorio: `code/README.md` (ruta relativa dentro del repositorio del modelo)
- Cliente oficial de OpenPI: paquete `openpi-client` incluido en `code/openpi/packages/openpi-client`
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/Rey-nard/fold_napkins
  - https://huggingface.co/datasets/Rey-nard/make_sandwich_bread
  - https://huggingface.co/datasets/Rey-nard/make_sandwich_cheese
  - https://huggingface.co/datasets/Rey-nard/make_sandwich_ham
  - https://huggingface.co/datasets/Rey-nard/make_sandwich_leaves
  - https://huggingface.co/datasets/Rey-nard/place_fork
