# lvndry/drone

## Resumen

drone-v2 es un modelo de detección de tonalidad musical (key detection) desarrollado por lvndry, pensado específicamente para software de DJ. Dada una pista de audio, el modelo identifica una de las 24 tonalidades posibles (12 tónicas en modo mayor o menor) junto con una puntuación softmax para cada una. Su relevancia radica en que consigue una precisión competitiva con un coste computacional mínimo: apenas 109.128 parámetros y 0,44 MB de pesos en float32.

La arquitectura es una red convolucional (CNN) que opera sobre un espectrograma de transformada Q constante (constant-Q transform) de la pista completa, promediando a lo largo del tiempo. Esto le permite procesar pistas de duración completa sin necesidad de segmentación manual, y ejecutarse en unos 60 ms por núcleo de CPU para una pista de dos minutos (57 ms corresponden a la red).

El modelo se distribuye con licencia MIT, en formatos PyTorch y ONNX, e incluye una versión anterior (drone-v1) en el mismo repositorio. Está integrado en Euphoria, una aplicación de DJ de código abierto, y está diseñado para funcionar en cualquier entorno donde se pueda ejecutar PyTorch, ONNX Runtime o unas pocas líneas de código nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN sobre espectrograma de transformada Q constante |
| Parametros totales | 109.128 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa la pista completa promediando en el tiempo) |
| Tipos de cuantizacion | float32 (0,44 MB de pesos); ONNX disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

drone-v2 es una red neuronal convolucional que recibe como entrada un espectrograma de transformada Q constante de la pista completa y produce 24 logits, uno por cada tonalidad posible. La red promedia la información a lo largo del tiempo, lo que le permite manejar pistas de duración arbitraria sin segmentación explícita. Con 109.128 parámetros, el modelo está optimizado para inferencia en CPU: la red tarda unos 57 ms en una pista de dos minutos en un núcleo de Apple M5.

Los datos de entrenamiento no se detallan en la información disponible más allá de que la mayor parte del audio de entrenamiento consiste en clips de 30 segundos o previews, y que los 604 previews de GiantSteps no comparten ninguna pista con el conjunto de entrenamiento. No se especifica el número total de tokens ni la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables a este tipo de modelo). La innovación técnica destacable es el uso de la transformada Q constante combinada con una CNN extremadamente compacta, que logra resultados comparables a modelos mucho mayores (como KeyMyna, de 22M de parámetros) en el dominio de la música electrónica de baile.

## Capacidades

- Detección de tonalidad musical: identifica una de 24 tonalidades (12 tónicas mayores o menores) con puntuación softmax por clase.
- Procesamiento de pistas completas: promedia la información a lo largo del tiempo, por lo que funciona con pistas de duración arbitraria.
- Inferencia en CPU: unos 60 ms por núcleo para una pista de dos minutos (57 ms de red).
- Despliegue multiplataforma: disponible en PyTorch, ONNX Runtime y código nativo.
- Integración con software de DJ: pensado para Euphoria y flujos de trabajo de mezcla armónica.
- Confianza por pista: genera una puntuación que permite filtrar detecciones de alta confianza (usada en Euphoria para marcar dos de cada tres pistas como alta confianza).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de audio, no un modelo generativo.

## Casos de uso

- Mezcla armónica en software de DJ: el modelo detecta la tonalidad de cada pista de la biblioteca para sugerir mezclas compatibles según la rueda Camelot, con una precisión del 90,6% en tonalidades usables (exacta o a una quinta) sobre pistas de referencia.
- Etiquetado automático de bibliotecas musicales: procesar colecciones completas de pistas en CPU para añadir metadatos de tonalidad, gracias a su velocidad de 0,3 s por pista de dos minutos en un núcleo de Apple M5.
- Integración en aplicaciones de DJ de código abierto: Euphoria ya lo utiliza para mostrar la tonalidad y la confianza de cada pista, lo que permite al DJ decidir sobre la marcha.
- Herramientas de análisis musical para producción: detectar la tonalidad de samples o loops para facilitar la composición y la armonización.
- Sistemas de recomendación musical: usar la tonalidad como característica para sugerir transiciones o listas de reproducción coherentes armónicamente.
- Análisis de catálogos en servidores sin GPU: al ejecutarse en ONNX Runtime o código nativo, puede desplegarse en entornos con recursos limitados sin necesidad de aceleradores hardware.
- Verificación cruzada de detecciones: comparar la salida del modelo con otros detectores (rekordbox, Mixed In Key) para identificar pistas ambiguas o con cambios de tonalidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Detector | Etiquetas originales GiantSteps (604) | Etiquetas expertas (571) | Etiquetas expertas, pistas de tonalidad única (457) |
|---|---:|---:|---:|
| libkeyfinder 2.2.8 | 60,4% | 69,9% | 76,2% |
| madmom KEY_CNN | 67,9% | 77,4% | 83,4% |
| drone-v1 | 68,5% | 77,4% | 83,4% |
| drone-v2 | 69,9% | 80,7% | 88,0% |

Métricas adicionales declaradas para drone-v2:

| Métrica | Valor |
|---|---|
| Exactitud en GiantSteps+ (pistas de tonalidad única, 457) | 87,96% |
| Exactitud en GiantSteps original (604) | 69,87% |
| Puntuación ponderada MIREX en GiantSteps original | 75,45 |
| Exactitud en FMAKv2 (500 pistas de géneros mixtos) | 75,0% |
| Tonalidad usable (exacta o a una quinta) en GiantSteps+ single-key | 90,6% |
| Tonalidad usable en GiantSteps original | 75,8% |

En FMAKv2, drone-v2 obtiene 75,0% de exactitud frente al 65,4% de drone-v1 (72,4% y 77,6% en los dos paneles de 250 pistas). En las pistas de tonalidad única con etiquetas expertas, drone-v2 supera a libkeyfinder en 11,8 puntos (intervalo de confianza del 95%: 8,1 a 15,5) y a drone-v1 en 4,6 puntos (2,0 a 7,4). En la mitad de esas pistas nunca usada para decisiones de desarrollo, las diferencias son de 12,4 y 6,2 puntos respectivamente.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para CPU. Los pesos float32 ocupan 0,44 MB.
- GPU recomendadas: no necesarias; cualquier CPU moderna es suficiente. No se han publicado requisitos de GPU.
- Cabe en cualquier GPU consumer y en cualquier CPU: el modelo es extremadamente ligero.
- Opciones de despliegue: PyTorch, ONNX Runtime, código nativo, paquete Python `drone-key` (requiere ffmpeg para decodificar audio).
- Latencia y throughput: unos 0,3 s por pista de dos minutos en un núcleo de Apple M5, de los cuales 57 ms corresponden a la red; el resto es decodificación de audio.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Exactitud (GiantSteps+ single-key) | Licencia |
|---|---|---:|---:|---|
| drone-v2 | 109.128 | CNN + CQT | 88,0% | MIT |
| drone-v1 | no disponible | CNN + CQT | 83,4% | MIT |
| madmom KEY_CNN | no disponible | CNN | 83,4% | no disponible |
| libkeyfinder 2.2.8 | no disponible | Algoritmo clásico | 76,2% | no disponible |
| KeyMyna | 22M | no disponible | no disponible (72,0% en GiantSteps original) | no disponible |

En las etiquetas originales de GiantSteps, KeyMyna (22M de parámetros) reporta un 72,0% de exactitud, por encima del 69,9% de drone-v2, según los datos declarados por el autor. No se dispone de comparación con Mixed In Key: los resultados publicados de este (85-89% exacto) proceden de otras pistas, etiquetas y criterios de puntuación, por lo que no son comparables.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- GiantSteps no es un test ciego para esta familia de modelos: se usó durante el desarrollo de Drone, aunque nunca para entrenar.
- Las puntuaciones softmax no son probabilidades: un valor de 0,8 no significa que la tonalidad sea correcta el 80% de las veces.
- Una pista que cambia de tonalidad recibe la tonalidad que la red escucha con mayor frecuencia; no se modelan modulaciones.
- La exactitud en pistas completas de 6 a 10 minutos no se ha medido por separado; la mayoría del audio de entrenamiento son clips de 30 segundos o previews.
- El modelo está optimizado para música electrónica de baile; en géneros mixtos (FMAKv2) la exactitud baja al 75,0%.
- No se dispone de información sobre sesgos por género musical, artista o región geográfica.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero se recomienda revisar el repositorio para condiciones de atribución.

## Enlaces

- Hugging Face: https://huggingface.co/lvndry/drone
- Repositorio GitHub: https://github.com/lvndry/drone
- Aplicación Euphoria: https://github.com/lvndry/euphoria
- GiantSteps+ expert re-annotation: https://zenodo.org/records/4153506
- FMAKv2: https://zenodo.org/records/12759100
- Documentación de uv: https://docs.astral.sh/uv/
