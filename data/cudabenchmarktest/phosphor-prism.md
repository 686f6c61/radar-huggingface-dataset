# cudabenchmarktest/Phosphor-Prism

## Resumen

Phosphor-Prism es un paquete de pesos multimodal publicado por la cuenta `cudabenchmarktest` el 8 de diciembre de 2026 y actualizado el 29 de diciembre de 2026. Se construye sobre tres modelos base: `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED` (un MoE de 35B parametros totales), `Qwen/Qwen3-Omni-30B-A3B-Instruct` y `adventists-ai/Sophon-Realtime-32B-E2E`. El repositorio ocupa 125,6 GB e incluye pesos en safetensors y ONNX, junto con conectores de audio, adaptadores de atencion y pesos de sintesis de voz.

El objetivo declarado es un sistema de voz duplex en tiempo real: un "graft" experimental que anade al MoE congelado un conector de audio de 1.280 a 2.048 dimensiones y cuatro adaptadores de salida de atencion, de modo que el propio modelo decide el turno de conversacion y genera la respuesta, mientras un Talker separado (Sophon) sintetiza el habla. La relevancia practica esta en la medicion publicada sobre un replay con A100: la latencia mediana desde el ultimo frame de voz hasta el monitor bajo de 52,445 s a 3,716 s, con 8 de 18 registros alcanzando reproduccion en menos de tres segundos.

El release es explicitamente incompleto: el autor senala que las puertas de reproduccion fisica, interrupcion y capacidades siguen abiertas, y que el paquete del Hub es una instantanea de pesos para un runtime nativo propio, no un modelo autonomo cargable en Transformers sin infraestructura adicional. No consta pipeline asignado ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer) base Qwen4 35B-A3B con conector de audio y adaptadores de atencion acoplados |
| Parametros totales | 35B (modelo base OBLITERATUS/Qwen4-35B-A3B-OBLITERATED); 30B en Qwen3-Omni-30B-A3B-Instruct y 32B en Sophon-Realtime-32B-E2E |
| Parametros activos | ~3B (sufijo A3B del modelo base; no se detalla por capas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (group-128) para los bancos de expertos residentes 29 a 39; BF16 para el resto |
| Idiomas soportados | no disponible |
| Licencia | other / component-specific (ver THIRD_PARTY_NOTICES.md) |
| Formato de pesos | safetensors y ONNX |
| Parametros del conector | 2.623.488 (conector de audio, checkpoint step 120) |
| Parametros de adaptadores | 393.216 (cuatro adaptadores de atencion) |
| Tamano del repositorio | 125,6 GB |
| Fecha de publicacion | 2026-12-08 (actualizado 2026-12-29) |

## Arquitectura y entrenamiento

El componente principal es un transformer MoE con 35B parametros totales y aproximadamente 3B activos, tomado de `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED`. Sobre ese backbone congelado se entrena conjuntamente un conector de audio (dimension 1.280 a 2.048) y cuatro adaptadores de salida de atencion. El checkpoint seleccionado es el step 120, con 2.623.488 parametros de conector y 393.216 de adaptadores. El perfil por defecto enlaza el par nuevo y habilita habla directa e incremental; el modelo destino asume la decision de turno y la respuesta, y la sintesis se delega en el Sophon Talker y pesos E2 fijados.

El protocolo de turnos (Sophon turn protocol) pide a la etapa cero un token y puntua cuatro estados posibles de turno; la implementacion de floor de Phosphor aplica los umbrales del checkpoint a esa distribucion. El habla privada puede comenzar durante la captura, la entrada reanudada invalida el borrador y las salidas publicas (texto y efectos de herramientas) esperan al turno aceptado. El cliente nativo usa Silero para deteccion de actividad sobre un reloj de 20 ms. En el replay emparejado sobre A100 se usaron bancos de expertos residentes 29 a 39 en INT8 group-128 y el resto en BF16, con un ambito de 75.000 MiB. No se detallan el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Los adaptadores antiguos de DPO y expresion requieren el conector padre y no funcionan con el par nuevo.

## Capacidades

- Generacion de texto en el backbone MoE de 35B (herencia de Qwen4 35B A3B; datos de calidad no disponibles).
- Entrada multimodal: audio, voz, vision y video (segun los tags del repositorio).
- Salida de voz directa e incremental mediante el conector de audio acoplado.
- Decision nativa de turno de conversacion (cuatro estados puntuados) sin turn-taking externo.
- Deteccion de actividad vocal en cliente con Silero a 20 ms.
- Tool calling y rondas de herramientas sin limite en el cliente de referencia (Phosphor Harness 0.4.20 o superior, tras 0.4.150 para la ruta de delegacion local a 9B).
- Ejecucion de herramientas en lado servidor, con el catalogo y el mensaje de sistema gestionados por el servidor acustico.
- Capacidad de delegacion local a un modelo de 9B ("9B family handoff") en el cliente Phosphor local.
- Control opcional de puntuacion final mediante pesos `punctuation-advance.json` para el Talker.
- Reconexion automatica del cliente si deja de consumir audio.

## Casos de uso

- Asistente de voz duplex en tiempo real: el modelo decide el turno y responde con sintesis directa; con latencia mediana de 3,716 s en el replay A100 es viable para conversacion interactiva con monitor virtual.
- Atencion al cliente telefonica con herramientas: el servidor acustico gestiona catalogo y ejecucion de herramientas, y el modelo puede cerrar rondas de tool calling sin limite mientras espera al turno aceptado.
- Transcripcion y diarizacion asistida con respuesta: al combinar deteccion de actividad (Silero, 20 ms) con el conector de audio se pueden segmentar intervenciones y responder solo al turno aceptado.
- Analisis de video y audio en un mismo pipeline: los tags declaran vision y video, por lo que sirve para resumir clips con voz asociada empleando el MoE de 35B como razonador.
- Agente local con delegacion a un modelo pequeno: Phosphor Harness deriva tareas ligeras a la familia de 9B y reserva el 35B para turnos complejos, reduciendo coste en estaciones de trabajo.
- Evaluacion de tecnicas de grafting de voz sobre MoE congelados: el paquete expone hashes, pines de evaluacion y guias de reproduccion para investigar acoplamiento de conectores de audio.
- Generacion de voz con control de puntuacion final: los pesos de punctuation advance permiten ajustar como el Talker cierra la puntuacion final en la voz clonada por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni equivalentes). Los unicos datos cuantitativos publicados son de latencia y comportamiento en el replay descrito:

| Metrica (replay A100, monitor virtual) | Valor |
|---|---|
| Latencia mediana ultimo frame de voz a monitor | 3,716 s (antes 52,445 s) |
| Registros con reproduccion en menos de 3 s | 8 de 18 |
| Casos validos con primer token del decoder antes del commit | 17 |
| Eventos de texto publico antes del commit | 2 |
| Condiciones de habla evaluadas (punctuation advance) | 68 |
| Tomas de cierre intencional reproducidas a fuerza completa | 27 de 27 |
| Tomas acortadas | 4, entre 2,12 y 3,08 s |
| Ediciones de palabra adicionales por el reconocedor | 0 en todas las tomas modificadas |
| Ambito de memoria del replay | 75.000 MiB en una A100 |

## Requisitos de hardware

- VRAM estimada: no se publica una cifra por cuantizacion; el replay validado uso 75.000 MiB en una A100 (decoder y Talker en la misma GPU).
- GPU recomendadas: A100 80 GB (configuracion medida). No hay mediciones en H100, L40S ni RTX 4090.
- GPU de consumo: el repositorio no confirma ejecucion en consumer GPU; con 35B totales y el TTS adicional, es previsible que no quepa en GPUs de 24 GB sin cuantizacion adicional no documentada.
- Plan residente: bancos de expertos 29 a 39 en INT8 group-128 y el resto en BF16, con colocacion en host para presupuestos de estacion de trabajo menores.
- Despliegue: runtime nativo Prism (cliente + servidor acustico autenticado por loopback o SSH forwarding), Phosphor Harness >= 0.4.20 (0.4.150 para la ruta de delegacion a 9B), Sophon Talker con `SOPHON_MODEL_DIR` apuntando a `speech/`, y una implementacion de Transformers compatible. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de 3,716 s en la ruta completa sobre grabaciones guiadas; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phosphor-Prism | 35B MoE (~3B activos) + conector 2,6M + adaptadores 393K | no disponible | audio, voz, vision, video | other / component-specific | Hub, runtime nativo propio |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B MoE | no disponible | texto | no disponible | Hub |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | 30B MoE | no disponible | omni (texto, vision, audio) | no disponible | Hub |
| adventists-ai/Sophon-Realtime-32B-E2E | 32B | no disponible | voz en tiempo real | no disponible | Hub |

No hay datos de benchmark disponibles para comparar rendimiento entre estos modelos.

## Limitaciones y advertencias

- Release experimental: el autor afirma que las puertas de reproduccion fisica, interrupcion y capacidades siguen abiertas; las cifras de latencia corresponden a grabaciones guiadas con monitor de altavoz virtual, no a captura real de microfono.
- Ningun PCM aceptado fue confirmado listo por el ultimo frame con voz, lo que condiciona el uso en produccion con audio real.
- La evidencia de timing se declara valida solo para la configuracion de replay nombrada; la ruta de 35B debe verificarse con independencia del timing de la familia de 9B.
- No es un modelo autonomo: requiere runtime nativo, servidor acustico, Talker separado y Portal con token privado; el paquete del Hub es solo una instantanea de pesos.
- Los adaptadores DPO y de expresion anteriores requieren el conector padre, por lo que no operan con el par por defecto.
- La licencia es "other / component-specific": hay que revisar THIRD_PARTY_NOTICES.md y manifest.json para saber que componentes permiten uso comercial; no se confirma redistribucion ni uso comercial general.
- Sesgos, idiomas soportados y riesgo de alucinacion no documentados; al derivar de modelos base distintos, la atribucion de comportamiento es incierta.
- Cero descargas y cero likes en el momento del archivo; no existe validacion comunitaria ni issues publicos que respalden el funcionamiento.
- La cuantizacion INT8 se aplica solo a un subconjunto de bancos de expertos; la memoria efectiva depende de la colocacion host/GPU elegida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cudabenchmarktest/Phosphor-Prism
- Avisos de terceros: https://huggingface.co/cudabenchmarktest/Phosphor-Prism/blob/main/THIRD_PARTY_NOTICES.md
- Revision anterior (conector padre): https://huggingface.co/cudabenchmarktest/Phosphor-Prism/tree/cb9f26d60cfe78211d2ca7c6b467f52a2d50c781
- Cliente Phosphor Harness: https://github.com/robit-man/phosphor-harness y https://www.npmjs.com/package/phosphor-harness/v/0.4.150
- Runtime Prism y suite de entrenamiento: https://github.com/robit-man/fine_tuning_suite/tree/19c8baf6986f2e928487c011d0a9d9d8a4eda650/experiments/phosphor-prism
- Protocolo de turnos Sophon: https://github.com/adventists-ai/sophon-realtime/blob/2eddefbdee84fe32e4b27b8c1b67b5e3af0e68b6/e2e/plugin/sophon_realtime/duplex.py
- Implementacion de floor: https://github.com/robit-man/fine_tuning_suite/blob/25e7d5bffccad192c66ae7bec39034b3623ccdba/training_suite/sophon_model_floor.py
- Ejemplos de punctuation advance: https://students-criteria-directory-territory.trycloudflare.com/reports/native-punctuation-advance/index.html
- Modelo base 1: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo base 2: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Modelo base 3: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-E2E
