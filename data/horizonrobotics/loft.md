# HorizonRobotics/LoFT

## Resumen

LoFT (Looped Foundation Transformer for Video Geometry) es un modelo de visión por computador desarrollado por HorizonRobotics cuyo objetivo es reconstruir la geometría 3D de una escena a partir de vídeo RGB ordenado. No es un modelo de lenguaje: se trata de un transformer de propósito específico que procesa secuencias de fotogramas para estimar estructura tridimensional, profundidad y movimiento de cámara, una tarea habitualmente denominada *structure-from-motion* o reconstrucción monocular de vídeo.

El modelo se distribuye como pesos preentrenados en formato PyTorch (`checkpoint.pt`), con un tamaño de repositorio de 2,1 GB, lo que sitúa el checkpoint en el orden de cientos de millones a pocos miles de millones de parámetros, aunque el autor no publica el recuento exacto en la model card. La innovación que da nombre al modelo es el uso de un transformer "en bucle" (looped): un mismo bloque de capas se aplica de forma iterativa, lo que permite aumentar la profundidad efectiva del cómputo sin multiplicar el número de parámetros.

Es relevante ahora porque la reconstrucción geométrica a partir de vídeo es una pieza clave en robótica, conducción autónoma, realidad aumentada y generación de gemelos digitales, y porque el modelo se libera con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La información pública disponible es escasa: no se detallan datos de entrenamiento, benchmarks ni idiomas (no aplica en un modelo de visión).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cómputo en bucle (looped transformer) para geometría de vídeo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa secuencias de fotogramas de vídeo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`checkpoint.pt`) |

## Arquitectura y entrenamiento

La model card identifica el modelo como un "Looped Foundation Transformer", es decir, un transformer en el que un bloque de capas se reutiliza iterativamente para incrementar la profundidad de cómputo sin aumentar proporcionalmente el número de parámetros. Está especializado en reconstrucción geométrica a partir de vídeo RGB ordenado, por lo que su entrada son secuencias de fotogramas y su salida es información de geometría 3D de la escena.

No se han publicado en la información disponible detalles sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF/DPO (no aplicable a este tipo de modelo) ni innovaciones adicionales más allá del esquema de bucle. Tampoco se especifican la resolución de entrada, la longitud máxima de secuencia ni el número de iteraciones del bucle.

## Capacidades

- Reconstrucción de geometría 3D a partir de vídeo RGB ordenado.
- Procesamiento de secuencias de vídeo (no de imágenes aisladas).
- Estimación implícita de estructura de escena y movimiento de cámara (según el propósito declarado del modelo).
- No soporta tool calling ni function calling.
- No está orientado a agentes ni a razonamiento multi-paso en lenguaje natural.
- No es multilingüe: no procesa texto.
- No dispone de modo "thinking", visión general, audio ni otras capacidades multimodales más allá del vídeo de entrada.

## Casos de uso

- Robótica móvil: reconstruir la geometría del entorno a partir de la cámara de un robot para planificación de trayectorias y evitación de obstáculos, aprovechando que el modelo procesa vídeo continuo.
- Digitalización de escenas: generar mallas o nubes de puntos de interiores y exteriores a partir de grabaciones de vídeo para gemelos digitales y modelado BIM.
- Realidad aumentada: estimar la geometría de la escena en tiempo de ejecución para anclar objetos virtuales de forma coherente con el entorno real.
- Conducción autónoma y ADAS: extraer estructura 3D de secuencias de cámara para percepción y localización relativa.
- Postproducción y VFX: reconstruir la geometría de un plano filmado para integración de elementos CGI y *matchmoving*.
- Inspección industrial: reconstruir la geometría de infraestructuras o piezas a partir de vídeos de dron o cámara manual para detección de defectos.
- Investigación en visión 3D: servir como modelo base preentrenado sobre el que hacer *fine-tuning* para tareas de profundidad, flujo óptico o SLAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el checkpoint ocupa 2,1 GB, por lo que en FP32 se necesitan al menos unos 3-4 GB solo para pesos, más memoria para activaciones de secuencias de vídeo.
- GPU recomendadas: no especificadas por el autor; por tamaño de checkpoint, una GPU consumer de gama media-alta (RTX 3060 12 GB o superior) podría ser suficiente, aunque la longitud de secuencia de vídeo puede elevar mucho el consumo de memoria.
- Cabe en GPU consumer: probablemente sí, en función de la resolución y del número de fotogramas procesados; no confirmado por el autor.
- Opciones de despliegue: inferencia vía PyTorch con el código del repositorio oficial; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoFT | Transformer en bucle para geometría de vídeo | no disponible | no disponible | Apache 2.0 | Pesos en HF |
| Alternativas de reconstrucción monocular de vídeo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables concretos con datos verificables; se indica "no disponible".

## Limitaciones y advertencias

- Información pública muy escasa: no se documentan parámetros, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Solo acepta vídeo RGB ordenado; no está pensado para imágenes sueltas ni para texto.
- Riesgo de errores geométricos en escenas con poca textura, movimiento rápido, oclusiones severas o iluminación adversa (limitación habitual en reconstrucción monocular, no confirmada específicamente por el autor).
- No se especifican sesgos conocidos; al ser un modelo geométrico, los sesgos relevantes serían de dominio (tipos de escena del dataset de entrenamiento).
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no impone restricciones de campo de uso.
- El comando de descarga de la model card referencia el repositorio `Svithjod/LoFT`, distinto del ID `HorizonRobotics/LoFT`; conviene verificar la ubicación real de los pesos antes de integrarlo en producción.
- Sin pipeline declarado en Hugging Face, por lo que no se puede cargar con `transformers` de forma estándar; requiere el código del repositorio oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HorizonRobotics/LoFT
- Paper: https://arxiv.org/abs/2612.12494
- Código: https://github.com/HorizonRobotics/LoFT
- Página del proyecto: https://horizonrobotics.github.io/robot_lab/loft/
