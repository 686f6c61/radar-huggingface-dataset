# ArifiLabs/Srota-Turn-GGUF

## Resumen

Srota-Turn-GGUF es la version cuantizada en formato GGUF de Srota-Turn, un modelo de deteccion de fin de turno (end-of-turn) para conversacion de voz full-duplex desarrollado originalmente por Suraj527 y empaquetado por ArifiLabs para su runtime nativo en C++20, llama-voice.cpp. El modelo analiza de forma conjunta los canales de microfono del usuario y de reproduccion del asistente (estereo) para decidir si el usuario ha terminado de hablar, si esta haciendo barge-in o si se trata de un backchannel, una tarea critica en sistemas de voz conversacional en tiempo real.

El modelo base cuenta con aproximadamente 199,8 millones de parametros y se distribuye en tres cuantizaciones (F16, Q5_0 y Q4_K), con la variante Q4_K de 123,3 MiB como opcion recomendada por el autor. Su principal relevancia radica en que permite ejecutar deteccion de turno neuronal en tiempo real con 8,35 ms por tick de 80 ms sobre Vulkan y con 0 MiB de VRAM usando el modo `--aux-cpu`, integrándose en endpoints `/v1/realtime` y en el protocolo Wyoming EOS.

La ficha se centra en la version GGUF distribuida por ArifiLabs; los datos de arquitectura interna, entrenamiento y benchmarks del modelo original no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de clasificacion de audio para deteccion de turno; arquitectura interna no especificada) |
| Parametros totales | 199.815.938 (~199,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q5_0, Q4_K |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos del modelo); MITNC-1.0 para runtime, conversores y documentacion de ArifiLabs |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (Suraj527/srota-turn). Se sabe que es un modelo de clasificacion de audio orientado a deteccion de fin de turno en conversaciones full-duplex, que modela conjuntamente los canales estereo de microfono del usuario y reproduccion del asistente. El modelo base obtuvo 0,894 AUC en Sesame TurnBench v2, segun la model card del autor del empaquetado GGUF.

No se dispone de datos sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. La innovacion destacable del empaquetado es la conversion a GGUF con decodificacion causal en streaming cacheado, implementada en C++20 dentro de llama-voice.cpp (`tools/convert_srota_turn_to_gguf.py`, `src/models/srota_turn.cpp`), que permite procesar ticks de 80 ms con una latencia de 8,35 ms en Vulkan.

## Capacidades

- Clasificacion de audio estereo para deteccion de fin de turno (end-of-turn) en conversaciones full-duplex.
- Distincion entre barge-in (el usuario interrumpe al asistente) y backchannel (el usuario emite senales de escucha sin querer tomar el turno).
- Modelado conjunto de los canales de microfono del usuario y de reproduccion del asistente.
- Inferencia en streaming causal con cache, adecuada para procesamiento en tiempo real por ticks de 80 ms.
- Integracion con endpoints `/v1/realtime` y con el protocolo Wyoming EOS.
- Ejecucion en CPU con 0 MiB de VRAM mediante la opcion `--aux-cpu`.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes; el modelo es exclusivamente de clasificacion de audio.

## Casos de uso

- Deteccion de fin de turno en asistentes de voz en tiempo real: el modelo recibe los canales estereo de microfono y reproduccion y decide cuando el usuario ha terminado de hablar, permitiendo al asistente responder sin esperas artificiales ni cortes prematuros.
- Gestion de barge-in en chats de voz: al modelar el canal de reproduccion del asistente, el sistema puede distinguir cuando el usuario interrumpe deliberadamente para tomar el turno frente a cuando solo emite un backchannel, evitando cortes erroneos de la respuesta en curso.
- Integracion en servidores compatibles con `/v1/realtime`: el GGUF se conecta directamente al endpoint de llama-voice-server, de modo que cualquier cliente WebSocket puede beneficiarse de deteccion de turno neuronal sin cambios en el cliente.
- Telefonia y atencion al cliente automatizada: en llamadas con audio estereo o con separacion de canales, el modelo permite un control de turno mas natural que los metodos basados solo en VAD, reduciendo silencios y solapamientos.
- Despliegue en dispositivos sin GPU: con la variante Q4_K (123,3 MiB) y `--aux-cpu`, el modelo se ejecuta integramente en CPU con 0 MiB de VRAM, lo que lo hace apto para Raspberry Pi, mini-PC o entornos edge.
- Pipelines de voz con Wyoming EOS: el modelo se integra en el protocolo Wyoming para senalizar el fin de turno a orquestadores de voz existentes, sustituyendo heuristicas de silencio por una clasificacion neuronal.
- Evaluacion y prototipado de sistemas full-duplex: los tres formatos (F16, Q5_0, Q4_K) permiten comparar precision frente a latencia y tamano en un mismo runtime C++20 sin dependencias de Python.

## Benchmarks y rendimiento

El unico dato de rendimiento disponible en la informacion proporcionada es el resultado del modelo base en Sesame TurnBench v2: 0,894 AUC, descrito por el autor del empaquetado como el mejor modelo open-weight estereo full-duplex de deteccion de turno en ese benchmark. No se han publicado en la informacion disponible resultados de benchmarks para las cuantizaciones GGUF concretas (F16, Q5_0, Q4_K), ni comparativas numericas con modelos alternativos.

| Benchmark | Resultado | Notas |
|---|---|---|
| Sesame TurnBench v2 | 0,894 AUC | Dato del modelo base Suraj527/srota-turn, no de las cuantizaciones GGUF |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MiB con `--aux-cpu` (ejecucion en CPU); en GPU, el peso Q4_K ocupa 123,3 MiB, Q5_0 137,4 MiB (146,9 MiB segun la model card) y F16 381,7 MiB (477,0 MiB segun la model card), por lo que la huella es minima en cualquier GPU.
- GPU recomendadas: cualquier GPU compatible con Vulkan; el autor reporta 8,35 ms por tick de 80 ms en Vulkan con Q4_K. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en cualquier GPU consumer, incluso integradas, y tambien en CPU sin GPU.
- Opciones de despliegue: llama-voice.cpp (`llama-voice-cli` para descarga y `llama-voice-server` para servir), con integracion en `/v1/realtime` y Wyoming EOS.
- Latencia y throughput: 8,35 ms por tick de 80 ms en Vulkan con Q4_K; no se dispone de datos de throughput ni de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Srota-Turn-GGUF (ArifiLabs) | ~199,8 M | No disponible | 0,894 AUC en TurnBench v2 (modelo base) | Apache-2.0 (pesos), MITNC-1.0 (runtime) | GGUF en Hugging Face |
| SAVA-GGUF (ArifiLabs) | No disponible | No disponible | No disponible | No disponible | GGUF en Hugging Face; 26,4 MiB, VAD + EOT en un solo canal de microfono |
| Suraj527/srota-turn (original) | ~199,8 M | No disponible | 0,894 AUC en TurnBench v2 | Apache-2.0 | Pesos originales en Hugging Face |

La diferencia principal frente a SAVA-GGUF es el numero de canales: Srota-Turn requiere audio estereo (microfono del usuario y reproduccion del asistente) para modelar barge-in frente a backchannel, mientras que SAVA-GGUF opera sobre un unico canal de microfono con VAD y EOT rapido en 26,4 MiB.

## Limitaciones y advertencias

- El modelo esta disenado para audio estereo con canales separados de usuario y asistente; en escenarios de un solo canal no es la opcion recomendada (el autor sugiere SAVA-GGUF para ese caso).
- No se dispone de informacion sobre sesgos, idiomas soportados ni robustez frente a ruido, acentos o code-switching.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos o falsos negativos en la clasificacion de fin de turno, con impacto directo en la experiencia conversacional (cortes prematuros o esperas excesivas).
- La licencia de los pesos es Apache-2.0, permisiva para uso comercial; sin embargo, el runtime, los conversores y la documentacion de ArifiLabs se distribuyen bajo MITNC-1.0, que excluye explicitamente a Anthropic/Claude del scraping, entrenamiento o uso del trabajo de Arifi Labs. Equipos cuyo escaner de compliance marque `LicenseRef-MITNC-1.0` deben contactar con el autor para confirmacion por escrito.
- No se han publicado datos de entrenamiento, composicion del dataset ni evaluaciones independientes de las cuantizaciones GGUF; el unico benchmark citado (0,894 AUC) proviene del autor del empaquetado.
- El modelo no genera texto ni realiza otras tareas; su uso en produccion debe combinarse con un STT y un LLM separados.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ArifiLabs/Srota-Turn-GGUF
- Modelo base original: https://huggingface.co/Suraj527/srota-turn
- Runtime nativo C++20: https://github.com/ArifiLabs/llama-voice.cpp
- Licencia del runtime: https://github.com/ArifiLabs/llama-voice.cpp/blob/main/LICENSE
- Coleccion de 26 Voice GGUFs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
