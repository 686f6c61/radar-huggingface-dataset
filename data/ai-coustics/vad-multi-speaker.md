# ai-coustics/vad-multi-speaker

## Resumen

VAD Multi Speaker es un modelo de deteccion de actividad de voz (VAD) orientado a produccion, desarrollado por ai-coustics. Su funcion es determinar cuando esta hablando cualquier persona en una senal de audio de microfono real, incluyendo escenarios con ruido, multiples hablantes y captacion de campo lejano (far-field), sin necesidad de un denoiser separado. Se posiciona como la opcion por defecto para turn-taking en tiempo real en agentes de voz.

El modelo se distribuye a traves del SDK propietario `aic-sdk` (disponible en Python, Rust, C/C++, Node.js y WebAssembly) y no requiere GPU ni dependencia de ONNX. Declara una latencia de 30 ms y funcionamiento agnostico al idioma, lo que lo hace adecuado para pipelines de voz en produccion donde la fiabilidad de la deteccion de turnos es critica.

La relevancia actual radica en que los agentes de voz necesitan distinguir con precision el habla del ruido y de otros hablantes para gestionar interrupciones y turnos. El autor afirma que supera a Silero VAD en precision, equilibrio y fiabilidad, aunque no se han publicado en la informacion disponible los datos numericos que respalden esa comparacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de deteccion de actividad de voz; variante `vad-ms-2.1-xxs-16khz`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa bloques de audio; latencia declarada de 30 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | agnostico al idioma (language-agnostic) |
| Licencia | ai-coustics-model-license (propietaria, enlace a terminos) |
| Formato de pesos | no disponible (se descarga via `aic.Model.download` del SDK `aic-sdk`) |

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna (tipo de red, capas, mecanismo de atencion o diseno de las features de audio). El modelo se identifica con la variante `vad-ms-2.1-xxs-16khz`, lo que sugiere una version 2.1, un tamano "xxs" (extra extra small) y una frecuencia de muestreo nativa de 16 kHz. La model card menciona soporte de multiples frecuencias de muestreo de entrada.

Tampoco se detallan el volumen de datos de entrenamiento, su composicion ni si se aplicaron tecnicas de RLHF o ajuste fino. La propuesta tecnica diferencial es que el detector opera directamente sobre audio ruidoso y multi-hablante sin requerir un paso previo de enhancement, y que puede ejecutarse en paralelo con un procesador de enhancement sobre el mismo bloque de audio original.

## Capacidades

- Deteccion de actividad de voz en audio con ruido, multiples hablantes y captacion far-field.
- Funcionamiento sin denoiser separado y en paralelo con modulos de speech enhancement.
- Procesamiento en tiempo real con latencia declarada de 30 ms.
- Inferencia en CPU, sin GPU ni dependencia de ONNX.
- Agnostico al idioma.
- Soporte de multiples frecuencias de muestreo de entrada.
- Parametros ajustables de turn-taking: sensibilidad (umbral de probabilidad 0.0-1.0), duracion minima de habla y duracion de retencion del habla (speech hold).
- Exposicion de la probabilidad VAD cruda por bloque (`raw_vad_probability`) y del retardo de prediccion en muestras (`get_prediction_delay`) para alinear decisiones con la linea temporal del audio.
- Integracion con frameworks de agentes de voz como LiveKit y Pipecat.
- Disponibilidad de SDK en Python, Rust, C/C++, Node.js y WebAssembly.

## Casos de uso

- Agentes de voz en tiempo real: el modelo decide cuando cualquier interlocutor empieza o deja de hablar, permitiendo gestionar turnos e interrupciones con 30 ms de latencia en audio de microfono ruidoso.
- Turn-taking en llamadas multi-participante: al detectar habla de cualquier hablante en el audio original, es adecuado para reuniones o salas donde no se conoce de antemano quien habla.
- Preprocesado de pipelines de speech-to-text: actuar como puerta (gate) que activa el reconocimiento solo cuando hay voz, reduciendo coste computacional y falsos positivos en entornos ruidosos.
- Deteccion de silencios para barge-in: en asistentes conversacionales, permite interrumpir la respuesta del agente cuando el usuario empieza a hablar, usando los parametros de sensibilidad y retencion de habla.
- Audio en dispositivos de borde: al ejecutarse en CPU sin GPU ni ONNX, encaja en dispositivos con recursos limitados o en despliegues WebAssembly en navegador.
- Monitorizacion de calidad de audio en produccion: combinado con la probabilidad VAD cruda y el retardo de prediccion, sirve para diagnosticar problemas de captacion y alinear metricas con la linea temporal.
- Integracion en frameworks de voz: mediante los quickstarts de LiveKit y Pipecat, se incorpora como componente VAD en arquitecturas de agentes ya existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que el modelo supera a Silero VAD en precision, equilibrio y fiabilidad, pero no se aportan cifras concretas que permitan verificar esa comparacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU y no requiere GPU.
- GPU recomendadas: no necesarias.
- Compatibilidad con GPU de consumo: no aplica (inferencia en CPU).
- Opciones de despliegue: SDK `aic-sdk` en Python, Rust, C/C++, Node.js y WebAssembly; integraciones documentadas con LiveKit y Pipecat.
- Latencia: 30 ms declarados por el autor.
- Throughput estimado: no disponible.
- Requiere una clave de SDK (gratuita con 30 dias de prueba) para la inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Latencia | Requiere GPU | Licencia | Notas |
|---|---|---|---|---|---|
| VAD Multi Speaker (ai-coustics) | VAD multi-hablante | 30 ms | No | ai-coustics-model-license (propietaria) | Sin denoiser, agnostico al idioma, multiples frecuencias de muestreo |
| Silero VAD | VAD | no disponible | No | no disponible en la informacion | Referencia de comparacion citada por el autor, que afirma superarlo |
| VAD Voice Focus (ai-coustics) | VAD de hablante principal | no disponible | No | ai-coustics-model-license | Orientado a turn-taking del hablante primario en agentes de voz |

No se dispone de datos numericos de rendimiento para establecer una comparacion cuantitativa con Silero VAD ni con otras alternativas.

## Limitaciones y advertencias

- La licencia es propietaria (`ai-coustics-model-license`); es necesario revisar los terminos en el enlace oficial antes de cualquier uso comercial.
- La inferencia requiere una clave de SDK; sin clave no es posible ejecutar el modelo.
- No se han publicado datos de arquitectura, parametros ni benchmarks, lo que dificulta una evaluacion tecnica independiente.
- El autor afirma superioridad frente a Silero VAD sin aportar cifras verificables en la informacion disponible.
- Aunque se declara agnostico al idioma, no se detallan los idiomas evaluados ni el rendimiento por idioma.
- No se especifican sesgos conocidos ni tasas de error en escenarios adversos (ruido extremo, reverberacion severa, solapamiento de hablantes).
- El ajuste de sensibilidad, duracion minima de habla y retencion de habla requiere calibracion por caso de uso; una configuracion inadecuada puede provocar falsos positivos o cortes prematuros.
- Para alinear decisiones con la linea temporal del audio es necesario usar `get_prediction_delay`; ignorarlo puede introducir desfases en pipelines en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-coustics/vad-multi-speaker
- Documentacion de VAD Multi Speaker: https://docs.ai-coustics.com/models/voice-activity-detection/vad-multi-speaker
- Quickstart del SDK: https://docs.ai-coustics.com/models/get-started/sdk-quickstart
- Documentacion general: https://docs.ai-coustics.com
- Quickstart de LiveKit: https://docs.ai-coustics.com/models/get-started/livekit-quickstart
- Ejemplo de Pipecat: https://github.com/pipecat-ai/pipecat/blob/main/examples/voice/voice-aicoustics-vad-only.py
- Versiones y checksums: https://artifacts.ai-coustics.io
- SDK de Python en PyPI: https://pypi.org/project/aic-sdk/
- Clave gratuita de SDK: https://developers.ai-coustics.com
- Licencia del modelo: https://ai-coustics.com/legal/model-license
- Licencia empresarial: https://ai-coustics.com/
- Servidor MCP: https://mcp.ai-coustics.com/mcp
- VAD Voice Focus: https://huggingface.co/ai-coustics/vad-voice-focus
- Quail Voice Focus: https://huggingface.co/ai-coustics/quail-voice-focus
- Quail Multi Speaker: https://huggingface.co/ai-coustics/quail-multi-speaker
- Rook Multi Speaker: https://huggingface.co/ai-coustics/rook-multi-speaker
- Tyto: https://huggingface.co/ai-coustics/tyto
