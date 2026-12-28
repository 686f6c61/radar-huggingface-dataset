# luxuansang/chotu-tts-vi

## Resumen

Chotu-TTS Vietnamese es un modelo de síntesis de voz (text-to-speech) en vietnamita de tamano extremadamente reducido: 898.886 parametros y un fichero de pesos de 3,6 MB. Lo publica el usuario luxuansang en Hugging Face como un ajuste fino (fine-tuning) de Chotu-TTS v0.3 de KingNish, entrenado sobre audio sintetizado por VieNeu-TTS v3 Turbo como modelo profesor. Genera audio a 24 kHz directamente en CPU, sin necesidad de GPU.

El modelo resuelve un caso de uso muy concreto: leer texto vietnamita en voz alta en dispositivos con recursos muy limitados o sin acelerador grafico. Ofrece dos voces fijas (una femenina y una masculina), sin clonacion de voz, y su calidad es inferior a la de su profesor en naturalidad, aunque el autor reporta una tasa de error de reconocimiento inferior en una evaluacion pequena. Es relevante ahora por su huella minima (3,6 MB) y su capacidad de ejecucion en CPU, lo que lo hace apto para sistemas embebidos o despliegues sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo TTS pequeno derivado de Chotu-TTS v0.3; emplea frontend de texto de Bambu Breeze y vocoder ajustado) |
| Parametros totales | 898.886 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el texto largo se divide en frases) |
| Tipos de cuantizacion | No disponible; pesos en PyTorch (`torch.load(..., weights_only=True)`) |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, fichero `chotu_vi_vieneu.pt`); no hay exportacion ONNX ni `.ctts` |
| Frecuencia de muestreo | 24 kHz |
| Voces | 2 fijas: `thuc-doan` (femenina) y `adam` (masculina) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint de Chotu-TTS v0.3 y se ajusta en varias etapas. Primero se hizo fine-tuning con voz sintetica en vietnamita de Bambu Breeze (dos voces del sur) y con frases de fechas. Despues se ajusto sobre voz sintetica de VieNeu-TTS v3 Turbo (snapshot `b5daee7`): 22.000 clips, 12,95 horas y dos voces. Finalmente se ajusto el vocoder con caracteristicas extraidas del audio de VieNeu. Todo el entrenamiento se realizo en CPU.

El modelo necesita el codigo del repositorio de GitHub y el frontend de texto en vietnamita de Bambu Breeze para funcionar. Los pesos liberados provienen de una cadena con algunas etapas manuales adicionales, por lo que ejecutar los scripts actuales no reproduce exactamente el modelo publicado. No se reportan datos sobre uso de RLHF o DPO.

## Capacidades

- Sintesis de voz en vietnamita a 24 kHz en CPU.
- Dos voces fijas predefinidas (`thuc-doan`, `adam`), sin clonacion de voz.
- Normalizacion de texto mediante el frontend de Bambu Breeze; las fechas se reescriben en estilo hablado del sur (por ejemplo, 2025 se lee "hai ngan hai muoi lam").
- Segmentacion de texto largo en frases para su sintesis.
- No se reporta soporte de tool calling, agentes ni otras modalidades.
- El autor indica que funciona bien con frases cortas y cotidianas.

## Casos de uso

- Lectura de notificaciones y avisos en dispositivos sin GPU: el modelo se ejecuta en CPU con 3,6 MB de pesos, por lo que puede integrarse en sistemas embebidos o mini-PC para leer mensajes cortos en vietnamita.
- Sistemas de accesibilidad para personas con discapacidad visual: puede convertir texto en voz en tiempo real en dispositivos de bajo coste, aunque la calidad es inferior a modelos mas grandes.
- Robotica y kioscos con recursos muy limitados: al no requerir GPU, es candidato para avisos locales en tiendas o terminales de informacion.
- Prototipado rapido de aplicaciones TTS en vietnamita: el despliegue con Docker y los scripts del repositorio permiten generar audio de muestra en minutos.
- Generacion de anuncios y motivadores de voz en entornos industriales o de hogar inteligente: el modelo produce audio a 24 kHz para mensajes cortos de estado.
- Educacion y lectura de frases basicas en vietnamita: apto para ejercicios de pronunciacion de frases cotidianas, con la advertencia de que debe indicarse a los oyentes que la voz es sintetica.

## Benchmarks y rendimiento

El autor reporta una evaluacion con tasa de error de silabas medida por un reconocedor (faster-whisper large-v3-turbo) sobre 19 frases generales por voz no incluidas en entrenamiento. Menor es mejor.

| Audio | `thuc-doan` | `adam` |
|---|---|---|
| Profesor VieNeu-TTS | 14,6% | 7,0% |
| Este modelo | 8,3% | 6,4% |

El propio autor advierte de que el conjunto es pequeno (157 silabas), que un error inferior al del profesor no implica mejor calidad o naturalidad, y que no se realizo ninguna prueba de escucha formal (como MOS).

## Requisitos de hardware

- Inferencia en CPU: el autor indica que corre en CPU sin GPU; el peso en memoria es minimo (3,6 MB de pesos mas el runtime de Python y PyTorch).
- GPU recomendadas: no necesarias; cualquier CPU es suficiente segun la model card.
- Opciones de despliegue: Docker con el Dockerfile `docker/vi-runtime.Dockerfile` del repositorio de GitHub; los scripts `scripts/fetch_vi_assets.sh` y `scripts/run_vi_speak.sh`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; tampoco hay exportacion ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada (el autor solo indica que corre en CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Voces | Licencia | Ejecucion en CPU |
|---|---|---|---|---|---|
| Chotu-TTS Vietnamese (este modelo) | 898.886 (3,6 MB) | Vietnamita | 2 fijas | Apache-2.0 | Si, segun model card |
| VieNeu-TTS v3 Turbo (profesor) | No disponible | Vietnamita | Voces predefinidas | Apache-2.0 | No disponible |
| Bambu Breeze (frontend de texto) | No disponible | Vietnamita | No disponible | Apache-2.0 | No disponible |
| Chotu-TTS v0.3 (base) | No disponible | No disponible | No disponible | Apache-2.0 | No disponible |

El autor recomienda usar VieNeu-TTS directamente cuando la calidad importa mas que el tamano. No se han proporcionado datos de parametros ni contexto de los modelos comparados mas alla de lo indicado.

## Limitaciones y advertencias

- Solo dos voces fijas; no soporta clonacion de voz.
- Menos natural y con entonacion mas uniforme que el profesor VieNeu-TTS v3 Turbo.
- Entrenado con clips cortos; el texto largo se divide en frases.
- No se han probado palabras en ingles, abreviaturas ni simbolos inusuales.
- La evaluacion es pequena (157 silabas) y no incluye pruebas formales de naturalidad (MOS); la tasa de error del reconocedor no mide calidad tonal.
- Uso previsto: lectura de texto en vietnamita en dispositivos pequenos o solo CPU. No debe usarse para suplantar identidades ni enganar; debe avisarse a los oyentes de que la voz es sintetica.
- Las declaraciones sobre consentimiento de los hablantes de las voces predefinidas y el uso comercial son las publicadas por las fuentes originales y no han sido verificadas ni revisadas legalmente.
- El modelo no tiene exportacion ONNX ni `.ctts`, y requiere el codigo del repositorio y el frontend de Bambu Breeze.

## Enlaces

- Hugging Face: https://huggingface.co/luxuansang/chotu-tts-vi
- Repositorio de codigo: https://github.com/sang-lu/chotu-tts-vi
- Modelo base Chotu-TTS v0.3: https://huggingface.co/KingNish/Chotu-TTS-v0.3
- Profesor VieNeu-TTS v3 Turbo: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- Frontend de texto Bambu Breeze: https://huggingface.co/Achilles822/bambu-breeze
- Registro de entrenamiento: https://github.com/sang-lu/chotu-tts-vi/blob/main/docs/notes/vi-pilot.md
- Muestras de audio: https://huggingface.co/luxuansang/chotu-tts-vi/resolve/main/samples/thuc-doan.wav y https://huggingface.co/luxuansang/chotu-tts-vi/resolve/main/samples/adam.wav
- Pesos del modelo: https://huggingface.co/luxuansang/chotu-tts-vi/resolve/main/chotu_vi_vieneu.pt
