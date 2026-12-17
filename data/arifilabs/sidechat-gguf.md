# ArifiLabs/Sidechat-GGUF

## Resumen

Sidechat-GGUF es la conversión a formato GGUF del modelo pipecat-ai/sidechat (variante side-r9tt-ettin-32m-s1), un clasificador de texto de 32,8 millones de parámetros diseñado como "chatter gate" o filtro de conversación ambiental para asistentes de voz manos libres. Lo publica ArifiLabs como parte de su runtime nativo en C++20 llama-voice.cpp, que permite ejecutar el modelo en CPU sin VRAM (0 MiB) y con latencias inferiores a 10 ms por clasificación.

El problema que resuelve es concreto: los asistentes de voz activados por wake word tienden a responder a conversaciones de fondo, diálogos de televisión o personas hablando entre sí cuando la ventana de seguimiento permanece abierta. Sidechat puntúa si un transcript va realmente dirigido al asistente antes de despertar al LLM principal, evitando activaciones espurias y ahorrando cómputo en el modelo generativo.

Su relevancia radica en la combinación de tamaño reducido (37,3 MiB en disco), ejecución 100 % nativa en C++20, licencia permisiva BSD-2-Clause y una función muy específica pero crítica en pipelines de voz en producción. Está orientado exclusivamente a inglés y su arquitectura se basa en el backbone Ettin-32M con dimensión de modelo d_model=384.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ettin-32M (encoder transformer, d_model=384) |
| Parámetros totales | 32.789.895 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (fichero sidechat.gguf de 37,3 MiB) |
| Idiomas soportados | inglés (en) |
| Licencia | BSD-2-Clause |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo deriva de pipecat-ai/sidechat (variante side-r9tt-ettin-32m-s1), construido sobre el backbone Ettin-32M con d_model=384. Se trata de un encoder transformer de 32,8 millones de parámetros orientado a clasificación de texto binaria o de relevancia: determina si un transcript debe considerarse dirigido al asistente o es charla ambiental. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La conversión a GGUF la realiza ArifiLabs mediante el script tools/convert_sidechat_to_gguf.py y el runtime nativo src/models/sidechat.cpp de llama-voice.cpp, escrito en C++20. La innovación destacable no está en el modelo en sí, sino en el runtime: inferencia nativa en CPU con 0 MiB de VRAM y clasificación en menos de 10 ms, sin dependencias de Python. El fichero GGUF incluye un checksum SHA-256 verificado (bde1eaa9568ed585f5b2eafcba049536a5213b3a0f94f6a83bfe26469ad78f99).

## Capacidades

- Clasificación de texto para determinar si un transcript está dirigido al asistente de voz (chatter gating).
- Filtrado de conversación ambiental: descarta charla de fondo, diálogos de televisión y conversaciones entre terceros antes de activar el LLM.
- Ejecución nativa en CPU mediante llama-voice.cpp, sin VRAM y con latencia inferior a 10 ms.
- Integración con servidores de voz unificados (llama-voice-server) junto a modelos STT como cohere-transcribe-2.0-nano.
- Descarga gestionada desde CLI (llama-voice-cli --download sidechat).
- Soporte exclusivo de inglés.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio; su función es estrictamente clasificatoria.

## Casos de uso

- Asistentes de voz manos libres en el hogar: el modelo actúa como puerta previa al LLM y evita que el asistente responda a conversaciones entre familiares o al audio de la televisión cuando la ventana de seguimiento tras el wake word está abierta.
- Altavoces inteligentes y dispositivos de sala: se ejecuta en CPU con 0 MiB de VRAM, por lo que cabe en hardware embebido o Raspberry Pi sin GPU y filtra charla ambiental antes de invocar modelos generativos más costosos.
- Sistemas de atención al cliente por voz: en entornos con ruido de fondo o múltiples hablantes, clasifica si la intervención va dirigida al bot antes de despertar el LLM, reduciendo falsos positivos.
- Pipelines de STT + LLM en producción: se inserta entre el transcriptor (por ejemplo, cohere-transcribe-2.0-nano) y el LLM para descartar segmentos irrelevantes y ahorrar tokens y latencia.
- Automoción y manos libres: en cabina, filtra conversaciones entre pasajeros o radio antes de activar el asistente, con latencia sub-10 ms compatible con requisitos de tiempo real.
- Kioscos y terminales de voz en espacios públicos: descarta voces de transeúntes no dirigidas al sistema, mejorando la precisión de activación en entornos ruidosos.
- Evaluación y depuración de asistentes: permite medir tasas de activación espuria y comparar umbrales de gating en pruebas A/B sin coste de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas operativas: latencia inferior a 10 ms en CPU para clasificación de texto y 0 MiB de VRAM.

## Requisitos de hardware

- VRAM estimada: 0 MiB (ejecución nativa en CPU).
- Tamaño en disco: 37,3 MiB para sidechat.gguf.
- GPU recomendadas: no aplica; el runtime llama-voice.cpp está diseñado para CPU.
- Cabe en cualquier hardware con CPU moderna, incluidos dispositivos embebidos y Raspberry Pi.
- Opciones de despliegue: llama-voice.cpp (llama-voice-cli y llama-voice-server), con descarga integrada del GGUF.
- Latencia estimada: menos de 10 ms por clasificación en CPU.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArifiLabs/Sidechat-GGUF | 32,8 M | no disponible | Chatter gate para voz | BSD-2-Clause | GGUF en HF |
| pipecat-ai/sidechat | 32,8 M | no disponible | Chatter gate para voz | BSD-2-Clause | Modelo original en HF |
| Ettin-32M (backbone) | 32 M | no disponible | Encoder base | MIT | HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado ni validado para otros idiomas.
- Es un clasificador, no un generador: no produce respuestas ni razonamiento.
- La model card no documenta sesgos conocidos, composición del dataset ni tasas de error (falsos positivos y falsos negativos) del gating.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea: podría descartar intervenciones legítimas o dejar pasar charla ambiental según el umbral configurado.
- La licencia BSD-2-Clause permite uso comercial con atribución; el backbone Ettin es MIT, también permisivo.
- Depende del runtime llama-voice.cpp para su despliegue; no es un GGUF estándar de llama.cpp y requiere ese runtime específico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria todavía.
- La longitud de contexto no está documentada, lo que limita el diseño de pipelines con transcripts largos.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Sidechat-GGUF
- Modelo base: https://huggingface.co/pipecat-ai/sidechat
- Runtime llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Product hub: https://arifilabs.com/llama-voice-cpp/
