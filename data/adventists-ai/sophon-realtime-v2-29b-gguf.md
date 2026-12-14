# adventists-ai/Sophon-Realtime-v2-29B-GGUF

## Resumen

Sophon-Realtime v2 es un asistente de voz full-duplex desarrollado por adventists-ai que escucha audio, decide cuándo hablar, razona mientras habla y admite interrupciones del usuario. A diferencia de los pipelines clasicos de reconocimiento de voz seguido de un LLM y sintesis, el audio entra directamente en el modelo sin paso intermedio de transcripcion: un cerebro de 27B de pesos actua como juez de turno, razonador y hablante, mientras un modelo auxiliar de 2B (el "talker") le da voz.

Esta publicacion concreta son los ficheros GGUF para llama.cpp, derivados del modelo base adventists-ai/Sophon-Realtime-v2-29B (licencia Apache 2.0). El repositorio incluye el cerebro cuantizado (Q4_K_M o Q8_0), el talker de sintesis de voz, dos proyectores multimodales (audio y decoder de audio), un parche obligatorio para llama.cpp y el motor en Python que implementa el control de turnos, el razonamiento durante el habla y la cancelacion de eco (barge-in).

Es relevante porque propone una arquitectura de voz en tiempo real completamente integrada y abierta, con soporte para 14 idiomas y clonacion de voz, aunque con un coste de despliegue alto (aproximadamente 36 GB de memoria con la configuracion por defecto) y la exigencia de aplicar un parche a llama.cpp, por lo que no es un GGUF que funcione directamente en Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Full-duplex speech-to-speech: cerebro transformer de 27B (juez de turno, razonador y hablante) + talker de 2B para sintesis de voz |
| Parametros totales | 26.895.998.464 (~29B, cerebro 27B + talker 2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (cerebro); BF16, Q8_0 y Q4_K_M (talker); F16 en los proyectores |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, ru, it, pt, vi, th, ar, yue (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El sistema se compone de dos procesos llama-server independientes: un cerebro DuplexJev-27B que recibe audio mediante un proyector multimodal (mmproj de audio F16) y actua simultaneamente como detector de fin de turno, motor de razonamiento y generador de respuesta; y un talker Sophon-TTS-Flash (r15) que convierte la salida en voz, con su propio proyector que incluye un codificador de hablante para clonacion de voz. El motor en Python (engine.py) orquesta el control de turnos, el razonamiento solapado con el habla y la interrupcion por parte del usuario.

El modelo base no es un transformer de texto convencional: integra el audio de entrada de forma nativa, sin transcripcion intermedia. Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La innovacion principal es el diseno full-duplex con razonamiento concurrente con la sintesis y capacidad de barge-in, implementado sobre llama.cpp mediante un parche especifico (commit 4f9c6e7 del 8 de diciembre de 2026).

## Capacidades

- Conversion audio-a-audio directa en tiempo real, sin paso de speech-to-text.
- Control de turnos autonomo: el modelo decide cuando intervenir.
- Razonamiento durante el habla (thinking while speaking).
- Interrupcion del usuario (barge-in) con cancelacion de eco integrada (aec.py).
- Entrada mixta de voz y texto: se puede escribir un mensaje mientras corre live.py y se responde por voz.
- Clonacion de voz a partir de una grabacion de 3 a 12 segundos de un unico hablante.
- Soporte multilingue en 14 idiomas, con modos explicitos para ingles (por defecto) y chino (--lang zh).
- API compatible con OpenAI en los dos servidores (entrada input_audio estilo OpenAI).
- Modo de simulacion (sim.py) para reproducir conversaciones grabadas a velocidad real y hacer pruebas y benchmarks.

## Casos de uso

- Agentes de voz para atencion al cliente: el motor full-duplex permite conversaciones naturales con interrupciones, y el razonamiento concurrente con el habla reduce la latencia percibida frente a pipelines STT-LLM-TTS.
- Asistentes telefonicos o de call center multilingues: con 14 idiomas soportados, un mismo despliegue puede atender llamadas en espanol, ingles, chino, arabe o japones sin cambiar de modelo.
- Pruebas automatizadas de agentes de voz: sim.py reproduce audio grabado a velocidad real y devuelve la conversacion, lo que permite montar tests de regresion de turnos y de interrupcion en CI.
- Prototipado de interfaces conversacionales con entrada mixta: la posibilidad de escribir texto mientras se habla facilita demos y entornos con ruido donde el microfono no es fiable.
- Locucion sintetica personalizada: la clonacion de voz con muestras de 3 a 12 segundos sirve para generar respuestas con una voz concreta autorizada (por ejemplo, un asistente de marca).
- Investigacion en interaccion conversacional: el codigo abierto del motor y del parche permite estudiar el control de turnos, el barge-in y el razonamiento solapado con la sintesis sobre pesos abiertos.
- Despliegue en hardware Apple: la build MLX del modelo base facilita prototipos en Mac con M1 Ultra (probado en AWS EC2 mac2-m1ultra con 128 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K ni metricas de latencia o WER) en la informacion disponible. La model card solo aporta datos de consumo: aproximadamente 33 GB de memoria de GPU en uso sobre una H100 de 80 GB, alrededor de 36 GB de memoria total con el cerebro Q4_K_M y el talker BF16 (28 GB + 8 GB en dos procesos), y unos 12 GB adicionales si se usa el cerebro Q8_0. El arranque de serve.sh tarda aproximadamente 30 segundos en imprimir "is ready".

## Requisitos de hardware

- VRAM estimada: unos 33 GB de GPU en uso en la configuracion probada (H100 80 GB); en total unos 36 GB de memoria con cerebro Q4_K_M (16,7 GB) y talker BF16 (3,5 GB) mas proyectores; con cerebro Q8_0 (28,6 GB) se suman unos 12 GB.
- GPU recomendadas: NVIDIA H100 80 GB (probado con CUDA 13 en Linux); el tamano hace inviable una RTX 4090 de 24 GB con la configuracion completa.
- Apple Silicon: probado en M1 Ultra de 128 GB con macOS 26.7 y Metal; existe build MLX especifica que es mas sencilla de configurar y responde mas rapido en Mac.
- No cabe en GPUs de consumo de 24 GB o menos con la configuracion por defecto; el parametro NGL de serve.sh permite repartir capas entre GPU y CPU.
- Despliegue: llama.cpp en el commit 4f9c6e7 con el parche patches/llama.cpp-sophon.patch, dos procesos llama-server gestionados por serve.sh, y Python 3.10+ con transformers 5 (o 4.5x con jinja2 >= 3.1), numpy, soundfile, scipy, sounddevice y livekit.
- No es compatible con Ollama, LM Studio ni llama.cpp sin parchear.
- Latencia y throughput: no disponibles de forma numerica; la model card solo indica que el arranque tarda unos 30 segundos y que la build MLX responde mas rapido en Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Despliegue |
|---|---|---|---|---|---|
| Sophon-Realtime-v2-29B (GGUF) | ~29B (27B + 2B) | no disponible | audio-a-audio full-duplex | apache-2.0 | llama.cpp parcheado, H100 o M1 Ultra |
| Sophon-Realtime-v2-29B (vLLM) | ~29B | no disponible | audio-a-audio full-duplex | apache-2.0 | vLLM, una GPU |
| Sophon-Realtime-v2-29B (MLX) | ~29B | no disponible | audio-a-audio full-duplex | apache-2.0 | MLX en Apple Silicon |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria (asistentes de voz full-duplex abiertos) para establecer una comparacion con cifras de rendimiento.

## Limitaciones y advertencias

- No es un GGUF de uso directo: requiere el parche de llama.cpp incluido y el motor Python del repositorio; no funciona en Ollama, LM Studio ni llama.cpp sin parchear.
- El repositorio ocupa 54,2 GB y el despliegue por defecto necesita unos 36 GB de memoria, lo que excluye GPUs de consumo con la configuracion completa.
- La clonacion de voz solo debe usarse con la propia voz o con permiso explicito del hablante; la model card lo advierte de forma expresa.
- Riesgo de alucinacion y de respuestas incorrectas inherente a un modelo de lenguaje de 27B; no se publican tasas de error ni evaluaciones de fidelidad.
- La model card solo declara en, zh como idiomas en los metadatos del Hub, aunque la lista de idiomas del modelo incluye 14; la cobertura real por idioma no esta cuantificada.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones largas o agentes con memoria extensa.
- No se han publicado benchmarks de calidad, latencia ni robustez frente a ruido, por lo que la evaluacion en produccion exige pruebas propias con sim.py.
- Dependencia de una version concreta de llama.cpp (commit 4f9c6e7); actualizaciones del upstream pueden romper la compatibilidad del parche.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-GGUF
- Modelo base (vLLM): https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B
- Build MLX para Mac: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-MLX
- Codigo del motor: https://github.com/adventists-ai/sophon-realtime
- llama.cpp (upstream): https://github.com/ggml-org/llama.cpp
- Paper de referencia: arxiv:2612.12517
- Paper de referencia: arxiv:2612.14317
