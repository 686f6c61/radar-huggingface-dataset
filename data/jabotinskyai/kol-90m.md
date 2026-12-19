# Jabotinskyai/kol-90m

## Resumen

Kol 90M (קול) es un modelo experimental de audio a audio en hebreo desarrollado por Jabotinskyai. A diferencia de los asistentes de voz convencionales basados en una tubería ASR-LLM-TTS, Kol opera en modo full-duplex: en cada paso de 80 ms escucha al interlocutor, observa su propia salida previa y predice si debe hablar y qué código de voz emitir, permitiendo solapamiento de habla y pausas.

El modelo se compone de una red de diálogo de 89,7 millones de parámetros (transformer causal de 12 capas, anchura 768, 12 cabezas y contexto de 384 tramas a 12,5 Hz) y una red de voz general de 21,3 millones de parámetros que predice los siete codebooks restantes del códec Mimi de Kyutai, que permanece congelado. En total suma 110.964.993 parámetros entrenables. No dispone de backbone de texto, transcripción objetivo ni reconocedor de voz en el bucle de diálogo.

Es relevante como pieza de investigación sobre sincronización conversacional y modelado de códigos de audio en hebreo, pero el propio autor advierte de que la calidad actual no produce respuestas inteligibles y coherentes: la salida es similar a habla pero no constituye un asistente conversacional utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (red de diálogo) + red de voz multi-hablante condicionada, sobre códec Mimi congelado |
| Parametros totales | 110.964.993 entrenables (89.674.753 en la red de diálogo; 21.290.240 en la red de voz) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tramas a 12,5 Hz (aproximadamente 30,7 s) en la red de diálogo |
| Tipos de cuantizacion | No disponible (pesos exportados en BF16 según los resultados publicados) |
| Idiomas soportados | Hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carga mediante el código PyTorch incluido en el repositorio) |

## Arquitectura y entrenamiento

La red de diálogo procesa dos flujos a 12,5 Hz (entrada del interlocutor y salida propia) y predice la actividad y el primer código Mimi en cada trama. La red de voz, separada, se condiciona en el primer código, las tramas anteriores y los niveles residuales previos para predecir los otros siete codebooks. El códec Mimi está congelado y se descarga aparte. Ambos componentes entrenables partieron de pesos aleatorios y no existe objetivo de texto ni reconocedor en el bucle; Whisper Small congelado se usó únicamente para filtrar habla en hebreo por probabilidad de idioma.

Los datos de entrenamiento incluyen HebDB de podcasts monocanal (791,34 h de entrenamiento, 43,08 h de validación), micrófonos emparejados de HebDB del podcast Yo (24,90 h de entrenamiento, 0,60 h de validación, 0,73 h de test) y Google FLEURS en hebreo solo voz (9,48 h de entrenamiento, 0,82 h de validación). La red de voz se entrenó únicamente con audio de FLEURS, con cambios de ganancia, velocidad y alineación de rejilla del códec solo en entrenamiento. Se realizó un experimento de emparejamiento de respuestas con 3.402 pares extraídos automáticamente, y el modelo final promedia cuatro ramas inicializadas desde el mismo checkpoint de 8.000 pasos; el promedio obtuvo la menor pérdida conjunta de validación (1,6401 nats por trama) y acertó 56 de 70 pares de validación. Un piloto de 238M con el mismo subconjunto inicial obtuvo 4,41761 frente a 4,40225 del de 90M en el mejor objetivo retenido.

## Capacidades

- Audio a audio full-duplex en hebreo: predicción de actividad (hablar o callar) y emisión de códigos de voz en pasos de 80 ms.
- Predicción de habla solapada y pausas, con observación de la propia salida previa.
- Generación de voz multi-hablante sin prompt de hablante, condicionada por el primer código Mimi.
- Modo offline sobre archivos WAV y modo en vivo con micrófono (`--mic`), además de modo CPU para pruebas offline.
- Ruta optimizada con grafos CUDA y ventana rodante del códec (`--fast`).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente.

## Casos de uso

- Investigación sobre sincronización conversacional: el modelo permite estudiar cómo un sistema aprende a decidir cuándo hablar y cuándo callar en pasos de 80 ms, gracias a su predicción explícita de actividad y pausas.
- Estudio de habla solapada: al predecir solapamientos, sirve para analizar interrupciones y turnos en diálogos reales de podcasts en hebreo.
- Experimentos de modelado de códigos de audio: la separación entre red de diálogo (primer codebook) y red de voz (siete codebooks restantes) facilita investigar la generación jerárquica de códigos Mimi.
- Evaluación de latencia en tiempo real: la ruta `--fast` con grafos CUDA permite medir el cumplimiento de plazos de 80 ms en hardware de gama alta (5,12 ms p95 en una NVIDIA B300 con 400 tramas).
- Filtrado y selección de corpus en hebreo: el pipeline de entrenamiento con Whisper Small como filtro de idioma es reutilizable para depurar datasets de habla hebrea.
- Prototipado académico de sistemas de voz sin transcripción: al no incluir ASR ni backbone de texto, es adecuado para líneas de investigación que quieran evitar la tubería ASR-LLM-TTS.
- No es adecuado como asistente conversacional en producción, según la advertencia explícita del autor.

## Benchmarks y rendimiento

Resultados retenidos con pesos BF16 de la red de diálogo, sobre un único día retenido con 22 clips (los tests de emparejamiento y actividad comparten grabaciones; no es un estudio de usuarios):

| Diagnostico | Resultado | Comparacion |
|---|---:|---:|
| Pérdida conjunta de siguiente trama (menor es mejor) | 1,7658 nats | 1,7882 con otro interlocutor; 1,8006 con interlocutor silencioso |
| Exactitud de actividad | 92,59% | 92,40% repitiendo el último estado de actividad |
| F1 exacto de transición de siguiente trama | 0,534 | 0,526 con otro interlocutor |
| Elecciones de respuesta emparejada | 70/92 | 69/92 tras (dato truncado en la información disponible) |

Latencia medida en una NVIDIA B300: la ruta `--fast` con grafos CUDA procesó 400 tramas con 5,12 ms de tiempo de cómputo p95 y todas dentro del hop de 80 ms; la ruta por defecto midió 129,68 ms p95 y perdió 120 plazos. La prueba usa entrada de archivo repetida y excluye configuración, latencia del dispositivo de audio, reacción humana, red y reproducción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 110,96 millones de parámetros en BF16 el peso ronda los 0,22 GB, más el códec Mimi congelado y los buffers de contexto.
- GPU recomendadas: NVIDIA B300 para la ruta `--fast` según la medición publicada; no se especifican otras GPU.
- Cabe en GPU de consumo: no disponible (no se han publicado pruebas en GPU consumer); el modo CPU (`--cpu`) está pensado para pruebas offline.
- Opciones de despliegue: PyTorch con CUDA (Python 3.12) y el código incluido en el repositorio (`talk.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,12 ms p95 por trama en `--fast` (400 tramas en B300); 129,68 ms p95 en la ruta por defecto. No se publica throughput agregado.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El propio autor menciona un piloto interno de 238M con el mismo subconjunto inicial de datos y lote de entrenamiento, cuyo mejor objetivo retenido fue 4,41761 frente a 4,40225 del modelo de 90M, en ejecuciones únicas con tasas de aprendizaje específicas por tamaño.

## Limitaciones y advertencias

- Calidad actual insuficiente: la salida probada es similar a habla pero no forma una respuesta inteligible y coherente en hebreo; el autor desaconseja usarlo como asistente conversacional.
- Sin cancelación de eco: el modo en vivo requiere auriculares y no se ha probado con micrófono físico.
- Riesgo de cambio de idioma, música, artefactos de temporización y etiquetas de idioma incorrectas en los datos, pese al filtrado con Whisper Small.
- Evaluación muy limitada: los resultados retenidos provienen de un solo día con 22 clips y no constituyen un estudio de usuarios; el emparejamiento y la actividad comparten grabaciones.
- Las etiquetas de respuesta adyacente son débiles y las señales acústicas locales pueden revelar la respuesta en el experimento de emparejamiento.
- La ruta `--fast` puede producir muestras distintas de la ruta por defecto y no está disponible si faltan los grafos CUDA.
- Licencia Apache 2.0 para el modelo, pero el uso comercial queda sujeto también a los derechos de terceros (códec Mimi de Kyutai y datasets de origen).
- Idiomas: solo hebreo; no hay soporte multilingüe ni de texto.
- No hay benchmark estándar (MMLU, HumanEval, GSM8K) porque el modelo no es de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Jabotinskyai/kol-90m
- Códec Mimi de Kyutai: https://huggingface.co/kyutai/mimi
- Dataset HebDB: https://huggingface.co/datasets/SLPRL-HUJI/HebDB
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Detalles de entrenamiento y créditos: TRAINING.md (en el repositorio del modelo)
- Comparación de ramas: validation.json (en el repositorio del modelo)
- Resultados del promedio: mean_validation.json (en el repositorio del modelo)
- Prueba de temporización: latency.json (en el repositorio del modelo)
