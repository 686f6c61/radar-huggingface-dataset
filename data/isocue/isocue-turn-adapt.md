# isocue/isocue-turn-adapt

## Resumen

`isocue/isocue-turn-adapt` es un clasificador de audio causal en ONNX, desarrollado por isocue, que resuelve el problema de la gestion de turnos de palabra (turn-taking) en conversaciones de voz entre un usuario y un agente. Emite cuatro probabilidades cada 10 ms: `take_floor_prob` (el turno del usuario ha terminado y se espera respuesta), `floor_elsewhere_prob` (backchannel del oyente o turno del agente), `user_speech_prob` y `partner_speech_prob`.

Su relevancia actual radica en que sustituye a los temporizadores de silencio fijos y a heurísticas de longitud de turno, habituales en asistentes de voz, por una estimacion causal con 0 ms de look-ahead. El artefacto INT8 ocupa 1,61 MB y se ejecuta en un solo hilo de CPU con una latencia p99 de 0,92 ms por paso. Ademas, adapta su comportamiento al ritmo del hablante en RAM transitoria: `reset()` limpia el estado y no se almacena ningun perfil biometrico.

La version documentada en la model card es v0.2.0, publicada bajo licencia Apache-2.0 e integrada con LiveKit y Pipecat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de audio causal en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana causal en streaming, sin look-ahead (0 ms); emision cada 10 ms |
| Tipos de cuantizacion | FP32 y INT8 (`model_fp32.onnx`, `model_int8.onnx`) |
| Idiomas soportados | no disponible; la model card indica que rinde mejor con ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

Otros datos de la model card: tamano del repo 0,0 GB (reportado por Hugging Face), artefacto INT8 de 1,61 MB y FP32 de 3,14 MB, salida en tiempo real con un solo hilo de CPU.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (capas, tipo de red ni parametros). Lo que si se especifica es que el modelo es causal y en streaming: procesa el audio sin look-ahead y produce cuatro probabilidades cada 10 ms con ONNX Runtime en un solo hilo de CPU. El repo incluye un fichero `ATTRIBUTION.tsv` con creditos de terceros (102 entradas CC-BY-3.0), lo que indica que el entrenamiento uso datos externos, aunque no se detalla el numero de tokens ni la composicion del dataset.

Tampoco se documenta si hubo RLHF o DPO. La innovacion tecnica destacable es la adaptacion al ritmo del hablante mantenida en RAM transitoria, con `reset()` para limpiar el estado, ademas de una capa de politica `TurnPolicy` que expone cuatro octavos de operacion: `threshold` (0,7 por defecto), `action_delay_ms` (200), `timeout_ms` (2000) y `pause_start_threshold` (0,5).

## Capacidades

- Clasificacion de audio en tiempo real con cuatro salidas: `take_floor_prob`, `floor_elsewhere_prob`, `user_speech_prob` y `partner_speech_prob`.
- Deteccion de fin de turno y de cambios de turno (`turn-shift`), con una AUC de 0,815 a 200 ms.
- Gestion de backchannels: cuando el oyente emite un `"mhm"` sobre el habla del agente, la salida resuelve como `backchannel_hold` en lugar de disparar una interrupcion, siempre que se pasen ambas pistas (usuario y agente).
- Modo de llamada en vivo con cadencia de llegada separada mediante `live=True`.
- Adaptacion al ritmo del hablante en RAM transitoria, sin almacenamiento de perfiles biometricos.
- Integraciones nativas con LiveKit (room tracks y LiveKit Agents con `turn_detection="manual"`) y Pipecat (`TurnAdaptProcessor`).
- Ejecucion offline con pesos locales (`ISOCUE_WEIGHTS_DIR`) y verificacion SHA-256 de los artefactos.
- No es un modelo generativo: no produce texto, codigo ni respuestas; solo clasifica estados de turno.

## Casos de uso

- Agentes de voz en atencion al cliente: el modelo permite decidir cuando termina el turno del usuario sin depender de un temporizador de silencio fijo, reduciendo los arranques prematuros del 54,9% (temporizador de silencio) al 32,3% (modelo) con umbral de 500 ms.
- Deteccion de interrupciones en asistentes telefonicos: con 0 ms de look-ahead y 0,92 ms p99 por paso, se puede integrar en el bucle de decision en tiempo real sin anadir latencia perceptible.
- Manejo de backchannels en llamadas: al pasar ambas pistas (usuario y agente), un `"mhm"` del oyente sobre el habla del agente se resuelve como `backchannel_hold` y no corta la respuesta del agente. Segun la model card, la tasa de descarrilamiento por backchannel a 80% de recall baja al 24,3% frente al 100% de la heuristica de longitud de turno.
- Orquestacion de pipelines con LiveKit o Pipecat: el modelo se conecta como procesador de turnos en el pipeline (transporte, STT, agregador de usuario, LLM, TTS, salida, procesador de turnos, agregador de asistente).
- Despliegue en entornos con recursos limitados: con 1,61 MB en INT8, 107 MB de RAM pico y un solo hilo de CPU, cabe en dispositivos edge o en contenedores sin GPU.
- Ajuste fino de politicas por caso de uso: los parametros de `TurnPolicy` (umbral, retardo de accion, timeout, umbral de actividad de habla) permiten adaptar el comportamiento a microfonos ruidosos o compartidos subiendo `pause_start_threshold` a 0,7.

## Benchmarks y rendimiento

La model card publica resultados de evaluacion sobre 8 hablantes no vistos y 19,4 horas de audio. Los datos de la tabla comparan el modelo con dos heuristicas (temporizador de silencio y longitud de turno):

| Metrica | Modelo | Temporizador de silencio | Longitud de turno |
|---|---|---|---|
| Arranques prematuros a 500 ms (menor es mejor) | 32,3% | 54,9% | 36,5% |
| Arranques prematuros a 700 ms (menor es mejor) | 20,7% | 36,4% | 24,0% |
| AUC de cambio de turno a 200 ms (mayor es mejor) | 0,815 | 0,500 | 0,789 |
| Descarrilamiento por backchannel a 80% recall (menor es mejor) | 24,3% | no disponible | 100,0% |
| Mejora de AUC por historial de sesion | +0,056 | no disponible | no disponible |
| Linea telefonica ruidosa: arranques prematuros a 500 ms | 43,7% (5 hablantes) | no disponible | no disponible |

| Artefacto / benchmark | Huella | Latencia p99 por paso |
|---|---|---|
| `model_fp32.onnx` | 3,14 MB | 0,89 ms |
| `model_int8.onnx` | 1,61 MB | 0,92 ms |
| End-to-end (benchmark de evaluacion, 1 nucleo de CPU) | 107 MB de RAM pico | 1,01 ms p99 |

La model card indica que los intervalos de confianza se omiten por debajo del minimo de hablantes y remite a `isocue.com/benchmarks` para la metodologia.

## Requisitos de hardware

- Inferencia en CPU: disenado para ejecutarse en un solo hilo de CPU con ONNX Runtime; no requiere GPU.
- VRAM estimada: 0 MB en GPU; el consumo relevante es de RAM (107 MB pico end-to-end en el benchmark de evaluacion con un nucleo).
- GPU recomendadas: no aplica; no se documenta uso de GPU. Cualquier CPU moderna sirve como referencia.
- Cabe en GPU de consumo: si, pero no es el escenario previsto; el artefacto INT8 de 1,61 MB ejecuta en CPU.
- Opciones de despliegue: ONNX Runtime, integracion con LiveKit y Pipecat mediante el paquete `isocue`, y ejecucion offline con `ISOCUE_WEIGHTS_DIR`.
- Latencia y throughput: p99 de 0,89 ms (FP32) y 0,92 ms (INT8) por paso, con emision cada 10 ms; 0 ms de look-ahead.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (clasificadores de turn-taking en streaming) en la informacion proporcionada. La model card unicamente compara el modelo con heuristicas no aprendidas (temporizador de silencio y longitud de turno), cuyos datos se recogen en la tabla de benchmarks.

| Alternativa | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Temporizador de silencio | Heuristica | no aplica | no aplica | 54,9% arranques prematuros a 500 ms | no aplica | no aplica |
| Longitud de turno | Heuristica | no aplica | no aplica | 36,5% arranques prematuros a 500 ms; 100% descarrilamiento por backchannel | no aplica | no aplica |
| Modelos neuronales de turn-taking | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento desigual segun la captura: funciona mejor con microfono cercano o auricular en ingles; la precision se degrada en lineas telefonicas de banda estrecha y ruidosas, y con microfonos de mesa en campo lejano (arranques prematuros del 43,7% en linea telefonica ruidosa con 5 hablantes).
- Requiere pistas separadas o con cancelacion de eco de usuario y agente para que el manejo de backchannels `"mhm"` sea fiable.
- Es necesario ajustar los umbrales de `TurnPolicy` en llamadas reales; en microfonos ruidosos o compartidos se recomienda subir `pause_start_threshold` (por ejemplo, a 0,7).
- La cuantizacion INT8 puede producir diferencias de hasta 0,005 en Apple Silicon frente a x86; para paridad estricta entre plataformas se debe usar `model_fp32.onnx`.
- La model card declara explicitamente fuera de alcance el uso para identificacion biometrica, inferencia de caracter, estado mental, capacidad o rasgos protegidos, vigilancia laboral, de estudiantes o de examenes (la frase final del documento esta cortada en la informacion disponible).
- Licencia Apache-2.0: permite uso comercial, con obligacion de atribucion segun los creditos listados en `ATTRIBUTION.tsv`.
- El modelo no genera texto ni respuestas; solo emite probabilidades de estado de turno, por lo que debe acompanarse de un componente de politica (`TurnPolicy`) y de los modelos de STT, LLM y TTS del pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isocue/isocue-turn-adapt
- Demo interactiva de turn-taking: https://isocue.com/interrupt/
- Metodologia de benchmarks: https://isocue.com/benchmarks/
