# Binu30/sava-onnx

## Resumen

`sava-onnx` es una conversión no oficial a ONNX del modelo SAVA (semantic acoustic voice activity) de Inworld AI, que combina detección de actividad de voz (VAD) en streaming con predicción de fin de turno (end-of-turn) en un único modelo pequeño. El modelo base está desarrollado por Inworld AI y este repositorio lo exporta a formato ONNX para ejecutarlo con ONNX Runtime sin dependencia de PyTorch, lo que permite desplegarlo en Python, Node.js, navegador (onnxruntime-web), C/C++, C#, Java, Rust, Go, Android e iOS.

La relevancia de esta conversión radica en que resuelve dos preguntas críticas en agentes de voz en tiempo real ("¿está hablando alguien?" y "¿ha terminado su turno?") cada 40 ms sobre CPU, con modelos de entre 32 y 103 MB según precisión. Inworld reporta que SAVA supera a Silero VAD en detección de habla y está a la par de pipecat smart-turn en detección de turno. El repo incluye seis grafos ONNX (offline y streaming, en fp32, fp16 e int8) y un paquete Python `sava-onnx` que replica la API oficial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Inworld SAVA; combinación de VAD acústico y predicción semántica de fin de turno) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplica (procesa audio en frames de 40 ms; 640 muestras a 16 kHz) |
| Tipos de cuantización | fp32, fp16, int8 |
| Idiomas soportados | No disponible (modelo de audio, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (seis grafos: offline y streaming en fp32/fp16/int8) |
| Tamaño del repo | 0,4 GB |
| Entrada de audio | 16 kHz mono float32 en [-1, 1] |
| Lookahead de habla | 3 frames (120 ms) |
| Horizontes de turno | 0, 5, 10 y 20 frames |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Inworld SAVA ni sobre su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. El modelo combina detección de actividad de voz en streaming con predicción de fin de turno, produciendo por cada frame de 40 ms una probabilidad de habla (`speech`) y una probabilidad de fin de turno (`turn`) con cuatro horizontes temporales (0, 5, 10 y 20 frames).

La conversión a ONNX mantiene paridad numérica con la implementación PyTorch de referencia: los grafos fp32 y fp16 coinciden dentro de 5e-6, y los grafos int8 conservan el 99,8% de los veredictos de habla. El modelo base está almacenado en bf16, por lo que el almacenamiento en fp16 no introduce pérdida medible. Se ofrecen dos modos: offline (procesa una grabación completa en una llamada, con memoria de atención que crece cuadráticamente con la duración) y streaming (procesa un frame de 40 ms por llamada, con estado gestionado por el usuario).

## Capacidades

- Detección de actividad de voz (VAD) en streaming y offline, con veredictos cada 40 ms.
- Predicción de fin de turno (end-of-turn) con cuatro horizontes temporales (0, 5, 10 y 20 frames).
- Salida dual: probabilidad de habla por frame (`speech`, `speech_on_time`) y probabilidad de fin de turno (`turn`, `turn_flush`).
- Segmentación de turnos con política configurable (`Policy`, `segment`), que filtra turnos y reporta motivo.
- Procesamiento de audio en piezas de cualquier tamaño mediante `Session.push` y `flush`.
- Ejecución sin PyTorch, solo con `numpy` y `onnxruntime` en Python.
- Portabilidad a múltiples runtimes: Python, Node.js, navegador (onnxruntime-web), C/C++, C#, Java, Rust, Go, Android e iOS.
- API compatible con el paquete oficial `inworld-sava` (`run`, `Session`, `Policy`, `segment`).

## Casos de uso

- Agentes de voz en tiempo real: el modelo decide cada 40 ms si el usuario está hablando y si ha terminado su turno, permitiendo que el agente responda sin cortar al usuario y sin esperas innecesarias. El grafo streaming int8 es el adecuado para este escenario por su latencia (1,6 ms por frame en Python).
- Segmentación de grabaciones y transcripción por turnos: el grafo offline `sava_int8.onnx` (33 MB) procesa archivos completos y devuelve curvas de habla y turno por frame, útiles para dividir audios largos en intervenciones antes de pasarlos a un ASR.
- Integración en pipelines de telefonía o VoIP: el modelo puede ejecutarse sobre CPU en servidores sin GPU, detectando silencios y fin de turno en llamadas entrantes para activar o desactivar el reconocedor de voz.
- Aplicaciones de navegador: mediante onnxruntime-web, el modelo puede correr en el cliente para detectar voz en demos web o asistentes sin enviar audio continuo al servidor.
- Sistemas embebidos y móviles: los grafos int8 de 32-33 MB caben en dispositivos Android/iOS y permiten VAD local con bajo consumo.
- Filtrado de audio en batch: para grandes volúmenes de grabaciones, el modo offline con int8 reduce el coste de cómputo y almacenamiento manteniendo el 99,8% de los veredictos de habla.
- Detección de fin de turno en asistentes multi-turno: los cuatro horizontes de `turn` permiten anticipar el final de la intervención del usuario con distintos márgenes de seguridad según la aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la información disponible. La model card menciona que Inworld reporta SAVA por delante de Silero VAD en detección de habla y a la par de pipecat smart-turn en detección de turno, pero no se incluyen cifras concretas en la información proporcionada.

Datos de rendimiento medidos en un hilo de CPU (Apple M-series, onnxruntime 1.32):

| Modo | Latencia |
|---|---|
| Offline | ~16 ms por segundo de audio |
| Streaming int8 (Python) | ~1,6 ms por frame de 40 ms |
| Streaming int8 (Node.js) | ~2,8 ms por frame de 40 ms |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no aplica (ejecución en CPU con ONNX Runtime).
- Cabe en cualquier CPU consumer y en dispositivos móviles; los grafos int8 ocupan 32-33 MB en disco.
- Opciones de despliegue: ONNX Runtime en Python (`sava-onnx`), Node.js (`onnxruntime-node`), navegador (`onnxruntime-web`), C/C++, C#, Java, Rust, Go, Android e iOS.
- Latencia estimada: ~1,6 ms por frame de 40 ms en streaming int8 con Python en un hilo de CPU Apple M-series; ~2,8 ms en Node.js; ~16 ms por segundo de audio en modo offline. En vCPUs pequeñas de cloud el presupuesto debe ser mayor.
- Memoria de atención: en modo offline crece cuadráticamente con la duración del clip; para grabaciones de más de unos minutos se recomienda el grafo streaming.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Binu30/sava-onnx` | VAD + end-of-turn (ONNX) | 32-103 MB según precisión | Apache 2.0 | Hugging Face, GitHub | Conversión no oficial de Inworld SAVA; sin PyTorch |
| `inworld/sava` | VAD + end-of-turn (PyTorch) | No disponible | No disponible | Hugging Face | Modelo base oficial; requiere PyTorch |
| Silero VAD | VAD | No disponible | No disponible | No disponible | Referencia citada por Inworld; SAVA reporta mejor detección de habla |
| pipecat smart-turn | End-of-turn | No disponible | No disponible | No disponible | Referencia citada por Inworld; SAVA reporta paridad en detección de turno |

## Limitaciones y advertencias

- Conversión no oficial: no está hecha, revisada ni respaldada por Inworld AI; los pesos y el comportamiento son de Inworld.
- No se dispone de datos sobre sesgos del modelo base ni sobre su comportamiento en idiomas o acentos concretos.
- Riesgo de alucinación no aplica en el sentido habitual (modelo de clasificación de audio), pero sí puede haber falsos positivos/negativos en la detección de habla y de fin de turno.
- En modo offline, la memoria de atención crece cuadráticamente con la duración; para clips de más de unos minutos debe usarse el grafo streaming.
- Los grafos int8 conservan el 99,8% de los veredictos de habla y los turnos pueden diferir en un frame respecto a la referencia; para máxima fidelidad usar fp32 o fp16.
- La licencia Apache 2.0 permite uso comercial, pero al ser una conversión comunitaria conviene revisar el NOTICE y los términos del modelo base `inworld/sava`.
- El audio debe ser 16 kHz mono float32 en [-1, 1]; otras frecuencias o canales requieren preprocesado.
- En vCPUs pequeñas de cloud la latencia puede superar las cifras medidas en Apple M-series.

## Enlaces

- Hugging Face: https://huggingface.co/Binu30/sava-onnx
- Modelo base: https://huggingface.co/inworld/sava
- Repositorio GitHub: https://github.com/Robinbinu/sava-onnx
- PyPI: https://pypi.org/project/sava-onnx/
- Benchmarks de Inworld SAVA: https://github.com/inworld-ai/sava/blob/main/bench/README.md
- Paridad numérica: https://github.com/Robinbinu/sava-onnx/blob/main/PARITY.md
- Tests: https://github.com/Robinbinu/sava-onnx/blob/main/tests/test_runtime.py
- Demo de micrófono: https://github.com/Robinbinu/sava-onnx/blob/main/examples/microphone.py
- Ejemplo Node.js: https://github.com/Robinbinu/sava-onnx/blob/main/examples/js/sava.mjs
- Releases: https://github.com/Robinbinu/sava-onnx/releases
- Licencia: https://github.com/Robinbinu/sava-onnx/blob/main/LICENSE
- NOTICE: https://github.com/Robinbinu/sava-onnx/blob/main/NOTICE
