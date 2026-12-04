# ai-coustics/quail-voice-focus

## Resumen

Quail Voice Focus es un modelo de mejora de voz (speech-to-speech) desarrollado por ai-coustics, orientado a aislar al hablante principal y suprimir ruido, reverberacion, voces competidoras y habla de fondo en tiempo real. No es un modelo de lenguaje generativo, sino un procesador de audio-audio que se coloca en el lado de captura (contact side) de una pila de Voice AI para mejorar la fiabilidad de los sistemas STT, VAD, turn-taking y speech-to-speech posteriores. Segun la model card, reduce hasta un 43% los errores de palabra (WER) en los principales proveedores de STT.

El modelo esta pensado para agentes de voz con un unico hablante principal y admite audio de campo lejano (far-field) de un solo hablante. No esta disenado para escenarios multi-hablante, para los que ai-coustics ofrece Quail Multi Speaker. Funciona con latencia de 30 ms, sin necesidad de GPU y sin dependencia de ONNX, lo que lo hace apto para despliegues en produccion sobre CPU.

La inferencia se realiza a traves del paquete `aic-sdk` (disponible para Python, Rust, C/C++, Node.js y WebAssembly), que requiere una clave de SDK. El modelo se distribuye bajo la licencia ai-coustics-model-license y su repo de Hugging Face no contiene pesos en el sentido tradicional (tamano de repo 0.0 GB), sino que los ficheros se descargan mediante el SDK.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Procesador de audio-audio para aislamiento de voz (arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (procesamiento por bloques en tiempo real; block_size configurable) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | agnostico al idioma (language-agnostic) |
| Licencia | ai-coustics-model-license (other) |
| Formato de pesos | ficheros descargados via `aic-sdk` (`aic.Model.download`); no disponible el formato exacto |
| Frecuencia de muestreo | 16 kHz (utilizable en pipelines de 8 kHz) |
| Latencia | 30 ms |
| Entrada | audio mono float32, procesado por bloques |
| Requiere GPU | no |
| Dependencia ONNX | no |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismos de atencion o componentes de separacion de fuentes). La model card lo describe como un modelo de speech-to-speech de produccion que aísla al hablante en primer plano y suprime ruido, reverberacion, voces competidoras y habla de fondo en tiempo real. El procesamiento se realiza por bloques (`config.block_size`), lo que permite un uso seguro en tiempo real, y expone un parametro `EnhancementLevel` ajustable entre 0.0 y 1.0 para optimizar el resultado segun el motor STT de destino.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF/DPO (no aplicables en un modelo de mejora de audio). Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal. La unica caracteristica tecnica destacable documentada es la latencia de 30 ms, la ausencia de GPU y de ONNX, y el soporte de multiples frecuencias de muestreo de entrada.

## Capacidades

- Aislamiento del hablante principal (primary-speaker isolation) en audio de un solo hablante.
- Supresion de ruido, reverberacion, voces competidoras y habla de fondo.
- Procesamiento en tiempo real con latencia de 30 ms.
- Ejecucion en CPU, sin GPU ni dependencia de ONNX.
- Agnostico al idioma: no esta limitado a un conjunto de lenguas concreto.
- Soporte de multiples frecuencias de muestreo de entrada (16 kHz, utilizable en pipelines de 8 kHz).
- Ajuste en tiempo de ejecucion del nivel de mejora (`EnhancementLevel`, 0.0-1.0) para adaptarse a un motor STT concreto.
- Integracion con pilas de Voice AI: STT, VAD, turn-taking y modelos speech-to-speech.
- SDK multi-lenguaje: Python, Rust, C/C++, Node.js y WebAssembly.
- Integracion con agentes de codificacion via servidor MCP (Claude Code, Codex, Gemini CLI, Cursor, OpenCode).
- No soporta escenarios multi-hablante (para ello existe Quail Multi Speaker).

## Casos de uso

- Agentes de voz con un hablante principal: el modelo se coloca antes del STT para aislar la voz del usuario y suprimir ruido de fondo, reduciendo hasta un 43% los errores de palabra en los principales proveedores de STT.
- Transcripcion en entornos ruidosos: en llamadas desde la calle, oficinas abiertas o vehiculos, el modelo elimina ruido y reverberacion antes de enviar el audio al motor de transcripcion.
- Deteccion de actividad de voz (VAD) fiable: ai-coustics recomienda emparejarlo con VAD Voice Focus para turn-taking de hablante principal, en lugar de encadenar la mejora a un VAD generico.
- Pipelines de speech-to-speech: al mejorar la relacion senal-ruido de la entrada, los modelos posteriores de reconocimiento y sintesis reciben audio mas limpio, lo que mejora la coherencia de la conversacion.
- Audio de campo lejano de un solo hablante: captacion a distancia (por ejemplo, microfonos de sala) con supresion de reverberacion y habla de fondo.
- Despliegue en dispositivos sin GPU: gracias a su ejecucion en CPU y a la ausencia de ONNX, puede integrarse en entornos de borde o servidores sin aceleradores, con latencia de 30 ms.
- Prototipado rapido con agentes de IA: mediante el servidor MCP, un agente de codificacion puede obtener un token temporal, la documentacion y los ficheros del modelo para prototipar sin registro previo.

## Benchmarks y rendimiento

La model card indica que el modelo reduce hasta un 43% los errores de palabra (WER) en los principales proveedores de STT, pero no se publican tablas con resultados numericos por benchmark (MMLU, HumanEval, GSM8K u otros) ni comparativas cuantitativas detalladas en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU.
- GPU recomendadas: no aplica (no necesita GPU). Puede ejecutarse en cualquier CPU moderna.
- Cabe en GPU consumer: no aplica, ya que no usa GPU.
- Opciones de despliegue: paquete `aic-sdk` para Python, Rust, C/C++, Node.js y WebAssembly; descarga de ficheros via `aic.Model.download`; integracion con agentes de codificacion via servidor MCP (`https://mcp.ai-coustics.com/mcp`).
- Latencia: 30 ms documentada.
- Throughput: no disponible.
- Requisitos adicionales: clave de SDK (prueba gratuita de 30 dias sin tarjeta) y audio de entrada mono en float32 procesado por bloques.

## Comparativa con modelos similares

| Modelo | Uso previsto | Frecuencia | Latencia | Licencia | Notas |
|---|---|---|---|---|---|
| Quail Voice Focus | Agentes de voz con un hablante principal; aislamiento de voz | 16 kHz (usable en 8 kHz) | 30 ms | ai-coustics-model-license | Hasta 43% menos WER; no apto para multi-hablante |
| Quail Multi Speaker | STT en condiciones ruidosas, campo lejano y multi-hablante | 8 y 16 kHz | no disponible | ai-coustics-model-license | Hasta 30% de reduccion de WER |
| Rook Multi Speaker | Escucha humano-a-humano: conferencias, telefonia | hasta 48 kHz | no disponible | ai-coustics-model-license | Mejora perceptiva; no recomendado para Voice AI |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- No esta disenado para escenarios multi-hablante; para esos casos debe usarse Quail Multi Speaker.
- Requiere una clave de SDK de ai-coustics para la inferencia; no es un modelo de pesos abiertos de uso libre.
- La licencia ai-coustics-model-license impone restricciones que deben revisarse antes de un uso comercial (consultar el enlace de licencia).
- La arquitectura interna, el numero de parametros y los datos de entrenamiento no estan disponibles, lo que limita la evaluacion tecnica independiente.
- Solo acepta entrada mono en float32; no se documenta soporte de audio multicanal.
- No se han publicado resultados de benchmarks detallados ni comparativas cuantitativas mas alla del dato de reduccion de WER.
- El rendimiento puede variar segun el motor STT de destino; se recomienda ajustar `EnhancementLevel` para cada caso.
- Riesgo de sesgos y alucinacion: no aplica en el sentido de los modelos generativos, pero no se documentan sesgos conocidos en la supresion de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-coustics/quail-voice-focus
- Web de ai-coustics: https://ai-coustics.com/
- Licencia del modelo: https://ai-coustics.com/legal/model-license
- Documentacion de Quail Voice Focus: https://docs.ai-coustics.com/models/voice-
- Paquete `aic-sdk` en PyPI: https://pypi.org/project/aic-sdk/
- Playground y claves SDK: https://developers.ai-coustics.com
- Servidor MCP: https://mcp.ai-coustics.com/mcp
- Quail Multi Speaker: https://huggingface.co/ai-coustics/quail-multi-speaker
- Rook Multi Speaker: https://huggingface.co/ai-coustics/rook-multi-speaker
- VAD Multi Speaker: https://huggingface.co/ai-coustics/vad-multi-speaker
- VAD Voice Focus: https://huggingface.co/ai-coustics/vad-voice-focus
- Tyto: https://huggingface.co/ai-coustics/tyto
