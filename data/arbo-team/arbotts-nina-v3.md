# arbo-team/arbotts-nina-v3

## Resumen

ArboTTS Nina v3.0 es un modelo de sintesis de voz (text-to-speech) bilingue indonesio-ingles desarrollado por ARBO-TEAM, disenado especificamente para manejar code-switching nativo entre ambos idiomas. Se distribuye como un unico fichero ONNX en FP32 de 60,57 MB con 23,66 millones de parametros, derivado de la arquitectura VITS de un solo hablante y afinado a partir de un checkpoint de dominio publico de `rhasspy/piper-checkpoints`.

La relevancia de esta version radica en su limpieza de licencias: elimina toda la ascendencia `CC BY-NC-SA 4.0` presente en las versiones anteriores v2.6 y v2.7, quedando bajo licencia Apache-2.0 con fines comerciales permitidos. Ademas, esta optimizado para inferencia en CPU sin GPU, con latencias declaradas de 112-155 ms por frase en portatiles estandar, lo que lo hace adecuado para despliegues en entornos con recursos limitados.

El modelo se entreno con un corpus de 3.426 clips (3,863 horas) sintetizados mediante `Ekam/Libra-TTS`, con filtrado dual por calidad (UTMOS >= 3,20 y verificacion ASR con `faster-whisper small`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (un solo hablante), 22.050 Hz mono PCM |
| Parametros totales | 23,66 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | FP32 (unico formato publicado en esta version) |
| Idiomas soportados | Indonesio (id) e ingles (en), con code-switching nativo |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero `arbotts_v3_nina_fp32.onnx`, 63.516.051 bytes) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura VITS de un solo hablante con 23,66 millones de parametros y salida de audio a 22.050 Hz en mono. Se parte del checkpoint `en/en_US/ljspeech/medium/lj-med_1000.ckpt` de `rhasspy/piper-checkpoints`, de dominio publico o CC0, lo que garantiza que no haya ascendencia de pesos con licencias no comerciales como `news_tts` o `lessac`.

El afinado se realizo sobre un corpus de 3.426 clips bilingues que suman 3,863 horas, compuesto por 2.376 clips en indonesio y 1.050 clips con code-switching indonesio-ingles. El corpus se sintetizo mediante `Ekam/Libra-TTS`, destilado de `Qwen3-TTS`, y se filtro con dos criterios: UTMOS >= 3,20 (con media de 4,0042 y mediana de 4,0391) y verificacion mediante ASR con `faster-whisper small`. El mejor checkpoint fue `epoch=1077-val_mos=3.8400.ckpt`, con `val_mos` de 3,8400 y `val_mel` de 0,4117.

Los parametros de inferencia por defecto son `speed=1.0`, `noise_scale=0.45` y `noise_w=0.65`.

## Capacidades

- Sintesis de voz bilingue indonesio-ingles con pronunciacion nativa de code-switching (mezcla de ambos idiomas dentro de una misma frase).
- Generacion de audio a 22.050 Hz mono en formato PCM.
- Inferencia en CPU sin necesidad de GPU, con latencias declaradas de 112-155 ms por frase.
- Control de velocidad de habla mediante el parametro `speed`.
- Control de variabilidad y expresividad mediante `noise_scale` y `noise_w`.
- Integracion mediante la libreria Python `arboTTS` (MIT) y linea de comandos (`arbotts -t nina "..." -o salida.wav`).
- Compatibilidad con el ecosistema Piper/ONNX.
- No dispone de soporte de tool calling, agentes, vision, audio de entrada ni modo de razonamiento; es exclusivamente un modelo TTS.

## Casos de uso

- Atencion al cliente automatizada en Indonesia: el modelo puede generar respuestas habladas en indonesio con inserciones naturales de terminos en ingles (por ejemplo, "meeting", "deploy", "deadline"), algo habitual en entornos corporativos indonesios, sin necesidad de GPU en el servidor.
- Sistemas de anuncios y megafonia en aeropuertos, estaciones o comercios: la baja latencia en CPU (112-155 ms por frase) permite generar avisos en tiempo real en hardware modesto, con soporte para mensajes mixtos indonesio-ingles.
- Asistentes de voz embebidos en dispositivos IoT o Raspberry Pi: el fichero ONNX de 60,57 MB y la inferencia solo en CPU lo hacen viable en dispositivos con recursos limitados.
- Generacion de audiolibros o contenido educativo bilingue: la licencia Apache-2.0 permite uso comercial, por lo que se puede emplear en productos editoriales o plataformas de aprendizaje de idiomas.
- Accesibilidad y lectura de pantalla: integracion en aplicaciones de lectura de texto a voz para usuarios indonesios que consumen contenido en ingles, con pronunciacion coherente en ambos idiomas.
- Prototipado rapido de productos de voz: la instalacion via `pip install git+https://github.com/ARBO-TEAM/arboTTS.git` y la API Python (`ArboTTS(tier="nina")`) permiten integrar TTS en pocos minutos sin infraestructura GPU.
- Dooblaje o locucion de videos cortos para redes sociales: la licencia comercial limpia y la calidad UTMOS media de 4,0728 en el benchmark de code-switching lo hacen adecuado para contenido comercial generado automaticamente.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| UTMOS medio en benchmark de code-switching ID-EN (5 frases, CPU FP32) | 4,0728 |
| UTMOS medio en ArboTTS v2.7.2 (referencia anterior) | 3,4853 |
| Mejora respecto a v2.7.2 | +0,5875 |
| Latencia CPU por frase | 112-155 ms |
| `val_mos` del mejor checkpoint | 3,8400 |
| `val_mel` del mejor checkpoint | 0,4117 |
| UTMOS medio del corpus de entrenamiento | 4,0042 |
| UTMOS mediano del corpus de entrenamiento | 4,0391 |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 MB (el modelo esta disenado para inferencia exclusiva en CPU).
- GPU recomendadas: no requerida; el modelo no necesita GPU.
- Cabe en cualquier CPU de portatil estandar, con latencias declaradas de 112-155 ms por frase.
- Opciones de despliegue: runtime ONNX (via `arboTTS` Python library o CLI `arbotts`), compatible con el ecosistema Piper/ONNX.
- Dependencia externa de fonemizacion: `espeak-ng` / `espeakng-loader` (GPL-3.0), que puede sustituirse por un backend G2P permisivo.
- Tamano en disco: 60,57 MB para el fichero ONNX FP32.
- Throughput y latencia detallados: 112-155 ms por frase en CPU estandar (dato declarado por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ArboTTS Nina v3.0 | 23,66 M | id, en (code-switching) | Apache-2.0 | ONNX FP32 | CPU-only, 22,05 kHz, comercial limpio |
| ArboTTS Nina v2.6/v2.7 | no disponible | id, en | CC BY-NC-SA 4.0 | ONNX (FP32 e int8) | No comercial; versiones anteriores |
| Piper (modelos base `rhasspy/piper-checkpoints`) | variable por checkpoint | multilingue | CC0 / dominio publico (checkpoints base) | ONNX | Ecosistema del que deriva este modelo |
| Ekam/Libra-TTS (corpus) | no disponible | id, en | Apache-2.0 | dataset | Corpus sintetico usado para el afinado, no modelo TTS comparable directamente |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de un solo hablante (voz "Nina"); no permite cambio de voz sin reentrenamiento o checkpoints adicionales.
- Solo se publica en FP32; no hay versiones cuantizadas (int8, int4) en esta release, lo que limita la reduccion de tamano en despliegues muy restringidos.
- El corpus de entrenamiento es completamente sintetico (generado con `Ekam/Libra-TTS`), lo que puede introducir artefactos o sesgos propios del modelo generador.
- Dependencia externa de `espeak-ng` (GPL-3.0) para fonemizacion: aunque los pesos son Apache-2.0, el runtime de fonemizacion impone obligaciones GPL-3.0 si se distribuye conjuntamente; el autor sugiere sustituirlo por un backend G2P permisivo.
- Riesgo de alucinacion o pronunciacion incorrecta en palabras poco frecuentes, nombres propios o terminos tecnicos fuera del dominio del corpus.
- No se han publicado evaluaciones con hablantes nativos ni pruebas de MOS subjetivo independientes; las metricas son UTMOS automaticas.
- La model card advierte explicitamente de no usar el modelo para suplantar a personas reales sin consentimiento explicito.
- El modelo esta orientado a indonesio e ingles; no hay garantia de pronunciacion correcta en otros idiomas.
- La fecha de creacion del repositorio (2026-12-22) y el hecho de tener 0 descargas y 0 likes indican que es una release muy reciente y sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/arbo-team/arbotts-nina-v3
- Repositorio de la libreria ArboTTS: https://github.com/ARBO-TEAM/arboTTS
- Model card extendida (versiones legacy): https://github.com/ARBO-TEAM/arboTTS/blob/main/MODEL_CARD.md
- Checkpoint base: `rhasspy/piper-checkpoints` (referenciado en la model card)
- Dataset de entrenamiento: `Ekam/Libra-TTS` (referenciado en la model card)
