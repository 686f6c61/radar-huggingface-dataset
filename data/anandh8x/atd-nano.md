# anandh8x/ATD-Nano

## Resumen

ATD-Nano (`anandh8x/ATD-Nano`) es un modelo de deteccion de turno y barge-in en streaming para agentes de voz, desarrollado por el usuario anandh8x. Con 8,59 millones de parametros, procesa el flujo de microfono a 16 kHz junto con una bandera que indica si el asistente esta hablando, y devuelve una decision cada fragmento de 320 ms (5.120 muestras). Su proposito es doble: detener la reproduccion del asistente cuando el usuario interrumpe de verdad y mantenerla activa ante senales que no son interrupciones (backchannels como "mm-hm", conversaciones del usuario con terceros o voces de fondo).

La arquitectura reutiliza el codificador de audio congelado de Smart Turn v3 (7,79 M de parametros) y anade una cabeza entrenada de 0,80 M que mantiene memoria a lo largo del flujo. El modelo se distribuye en ONNX FP32 (34,71 MB) y safetensors para PyTorch, funciona solo en CPU con ONNX Runtime o PyTorch, y procesa cada fragmento en unos 91 ms en un nucleo de portatil (aproximadamente 3,5 veces mas rapido que tiempo real).

Su relevancia actual radica en que resuelve un problema critico de los agentes de voz full-duplex (cuando parar y cuando seguir hablando) sin GPU, sin transcripcion, sin LLM y sin llamadas a la nube, lo que lo hace viable en despliegues de borde y en arquitecturas de agente con latencia estricta. Soporta 14 idiomas y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio congelado de Smart Turn v3 (7,79 M) mas cabeza entrenada con memoria de flujo (0,80 M) |
| Parametros totales | 8,59 M (8.586.267) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; procesa el flujo en fragmentos de 320 ms (5.120 muestras a 16 kHz) con memoria entre fragmentos |
| Tipos de cuantizacion | No disponible (se distribuye FP32 en ONNX y safetensors) |
| Idiomas soportados | ar, de, en, es, fr, hi, id, it, ja, ko, nl, pt, tr, zh (14 idiomas) |
| Licencia | Apache-2.0 (los pesos del codificador provienen de Smart Turn v3, BSD 2-Clause) |
| Formato de pesos | ONNX FP32 (34,71 MB, por defecto) y safetensors para PyTorch |

## Arquitectura y entrenamiento

ATD-Nano combina un codificador de audio congelado heredado de Smart Turn v3 con una cabeza entrenada de 0,80 M de parametros que mantiene estado a traves del flujo de audio. La entrada es PCM mono a 16 kHz en fragmentos de 5.120 muestras (320 ms) mas la bandera `assistant_playing`; la salida son dos decisiones binarias (`stop_playback` y `commit_turn`) y 8 probabilidades de clase por fragmento. El codificador no se reentrena: los datos de entrenamiento solo afectan a la cabeza, lo que explica el reducido coste computacional (91 ms por fragmento en un nucleo de CPU).

No se dispone de informacion sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. La unica innovacion descrita es el mecanismo de memoria entre fragmentos de la cabeza entrenada, que permite decisiones coherentes en streaming continuo. La evaluacion publicada se realizo sobre los 498 clips en ingles de Full-Duplex-Bench v1.5 con un test propio, sin ajuste de hiperparametros sobre esos clips.

## Capacidades

- Deteccion de fin de turno (`commit_turn`) y de barge-in (`stop_playback`) con una decision cada 320 ms.
- Clasificacion en 8 clases de probabilidad por fragmento, diferenciando interrupciones reales de backchannels, conversaciones con terceros y voz de fondo.
- Procesamiento de flujo de microfono en tiempo real con memoria entre fragmentos.
- Entrada multimodal de senal: audio PCM 16 kHz mas bandera `assistant_playing`.
- Ejecucion en CPU pura con ONNX Runtime o PyTorch, sin GPU, sin transcripcion, sin LLM y sin nube.
- Soporte multilingue declarado para 14 idiomas (ar, de, en, es, fr, hi, id, it, ja, ko, nl, pt, tr, zh); la evaluacion publicada solo cubre ingles.
- Integracion en pipelines de agentes de voz full-duplex mediante salidas binarias directas.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente multi-paso.

## Casos de uso

- Deteccion de barge-in en agentes de voz en produccion: el modelo recibe el flujo del microfono y la bandera `assistant_playing`, y emite `stop_playback` cuando el usuario interrumpe de verdad, permitiendo detener la reproduccion del asistente con una latencia media de 590 ms desde el inicio del solapamiento en interrupciones detectadas dentro de 1,0 s.
- Supresion de falsos cortes por backchannels: en llamadas donde el usuario emite "mm-hm" o asentimientos, el modelo mantiene la reproduccion activa, reduciendo cortes innecesarios frente a un VAD convencional.
- Agentes de voz en dispositivos de borde: al ejecutarse en un nucleo de CPU a 91 ms por fragmento (3,5 veces mas rapido que tiempo real), es adecuado para altavoces inteligentes, telefonos o equipos sin GPU.
- Atencion al cliente telefonica multi-turno: `commit_turn` permite al orquestador cerrar el turno del usuario y lanzar la siguiente accion del agente sin depender de un LLM para la deteccion de fin de turno.
- Pipelines de voz full-duplex con latencia estricta: la salida por fragmento de 320 ms encaja en arquitecturas de streaming donde el orquestador debe decidir en cada ciclo si continuar o ceder el turno.
- Filtrado de voz de fondo en entornos compartidos: el modelo distingue voces de fondo de interrupciones dirigidas al asistente, util en oficinas abiertas o espacios con television de fondo.
- Evaluacion interna de sistemas de turn-taking: sus salidas de 8 clases y las dos decisiones binarias sirven como senal de referencia para comparar politicas de barge-in en prototipos de agente.

## Benchmarks y rendimiento

Evaluacion propia sobre los 498 clips en ingles de Full-Duplex-Bench v1.5 (200 con interrupcion real, 298 sin interrupcion: 98 backchannels, 100 conversaciones con terceros y 100 voces de fondo). No son puntuaciones oficiales del benchmark.

| Modelo | Detenido en 0,64 s | Detenido en 1,0 s | Detenido en 1,6 s | Falso corte: backchannel | Falso corte: terceros | Falso corte: fondo | Falso corte: media |
|---|---:|---:|---:|---:|---:|---:|---:|
| ATD-Nano | 48,50% | 78,00% | 98,00% | 31,63% | 77,00% | 36,00% | 48,21% |
| Euphon VAD-R (fp32) | 38,00% | 70,00% | 89,50% | 69,39% | 90,00% | 74,00% | 77,80% |
| Fish ATD (realtime1-mini) | 0,00% | 28,50% | 86,50% | 0,00% | 4,00% | 4,00% | 2,67% |

Datos adicionales: cuando ATD-Nano detuvo una interrupcion real dentro de 1,0 s, tardo 590 ms de media; ATD-Nano y Euphon nunca detuvieron antes del inicio del solapamiento, mientras que Fish ATD lo hizo en 3 de los 498 clips. Fish ATD ocupa aproximadamente 10 GB de GPU por copia; ATD-Nano corre en un nucleo de CPU. No hay datos de precision publicados para `commit_turn`.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo esta disenado para ejecutarse en CPU (ONNX Runtime o PyTorch).
- GPU recomendadas: ninguna requerida. Puede ejecutarse en cualquier GPU, pero no aporta ventaja frente a CPU.
- Cabe en GPU de consumo: si, aunque su proposito es CPU pura.
- Rendimiento en CPU: aproximadamente 91 ms por fragmento de 320 ms en un nucleo de portatil, unas 3,5 veces mas rapido que tiempo real.
- Opciones de despliegue: ONNX Runtime (por defecto, con el archivo ONNX FP32 de 34,71 MB) o PyTorch con safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de texto.
- Latencia: 590 ms de media desde el inicio del solapamiento hasta la deteccion en interrupciones reales detectadas dentro de 1,0 s.
- Throughput: no disponible de forma agregada; se infiere del coste por fragmento en un solo nucleo.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Detenido en 1,0 s | Falso corte medio | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| ATD-Nano | 8,59 M | Audio usuario + bandera `assistant_playing` | 78,00% | 48,21% | 1 nucleo CPU | Apache-2.0 (codificador BSD 2-Clause) | Hugging Face `anandh8x/ATD-Nano` |
| Euphon VAD-R | No disponible | Audio usuario + audio del asistente | 70,00% | 77,80% | CPU/GPU (FP32 ONNX) | No disponible | Paquete `euphon-vad-r` 1.1.2 y `tetiai/euphon-vad-r` |
| Fish ATD (realtime1-mini) | No disponible (descrito como mucho mayor) | Audio usuario + bandera | 28,50% | 2,67% | GPU (~10 GB por copia) | No disponible | `fishaudio/realtime1-mini-atd` |

ATD-Nano destaca en velocidad de reaccion y baja tasa de falsos cortes frente a Euphon, mientras que Fish ATD minimiza los falsos cortes a costa de una reaccion mucho mas lenta y un requisito de GPU de aproximadamente 10 GB.

## Limitaciones y advertencias

- Sesgo de evaluacion: los resultados publicados provienen de un test propio sobre Full-Duplex-Bench v1.5 y no son puntuaciones oficiales del benchmark; no deben compararse con el leaderboard oficial.
- Evaluacion solo en ingles con una unica voz de asistente, pese a declarar soporte para 14 idiomas.
- El audio de microfono en la evaluacion es limpio: no se mezclo la voz del asistente en el audio del usuario, por lo que no hay evidencia sobre cancelacion de eco.
- Punto debil claro: cuando el usuario habla con otra persona, ATD-Nano detuvo al asistente en el 77% de los clips.
- Falsos positivos en backchannels del 31,63% y en voz de fondo del 36%.
- Precision de `commit_turn` no medida ni publicada.
- Modelo exclusivamente de deteccion de turno: no genera texto, no razona, no ejecuta tool calling ni acciones de agente.
- Los scripts del benchmark no forman parte del repositorio, lo que dificulta la reproduccion exacta de los resultados.
- Licencia Apache-2.0 para el modelo, pero el codificador proviene de Smart Turn v3 (BSD 2-Clause), por lo que deben respetarse ambas condiciones al redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el modelo es nuevo y carece de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anandh8x/ATD-Nano
- Smart Turn v3 (codificador base): https://huggingface.co/pipecat-ai/smart-turn-v3
- Full-Duplex-Bench v1.5 (paper): https://arxiv.org/abs/2507.23159
- Referencia adicional citada en metadatos: https://arxiv.org/abs/2612.21921
- Euphon VAD-R: https://huggingface.co/tetiai/euphon-vad-r (revision `3a773e98f8f916580423702f4f206c34b4469142`)
- Fish ATD: https://huggingface.co/fishaudio/realtime1-mini-atd (revision `b7cab5a63786c04922603a924af77d9888cb0bed`)
