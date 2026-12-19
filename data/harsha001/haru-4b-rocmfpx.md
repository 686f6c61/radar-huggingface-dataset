# Harsha001/Haru-4B-ROCmFPX

## Resumen

Haru-4B-ROCmFPX es una distribucion en formato GGUF del modelo higurashi-ai/Haru-4B, un modelo de dialogo hablado en modalidad full-duplex desarrollado por higurashi-ai. Su particularidad es que escucha y habla simultaneamente: cada 133 ms consume un frame de audio del usuario y produce un frame de audio propio junto con texto. El backbone de lenguaje es un Qwen3.5-4B, sobre el que se anade una cabeza MeanFlow que convierte el estado oculto en un latente de audio de 64 dimensiones, y un codec causal VibeVoice que lo transforma en audio de 24 kHz.

El repositorio, publicado por Harsha001, no contiene los pesos originales en safetensors sino cuantizaciones GGUF en formato ROCmFPX (8 y 6 bits con escalas por tensor), pensadas para ejecutarse con el runtime nativo en C++ `llama-haru` del fork ROCmFPX de llama.cpp. Los metadatos del Hub indican 1.064.254.723 parametros de pesos completos y un tamano de repositorio de 14,6 GB, con alrededor de 3.585 descargas y licencia Apache 2.0.

Su relevancia actual radica en que ofrece una via de inferencia local para un modelo de speech-to-speech full-duplex sin depender de PyTorch, con verificacion numerica frente a la implementacion oficial (coseno de 0,999998 en estados ocultos del LM y coincidencia del token top en 24 de 24 frames). No obstante, el runtime es por ahora offline (fichero de entrada, fichero de salida) y no incluye modo de microfono en vivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de lenguaje Qwen3.5-4B + cabeza MeanFlow (latente de audio de 64 dimensiones) + codec causal VibeVoice a 24 kHz; dialogo full-duplex con frames de 133 ms |
| Parametros totales | 1.064.254.723 (metadatos del Hub); el backbone se denomina comercialmente 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF ROCmFPX Q8_0 (4,37 GB) y Q6_0 (3,48 GB) para el LM; audio en F16 (2,30 GB) |
| Idiomas soportados | en, es, pt, de, fr, zh, ja, ru, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere el fork ROCmFPX de llama.cpp para los ficheros ROCmFPX) |

## Arquitectura y entrenamiento

El modelo combina un transformer de lenguaje (Qwen3.5-4B) con dos modulos de audio: una cabeza MeanFlow que proyecta el estado oculto del LM a un latente de audio de 64 dimensiones, y un codec causal VibeVoice que decodifica ese latente a audio de 24 kHz. El flujo es estrictamente por frames: cada 133 ms se procesa un frame de audio entrante y se emiten un frame de audio saliente y el texto correspondiente, lo que permite operacion full-duplex (escucha y habla a la vez). El runtime `llama-haru` incluye los dos proyectores de audio, la cabeza MeanFlow y el codec dentro del fichero `Haru-4B-audio-F16.gguf`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card del fork no los detalla. La innovacion tecnica destacable es el formato de cuantizacion ROCmFPX con escalas por tensor y la verificacion par a par contra PyTorch en float32: similitud coseno de 1,000000 en codec y proyectores, 0,999998 en estados ocultos del LM y 0,999999 en logits de texto, con el mismo token top en 24 de 24 frames de dialogo. En cuantizacion, el Q8_0 ROCmFPX presenta una divergencia KL de 0,0019 frente a BF16 en wiki text (40 x 512 tokens) y un coseno de 0,9966 en frames de dialogo, mejor que el Q8_0 estandar (KLD 0,0031, coseno 0,9954).

## Capacidades

- Dialogo hablado full-duplex: escucha y genera audio simultaneamente con frames de 133 ms.
- Speech-to-speech: entrada de audio y salida de audio a 24 kHz, con transcripcion de texto emitida en terminal.
- Clonacion de voz a partir de una referencia de 3 segundos a 3 minutos de habla limpia (`--voice`).
- Salida estereo opcional (`answer-stereo.wav`) con usuario en canal izquierdo y modelo en canal derecho.
- Control mediante character card (system prompt) con el formato de tarjeta usado en el entrenamiento.
- Multilingue en nueve idiomas: ingles, espanol, portugues, aleman, frances, chino, japones, ruso y coreano.
- Modo offline de fichero a fichero (WAV de entrada, WAV de salida); no hay modo de microfono en vivo en esta version.
- Parametros de muestreo configurables: temperatura 0,7, top-k 25, guidance 1,5 y DRY activado por defecto.

## Casos de uso

- Prototipado de asistentes conversacionales full-duplex: el modelo permite experimentar con interacciones donde el sistema interrumpe y responde mientras el usuario sigue hablando, gracias a su procesamiento por frames de 133 ms sin necesidad de turnos estrictos.
- Evaluacion de clonacion de voz en investigacion: con una referencia de 3 segundos a 3 minutos se puede generar la respuesta hablada con la voz del clip, util para estudios de sintesis y prosodia.
- Generacion de audio conversacional para datasets: a partir de pares de WAV (pregunta y voz de referencia) se producen respuestas habladas con transcripcion, utiles para construir corpus de dialogo multilingue.
- Pruebas de sistemas de dialogo en nueve idiomas: el soporte de en, es, pt, de, fr, zh, ja, ru y ko permite validar comportamiento multilingue en un mismo modelo con un unico pipeline de ficheros.
- Integracion en pipelines de evaluacion reproducibles: el runtime `llama-haru` es determinista con `--seed` y acepta `--temp`, `--guidance` y `--tail`, lo que facilita comparativas controladas entre cuantizaciones (Q8_0 frente a Q6_0) y frente a la implementacion PyTorch.
- Investigacion sobre cuantizacion de modelos de audio: el repositorio publica metricas de KLD y similitud de estados ocultos por cuantizacion, por lo que sirve como banco de pruebas para estudiar el impacto de ROCmFPX en modelos multimodales de voz.
- Demostraciones offline de personajes: con una character card y una voz de referencia se pueden generar respuestas de un personaje concreto para videos o prototipos, sin conexion a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas publicadas son de fidelidad numerica del runtime frente a PyTorch y de cuantizacion:

| Componente | Similitud coseno frente a PyTorch (float32) |
|---|---|
| Codec encode (clip completo y streaming), decode en streaming | 1,000000 |
| Proyectores de audio (embeddings de entrada) | 1,000000 |
| Estados ocultos del LM | 0,999998 |
| Logits de texto | 0,999999 (mismo token top en 24/24 frames) |
| Latentes de la cabeza MeanFlow | 1,000000 |

| Modelo de lenguaje | Tamano | KLD en wiki text | Coseno en frames de dialogo |
|---|---|---|---|
| Q8_0_ROCMFPX (este repo) | 4,37 GB | 0,0019 | 0,9966 |
| Q8_0 estandar (no subido) | 4,48 GB | 0,0031 | 0,9954 |
| Q6_0_ROCMFPX (este repo) | 3,48 GB | 0,0113 | 0,9915 |
| Q6_K estandar (no subido) | 3,46 GB | 0,0153 | 0,9913 |

El fichero de audio en F16 presenta un coseno de la cabeza de 0,9999997 frente a la version float32.

## Requisitos de hardware

- VRAM estimada para inferencia: el LM Q8_0 ocupa 4,37 GB y el Q6_0 3,48 GB; el fichero de audio F16 ocupa 2,30 GB. En conjunto, alrededor de 6,7 GB para la configuracion Q8_0 y unos 5,8 GB para Q6_0, mas el overhead del runtime.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. El runtime solo ha sido verificado en CPU (ARM); los backends de GPU no han sido probados con esta implementacion.
- Cabe en GPU de consumo: por tamano de pesos, si, en tarjetas con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti/4060 Ti en Q6_0 o RTX 4070/4080 en Q8_0), pero no hay validacion publicada de esos backends.
- Opciones de despliegue: runtime nativo `llama-haru` del fork ROCmFPX de llama.cpp (compilacion con CMake, target `llama-haru`). No se indica soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card indica que en CPU es mas lento que tiempo real y que el uso en tiempo real requiere una compilacion con GPU.
- Nota de version: en CPU es necesario el fork en el commit `4310e2480` o posterior para el fichero ROCmFPX de 8 bits; builds anteriores redondeaban las activaciones a 8 bits antes de cada multiplicacion de matrices y degradaban la similitud en frames de dialogo a 0,966.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. La unica comparativa publicada es interna, entre cuantizaciones del mismo modelo (Q8_0 ROCmFPX, Q8_0 estandar, Q6_0 ROCmFPX y Q6_K estandar), recogida en la seccion de benchmarks. Frente a otros modelos de dialogo hablado full-duplex o speech-to-speech no hay cifras disponibles en esta ficha.

## Limitaciones y advertencias

- Es un modelo base preentrenado para investigacion: mantiene una conversacion natural, pero no es una fuente fiable de hechos y no sigue instrucciones como lo haria un asistente.
- Riesgo de alucinacion en contenido factual, agravado por el uso como modelo base sin alineamiento de asistente.
- El runtime es offline (fichero de entrada, fichero de salida); no incluye modo de microfono en vivo en esta version.
- Solo verificado en CPU (ARM), donde es mas lento que tiempo real; los backends de GPU no se han probado con este runtime.
- Los ficheros ROCmFPX requieren el fork ROCmFPX de llama.cpp y, en CPU, el commit `4310e2480` o posterior; no funcionan con llama.cpp estandar.
- La clonacion de voz puede imitar la voz de un clip de referencia; solo deben usarse voces sobre las que se tengan derechos.
- No hay informacion publicada sobre longitud de contexto, datos de entrenamiento ni sesgos conocidos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de la licencia, pero la naturaleza de modelo base hace recomendable evaluacion previa antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/Haru-4B-ROCmFPX
- Modelo base: https://huggingface.co/higurashi-ai/Haru-4B
- Codigo oficial de Haru: https://github.com/higurashi-ai/Haru
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- Repositorio citado en la model card (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
