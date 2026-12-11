# iapp/OpenThai2.1-ASR-Edge-20261205-MLX

## Resumen

OpenThai2.1-ASR-Edge-20261205-MLX es la conversión a MLX de OpenThai2.1 ASR Edge, un modelo de reconocimiento automático del habla (ASR) para tailandés desarrollado por iApp Technology. Se trata de un modelo compacto de 33,14 millones de parámetros que emplea una arquitectura FastConformer con dos cabezas de decodificación (TDT y CTC), diseñado específicamente para ejecutarse en dispositivos con recursos limitados ("edge") y, en esta variante, en Macs con Apple Silicon mediante el framework MLX.

El modelo resuelve el problema de la transcripción de voz en tailandés con un coste computacional muy bajo: un MacBook Pro con M3 Max transcribe una grabación de 60 minutos en 6,5 segundos con la cabeza precisa (unas 550 veces más rápido que tiempo real), frente a los 20,6 segundos que tarda la build de ONNX Runtime en CPU del mismo equipo. No se ha reentrenado nada: los pesos son los mismos que el modelo original, convertidos a arrays MLX en float32 sin cuantizar.

Su relevancia ahora radica en que demuestra que un ASR de calidad para un idioma de bajos recursos como el tailandés puede ejecutarse localmente en hardware de consumo Apple con latencias muy bajas y sin depender de servicios en la nube, manteniendo una salida prácticamente idéntica a la del modelo original en NeMo (8,08 % de caracteres erróneos frente a 8,06 % en TVSpeech).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer con cabezas TDT y CTC |
| Parámetros totales | 33.145.479 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por piezas de hasta 300 s por defecto; 28 s es el ajuste más rápido en GPU) |
| Tipos de cuantización | no cuantizado (float32); no se ofrecen variantes cuantizadas en este repo |
| Idiomas soportados | tailandés (th) |
| Licencia | OpenThai Community License 1.1 |
| Formato de pesos | safetensors (model.safetensors, 133 MB), config.json, frontend.npz |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer, una variante eficiente del Conformer que reduce el coste computacional mediante subsampling de las representaciones de audio. Dispone de dos cabezas de decodificación: TDT (Token-and-Duration Transducer), que constituye la cabeza precisa, y CTC (Connectionist Temporal Classification), que actúa como cabeza rápida con una ligera pérdida de precisión (8,58 % de caracteres erróneos frente a 8,08 % en TVSpeech). Los pesos originales se distribuyen como un archivo `.nemo` en el repositorio principal y esta build los convierte a arrays MLX sin reentrenamiento ni modificación de los parámetros.

No se dispone en la información proporcionada de detalles sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino supervisado. La build MLX separa el cómputo: el encoder se ejecuta en la GPU mediante MLX (donde recae casi toda la aritmética) mientras que la extracción de características de audio y el bucle de decodificación greedy se ejecutan en CPU con NumPy, evitando el coste de ida y vuelta a la GPU por cada token. El runner limita la caché de buffers GPU liberados a 1 GB (configurable con `EDGE_MLX_CACHE_GB`); sin ese límite la caché crecía hasta 15 GB a cambio de solo un 2 % más de velocidad.

## Capacidades

- Reconocimiento automático del habla en tailandés con dos modos de decodificación: precisa (TDT) y rápida (CTC).
- Transcripción de audio de cualquier duración y formato legible por ffmpeg, con corte automático en pausas y unión de los textos resultantes.
- Procesamiento por piezas configurable (`--max-piece-s`), con 300 segundos por defecto y 28 segundos como ajuste más rápido en GPU.
- Ejecución local en Apple Silicon mediante MLX, con aceleración por GPU del encoder.
- Uso programático desde Python mediante la clase `EdgeMLX` y las funciones `read_audio` y `transcribe_long`.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y actas: el modelo procesa grabaciones de una hora en 6,5 segundos en un M3 Max, lo que permite transcribir reuniones completas de forma local e inmediata sin subir audio a la nube, algo relevante por privacidad y por coste.
- Subtitulado de contenido en tailandés: la velocidad de más de 500 veces tiempo real con la cabeza TDT permite generar subtítulos de vídeos largos en segundos, y la cabeza CTC (más de 1.000 veces tiempo real) sirve para previsualizaciones rápidas.
- Notas de voz y dictado en aplicaciones de escritorio para Mac: al ocupar solo 133 MB de pesos y un pico de 2,6 GB de memoria para una grabación de 60 minutos, puede integrarse en apps nativas de Apple Silicon sin dependencias de servidor.
- Investigación en ASR para idiomas de bajos recursos: sirve como línea base ligera y reproducible para experimentos con tailandés, con la ventaja de que la build MLX produce una salida casi idéntica a la de NeMo (431 de 570 clips idénticos en TVSpeech).
- Archivado y búsqueda de audio: la transcripción rápida y local permite indexar grandes volúmenes de grabaciones tailandesas (entrevistas, llamadas, podcasts) para búsqueda por texto sin costes de API.
- Evaluación comparativa de runtimes: el repositorio incluye el runner `edge_mlx.py` y el conversor `export_mlx_edge.py`, útiles para medir y comparar el rendimiento de MLX frente a ONNX Runtime en el mismo hardware.
- Prototipado en el dispositivo: gracias a su tamaño reducido y a la licencia comunitaria, es adecuado para validar productos de voz en tailandés antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados de precisión en TVSpeech (570 clips, 3,75 horas), con el método de puntuación del leaderboard público de ASR tailandés:

| Build | Cabeza | Caracteres erróneos (%) |
|---|---|---|
| Esta build MLX | TDT (precisa) | 8,08 |
| NeMo original | TDT (precisa) | 8,06 |
| Esta build MLX | CTC (rápida) | 8,58 |

Diferencia entre la build MLX y la original: +0,02 puntos (intervalo de confianza del 95 %: −0,06 a +0,08, emparejado y remuestreado por vídeo). 431 de los 570 clips tienen texto idéntico.

Rendimiento medido en un MacBook Pro con M3 Max y 48 GB (7 de diciembre de 2026), sobre una grabación tailandesa de 60 minutos cortada en 163 piezas de hasta 28 segundos:

| Ejecución en el mismo Mac | Cabeza TDT | Cabeza CTC |
|---|---|---|
| ONNX Runtime en CPU, 8 hilos | 20,6 s (175× tiempo real) | 14,6 s (246×) |
| Esta build MLX | 6,5 s (unas 550×) | 3,5 s (unas 1.030×) |
| Esta build, piezas de hasta 5 minutos | 12,4 s | 7,5 s |

- Arranque en frío completo (cargar modelo, leer archivo y transcribir): 6,9 s con TDT y 3,9 s con CTC.
- TVSpeech completo (570 clips, uno tras otro): 21,1 s con TDT y 9,5 s con CTC.
- Memoria pico: 2,6 GB para la grabación de 60 minutos.
- En una medición consecutiva con el Mac ocupado, ONNX Runtime tardó 20,7 s y esta build 9,3 s; el autor recomienda esperar entre dos y tres veces la velocidad de la build de CPU con la cabeza precisa, y unas cuatro veces con la rápida.

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,6 GB en el pico para una grabación de 60 minutos; el repo pesa 0,1 GB y el archivo de pesos 133 MB.
- Hardware objetivo: Macs con Apple Silicon. Probado con Python 3.12, mlx 0.32.5 y parakeet-mlx 0.8.0 en macOS 26; requiere Python 3.10 o superior (el python3 del sistema en macOS es 3.9).
- GPU recomendadas: no se documentan GPU NVIDIA ni AMD; el modelo está pensado para la GPU integrada de los chips Apple (medido en M3 Max con 48 GB).
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon, dado el reducido tamaño del modelo y el pico de memoria de 2,6 GB.
- Opciones de despliegue: runner propio `edge_mlx.py` incluido en el repo; instalación vía `uv pip install parakeet-mlx` o `pip install parakeet-mlx`; requiere ffmpeg para leer el audio. La build original del repositorio principal usa ONNX Runtime en CPU.
- Latencia y throughput: unas 550× tiempo real con TDT y unas 1.030× con CTC en M3 Max; 6,5 s y 3,5 s respectivamente para 60 minutos de audio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración de audio | Precisión (TVSpeech) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai2.1-ASR-Edge-MLX (esta ficha) | 33,1 M | piezas de hasta 300 s (28 s modo rápido) | 8,08 % CER (TDT) | OpenThai Community License 1.1 | Hugging Face, MLX |
| OpenThai2.1-ASR-Edge (original NeMo/ONNX) | 33,1 M | no disponible | 8,06 % CER (TDT) | OpenThai Community License 1.1 | Hugging Face, NeMo/ONNX |
| Otros modelos ASR para tailandés | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de otros modelos ASR comparables en tailandés, por lo que la comparativa se limita a las dos builds del mismo modelo.

## Limitaciones y advertencias

- Solo soporta tailandés; no se documentan otros idiomas.
- La cabeza CTC es menos precisa que la TDT (8,58 % frente a 8,08 % de caracteres erróneos en TVSpeech), por lo que el modo rápido debe usarse solo cuando la latencia prime sobre la exactitud.
- La licencia OpenThai Community License 1.1 es una licencia comunitaria con condiciones específicas; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- El modelo está pensado y probado exclusivamente para Apple Silicon con MLX; no hay garantías de funcionamiento en otras plataformas con esta build.
- Los datos de rendimiento proceden de una única máquina (M3 Max, 48 GB) y de mediciones del propio autor; el rendimiento puede variar en otros equipos y cargas.
- El límite de caché de GPU por defecto (1 GB) puede reducir el rendimiento en flujos de trabajo muy intensivos; sin el límite la caché crecía hasta 15 GB.
- No se documentan sesgos específicos ni tasas de alucinación; como todo modelo ASR, puede producir errores en audio con ruido, acentos marcados o solapamiento de hablantes.
- El repositorio tiene un uso muy bajo (49 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la comunidad y el soporte son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iapp/OpenThai2.1-ASR-Edge-20261205-MLX
- Repositorio principal (NeMo/ONNX): https://huggingface.co/iapp/OpenThai2.1-ASR-Edge-20261205
- MLX (framework): https://github.com/ml-explore/mlx
- Assets de la model card: https://huggingface.co/datasets/iapp/OpenThai2.0-model-card-assets
