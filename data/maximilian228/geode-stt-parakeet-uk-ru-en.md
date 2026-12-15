# Maximilian228/Geode-STT-parakeet-uk-ru-en

## Resumen

Geode-STT-parakeet-uk-ru-en es un paquete de reconocimiento automatico del habla (ASR) en formato sherpa-onnx, derivado del fine-tune ucraniano de Parakeet TDT 0.6B v3 de NVIDIA y adaptado por el proyecto Geode para cubrir ucraniano, ruso e ingles en un unico modelo. Emplea una arquitectura transducer (encoder-decoder-joiner) con decodificacion TDT y unos 0,6 mil millones de parametros, cuantizados a int8 en las matrices MatMul para su ejecucion en dispositivos moviles.

El modelo esta pensado para inferencia local y sin conexion en la aplicacion Android Geode, que lo utiliza como uno de sus reconocedores de voz. Su relevancia radica en que unifica tres idiomas eslavos y germanicos en un solo paquete ligero (0,9 GB de repositorio) con metricas de error publicadas en FLEURS y Common Voice 17, y con un rendimiento medido en un telefono de gama media (Snapdragon 720G) con RTF de 0,187 y un pico de memoria de 1081 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer (encoder-decoder-joiner) con decodificacion TDT, tipo `transducer` en sherpa-onnx |
| Parametros totales | 0,6 B (segun el nombre del modelo base, Parakeet TDT 0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (QInt8) en pesos MatMul; convoluciones y LSTM en fp32 |
| Idiomas soportados | Ucraniano (uk), ruso (ru), ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx) + tokens.txt |
| Libreria | sherpa-onnx |
| Modelo base | ihnatov-yuri/parakeet-tdt-0.6b-v3-uk (revision 5c4bcfaca501587beaedfd23b72a678bf7194de1) |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Parakeet TDT v3 de NVIDIA, un transducer con decodificacion Token-and-Duration Transducer (TDT), que predice conjuntamente tokens y duraciones para acelerar la decodificacion. Sobre los pesos del fine-tune ucraniano de ihnatov-yuri se realizo un ajuste adicional con datos de FLEURS (Google, CC-BY-4.0) y Common Voice 17.0 (Mozilla, CC0) para incorporar ruso e ingles junto al ucraniano.

La conversion a sherpa-onnx se hizo sustituyendo los pesos por valor en el grafo Parakeet v3 de sherpa-onnx (herramienta `swap_weights.py`) y aplicando cuantizacion int8 exclusivamente a los pesos MatMul mediante `quant_int8.py`, manteniendo convoluciones y LSTM en fp32. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas como RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en ucraniano, ruso e ingles con un unico modelo.
- Decodificacion TDT (token-and-duration transducer) optimizada para baja latencia.
- Ejecucion completamente offline y en dispositivo (on-device), sin necesidad de conexion a red.
- Inferencia en CPU, GPU o NPU en Android (a traves del motor propio de Geode 0.10.12+), con seleccion automatica del modo mas rapido.
- Formato compatible con sherpa-onnx, lo que permite integracion en pipelines de ASR en C++, Python, Android y otras plataformas soportadas por la libreria.
- No se documentan capacidades de vision, audio distinto de voz, tool calling ni agentes.

## Casos de uso

- Dictado por voz en aplicaciones Android: el modelo se integra en Geode como reconocedor de voz para entrada de texto en el chat, funcionando sin conexion y con un pico de memoria de 1081 MB en un Snapdragon 720G, adecuado para telefonos de gama media.
- Transcripcion de conversaciones multilingues uk/ru/en: al cubrir los tres idiomas en un solo paquete, permite transcribir reuniones o notas de voz donde se mezclan ucraniano, ruso e ingles sin cambiar de modelo.
- Asistentes de voz manos libres: la baja latencia (RTF de 0,187 en un clip de 10 s) y la decodificacion TDT lo hacen apto para interaccion en tiempo real con respuestas leidas en voz alta.
- Subtitulado y transcripcion offline en dispositivos sin conectividad: util en entornos con red limitada o por requisitos de privacidad, ya que el audio no sale del dispositivo.
- Investigacion en ASR de bajo recurso para lenguas eslavas: el paquete publica WER medidos en FLEURS y Common Voice 17, sirviendo como referencia reproducible para comparar fine-tunes en ucraniano y ruso.
- Integracion en pipelines sherpa-onnx en servidor o escritorio: los archivos ONNX y tokens.txt pueden cargarse con la CLI de sherpa-onnx para transcripcion por lotes en CPU con cuantizacion int8.
- Prototipado de aplicaciones de accesibilidad: transcripcion de voz a texto para usuarios con dificultades de escritura en contextos ucraniano/ruso/ingles.

## Benchmarks y rendimiento

Error medido en FLEURS test (normalizado: sin mayusculas ni puntuacion), sherpa-onnx int8 en CPU, 30 enunciados por idioma:

| Idioma | Metrica | Error % | Enunciados | Conjunto |
|---|---|---|---|---|
| uk | WER | 4,51 | 30 | FLEURS test |
| ru | WER | 5,84 | 30 | FLEURS test |
| en | WER | 4,95 | 30 | FLEURS test |
| uk | WER | 7,81 | 30 | Common Voice 17 test (fuera de dominio) |
| ru | WER | 3,42 | 30 | Common Voice 17 test (fuera de dominio) |
| en | WER | 10,84 | 30 | Common Voice 17 test (fuera de dominio) |

Comparacion con los paquetes que sustituye (mismo test, int8 en CPU):

| Idioma | Este paquete | Parakeet-UK | Parakeet v3 |
|---|---|---|---|
| uk (FLEURS) | 4,51 | 4,51 | no disponible |
| ru (FLEURS) | 5,84 | no disponible | 7,79 |
| en (FLEURS) | 4,95 | no disponible | 5,4 |
| uk (Common Voice) | 7,81 | 6,77 | 8,33 |
| ru (Common Voice) | 3,42 | no disponible | 4,18 |
| en (Common Voice) | 10,84 | no disponible | 12,85 |

Rendimiento en dispositivo (Redmi Note 9 Pro, Snapdragon 720G, sherpa-onnx v2.0.1 CLI, 4 hilos):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 4,6 s |
| RTF (clip de 10 s) | 0,187 |
| Pico de RSS (VmHWM) | 1081 MB |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pico de RSS medido de 1081 MB en CPU movil con cuantizacion int8; en GPU se espera un consumo de memoria similar o inferior al estar los pesos en int8.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU movil (Snapdragon 720G) y tambien puede ejecutarse en GPU o NPU en Android segun el motor de Geode.
- Cabe en GPU de consumo: si, dado su tamano de 0,6 B en int8 (menos de 1 GB de pesos), es apto para GPUs de consumo como RTX 3060 o superiores, aunque no hay mediciones publicadas en esas plataformas.
- Opciones de despliegue: sherpa-onnx (CLI y librerias), motor propio de Geode en Android (CPU/GPU/NPU); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un modelo ASR y no de un LLM.
- Latencia y throughput: RTF de 0,187 en un clip de 10 s con 4 hilos en Snapdragon 720G; tiempo de carga de 4,6 s.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | WER (FLEURS uk/ru/en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Geode-STT-parakeet-uk-ru-en | 0,6 B | uk, ru, en | no disponible | 4,51 / 5,84 / 4,95 | CC-BY-4.0 | Hugging Face, sherpa-onnx |
| Parakeet TDT 0.6B v3 (NVIDIA) | 0,6 B | multilingue (incluye uk, ru, en) | no disponible | no disponible / 7,79 / 5,4 | CC-BY-4.0 | Hugging Face |
| ihnatov-yuri/parakeet-tdt-0.6b-v3-uk | 0,6 B | uk | no disponible | 4,51 (FLEURS uk) | CC-BY-4.0 | Hugging Face |

El paquete de Geode mejora el WER de Parakeet v3 en ruso (5,84 frente a 7,79 en FLEURS) y en ingles (4,95 frente a 5,4), mientras que en ucraniano iguala al fine-tune ucraniano en FLEURS (4,51) y queda por detras en Common Voice (7,81 frente a 6,77).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse con FLEURS y Common Voice, puede heredar los sesgos de dominio y de hablantes de esos corpus.
- Riesgo de alucinacion: como todo modelo ASR, puede producir transcripciones erroneas en audio ruidoso o con acentos no representados; los WER en Common Voice (fuera de dominio) suben hasta 10,84 % en ingles.
- Limitaciones de contexto o idioma: solo cubre ucraniano, ruso e ingles; no se especifica la longitud maxima de audio procesable ni el comportamiento con mezcla de idiomas dentro de una misma frase.
- Restricciones de licencia: CC-BY-4.0 exige atribucion a NVIDIA (Parakeet TDT 0.6B v3), a ihnatov-yuri (fine-tune ucraniano) y al proyecto Geode, asi como a FLEURS (CC-BY-4.0) y Common Voice 17.0 (CC0); es compatible con uso comercial con atribucion.
- Caveats para produccion: las metricas se midieron con solo 30 enunciados por idioma, por lo que la precision estadistica es limitada; el modelo esta empaquetado para sherpa-onnx y no es directamente cargable en frameworks como PyTorch o vLLM sin conversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada fuera de la aplicacion Geode.

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Geode-STT-parakeet-uk-ru-en
- Modelo base: https://huggingface.co/ihnatov-yuri/parakeet-tdt-0.6b-v3-uk
- Aplicacion Geode: https://geode.tifu.xyz
- Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
