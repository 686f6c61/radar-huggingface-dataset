# isseninc/issen-eot

## Resumen

ISSEN-EOT v1.2 es un detector de fin de turno (*end-of-turn*, EOT) y de interrupciones para sistemas de voz full-duplex, publicado por isseninc bajo licencia Apache 2.0. Se construye mediante ajuste fino sobre `mistralai/Voxtral-Mini-4B-Realtime-2602` y predice, a partir de audio crudo a 16 kHz, si un silencio corresponde a un turno completado o a una pausa intermedia, sin depender de una transcripcion ASR externa. El modelo unifica en un unico checkpoint tres modos de operacion: deteccion mono-canal multilingue (`predict()` / `predict_details()`), streaming incremental con cache KV `O(1)` (`create_stream()`) y deteccion stereo a 50 Hz de EOT e interrupciones (`predict_stereo()`).

El problema que aborda es el compromiso clasico del *endpointing* en voz en tiempo real: esperar demasiado introduce latencia conversacional y esperar poco provoca interrupciones al usuario. ISSEN lo lleva a un caso extremo (aprendices de idiomas con pausas de hasta 6 segundos, mezcla de idiomas y pronunciacion incorrecta), donde segun la model card los modelos de deteccion de turnos probados rendian mal.

Su relevancia actual reside en el rendimiento declarado y en la latencia: la model card reporta 90,50 % ROC-AUC en Sesame TurnBench v2 dev, 98,05 % en Krisp v1 zero-shot y 73,3-74,9 ms de latencia por inferencia en A100 BF16 (con `torch.compile` y 9,38 GB de VRAM en T4 FP16). El repositorio ocupa 1,1 GB y soporta 15 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de audio basado en `mistralai/Voxtral-Mini-4B-Realtime-2602` (ajuste fino para clasificacion EOT/interrupcion); causal estricta con equivarianza de `0.000e+00` |
| Parametros totales | No disponibles de forma explicita (repositorio de 1,1 GB; backbone Voxtral-Mini-4B-Realtime, 4B en el nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los benchmarks se reportan en BF16 (A100) y FP16 (T4) |
| Idiomas soportados | 15: en, es, fr, de, it, pt, nl, tr, ar, hi, id, ja, ko, zh, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`issen_eot_v1.2_weights.safetensors`) |

## Arquitectura y entrenamiento

ISSEN-EOT v1.2 emplea `mistralai/Voxtral-Mini-4B-Realtime-2602` como backbone y lo ajusta para tareas de clasificacion de audio. La innovacion principal declarada es la unificacion, en un solo checkpoint de pesos `issen_eot_v1.2_weights.safetensors` con licencia Apache 2.0, de tres modos: prediccion mono-canal multilingue (`predict()` y `predict_details()`), streaming incremental con cache KV `O(1)` mediante `create_stream()`, y prediccion stereo a 50 Hz de EOT e interrupciones con `predict_stereo()`. El modelo es causal estricto con cero *lookahead* futuro (verificado con `0.000e+00` de equivarianza en TurnBench `conv-105`).

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si describe el objetivo de salida: prediccion de completitud de turno, reanudacion del habla en multiples horizontes temporales, temporizacion esperada del *onset* e interrupciones conversacionales, todo a partir de audio crudo de 16 kHz (mono con contexto de texto opcional, o stereo a 50 Hz) sin transcripcion ASR externa. El caso de estudio ISSEN (pausas de hasta 6 s, idiomas mezclados, pronunciacion incorrecta) motiva el conjunto de evaluacion propio de 500 pausas a ciegas.

## Capacidades

- Deteccion de fin de turno (*end-of-turn*) y de interrupciones en sistemas de voz full-duplex.
- Prediccion de multiples horizontes de reanudacion del habla (+0, +200 y +500 ms) y del *onset* esperado.
- Deteccion en dos canales (stereo) a 50 Hz mediante `predict_stereo()`.
- Streaming incremental con cache KV de coste `O(1)` mediante `create_stream()`.
- Funcionamiento sin transcripcion ASR externa: acepta audio crudo a 16 kHz (opcionalmente con contexto de texto de la conversacion en modo mono).
- Multilingue: 15 idiomas (en, es, fr, de, it, pt, nl, tr, ar, hi, id, ja, ko, zh, yue).
- API compatible hacia atras al 100 % respecto a versiones previas.
- Requisitos de dependencias declarados: `transformers>=5.2.0` y `mistral-common>=1.5.0`.

## Casos de uso

- Atencion al cliente automatizada: controlar cuando el agente de voz debe responder y cuando mantenerse silencioso en conversaciones multi-turno, reduciendo la latencia percibida sin interrumpir pausas del usuario gracias a la prediccion de EOT a +0/+200/+500 ms.
- Agentes de voz full-duplex: deteccion de interrupciones (API stereo a 50 Hz) para que el asistente ceda el turno cuando el usuario le interrumpe; la model card reporta 94,17 % ROC-AUC de interrupcion a +500 ms en TurnBench v2 dev.
- Aplicaciones de aprendizaje de idiomas: el caso de estudio ISSEN demuestra el uso con aprendices que tardan hasta 6 s en construir frases, mezclan idiomas y tienen pronunciacion imprecisa (93,41 % AUC sobre 500 pausas a ciegas).
- Endpointing en teleoperadores y call centers multilingues: 15 idiomas soportados y modo audio-only (92,35 % AUC en el conjunto ISSEN sin contexto de texto) permiten desplegar sin transcripcion previa.
- Transcripcion y asistentes en tiempo real: integrar `create_stream()` en pipelines de ASR en streaming para decidir el cierre de frases con latencia plana de 83,6 ms (A100) sin re-procesar el contexto completo.
- Sistemas de voz en produccion con hardware modesto: ejecucion en Tesla T4 con 9,38 GB de VRAM (72,9-85,6 ms por turno de 2-5 s) y 6,9 puntos de balance sobre `p99lab/turn-1` en el promedio de estres acustico de 6 condiciones.

## Benchmarks y rendimiento

Resultados declarados en la model card (todos sobre el modelo v1.2, salvo la comparacion con v1.0):

| Benchmark | ISSEN-EOT v1.2 | Referencia |
|---|---|---|
| Sesame TurnBench v2 dev, EOT (50 Hz) | 89,61 % / 90,50 % / 90,25 % (+0 / +200 / +500 ms) | VAP-2 dev 88,50 % (+2,00 pts); v1.0 56,57 / 84,48 / 83,59 % |
| Sesame TurnBench v2 dev, INT (50 Hz) | 74,66 % / 89,91 % / 94,17 % (+0 / +200 / +500 ms) | VAP-2 dev 87,10 % (+2,81 pts) |
| Krisp v1 (zero-shot, solo audio) | 98,05 % AUC; 94,04 % BalAcc; 90,87 % F1 | Sprag Turns (cerrado) 97,7 %; v1.0 97,0 % AUC |
| ISSEN Learner Calls (500 pausas ciegas) | 93,41 % AUC (onset); 93,28 % (sem, 20,8 % slow-10); 92,35 % / 92,16 % solo audio | v1.0 93,25 % AUC; 22,0 % slow-10 |
| SmartTurn v3.2 Test | 99,62 % Human; 98,44 % All | Pipecat SmartTurn v3.2 98,50 % Human (+1,12 pts); v1.0 99,84 / 99,33 % |
| Easy-Turn Test | 98,92 % Real; 96,98 % All | ultraVAD 98,49 %; v1.0 98,26 % |
| LiveKit Multilingual (14 idiomas / 13 no ingles) | 651,4 ms / 632,2 ms | LiveKit v1.1-mini 744,3 ms |
| Estres acustico en 6 condiciones (media) | 83,0 % BalAcc (86,0 % señales tranquilas; 85,8 % telefono) | `p99lab/turn-1` 76,1 % (+6,9 pts); SmartTurn 65,2 % (+17,8 pts) |

Latencia declarada: 73,3-74,9 ms sin estado en A100 BF16; 83,6 ms en streaming KV `O(1)` (A100); 72,9-85,6 ms en Tesla T4 FP16 con `torch.compile` (turnos de 2-5 s) y 89,6 ms en el modo streaming KV.

## Requisitos de hardware

- VRAM: la model card reporta 9,38 GB en Tesla T4 FP16 con `torch.compile`; para el resto de configuraciones no se indica el consumo de memoria.
- GPUs recomendadas: A100 (BF16, 73,3-74,9 ms sin estado), Tesla T4 (FP16, 72,9-85,6 ms), L4 (usada por v1.0, 45,3 ms en BF16).
- GPU de consumo: no disponible informacion sobre ejecucion en RTX 4090 ni tarjetas domesticas.
- Despliegue: integracion via `transformers>=5.2.0` y `mistral-common>=1.5.0`; no se detalla soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 73,3-74,9 ms (A100 BF16, sin estado); 83,6 ms (streaming KV `O(1)`, A100); 89,6 ms (streaming KV, T4); 72,9-85,6 ms (T4 FP16 compilado).

## Comparativa con modelos similares

| Modelo | Backbone | Licencia | TurnBench v2 dev EOT | Krisp v1 | LiveKit 14-lang | Notas |
|---|---|---|---|---|---|---|
| ISSEN-EOT v1.2 | Voxtral-Mini-4B-Realtime-2602 | Apache 2.0 | 90,50 % | 98,05 % AUC | 651,4 ms | Mono + stereo 50 Hz + streaming KV `O(1)` |
| ISSEN-EOT v1.0 | Qwen3-ASR-1.7B | Apache 2.0 | 84,48 % | 97,0 % AUC | 657,4 ms | Solo mono causal, 45,3 ms en L4 BF16 |
| VAP-2 | No disponible | No disponible | 88,50 % | No disponible | No disponible | Solo desarrollo; -2,00 pts en EOT |
| Sprag Turns | No disponible | Cerrado | No disponible | 97,7 % | No disponible | Modelo propietario |
| Pipecat SmartTurn v3.2 | No disponible | No disponible | No disponible | No disponible | No disponible | 98,50 % Human en SmartTurn v3.2 Test |
| LiveKit v1.1-mini | No disponible | Peso abierto (no se indica licencia) | No disponible | No disponible | 744,3 ms | Modelo de pesos abiertos de referencia |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: el modelo es un clasificador de audio, no un generador de texto; no aplica del mismo modo, pero no se detallan tasas de error por idioma.
- Rendimiento en contextos extremos: el promedio en estres acustico de 6 condiciones baja a 83,0 % BalAcc (86,0 % en señales tranquilas, 85,8 % en telefono), por debajo de los benchmarks principales.
- El conjunto ISSEN de evaluacion es propio y esta orientado a aprendices de idiomas con pausas asi largas; los resultados pueden no generalizar a otros dominios.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es Voxtral-Mini-4B-Realtime-2602 y conviene revisar tambien su licencia y condiciones.
- Ligero retroceso frente a v1.0 en SmartTurn v3.2 Test (99,62 % vs 99,84 % Human; 98,44 % vs 99,33 % All) y en LiveKit en 13 idiomas no ingleses (632,2 ms vs 623,8 ms).
- Requisitos de dependencias estrictos: `transformers>=5.2.0` y `mistral-common>=1.5.0`; versiones anteriores pueden no ser compatibles.
- No se informa de cuantizaciones disponibles ni de ejecucion en GPU de consumo, lo que limita opciones de despliegue fuera de entornos con T4/A100 o superiores.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/isseninc/issen-eot)
- [Modelo base: mistralai/Voxtral-Mini-4B-Realtime-2602](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602)
