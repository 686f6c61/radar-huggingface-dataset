# LingoIITGN/Manushya-7B

## Resumen

Manushya-7B es un modelo de dialogo de voz a voz en hindi con capacidad full-duplex, desarrollado por el Lingo Research Group del IIT Gandhinagar (Indrayudh Mandal, Vandan Raval y Mayank Singh). Se construye como un finetune del modelo Moshiko de Kyutai (arquitectura Moshi) y resuelve un problema concreto: la conversacion hablada en tiempo real en hindi, donde el modelo escucha mientras habla, gestiona solapamientos, retroalimentacion verbal (backchannels) y turnos de palabra como predicciones de siguiente token sobre flujos paralelos de usuario y modelo.

Tecnicamente es un modelo de ~7,7B parametros con arquitectura Temporal + Depth Transformer, codec de audio Mimi congelado (24 kHz a 12,5 Hz, 8 codebooks RVQ) y tokenizador SentencePiece en hindi de 32.000 tokens. Su relevancia actual radica en que cubre un hueco poco explorado: el dialogo hablado full-duplex en lenguas indias, con evaluacion comparativa frente a JoshTalksAI/Human-1 y licencia permisiva CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Temporal + Depth Transformer (Moshi), full-duplex speech-to-speech |
| Parametros totales | ~7,7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (principal); fp16 anunciado como proximo |
| Idiomas soportados | hindi (hi) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (model_bf16.safetensors ~15,3 GB; mimi.safetensors; tokenizer_hindi.model) |

## Arquitectura y entrenamiento

El modelo sigue la receta Moshi: un Temporal Transformer que modela la secuencia temporal y un Depth Transformer que modela los codebooks RVQ dentro de cada paso, con un codec de audio Mimi congelado que convierte audio de 24 kHz en tokens a 12,5 Hz con 8 codebooks. El texto se tokeniza con SentencePiece en hindi (32.000 tokens). El entrenamiento parte del checkpoint base kyutai/moshiko-pytorch-bf16 y se afina con audio conversacional en hindi.

Los datos de preentrenamiento son conversaciones de YouTube con licencia Creative Commons, curadas mediante separacion de hablantes, y el ajuste fino emplea un subconjunto de IndicVoices (CC BY 4.0). El entrenamiento se realizo en 8 GPU NVIDIA H200 (141 GB HBM3e) durante 75 horas de reloj (600 GPU-horas) en India. No se detalla el numero total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Dialogo de voz a voz full-duplex en hindi: el modelo escucha y habla simultaneamente.
- Gestion de turnos de palabra, solapamientos, pausas y backchannels como predicciones de siguiente token.
- Generacion de audio de salida a traves del codec Mimi (24 kHz).
- Conversacion multi-turno en tiempo real o en modo offline.
- Capacidad de finetune para dominios concretos (asistentes en hindi, dialogo telefonico de servicio).
- No se documentan capacidades de vision, tool calling ni function calling.

## Casos de uso

- Atencion al cliente telefonica en hindi: el modelo puede gestionar llamadas de servicio con turnos fluidos y backchannels, aunque la calidad de respuesta en guiones de servicio es modestia segun la propia evaluacion.
- Prototipado de asistentes de voz en tiempo real: integracion del flujo de audio del usuario y reproduccion del flujo del modelo para validar experiencias conversacionales antes de produccion.
- Investigacion en dialogo full-duplex para lenguas indias: base para replicar la receta Moshi en otros idiomas de la India mediante finetune.
- Sistemas de recepcion o triaje automatizado: conversaciones breves con deteccion de pausas e interrupciones del usuario.
- Evaluacion de modelos de voz: referencia comparativa frente a Human-1 en pruebas de escucha y llamadas guionizadas.
- Aplicaciones educativas conversacionales en hindi: practica de idioma o tutoria por voz con turnos naturales.
- Generacion de datos sinteticos de dialogo hablado en hindi para entrenar otros sistemas.

## Benchmarks y rendimiento

Comparativa publicada frente a JoshTalksAI/Human-1 (revision 73af99e) bajo entradas, decodificacion, harness de streaming y semilla identicos en una H200 en bf16:

| Metrica | Human-1 | Manushya-7B | n | p |
|---|---:|---:|---:|---:|
| Exito de backchannel (%) | 55,0 | 95,0 | 40 | 0,00014 |
| Exito en manejo de pausas (%) | 66,7 | 88,9 | 9 | 0,63 |
| Puntuacion de turno en llamada de servicio (1-5) | 1,72 | 1,74 | 204 turnos | no disponible |
| Puntuacion de dialogo en llamada de servicio (1-5) | 1,42 | 1,50 | 36 dialogos | no disponible |
| Respuestas fuertes, puntuacion >= 4 (%) | 7,8 | 10,8 | 204 | 0,39 |
| Respuestas en bucle (%) | 2,5 | 1,5 | 204 | 0,72 |

Manushya-7B produjo 8 respuestas perfectas (puntuacion 5) frente a 4 de Human-1. La ganancia en backchannel es significativa con McNemar exacto bilateral sobre pares discordantes. Las pruebas de escucha usan IndicVoices retenido con hablantes disjuntos y reglas VAD de IndicFDB / Full-Duplex-Bench; las llamadas de servicio usan 9 dialogos guionizados en hindi por 4 muestras (36 dialogos, 204 turnos), con audio de cliente generado por TTS y juicio automatico por ASR y juez.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: ~15,3 GB solo de pesos del LM, mas el codec Mimi y buffers de audio; en la practica, alrededor de 18-20 GB.
- GPU recomendadas por el autor: A100, H100, H200 y L40S en bf16.
- GPU consumer: cabe en tarjetas con 24 GB o mas (por ejemplo RTX 4090) en bf16; en GPUs sin bf16 (como V100 de 32 GB) se anuncia una variante fp16.
- Opciones de despliegue: libreria moshi de Kyutai; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el diseno full-duplex implica streaming en tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Manushya-7B | ~7,7B | no disponible | Si | Hindi | CC BY 4.0 | Hugging Face (LingoIITGN) |
| JoshTalksAI/Human-1 | no disponible | no disponible | Si (evaluado como par) | Hindi | no disponible | Hugging Face |
| kyutai/moshiko-pytorch-bf16 | ~7B | no disponible | Si | Ingles | CC BY 4.0 | Hugging Face |
| Moshi (kyutai) | ~7B | no disponible | Si | Ingles | CC BY 4.0 | Hugging Face / GitHub |

Manushya-7B se distingue de Moshiko y Moshi por el idioma (hindi frente a ingles) y de Human-1 por una ventaja medida en backchannel (95,0% frente a 55,0%) y resultados ligeramente superiores en llamadas de servicio, aunque sin significacion estadistica en la mayoria de metricas de respuesta.

## Limitaciones y advertencias

- El audio de preentrenamiento proviene de YouTube con licencia Creative Commons curada por separacion de hablantes; la cobertura de dialectos, acentos y dominios es desigual y la licencia del uploader no equivale al consentimiento individual de los hablantes.
- La calidad de respuesta en llamadas de servicio guionizadas es modestia: el modelo puede ser incompleto, salirse del tema o repetirse.
- El timing full-duplex es imperfecto; las categorias de toma de turno e interrupcion del usuario no se reportan a gran escala.
- Los jueces automaticos y las metricas basadas en VAD no sustituyen la evaluacion humana.
- Riesgo de alucinacion y de generacion de voz sintetica: el autor prohibe explicitamente imitar personas reales, clonar voces, generar speech enganoso, llamadas automatizadas sin divulgacion de IA, fraude, ingenieria social y vigilancia no autorizada.
- Uso en decisiones criticas de seguridad requiere supervision humana.
- Licencia CC BY 4.0: permite uso comercial con atribucion; deben respetarse las atribuciones de Moshi, IndicVoices, Mimi y los componentes del pipeline de curacion.
- Solo soporta hindi; no hay datos de rendimiento multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LingoIITGN/Manushya-7B
- Discusiones: https://huggingface.co/LingoIITGN/Manushya-7B/discussions
- Modelo base: https://huggingface.co/kyutai/moshiko-pytorch-bf16
- Repositorio Moshi: https://github.com/kyutai-labs/moshi
- Paper de Moshi: https://arxiv.org/abs/2410.00037
- Modelo comparado: https://huggingface.co/JoshTalksAI/Human-1
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Contacto: indrayudhmandal2010@gmail.com
