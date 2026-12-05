# espnet/frontia_vad_v2_3

## Resumen

Frontia VAD v2.3 es un detector de actividad de voz (VAD) desarrollado por el equipo de ESPnet, publicado en Hugging Face bajo el identificador `espnet/frontia_vad_v2_3`. Se trata de un modelo de audio especializado que asigna a cada trama de 8 ms la probabilidad de que haya habla, y que además puede emplearse como base para diarización de un solo hablante (todos los hablantes se colapsan en una única etiqueta "habla"). Su principal novedad frente a la versión anterior `frontia_vad_v1_*` es que un único modelo TCN sirve tanto para modo en línea como para modo fuera de línea, evitando mantener dos artefactos separados.

El modelo trabaja sobre audio a 16 kHz con STFT de 512 puntos sin centrado, hop de 128 muestras y 40 canales mel, lo que produce una resolución temporal de 8 ms por trama. La arquitectura es una red convolucional temporal (TCN) con 5 bloques, 2 repeticiones por bloque, cuello de botella de 64 y dimensión oculta de 128, con normalización de capa acumulativa y un decodificador lineal. El modo en línea no lee audio futuro (look-ahead 0), mientras que el modo fuera de línea usa 124 tramas de look-ahead (aproximadamente 0,99 s).

La relevancia de este modelo radica en su doble modo de operación con un solo conjunto de pesos y en su licencia CC-BY-4.0, que permite uso comercial con atribución. Está pensado para integrarse en pipelines de ESPnet mediante `DiarizeSpeech` o, una vez fusionado el PR espnet/espnet#7041, mediante `VoiceActivityDetector.for_mode` y la CLI `espnet detect`. El repositorio ocupa 0.0 GB según la información disponible, lo que sugiere pesos muy compactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TCN (red convolucional temporal), 5 bloques x 2 repeticiones, bottleneck 64, hidden 128, kernel 3, normalizacion de capa acumulativa, future_taps 2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa audio por tramas de 8 ms con look-ahead 0 (online) o 124 tramas / 0,99 s (offline) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo detecta habla, no transcribe; los conjuntos de evaluacion incluyen AMI, LibriCSS y AISHELL-5) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; se carga via `DiarizeSpeech.from_pretrained` de ESPnet) |

## Arquitectura y entrenamiento

El modelo es un TCN con 5 bloques convolucionales, cada uno repetido 2 veces, con cuello de botella de 64, dimensión oculta de 128 y salida de 128, kernel de tamaño 3 y normalización de capa acumulativa. Incorpora `future_taps 2` y se entrena con `look_aheads: [0, 124]`, es decir, el mismo conjunto de pesos aprende a operar con y sin audio futuro. La entrada se normaliza con MVN global y la salida pasa por un decodificador lineal que produce la probabilidad de habla por trama. El front-end es una STFT de 512 puntos sin centrado, hop de 128 muestras (8 ms a 16 kHz) y 40 canales mel.

El entrenamiento se realizó como diarización de un solo hablante (`diar1`, `num_spk 1`), fusionando todos los hablantes de cada grabación en una única etiqueta de habla. Según la model card, se usó ESPnet 202609.post1 y PyTorch 2.11.0, con el fichero de configuración `train_dualmode_v2_3_lr1e-3.yaml` y selección de checkpoint por media de `valid.acc` de los 2 mejores checkpoints. No se especifican en la información disponible el número de horas de audio, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables típicamente a un VAD, pero no confirmado).

## Capacidades

- Detección de actividad de voz por trama con resolución de 8 ms, devolviendo una probabilidad de habla por trama.
- Operación en modo en línea con look-ahead 0, apto para micrófono y streams en vivo.
- Operación en modo fuera de línea con look-ahead de 124 tramas (0,99 s), apto para grabaciones completas y limpieza de corpus.
- Modo diarización de un solo hablante: colapsa todos los hablantes en una etiqueta "habla".
- Regla de decisión configurable: umbral (por defecto 0,6) y filtro de mediana centrado de 25 tramas, ajustables mediante `threshold=` y `median=`.
- Integración con ESPnet mediante `DiarizeSpeech.from_pretrained` y, tras el PR espnet/espnet#7041, mediante `VoiceActivityDetector.for_mode`, la CLI `espnet detect` y la herramienta MCP `detect`.
- No soporta tool calling, function calling, agentes, visión, audio generativo ni razonamiento multi-paso: es un modelo discriminativo de audio.

## Casos de uso

- Segmentación de reuniones y transcripción: el modo fuera de línea con look-ahead de 0,99 s permite recortar silencios antes de pasar el audio a un ASR, reduciendo coste computacional y errores de transcripción en grabaciones de AMI o similar.
- Asistentes de voz en tiempo real: el modo en línea con look-ahead 0 y latencia de unos 128 ms (de los cuales 96 ms son del filtro de mediana) sirve para activar la captura solo cuando hay habla en el micrófono.
- Limpieza de corpus de audio: aplicar el modo fuera de línea sobre grandes colecciones para eliminar segmentos no hablados antes de entrenar modelos de ASR o de diarización.
- Diarización de un solo hablante: usar la salida por trama como etiqueta "habla" en pipelines que requieren separar habla de ruido sin distinguir interlocutores.
- Detección de turnos en sistemas de subtitulado en directo: la resolución de 8 ms y el filtro de mediana de 25 tramas permiten marcar inicio y fin de intervención con bordes limpios, sin segmentos de una sola trama.
- Preprocesado en pipelines de CI/CD de audio: integrar `espnet detect` en un flujo automatizado que valide que las grabaciones de un dataset contienen habla antes de aceptarlas.
- Filtrado de llamadas en centros de contacto: descartar automáticamente audios sin habla (buzón, ruido) antes de encolarlos para revisión humana.

## Benchmarks y rendimiento

Resultados publicados en la model card: medias macro sobre 23 conjuntos (los 21 de `frontia_vad_v1` más LibriCSS y AISHELL-5 eval), con DetER mediante md-eval sobre grabaciones completas con collar 0 y EER por trama.

| Modo | Mediana | Umbral | DetER macro (%) | EER macro por trama (%) |
|---|---|---|---|---|
| online (look-ahead 0) | 1 | 0.5 | 11.77 | 14.84 |
| online (look-ahead 0) | 25 | 0.6 | 11.57 | 14.29 |
| offline (look-ahead 124) | 1 | 0.6 | 9.90 | 12.49 |
| offline (look-ahead 124) | 25 | 0.6 | 9.79 | 12.37 |

Comparativa con la versión anterior, sobre los mismos conjuntos y con el mismo scorer:

| Modelo | Look-ahead | Mediana | DetER macro (%) | EER macro (%) |
|---|---|---|---|---|
| frontia_vad_v2_3 offline | 124 | 25 | 9.79 | 12.37 |
| frontia_vad_v1_offline | 124 | 1 | 11.02 | 12.99 |
| frontia_vad_v1_offline | 124 | 11 | 10.97 | 12.94 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamano del repo (0.0 GB) y la arquitectura TCN con hidden 128, se espera un consumo muy bajo, pero no se confirma.
- GPU recomendadas: no disponible; por el perfil del modelo, cualquier GPU consumer moderna debería ser suficiente, pero no se aporta dato oficial.
- Cabe en GPU consumer: probablemente sí, aunque no confirmado en la información disponible.
- Opciones de despliegue: ESPnet (`DiarizeSpeech.from_pretrained`, `VoiceActivityDetector.for_mode`), CLI `espnet detect` y herramienta MCP `detect` tras el PR espnet/espnet#7041. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: en modo online, la probabilidad de la trama i está lista 32 ms después de su inicio; el filtro de mediana centrado de 25 tramas añade 96 ms, total aproximado de 128 ms. En modo offline se suma el look-ahead de 992 ms más 96 ms. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Look-ahead | DetER macro (%) | EER macro (%) | Licencia |
|---|---|---|---|---|---|
| espnet/frontia_vad_v2_3 | TCN dual-mode | 0 / 124 | 11.57 / 9.79 | 14.29 / 12.37 | cc-by-4.0 |
| espnet/frontia_vad_v1_offline | TCN offline | 124 | 10.97 (mediana 11) | 12.94 | no disponible |
| Otros VAD de ESPnet | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con `frontia_vad_v1_offline`, que obtiene peor DetER y EER que la versión 2.3 en modo offline con la misma métrica. No se aportan datos de alternativas externas como Silero VAD o WebRTC VAD.

## Limitaciones y advertencias

- La decisión por defecto en modo online no es estrictamente causal: el filtro de mediana centrado de 25 tramas espera 12 tramas posteriores (96 ms). Con `median 1` la decisión sí es causal.
- El umbral (0,6) se ajustó sobre `ami_mh_dev_v1`; puede no ser óptimo para otros dominios o condiciones acústicas.
- El modelo está entrenado como diarización de un solo hablante: no distingue interlocutores, solo habla frente a no habla.
- No se especifican los idiomas ni la composición del dataset de entrenamiento, por lo que el comportamiento fuera de los dominios evaluados (AMI, LibriCSS, AISHELL-5 y los 21 conjuntos de v1) no está caracterizado.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede haber falsos positivos en audio con música, ruido o habla superpuesta.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar al autor y conservar el aviso de licencia.
- Para usar `VoiceActivityDetector.for_mode`, la CLI `espnet detect` y la herramienta MCP `detect` es necesario esperar a la fusión del PR espnet/espnet#7041 y a la siguiente release; hasta entonces debe usarse `DiarizeSpeech` y aplicar la regla de decisión manualmente.
- El repositorio figura con tamano 0.0 GB, lo que puede indicar que los pesos no están alojados en el repo o que la información de tamano no es fiable.

## Enlaces

- Hugging Face: https://huggingface.co/espnet/frontia_vad_v2_3
- Pull request de ESPnet: https://github.com/espnet/espnet/pull/7041
- ESPnet (repositorio principal): https://github.com/espnet/espnet
- Modelo anterior de referencia: https://huggingface.co/espnet/frontia_vad_v1_offline
