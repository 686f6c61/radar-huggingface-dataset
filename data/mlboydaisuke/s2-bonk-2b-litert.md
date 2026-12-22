# mlboydaisuke/S2-Bonk-2B-LiteRT

## Resumen

S2-Bonk-2B-LiteRT es una conversión no oficial a LiteRT (TFLite) del modelo S2-Bonk (2B) de Superwhisper, un detector de eventos sonoros vocales que identifica efectos de sonido producidos con la voz (silbidos, beatboxing, imitaciones de motores, disparos, canto de garganta, sílabas cantadas) dentro de una grabación de audio y devuelve las marcas temporales de inicio y fin de cada uno. El modelo está diseñado explícitamente para ignorar el habla ordinaria, de modo que puede distinguir una conversación normal de un efecto vocal imitado.

La conversión, realizada por el usuario mlboydaisuke, cuantiza a 8 bits las capas densas del encoder y reescribe el preprocesado en NumPy para que el modelo pueda ejecutarse en dispositivos con LiteRT. El archivo resultante (`s2bonk_int8.tflite`, 2,01 GB) mantiene el comportamiento del original en las pruebas realizadas: sobre ocho grabaciones de 3,6 a 35 segundos, ambos producen el mismo número de segmentos detectados y los tiempos de inicio y fin coinciden dentro de 40 ms (un frame de puntuación).

Es relevante ahora porque demuestra que un modelo de detección de eventos sonoros de 2B parámetros puede ejecutarse en un móvil Android (Pixel 8a) con LiteRT sobre CPU en aproximadamente 1,7 segundos por ventana de 20 segundos, con unos 3,8 GB de memoria, lo que abre la puerta a la detección de efectos vocales en dispositivo sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base S2-Bonk; encoder con capas densas cuantizadas a 8 bits, resto de pesos en float32) |
| Parametros totales | 2B (según nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; procesa ventanas de audio de 20 segundos con solapamiento (entrada float32 de forma [1, 2001, 128]) |
| Tipos de cuantizacion | Pesos de capas densas del encoder en int8; resto de pesos en float32 |
| Idiomas soportados | No disponible (modelo de audio, no de texto; no se especifican idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite / LiteRT (`s2bonk_int8.tflite`, 2,01 GB) |
| Libreria | litert |
| Pipeline | audio-classification |
| Tarea | Detección de eventos sonoros vocales (vocal SFX) |
| Entrada | Audio mono a 16 kHz; tensor float32 [1, 2001, 128] y tensor int32 [3] |
| Salida | Tensor float32 [1, 502] con puntuaciones; se conservan las N primeras (N = tercer valor del tensor int32) |
| Resolucion temporal | Una puntuación cada 40 ms |
| Revision base | superwhisper/s2-bonk en revisión 62d0c326 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base S2-Bonk más allá de que es un modelo de 2B parámetros con un encoder cuyas capas densas han sido cuantizadas a 8 bits en esta conversión. El modelo incluye pesos de encoder afinados a partir de CohereLabs/cohere-transcribe-2.0 (también Apache 2.0), según indica el aviso de licencia.

El preprocesado se ha reescrito en NumPy e incluye ventanas de Hann (`hann.npy`), filtros mel (`mel_filters.npy`) y un archivo de configuración (`host.json`). El modelo procesa audio en ventanas de 20 segundos con solapamiento cuando la grabación supera esa duración. La decodificación de segmentos (`decode_spans`) fusiona sonidos separados por hasta medio segundo en un único segmento y descarta segmentos de menos de 0,18 segundos, replicando el comportamiento del original. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Detección de efectos sonoros vocales: silbidos, beatboxing, imitaciones de motor, imitaciones de disparo, canto de garganta y sílabas cantadas.
- Distinción entre habla ordinaria y efectos vocales: el modelo está diseñado para no marcar el habla normal como efecto sonoro.
- Localización temporal: devuelve inicio y fin de cada segmento en segundos, con una puntuación de confianza (máximo tras filtro de mediana sobre tres puntuaciones).
- Procesamiento de grabaciones largas mediante ventanas solapadas de 20 segundos.
- Ejecución en dispositivo (on-device) mediante LiteRT sobre CPU.
- No soporta generación de texto, tool calling, agentes, visión ni audio generativo: es un clasificador de audio.

## Casos de uso

- Edición de vídeo y podcast: detectar automáticamente silbidos, beatboxing o imitaciones en una grabación para marcar regiones de interés o generar subtítulos descriptivos, aprovechando la localización temporal con resolución de 40 ms.
- Moderación de contenido en apps de audio: filtrar o etiquetar clips que contienen imitaciones de disparos u otros efectos vocales potencialmente sensibles, con procesamiento local que evita subir el audio a la nube.
- Apps móviles de música y creación: en un Pixel 8a el modelo ejecuta una ventana de 20 segundos en unos 1,7 segundos sobre CPU con 4 hilos y unos 3,8 GB de memoria, lo que permite integrar la detección en una app Android sin servidor.
- Indexación y búsqueda de archivos de audio: procesar archivos largos por ventanas solapadas de 20 segundos para etiquetar segmentos con efectos vocales y permitir búsquedas por tipo de sonido.
- Investigación en análisis de audio: obtener segmentos etiquetados de forma reproducible (el script permite guardar todas las puntuaciones con `--save scores.npy`) para construir datasets o validar otros detectores.
- Automatización de flujos de postproducción: integrar el script `s2bonk_litert.py` en pipelines que reciben un WAV mono de 16 kHz y devuelven JSON con los segmentos detectados, por ejemplo para disparar cortes automáticos o insertar marcadores en una línea de tiempo.
- Prototipado en dispositivos de bajo consumo: el modelo funciona en CPU x86-64 con Python 3.12 y en Android vía LiteRT, lo que permite validar casos de uso antes de portar el preprocesado y la decodificación a una app nativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo de clasificación de audio. La model card incluye una comparación funcional entre el original (PyTorch, CPU Linux) y esta conversión LiteRT sobre ocho grabaciones:

| Grabación | Duración | Original (s) | Esta conversión (s) |
|---|---:|---|---|
| Habla leída | 5,9 s | ninguno | ninguno |
| Habla leída | 29,4 s | ninguno | ninguno |
| Silbido | 11,7 s | 0,84–3,92, 4,44–11,60 | 0,84–3,92, 4,44–11,56 |
| Sílabas cantadas | 13,7 s | 0,00–2,04, 2,96–4,24, 4,84–5,72, 6,56–12,68 | idéntico |
| Canto de garganta | 15,5 s | 2,72–14,72 | idéntico |
| Imitación de disparo | 3,6 s | 0,36–1,96 | idéntico |
| Habla, beatboxing, habla | 15,7 s | 4,96–9,84 | idéntico |
| Habla, imitación de motor, habla | 35,0 s | 12,72–21,48 | 12,72–21,44 |

Ambos modelos detectaron el mismo número de segmentos (diez en total) y todos los inicios y fines coincidieron dentro de 40 ms. En un Intel Xeon E5-2620 v3, las ocho grabaciones tardaron entre 7 y 14 segundos cada una (incluida la carga del modelo) con un pico de memoria de unos 4,3 GB. En un Pixel 8a, la ejecución en CPU con LiteRT tardó 1,7 segundos de media en tres ejecuciones con 4 hilos (sin carga ni preprocesado) y unos 3,8 GB de memoria; con la GPU activada, el mismo input tardó 22 segundos.

## Requisitos de hardware

- VRAM/memoria estimada: unos 4,3 GB de pico en CPU x86-64 durante la inferencia con carga incluida; unos 3,8 GB en Pixel 8a.
- GPU recomendadas: no se especifican; la model card recomienda usar CPU. Con GPU activada en Pixel 8a el rendimiento empeora (22 s frente a 1,7 s).
- Cabe en GPU de consumo: no hay datos de ejecución en GPU de consumo; el modelo está pensado para CPU.
- Opciones de despliegue: LiteRT (`ai-edge-litert==2.5.0`) con Python 3.12 en Linux x86-64, y LiteRT en Android (probado en Pixel 8a). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 7–14 s por grabación de 3,6 a 35 s en Intel Xeon E5-2620 v3 (con carga); 1,7 s por ventana de 20 s en Pixel 8a con 4 hilos. Cada ejecución consume una ventana completa de 20 segundos independientemente de la duración real de la grabación.
- No probado en: Mac, Windows, iPhone, NPU ni móviles distintos del Pixel 8a.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de detección de efectos sonoros vocales en la documentación proporcionada. Como referencia del linaje del modelo:

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| S2-Bonk-2B-LiteRT (este) | 2B | TFLite/LiteRT, encoder en int8 | Apache 2.0 | Conversión no oficial, preprocesado en NumPy, ejecución on-device en CPU |
| superwhisper/s2-bonk (original) | 2B | No disponible (PyTorch según la model card) | Apache 2.0 | Incluye dos cabezas adicionales para apps con Cohere Transcribe 2.0, no convertidas aquí |
| CohereLabs/cohere-transcribe-2.0 | No disponible | No disponible | Apache 2.0 | Origen de los pesos del encoder afinados |

## Limitaciones y advertencias

- Conversión no oficial y modificada: los pesos de las capas densas del encoder están cuantizados a 8 bits y el preprocesado se ha reescrito en NumPy; el autor indica que la velocidad aún se está ajustando.
- El benchmark de recall y falsos positivos de la model card original no se ha ejecutado sobre este archivo; esas cifras corresponden a los archivos originales.
- Solo se ha convertido el modelo 2B independiente; las dos cabezas adicionales para apps que ya ejecutan Cohere Transcribe 2.0 no están incluidas.
- No hay código de app Android: una app debe portar el preprocesado, el ventaneo y `decode_spans` desde `s2bonk_litert.py`.
- Usar CPU: con GPU activada en Pixel 8a el modelo sigue ejecutando la mayor parte en CPU y el mismo input tarda 22 segundos frente a 1,7 segundos.
- Cada ejecución consume una ventana completa de 20 segundos aunque la grabación sea más corta.
- No probado en Mac, Windows, iPhone, NPU ni móviles distintos del Pixel 8a.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existen falsos positivos y falsos negativos en la detección de efectos vocales; no se publican tasas de error para esta conversión.
- Licencia Apache 2.0 con obligaciones del NOTICE: escribir el nombre exactamente como "S2-Bonk", acreditar a Superwhisper como origen e indicar claramente cuando una versión está modificada. Los pesos del encoder provienen de CohereLabs/cohere-transcribe-2.0, también Apache 2.0.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/S2-Bonk-2B-LiteRT
- Modelo base original: https://huggingface.co/superwhisper/s2-bonk
- Revisión base concreta: https://huggingface.co/superwhisper/s2-bonk/tree/62d0c326f5dd066f254aadefa56f25a161235da5
- Modelo de origen de los pesos del encoder: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Licencia: https://huggingface.co/mlboydaisuke/S2-Bonk-2B-LiteRT/blob/main/LICENSE
- Aviso de licencia: https://huggingface.co/mlboydaisuke/S2-Bonk-2B-LiteRT/blob/main/NOTICE
