# isocue/isocue-voice-emotion

## Resumen

isocue-voice-emotion es un clasificador de emociones en voz en tiempo real, publicado por isocue bajo licencia Apache-2.0 y empaquetado en ONNX. A diferencia de los modelos SER (speech emotion recognition) orientados al análisis por turnos, este está diseñado explícitamente para streaming causal: emite siete probabilidades que suman 1 cada 10 ms de audio en directo, con 0 ms de look-ahead y ejecución en un único hilo de CPU.

El modelo cubre `neutral` y seis emociones (happiness, sadness, anger, fear, disgust, surprise), y el autor insiste en una matización importante: describe cómo *suena* la voz, no lo que una persona siente. El artefacto INT8 ocupa 4.12 MB (frente a 11.48 MB del FP32) y tiene una latencia p99 de 1.38–1.4 ms por paso de 10 ms sobre un AMD EPYC 7282, lo que lo hace viable dentro de pipelines de agentes de voz sin añadir latencia perceptible.

Es relevante ahora por su integración nativa con LiveKit y Pipecat, los dos frameworks más usados para construir agentes de voz en tiempo real, y por ofrecer una alternativa ligera a modelos SER basados en transformers grandes (Wav2Vec2, HuBERT) que no admiten streaming causal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de audio en ONNX; el autor no detalla la arquitectura interna) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (ventana causal por tramos de 10 ms) |
| Tipos de cuantización | INT8 (`model_int8.onnx`, 4.12 MB) y FP32 (`model_fp32.onnx`, 11.48 MB) |
| Idiomas soportados | no disponible como lista cerrada; el autor reporta ciertas cifras por idioma (de, en, es, fr, ja) en habla natural |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El autor no publica detalles de la arquitectura más allá de que el modelo es causal, sin look-ahead (`0 ms`), y opera tramo a tramo con un paso de 10 ms, ejecutándose vía ONNX Runtime en un único hilo de CPU. El modelo normaliza el nivel de la voz internamente durante la escucha, de modo que no hace falta preprocesar la ganancia antes de la inferencia.

En cuanto al entrenamiento, la model card indica que las seis emociones se aprendieron de hablantes a los que se pidió *actuarlas*, mientras que `neutral` procede de clips sin emoción actuada y está anclado en habla natural no actuada. La validación se realizó sobre 278 hablantes no vistos y 9.990 clips procedentes de once corpus (SUBESCO, EMO-DB 2, BanglaSER, EmoGator, Emozionalmente, Hi KIA, AlbEmo, Kannada Emotional Speech, HESD, Glasgow y BERSt). No se informa del número de tokens ni de la composición exacta del dataset, ni de si hubo RLHF o DPO (no aplica a un clasificador).

## Capacidades

- Clasificación de emociones en audio en streaming causal, con salida de siete probabilidades que suman 1 cada 10 ms.
- Salidas específicas para `neutral_prob`, `happiness_prob`, `sadness_prob`, `anger_prob`, `fear_prob`, `disgust_prob` y `surprise_prob`.
- Funcionamiento con audio PCM multicanal y múltiples frecuencias de muestreo (el ejemplo usa 48 kHz y 2 canales).
- Normalización automática del nivel de voz durante la escucha.
- Integración con LiveKit mediante `isocue.plugins.livekit` (`events`, `tap`).
- Integración con Pipecat mediante `VoiceRCSProcessor`.
- Ejecución offline con el directorio de pesos especificado por `ISOCUE_WEIGHTS_DIR`.
- No dispone de tool calling, capacidad de agentes, razonamiento multilingüe generativo ni otras capacidades de un modelo de lenguaje: es un clasificador.
- Independiente del idioma en al menos de, en, es, fr y ja según los datos de evaluación del autor.

## Casos de uso

- **Enrutado de llamadas en contact center**: usar la probabilidad dominante cada 10 ms para detectar frustración (`anger_prob` sostenida) y escalar la llamada a un agente humano dentro de los primeros segundos del turno, sin esperar a que termine la transcripción.
- **Agentes de voz en tiempo real con LiveKit o Pipecat**: insertar el modelo como tap en el pipeline de STT y consumir eventos de emoción para modular el tono y la longitud de respuesta del LLM o TTS.
- **Análisis de calidad de locuciones y podcasts**: procesar un fichero o un directo una vez por segundo para reportar el porcentaje de habla `neutral` por canal; el autor reporta 93.5% en habla web abierta y 94.5% en conversaciones de podcast.
- **Detección de cambio de registro en una conversación**: monitorizar derivas de `neutral_prob` (por debajo de umbral) para marcar segmentos donde el tono se vuelve ansioso, útil en entrevistas de investigación o en evaluaciones de sesión.
- **Teleasistencia y seguimiento de salud emocional en encuestas de voz**: aplicar el modelo sobre respuestas de voz de encuestas estructuradas donde las emociones son actuadas o leídas, aprovechando el mejor rendimiento del autor sobre corpus de habla actuada (SUBESCO 74.2%, EMO-DB 2 67.7%).
- **Módulos de seguridad en aplicaciones de voz**: como señal adicional (no como única fuente) para detectar cambios bruscos de tono en entornos de soporte, con la advertencia de que el modelo no mide sentimiento real.
- **Aplicaciones accesibles de bajo consumo**: despliegue en dispositivos sin GPU, aprovechando los 4.12 MB de INT8 y los 1.4 ms por paso en un solo hilo de CPU.

## Benchmarks y rendimiento

Rendimiento de ingeniería:

| Artefacto | Huella | Latencia p99 por paso |
|---|---|---|
| `model_fp32.onnx` | 11.48 MB | 1.62 ms |
| `model_int8.onnx` | 4.12 MB | 1.38 ms |

Evaluación de emociones actuadas (278 hablantes no vistos, 9.990 clips; un clasificador aleatorio acertaría un 14.3%):

| Emoción actuada | Acierto | Confusión más frecuente |
|---|---|---|
| `neutral` | 67.1% | `sadness` 9.4% |
| `happiness` | 47.2% | `surprise` 14.6% |
| `sadness` | 54.0% | `neutral` 17.3% |
| `anger` | 52.9% | `happiness` 11.7% |
| `fear` | 41.8% | `sadness` 14.5% |
| `disgust` | 51.3% | `neutral` 13.4% |
| `surprise` | 61.9% | `fear` 10.3% |
| Media de las 7 | 53.7% (IC 49.2%–58.3%) | — |

Por corpus: SUBESCO 74.2%, EMO-DB 2 67.7%, BanglaSER 62.2%, EmoGator 60.1%, Emozionalmente 58.5%, Hi KIA 52.6%, AlbEmo 43.1%, Kannada Emotional Speech 38.9%, HESD 34.5%, Glasgow 32.1%, BERSt 30.8%.

Evaluación en habla natural no actuada (streaming a 1 Hz):

| Fuente | Respuestas | `neutral` | Otra emoción más común |
|---|---|---|---|
| Habla web abierta | 22.871 en 66 canales | 93.5% (90.1–96.3) | `disgust` 3.5% |
| Conversaciones de podcast | 27.702 en 187 canales | 94.5% (93.0–95.8) | `disgust` 2.5% |
| Charlas, declaraciones UE y entrevistas | 16.913 en 48 canales | 97.1% (94.9–98.8) | `disgust` 1.5% |

Umbral del autor: ≥75% `neutral` y ninguna otra emoción >8%. Por idioma en directo: de 96.6–98.0%, en 91.7–97.5%, es 95.5–97.8%, fr 86.0–92.2%, ja 93.3%. El propio autor reconoce un caso que incumple el umbral: francés en habla web abierta (86.0% neutral, 8.7% `disgust`).

## Requisitos de hardware

- **VRAM**: no requiere GPU; ejecuta en CPU con ONNX Runtime.
- **CPU**: un único hilo es suficiente (1.4–1.6 ms por paso de 10 ms); el ejemplo del autor usa AMD EPYC 7282, pero cualquier CPU moderna supera el presupuesto de 10 ms por paso con holgura.
- **Almacenamiento**: 4.12 MB (INT8) o 11.48 MB (FP32).
- **GPU**: compatible con ONNX Runtime sobre GPU si se desea, pero no es necesario.
- **Despliegue**: ONNX Runtime (incluido en el paquete `isocue`), integraciones nativas de LiveKit y Pipecat; el paquete se instala con `pip install "isocue[livekit,pipecat]"`.
- **Latencia**: p99 de 1.38 ms (INT8) y 1.62 ms (FP32) por paso, 0 ms de look-ahead, causal.
- **Throughput**: no publicado explícitamente; con 1.4 ms por paso de 10 ms queda margen de unas 7 veces en tiempo real por hilo.

## Comparativa con modelos similares

No se han aportado datos de modelos comparables en la información disponible. Los benchmarks del autor no incluyen referencias a otros clasificadores SER (Wav2Vec2-SER, HuBERT-SER ni modelos de emoción en audio de terceros), por lo que no se puede construir una tabla comparativa sin inventar cifras.

## Limitaciones y advertencias

- **Mide cómo suena la voz, no lo que la persona siente**: la propia model card lo subraya; no debe usarse para inferir estados mentales reales.
- **Rendimiento bajo en emociones actuadas**: media de 53.7% de acierto y casos como `fear` con 41.8% o `happiness` con 47.2%; confunde a menudo `fear` con `sadness` y `anger` con `happiness`.
- **Sesgo por corpus**: el rendimiento varía de 74.2% en SUBESCO a 30.8% en BERSt; los idiomas y acentos no representados en el entrenamiento se degradan (francés en habla web abierta rompe el umbral).
- **Dependencia del umbral de arranque**: el ejemplo del autor descarta los primeros 3 segundos porque "ha oído muy poco de una voz"; usar el modelo en fragmentos muy cortos produce salidas poco fiables.
- **Falsos positivos en habla natural**: la emoción más frecuente fuera de `neutral` es `disgust`, entre 1.5% y 8.7% según la fuente.
- **Licencia Apache-2.0**: permite uso comercial y modificación; no obstante, la responsabilidad sobre el uso en aplicaciones sensibles (salud, selección de personal) es del desarrollador.
- **Integraciones**: las integraciones con LiveKit y Pipecat las suministra el SDK de isocue; cambios en esos frameworks podrían requerir actualizaciones del SDK.

## Enlaces

- Hugging Face: https://huggingface.co/isocue/isocue-voice-emotion
- Paquete Python de isocue: no disponible como URL directa en la información proporcionada (instalación vía `pip install "isocue[livekit,pipecat]"`)
- Repositorios de LiveKit y Pipecat: no disponibles como enlaces en la información proporcionada
