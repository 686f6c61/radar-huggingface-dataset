# mlboydaisuke/S2-Bonk-2B-LiteRT

## Resumen

S2-Bonk-2B-LiteRT es una conversión no oficial del modelo S2-Bonk (2B) de Superwhisper a formato LiteRT/TFLite, orientada a la ejecución en dispositivo (on-device). El modelo detecta en grabaciones de audio efectos sonoros producidos con la voz (silbidos, beatboxing, imitaciones de motores, disparos, canto gutural, etc.) y devuelve los intervalos de inicio y fin de cada uno, ignorando el habla ordinaria. La conversión ya está realizada por el usuario mlboydaisuke.

El proceso de conversión cuantiza a 8 bits los pesos de las capas densas del encoder (el resto de pesos permanecen en float32) y reescribe el preprocesado en NumPy para eliminar dependencias de PyTorch. El resultado es un único fichero `s2bonk_int8.tflite` de 2,01 GB (repositorio de 2,0 GB) que puede ejecutarse en CPU con la librería `ai-edge-litert`, incluyendo teléfonos Android como el Pixel 8a.

Su relevancia radica en habilitar la detección de efectos vocales en tiempo de ejecución sin servicios en la nube, con una salida JSON de spans con confianza por detección y una ventana de análisis de 20 segundos con solapamiento. Es un proyecto en desarrollo activo: la propia model card indica que la velocidad «still being tuned».

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer de audio con capas densas (base: superwhisper/s2-bonk, encoder ajustado a partir de CohereLabs/cohere-transcribe-2.0); detalles internos no disponibles |
| Parametros totales | 2B (denominación del modelo base; recuento exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 20 s con solapamiento; grabaciones más largas se procesan en ventanas solapadas de 20 s |
| Tipos de cuantizacion | Capas densas del encoder en int8; resto de pesos en float32 |
| Idiomas soportados | No disponible (la detección es independiente del idioma; el habla se ignora) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (LiteRT); fichero `s2bonk_int8.tflite`; entrada float32 [1, 2001, 128] + int32 [3]; salida float32 [1, 502] |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de S2-Bonk (2B) en detalle; se deriva del modelo base `superwhisper/s2-bonk`, cuyo encoder incorpora pesos ajustados a partir de `CohereLabs/cohere-transcribe-2.0` (también Apache 2.0). La conversión a LiteRT ha cuantizado a 8 bits los pesos de las capas densas del encoder, dejando el resto en float32, y ha reescrito el preprocesado (ventanas de 20 s con solapamiento, filtros mel y ventana de Hann) en NumPy a partir de `host.json`, `hann.npy` y `mel_filters.npy`.

El entrenamiento original (composición del dataset, número de tokens, uso de RLHF/DPO) no está disponible en la información proporcionada. La conversión se realizó desde la revisión `62d0c326` de `superwhisper/s2-bonk`. La inferencia produce puntuaciones por frame (una cada 40 ms, 502 frames por ventana de 20 s) y aplica una mediana de orden 3, fusionando sonidos separados por hasta 0,5 s y descartando spans de menos de 0,18 s.

## Capacidades

- Detección de efectos sonoros vocales (sound-event-detection) en grabaciones de audio: silbidos, beatboxing, canto pentasilábico, canto gutural, imitación de motores, imitación de disparos, entre otros.
- Segmentación temporal con inicio, fin y confianza por span, en formato JSON.
- Separación explícita de habla ordinaria: el modelo está diseñado para ignorar la voz hablada y detectar solo efectos imitados con la voz.
- Procesamiento de grabaciones largas mediante ventanas solapadas de 20 s.
- Ejecución en CPU mediante LiteRT (XNNPACK) y en dispositivos Android (probado en Pixel 8a).
- API de Python importable: clases `S2BonkLiteRT` y función `decode_spans`.
- Salida de puntuaciones por frame (cada 40 ms) con opciones `--save scores.npy`.
- No dispone de soporte de tool calling, agentes, visión, ni capacidades multilingües de generación de texto: es un clasificador de audio.

## Casos de uso

- Edición de audio y postproducción: localizar automáticamente en una grabación de voz los segmentos de beatboxing o silbido para aislarlos, recortarlos o etiquetarlos antes de exportar pistas.
- Búsqueda y etiquetado de archivos de audio: indexar horas de grabaciones con spans de inicio/fin y confianza para recuperar, por ejemplo, todos los minutos de canto gutural en un archivo extenso.
- Aplicaciones móviles de producción musical: detección de sonidos vocales en tiempo de ejecución en Android (probado en Pixel 8a) sin enviar audio a la nube, gracias a la conversión a LiteRT y al uso de CPU.
- Sincronización y alineado en vídeo: usar los spans para colocar marcadores o subtítulos de efectos sonoros en editor de vídeo, con precisión de 40 ms en los bordes respecto al modelo original.
- Filtrado de contenido en plataformas de voz: marcar grabaciones con efectos vocales no declarados (imitaciones de disparos, motores) o verificar que un audio es solo habla y no contiene efectos.
- Investigación y benchmarks de on-device: comparar el rendimiento de la versión int8 LiteRT frente al modelo original en PyTorch sobre conjuntos de grabaciones de prueba, usando el script `s2bonk_litert.py` como referencia.
- Automatización de comprobaciones en pipelines de audio: invocar el script en lote sobre carpetas de `clip.wav` (mono, 16 kHz) y consumir el JSON de salida en un proceso de CI/control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (como MMLU, HumanEval o GSM8K) al tratarse de un modelo de clasificación de audio. La model card incluye una comparación de conjuntos de spans entre el modelo original en PyTorch (CPU, Linux) y la conversión LiteRT sobre ocho grabaciones, ejecutada en un AMD Ryzen 7 5800X, con coincidencia de número de spans y bordes dentro de 40 ms:

| Grabación | Duración | Original (s) | Esta conversión (s) |
|---|---:|---|---|
| Habla leída | 5,9 s | none | none |
| Habla leída | 29,4 s | none | none |
| Silbido | 11,7 s | 0,84–3,92, 4,44–11,60 | 0,84–3,92, 4,44–11,56 |
| Sílabas cantadas | 13,7 s | 0,00–2,04, 2,96–4,24, 4,84–5,72, 6,56–12,68 | igual |
| Canto gutural | 15,5 s | 2,72–14,72 | igual |
| Disparo imitado | 3,6 s | 0,36–1,96 | igual |
| Habla, beatbox, habla | 15,7 s | 4,96–9,84 | igual |
| Habla, motor imitado, habla | 35,0 s | 12,72–21,48 | 12,72–21,44 |

En un Intel Xeon E5-2620 v3, el disparo imitado empezó en 0,40 s (40 ms de diferencia respecto al original). En el Pixel 8a, ejecutando en CPU con el benchmark de LiteRT, la conversión produjo el mismo inicio y fin, con un coste de una ventana completa de 20 s por ejecución independientemente de la duración del clip.

## Requisitos de hardware

- VRAM/RAM estimada: en CPU, el proceso alcanzó un pico de unos 4,3 GB de memoria con el modelo cargado sobre el Xeon E5-2620 v3.
- GPU recomendadas: no hay datos de GPU; la model card indica explícitamente «Use the CPU» y advierte que, con la GPU activada en el Pixel 8a, la mayor parte del modelo seguía ejecutándose en CPU y la ejecución era más lenta. No se probaron NPUs.
- Compatibilidad con GPU de consumo: no evaluada (no disponible).
- Despliegue: LiteRT (`ai-edge-litert==2.5.0`) en Linux x86-64 con Python 3.12; script `s2bonk_litert.py`; Android por medio de LiteRT (requiere portar el preprocesado, el ventaneo y `decode_spans`).
- Latencia y throughput: en el Intel Xeon E5-2620 v3, grabaciones de 3,6 a 35 s tardaron entre 7 y 14 s cada una, incluyendo la carga del modelo; grabaciones más largas requieren más tiempo. En el Pixel 8a, cada ejecución consume una ventana completa de 20 s.
- Memoria de almacenamiento: fichero `s2bonk_int8.tflite` de 2,01 GB (repositorio de 2,0 GB).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos de detección de efectos sonoros vocales ni con modelos de audio de tamaño similar.

| Modelo | Parámetros | Contexto/ventana | Licencia | Disponibilidad |
|---|---:|---|---|---|
| S2-Bonk-2B-LiteRT (esta ficha) | 2B (base) | 20 s (ventanas solapadas) | Apache 2.0 | Hugging Face (mlboydaisuke/S2-Bonk-2B-LiteRT) |
| superwhisper/s2-bonk (Original) | 2B | 20 s (ventanas solapadas) | Apache 2.0 | Hugging Face (superwhisper/s2-bonk) |
| CohereLabs/cohere-transcribe-2.0 | No disponible | No disponible | Apache 2.0 | Hugging Face (CohereLabs/cohere-transcribe-2.0) |

## Limitaciones y advertencias

- Riesgo de alucinación: en el contexto de detección de eventos, falsos positivos; la model card advierte que las cifras de recall y falsas alarmas publicadas para el original corresponden a los ficheros originales y no se han ejecutado sobre esta conversión.
- Rendimiento en GPU: con GPU activada en Pixel 8a, la mayor parte del cálculo seguía en CPU y era más lenta; se recomienda ejecutar en CPU con XNNPACK.
- Entradas: solo grabaciones mono a 16 kHz; el preprocesado, el ventaneo y `decode_spans` hay que portarlos manualmente para aplicaciones Android.
- No se han probado Macs, Windows, iPhone, NPUs ni teléfonos distintos del Pixel 8a.
- Solo se convierte el modelo base de 2B; las dos cabezas añadidas para aplicaciones que ya ejecutan Cohere Transcribe 2.0 no están convertidas.
- Duración y latencia: cada ejecución consume una ventana completa de 20 s aunque la grabación sea más corta; grabaciones largas tardan proporcionalmente más (7–14 s para clips de 3,6–35 s en un Xeon E5-2620 v3).
- Licencia: Apache 2.0, pero el NOTICE exige escribir el nombre exactamente como «S2-Bonk», acreditar a Superwhisper como origen y declarar claramente las versiones modificadas.
- La conversión es no oficial y modificada (cuantización int8 de capas densas y reescritura del preprocesado en NumPy); el autor indica que la velocidad está en ajuste y se publicarán actualizaciones.
- No se dispone de información sobre sesgos, idiomas soportados ni cobertura de efectos vocales fuera de los ejemplos documentados (silbido, beatboxing, canto, canto gutural, motor y disparo imitados).

## Enlaces

- [Hugging Face: mlboydaisuke/S2-Bonk-2B-LiteRT](https://huggingface.co/mlboydaisuke/S2-Bonk-2B-LiteRT)
- [Modelo base: superwhisper/s2-bonk](https://huggingface.co/superwhisper/s2-bonk)
- [Revisión del modelo base usada en la conversión](https://huggingface.co/superwhisper/s2-bonk/tree/62d0c326f5dd066f254aadefa56f25a161235da5)
- [Licencia Apache 2.0 del repositorio](https://huggingface.co/mlboydaisuke/S2-Bonk-2B-LiteRT/blob/main/LICENSE)
- [NOTICE del repositorio](https://huggingface.co/mlboydaisuke/S2-Bonk-2B-LiteRT/blob/main/NOTICE)
- [CohereLabs/cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
