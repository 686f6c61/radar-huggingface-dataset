# adventists-ai/Sophon-Realtime-v2-29B-MLX

## Resumen

Sophon-Realtime v2 (29B) es un asistente de voz full-duplex empaquetado para ejecutarse localmente en Apple silicon mediante MLX. Lo desarrolla adventists-ai y su propuesta central es eliminar el paso intermedio de speech-to-text: el audio entra directamente en un modelo de lenguaje que actua simultaneamente como juez de turno, motor de razonamiento y generador de habla. Un unico peso de 27B (DuplexJev-27B) desempena los tres roles, acompanado de una torre de audio para la entrada y un sintetizador Sophon-TTS-Flash para la salida.

El paquete resuelve un problema practico: vLLM y vLLM-Omni requieren GPU CUDA, por lo que este release incorpora su propio motor de inferencia para MLX. El resultado es un sistema capaz de escuchar, decidir cuando hablar, pensar mientras habla y ser interrumpido, todo en un Mac. La distribucion ocupa 20,4 GB en disco y consume unos 23 GB de memoria en ejecucion, con cuantizacion 4-bit del modelo de lenguaje (group size 64, 4,5 bits por peso).

La relevancia actual esta en la combinacion de full-duplex real (turn-taking decidido por el propio modelo, barge-in, cancelacion de eco WebRTC AEC3) con un motor que mantiene snapshots de KV para ramificar la pregunta de turno y cada clausula de la respuesta. La licencia es Apache 2.0 y el formato de pesos es safetensors bajo la libreria MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje DuplexJev-27B con torre de audio y proyector, mas sintetizador Sophon-TTS-Flash; motor full-duplex propio sobre MLX |
| Parametros totales | 29B (27B en el modelo de lenguaje; el resto en torre de audio y talker) |
| Parametros activos | no disponible |
| Longitud de contexto | 4 turnos previos en contexto (audio del usuario y texto del asistente); ventana en tokens no disponible |
| Tipos de cuantizacion | 4-bit para el modelo de lenguaje (group size 64, 4,5 bits por peso); bf16 para torre de audio y talker |
| Idiomas soportados | Ingles y chino (prompts de sistema y modos `--lang zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); repositorio de 20,4 GB |

## Arquitectura y entrenamiento

El sistema se compone de tres bloques empaquetados: `thinker_mlx/` contiene DuplexJev-27B en 4-bit (14 GB), `ear/` aloja la torre de audio y el proyector en bf16 (0,75 GB), y `talker/` contiene Sophon-TTS-Flash en bf16 (4,2 GB). El motor (`engine.py`) orquesta el ciclo full-duplex: un VAD de energia de 20 ms detecta pausas y, en cada pausa, se pregunta al modelo si el usuario ha terminado; una pausa a mitad de frase no se interpreta como fin de turno y tras 2 s de silencio se responde igualmente. El sistema prompt, el historial y el audio del usuario se calculan una vez y se conservan como snapshots de KV, de los que ramifican la pregunta de turno y cada clausula de la respuesta.

La innovacion destacable es el "think while speaking": el hablante arranca de inmediato y escribe clausula a clausula, y cada clausula ve solo la parte del pensamiento que realmente ha llegado. Mientras el razonamiento sigue en curso, una clausula que enuncie un veredicto (si/no, valido/invalido) o un numero se retiene y se sustituye por un relleno breve del tipo "Let me...", con lo que se evita concluir antes de tiempo (variables `SOPHON_VG` y `SOPHON_VGN`, activas por defecto). El barge-in detiene la reproduccion cuando el usuario habla encima y el historial conserva solo lo que se oyo realmente; si el usuario sigue hablando justo despues de que el modelo tome el turno, esa respuesta se descarta y ambas partes se fusionan en un unico turno. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Asistente de voz full-duplex: escucha audio directamente, sin paso de speech-to-text, y responde con voz sintetizada.
- Turn-taking autonomo: el propio modelo decide si el usuario ha terminado, distinguiendo pausas internas de fin de turno.
- Razonamiento durante el habla: genera la respuesta clausula a clausula mientras el pensamiento continua, con retencion de veredictos y numeros hasta que el razonamiento concluye.
- Interrupcion (barge-in): detiene la reproduccion en 0,08-0,11 s tras el inicio del habla del usuario.
- Fusion de turnos: descarta la respuesta prematura y combina ambos fragmentos si el usuario retoma la palabra.
- Cancelacion de eco (WebRTC AEC3) para usar altavoces sin que el modelo se escuche a si mismo.
- Etiquetas de sonido opcionales: `[laughter]`, `[sigh]`, `[breath]` y `<strong>word</strong>`, que el modelo puede escribir por si mismo con los prompts de etiquetas.
- Capacidades multilingues limitadas a ingles y chino.
- No se documenta soporte de tool calling, function calling ni vision en la informacion disponible.

## Casos de uso

- Asistente de voz en escritorio para Mac: el paquete se ejecuta sobre MLX en Apple silicon con 23 GB de memoria, lo que permite tener un asistente conversacional local sin depender de la nube.
- Atencion al cliente con interrupcion natural: el motor de barge-in y la fusion de turnos permiten conversaciones donde el usuario corrige o interrumpe sin romper el hilo, con historial de los ultimos 4 turnos.
- Demostraciones y pruebas de voz automatizadas: `sim.py` inyecta habla grabada a velocidad real y devuelve un wav con canal izquierdo (usuario) y derecho (modelo), util para evaluaciones reproducibles y benchmarks.
- Respuesta offline a una unica pregunta hablada: `infer.py` toma un wav de 16 kHz mono y produce una respuesta de voz con la voz `chelsie`, adecuado para procesamiento por lotes de consultas de audio.
- Prototipado de interfaces conversacionales con expresividad: las etiquetas de sonido permiten anadir risas, suspiros o enfasis en palabras cuando el texto lo justifica, con un prompt especifico en ingles o chino.
- Investigacion en interaccion full-duplex: los snapshots de KV y la ramificacion por clausula ofrecen un banco de pruebas para estudiar latencia, turn-taking y retencion de conclusiones en asistentes de voz.
- Evaluacion de latencia en hardware Apple: el sistema reporta medianas de 1,12 s (ingles) y 0,96 s (chino) desde el fin del habla del usuario hasta el primer sonido de la respuesta, util como referencia para comparativas de despliegue.

## Benchmarks y rendimiento

Los datos son automedidos por el autor en un Mac Studio con M2 Ultra, 192 GB y macOS 27.2, con habla inyectada a velocidad real mediante `sim.py` y preguntas locutadas por voces integradas de macOS.

| Prueba | Resultado |
|---|---|
| 30 preguntas cotidianas cortas, ingles | mediana 1,12 s; P90 1,57 s |
| 20 preguntas cotidianas cortas, chino | mediana 0,96 s; P90 1,51 s |
| Conversacion de 30 turnos (ingles) | 0,79 a 1,9 s (mediana 1,05 s) |
| Conversacion de 20 turnos (chino) | 0,80 a 1,67 s |
| Memoria durante la conversacion | estable en 23,0 GB |
| Interrupcion del usuario | reproduccion detenida 0,08 a 0,11 s tras el inicio del habla |
| Pausa de 0,9 s dentro de una frase | P(finished) 0,02 a 0,04: el modelo espera |
| Etiquetas de sonido | 2 de 8 turnos emocionales etiquetados (ingles) y 3 de 8 (chino); latencia y precision sin cambios |
| Precision Big Bench Audio (release GPU) | 96 % con y sin prompt de etiquetas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Mac con Apple silicon y macOS 14 o superior; probado unicamente en Mac Studio M2 Ultra de 192 GB con macOS 27.2.
- Unos 23 GB de memoria en ejecucion; segun el autor deberia caber en un Mac de 32 GB, aunque no se ha probado.
- 20 GB de disco para el repositorio de 20,4 GB.
- Microfono necesario: Mac Studio y Mac mini no lo incorporan; se puede listar y seleccionar con `live.py --list`, `--in` y `--out`.
- Despliegue mediante MLX: `mlx==0.32.5`, `mlx-lm==0.32.2`, `mlx-audio==0.6.9`, `mlx-whisper`, `transformers`, `soundfile`, `numpy`, `scipy`, `sounddevice` y `livekit`, en un entorno `uv` con Python 3.12.
- No aplica a GPU CUDA: vLLM y vLLM-Omni no sirven para este paquete, que trae su propio motor para MLX.
- Alternativa de descarga en China continental via ModelScope y espejo de PyPI de Tsinghua.
- Latencia y throughput medidos: mediana de 1,12 s (ingles) y 0,96 s (chino) hasta el primer sonido; no se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada; las alternativas full-duplex habituales (por ejemplo, sistemas basados en vLLM-Omni sobre CUDA) no aparecen con especificaciones medibles en esta documentacion.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sophon-Realtime v2 29B MLX | 29B (27B LM) | 4 turnos | mediana 1,12 s EN / 0,96 s ZH | Apache 2.0 | Hugging Face, MLX |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Probado en una sola maquina (Mac Studio M2 Ultra, 192 GB); el funcionamiento en un Mac de 32 GB no esta verificado.
- Solo soporta ingles y chino; no se documentan otros idiomas.
- El contexto conversacional se limita a los ultimos 4 turnos, lo que puede perder informacion en dialogos largos.
- El VAD es de energia a 20 ms, por lo que entornos ruidosos pueden afectar la deteccion de pausas y el turn-taking.
- Las etiquetas de sonido estan desactivadas por defecto y su activacion es estadisticamente poco frecuente (2 de 8 y 3 de 8 turnos en las pruebas del autor), por lo que la expresividad es limitada.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad; el riesgo de alucinacion en un modelo de lenguaje de 27B sin datos de alineacion publicados debe considerarse.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el rendimiento reportado es automedido.
- Dependencia de versiones concretas de MLX y macOS 14 o superior; la compatibilidad con versiones futuras no esta garantizada.
- Requiere microfono y, para uso con altavoces, la cancelacion de eco AEC3; con auriculares se puede desactivar con `--no-aec`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-MLX
- Descarga alternativa en ModelScope: https://modelscope.cn/models/AdventistsAI/Sophon-Realtime-v2-29B-MLX
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
- Repositorio mlx-whisper: https://github.com/ml-explore/mlx-examples
- WebRTC AEC3 (cancelacion de eco): https://webrtc.googlesource.com/src
- LiveKit: https://github.com/livekit/livekit
