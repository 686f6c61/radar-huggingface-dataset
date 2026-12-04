# fyychs/kitsune-wake-words

## Resumen

Kitsune wake word models es una coleccion de clasificadores de palabra de activacion (wake word) de pequeno tamano desarrollados por fyychs para Kitsune, un asistente de voz para Android que se conecta a un agente autoalojado. No se trata de un modelo de lenguaje generativo, sino de dos detectores de keyword spotting que siguen el patron "dnn" de openWakeWord sobre sus embeddings de voz de 96 dimensiones. Se distribuyen en dos formatos: `.owwc`, el formato propio de la aplicacion (cabecera JSON con la frase y los valores ajustados, seguida de pesos float32), y `.onnx` para su uso directo con openWakeWord.

El modelo resuelve un problema muy concreto: la deteccion fiable de frases de activacion ("Hey Kitsune" y "Hey Computer", con variantes como "Hallo", "Okay" o "Hi") en un dispositivo movil, con umbrales de confianza calibrados y una comprobacion de voz adicional en la aplicacion. Al estar entrenado exclusivamente con voces sinteticas, esta pensado para personalizarse anadiendo grabaciones del propio usuario mediante la herramienta `wake-model` de Kitsune.

La relevancia de esta ficha es limitada fuera de su nicho: no hay pipeline declarado, el repositorio pesa 0.0 GB y no cuenta con descargas ni likes en el momento de la consulta. Es un componente de infraestructura para un asistente concreto, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador DNN sobre embeddings de voz de 96 dimensiones (patron "dnn" de openWakeWord) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de audio, no modelo de secuencia de texto) |
| Tipos de cuantizacion | no disponible (pesos float32 en `.owwc`; `.onnx` exportado sin cuantizacion declarada) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `.owwc` (cabecera JSON + pesos float32) y `.onnx` |

## Arquitectura y entrenamiento

Cada modelo es un clasificador DNN que opera sobre los embeddings de voz de 96 dimensiones de openWakeWord, siguiendo su patron "dnn". Requiere en tiempo de ejecucion los componentes `melspectrogram` y `embedding_model` de openWakeWord (release v0.5.1), que no se incluyen en el repositorio. La salida es una puntuacion de confianza que se compara con un umbral: 0.9 para ambas frases, con un umbral aislado de 0.995 para "Hey Kitsune" cuando no se aplica la comprobacion de voz de la aplicacion.

El entrenamiento se realizo exclusivamente con voces sinteticas, sin grabaciones de personas reales. Las fuentes incluyen voces Piper entrenadas con datos CC0, CC BY 4.0 y de dominio publico (Thorsten, Kerstin, LibriTTS, LJ Speech, Hi-Fi TTS 92, Cori, Alba) y, para "Hey Kitsune", voces alemanas clonadas con Chatterbox Multilingual (MIT) a partir de hablantes de Multilingual LibriSpeech (CC BY 4.0). Los negativos y fondos proceden de Multilingual LibriSpeech y LibriSpeech (CC BY 4.0), clips de FSD50K bajo CC0 o CC BY, pistas de Free Music Archive bajo CC BY, CC BY-SA, CC0 o dominio publico, y respuestas de impulso de sala de OpenSLR 28 (Apache 2.0). El autor documenta cada fuente y licencia en `ATTRIBUTION.md`, `attribution_fma.tsv` y `attribution_fsd50k.tsv`.

## Capacidades

- Deteccion de palabra de activacion para las frases "Hey Kitsune" (con variantes "Hallo", "Okay", "Hi") y "Hey Computer" (con variantes "Hallo", "Okay").
- Clasificacion binaria de audio con puntuacion de confianza y umbral ajustable.
- Comprobacion de voz opcional en la aplicacion entre los umbrales 0.9 y 0.995 para "Hey Kitsune", que confirma la palabra mediante reconocimiento de voz.
- Soporte de dos idiomas: aleman e ingles.
- Integracion con openWakeWord mediante el formato `.onnx`.
- Integracion con la aplicacion Kitsune mediante el formato `.owwc`.
- Personalizacion mediante la herramienta `wake-model` de Kitsune, que entrena un modelo a partir de grabaciones hechas en la app.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Activacion por voz de un asistente Android autoalojado: el modelo detecta "Hey Kitsune" en el dispositivo y despierta al agente sin enviar audio continuo a un servidor, lo que reduce consumo y preserva la privacidad.
- Deteccion de "Hey Computer" en entornos de escritorio o moviles: util para invocar un asistente generico con una frase neutra, con umbral de 0.9 y confirmacion por reconocimiento de voz.
- Personalizacion por usuario en el hogar: a partir de las grabaciones hechas en la app con `wake-model`, se entrena un modelo adaptado a la voz del usuario, lo que en una muestra pequena de un hogar mejoro la tasa de deteccion para las dos voces entrenadas.
- Filtrado previo en pipelines de audio: usar el `.onnx` como primera etapa de un pipeline openWakeWord para descartar segmentos sin palabra de activacion antes de invocar un modelo mayor.
- Asistentes bilingues aleman/ingles: el soporte de ambos idiomas permite desplegar el mismo detector en hogares o dispositivos con usuarios de las dos lenguas.
- Evaluacion de tecnicas de entrenamiento sintetico: el modelo sirve como referencia para estudiar el rendimiento de clasificadores entrenados solo con voces Piper y clonadas, con metricas publicadas de falsos positivos y falsos negativos.

## Benchmarks y rendimiento

| Metrica | Hey Kitsune (diciembre 2026) | Hey Computer (noviembre 2026, umbral 0.9) |
|---|---|---|
| Llamadas sinteticas con voces no vistas | 70 % de 16.488 llamadas (siete condiciones, de limpio a ruido y musica) | 782 de 800 frases disparan |
| Llamadas reales de dos personas no vistas | 58 % | no disponible |
| Frases similares que activan el modelo | 0.8 % | no disponible (sin falsos disparos en los negativos de esa evaluacion) |
| Falsos arranques en 8,5 horas de audio (aleman e ingles, ruido y musica) | 0 | no disponible |
| Con comprobacion de voz | no disponible | 729 de 800 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un clasificador de audio de muy pequeno tamano, la huella es minima y cabe en CPU.
- GPU recomendadas: no aplica; el modelo esta pensado para ejecucion en dispositivo (Android) o CPU.
- Cabe en GPU consumer: si, aunque no es necesario; el despliegue tipico es en CPU o NPU movil.
- Opciones de despliegue: openWakeWord (runtime `.onnx`, release v0.5.1 con `melspectrogram` y `embedding_model`) y la aplicacion Kitsune (formato `.owwc`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| Kitsune wake word models | Clasificador DNN sobre embeddings openWakeWord | de, en | CC BY-SA 4.0 | no aplica | Hugging Face (0 descargas) |
| openWakeWord (modelos preentrenados) | Clasificador DNN sobre embeddings de 96 dimensiones | en (principalmente) | CC BY-NC-SA 4.0 segun README upstream | no aplica | GitHub / Hugging Face |
| Porcupine (Picovoice) | Detector de wake word comercial | multiidioma | Comercial | no aplica | SDK propietario |
| Snowboy | Detector de wake word | multiidioma | Apache 2.0 (proyecto archivado) | no aplica | GitHub |

La comparativa se limita a la categoria de keyword spotting; no hay modelos de lenguaje comparables porque Kitsune wake word models no genera texto. Los datos de openWakeWord, Porcupine y Snowboy se incluyen como referencia de categoria y no proceden de la informacion proporcionada en esta busqueda.

## Limitaciones y advertencias

- Entrenado exclusivamente con voces sinteticas: la tasa de deteccion en voces reales no vistas es del 58 % para "Hey Kitsune", lo que limita su uso sin personalizacion.
- El rendimiento de "Hey Computer" se midio solo con voces sinteticas, no con hablantes reales.
- Requiere los componentes `melspectrogram` y `embedding_model` de openWakeWord v0.5.1, no incluidos, cuya licencia no esta resuelta upstream (issues #338, #348 y #357): el modelo de embeddings reimplementa `speech_embedding` de Google (Apache 2.0), mientras que el README de openWakeWord lista sus modelos preentrenados bajo CC BY-NC-SA 4.0. Esto puede afectar al uso comercial.
- Licencia CC BY-SA 4.0: obliga a atribuir "Kitsune wake word models (https://huggingface.co/fyychs/kitsune-wake-words)" y a conservar los ficheros de atribucion; es una licencia copyleft, lo que puede condicionar la distribucion de derivados.
- Solo soporta aleman e ingles; no hay soporte de otros idiomas.
- Repositorio sin descargas ni likes y con pipeline no declarado: no hay evidencia de uso en produccion por terceros.
- Riesgo de falsos positivos del 0.8 % en frases similares para "Hey Kitsune"; la comprobacion de voz de la aplicacion mitiga este riesgo entre 0.9 y 0.995.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/fyychs/kitsune-wake-words
- openWakeWord (repositorio upstream): https://github.com/dscripka/openWakeWord
- openWakeWord release v0.5.1: https://github.com/dscripka/openWakeWord/releases/tag/v0.5.1
- openWakeWord issues de licencia: #338, #348, #357 (en el repositorio upstream)
