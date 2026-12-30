# anandh8x/ATD-Nano

## Resumen
ATD-Nano (`anandh8x/ATD-Nano`) es un modelo de deteccion de turno y de barge-in en streaming disenado para agentes de voz. Lo desarrolla el usuario anandh8x y resuelve un problema muy concreto de los asistentes conversacionales en tiempo real: decidir, para cada fragmento de audio, si el usuario realmente interrumpe al asistente o si solo emite un backchannel ("mm-hm"), habla con otra persona de la habitacion o hay voces de fondo.

El modelo procesa la senal de microfono a 16 kHz y un indicador booleano que senala si el asistente esta hablando, y devuelve una decision cada 320 ms (4.096 muestras... en concreto, fragmentos de 5.120 muestras). Tiene 8,59 millones de parametros (7,79 M en un encoder congelado reutilizado de Smart Turn v3 y 0,80 M en una cabeza entrenada) y se ejecuta en tiempo real en un solo nucleo de CPU, a unos 91 ms por fragmento (aproximadamente 3,5 veces mas rapido que el tiempo real).

Su relevancia actual radica en que ofrece una alternativa ligera y sin dependencias de GPU, transcripcion o LLM para un componente critico de los agentes de voz full-duplex: el control de barge-in. Se publica bajo licencia Apache-2.0, con pesos en ONNX FP32 y safetensors para PyTorch.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio congelado (Smart Turn v3) mas cabeza entrenada con memoria de flujo; no disponible el detalle interno de la cabeza |
| Parametros totales | 8,59 M (8.586.267: 7,79 M encoder + 0,80 M cabeza) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (procesa el flujo en fragmentos de 5.120 muestras / 320 ms con memoria entre fragmentos) |
| Tipos de cuantizacion | ONNX FP32; no se especifican otras cuantizaciones |
| Idiomas soportados | ar, de, en, es, fr, hi, id, it, ja, ko, nl, pt, tr, zh |
| Licencia | Apache-2.0 (encoder de Smart Turn v3 bajo BSD 2-Clause) |
| Formato de pesos | ONNX FP32 (34,71 MB, por defecto) y safetensors para PyTorch |

## Arquitectura y entrenamiento
ATD-Nano reutiliza el encoder de audio congelado de Smart Turn v3 (7,79 M de parametros) y le anade una cabeza entrenada de 0,80 M de parametros que mantiene memoria a lo largo del flujo de audio. La entrada es audio PCM mono a 16 kHz troceado en bloques de 5.120 muestras (320 ms) junto con un indicador `assistant_playing` que informa de si el asistente esta hablando. Por cada bloque, el modelo emite `stop_playback`, `commit_turn` y ocho probabilidades de clase.

Los datos de entrenamiento no se detallan en la informacion disponible: no se especifica el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo cita dos articulos (arXiv:2507.23159 y arXiv:2612.21921) como referencias, pero su contenido no aparece en la model card. Como innovacion destacable, la combinacion de un encoder congelado y una cabeza con memoria permite obtener una latencia muy baja (91 ms por bloque en una CPU) frente a alternativas que requieren GPU.

## Capacidades
- Deteccion de barge-in: decide cuando interrumpir la reproduccion del asistente (`stop_playback`) ante una interrupcion real del usuario.
- Deteccion de fin de turno: emite `commit_turn` cuando el usuario termina de hablar (la model card no reporta precision para esta salida).
- Discriminacion de ruido conversacional: distingue interrupciones reales de backchannels, conversacion dirigida a terceros y voces de fondo.
- Salida probabilistica: ocho probabilidades de clase por cada fragmento de 320 ms.
- Soporte para streaming: procesa flujos continuos con memoria entre fragmentos.
- Multilingue: declara 14 idiomas (ar, de, en, es, fr, hi, id, it, ja, ko, nl, pt, tr, zh).
- Ejecucion en CPU: no requiere GPU, transcripcion ni llamadas a la nube.
- Compatibilidad de runtime: ONNX Runtime y PyTorch.

## Casos de uso
- Atencion al cliente automatizada: el modelo permite que un agente de voz corte la locucion cuando el cliente realmente interrumpe, con una mediana de 590 ms cuando la interrupcion se detiene dentro de 1,0 s, mejorando la sensacion de conversacion natural.
- Agentes de voz full-duplex en entornos ruidosos: al mantener la reproduccion ante backchannels ("mm-hm") o voces de fondo, evita cortes prematuros en oficinas o espacios compartidos.
- Integracion en telefonos y asistentes domesticos: al ejecutarse en un solo nucleo de CPU y con 34,71 MB en ONNX FP32, puede empotrarse en dispositivos con recursos limitados sin GPU.
- Nachsprechen/barge-in en asistentes de accesibilidad: usuarios que necesitan interrumpir rapida y repetidamente una respuesta larga encuentran un control fiable y de baja latencia.
- Prototipado de agentes conversacionales: al no requerir LLM, transcripcion ni llamadas a la nube, acelera la iteracion en entornos de desarrollo.
- Monitorizacion de calidad en centros de llamadas: registrando `stop_playback` y `commit_turn` junto con el audio puede medirse la tasa de interrupciones y la reactividad del asistente.
- Sistemas de voz en cascada: puede actuar como modulo previo a ASR o TTS para decidir la sincronizacion entre turnos en pipelines convencionales.

## Benchmarks y rendimiento
Se evalua en los 498 clips en ingles de Full-Duplex-Bench v1.5 (200 clips con interrupcion real, 298 sin interrupcion: 98 backchannels, 100 conversaciones con terceros y 100 voces de fondo).

| Modelo | Detenido en 0,64 s | Detenido en 1,0 s | Detenido en 1,6 s | Falsa parada: backchannel | Falsa parada: hablar con otro | Falsa parada: voz de fondo | Falsa parada media |
|---|---:|---:|---:|---:|---:|---:|---:|
| ATD-Nano | 48,50% | 78,00% | 98,00% | 31,63% | 77,00% | 36,00% | 48,21% |
| Euphon VAD-R (fp32) | 38,00% | 70,00% | 89,50% | 69,39% | 90,00% | 74,00% | 77,80% |
| Fish ATD (realtime1-mini) | 0,00% | 28,50% | 86,50% | 0,00% | 4,00% | 4,00% | 2,67% |

Notas de la evaluacion:
- No son puntuaciones oficiales de Full-Duplex-Bench; el benchmark oficial no se ha ejecutado.
- Las entradas de cada modelo difieren: Euphon recibe tambien el audio del asistente.
- El audio de microfono es limpio, sin mezcla de la voz del asistente, por lo que la prueba no valora el eco.
- No se ajusto ningun parametro por parte del autor; todos los modelos usaron sus ajustes de fabri y los clips son en ingles con una unica voz de asistente.
- ATD-Nano y Euphon nunca detuvieron al asistente antes de que empezara el solapamiento; Fish ATD lo hizo en 3 de 498 clips.
- Fish ATD es un modelo mucho mayor (unos 10 GB de GPU por copia), mientras que ATD-Nano funciona en un nucleo de CPU.

## Requisitos de hardware
- VRAM estimada: no disponible; el modelo esta pensado para CPU y no requiere GPU.
- GPU recomendadas: no aplica; funciona en CPU. La model card destaca su ejecucion en un nucleo de laptop.
- Consumer GPU: no es necesario; el modelo es compatible con cualquier CPU moderna.
- Opciones de despliegue: ONNX Runtime (formato ONNX FP32, 34,71 MB) y PyTorch (safetensors).
- Latencia y throughput estimados: unos 91 ms por fragmento de 320 ms, aproximadamente 3,5 veces mas rapido que el tiempo real en un nucleo de CPU.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / entrada | Rendimiento (detenido en 1,0 s) | Tasa media de falsa parada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ATD-Nano | 8,59 M | Fragmentos de 320 ms + `assistant_playing` | 78,00% | 48,21% | Apache-2.0 (encoder BSD 2-Clause) | Hugging Face: anandh8x/ATD-Nano |
| Euphon VAD-R | No disponible | Fragmentos + audio del asistente | 70,00% | 77,80% | No disponible | tetiai/euphon-vad-r (paquete euphon-vad-r 1.1.2) |
| Fish ATD (realtime1-mini) | No disponible (aprox. 10 GB GPU por copia) | Fragmentos + `assistant_playing` | 28,50% | 2,67% | No disponible | fishaudio/realtime1-mini-atd |

## Limitaciones y advertencias
- Sesgos: no se detallan; la evaluacion usa clips en ingles y una unica voz de asistente, por lo que el comportamiento en otros idiomas no esta validado.
- Alucinacion: relevante en el sentido de falsas paradas; ATD-Nano presenta una tasa media de falsa parada del 48,21%, y especialmente alta (77,00%) cuando el usuario habla con otra persona.
- Limitaciones de contexto y formato: procesa audio en bloques de 320 ms y declara 14 idiomas, pero solo hay resultados en ingles.
- Restricciones de licencia: Apache-2.0 para el modelo, pero el encoder proviene de Smart Turn v3 bajo BSD 2-Clause; es necesario respetar ambas.
- Caveats para produccion: la prueba no incluye eco ni audio contaminado; ademas no son puntuaciones oficiales de Full-Duplex-Bench. La precision de `commit_turn` no se ha medido y no se dispone de un informe de resultados detallado.
- Los scripts del benchmark no estan en el repositorio.

## Enlaces
- Pagina del modelo: https://huggingface.co/anandh8x/ATD-Nano
- Articulo de Full-Duplex-Bench v1.5: https://arxiv.org/abs/2507.23159
- Segunda referencia citada: arXiv:2612.21921 (sin URL completa en la informacion disponible)
- Encoder base (Smart Turn v3): https://huggingface.co/pipecat-ai/smart-turn-v3
- Euphon VAD-R: https://huggingface.co/tetiai/euphon-vad-r (revision `3a773e98f8f916580423702f4f206c34b4469142`)
- Fish ATD: https://huggingface.co/fishaudio/realtime1-mini-atd (revision `b7cab5a63786c04922603a924af77d9888cb0bed`)
