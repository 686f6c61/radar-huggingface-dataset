# ai-coustics/vad-voice-focus

## Resumen

VAD Voice Focus es un modelo de deteccion de actividad vocal (VAD) desarrollado por ai-coustics, orientado especificamente a la gestion de turnos de palabra (*turn-taking*) del hablante principal en agentes de voz. A diferencia de un VAD generico, decide cuando habla el hablante primario directamente sobre audio de microfono ruidoso, ignorando voces competidoras y habla de fondo. Esta disenado para funcionar sin un denoiser separado y de forma paralela o independiente a la mejora de voz.

El modelo se distribuye como artefacto propietario a traves del paquete `aic-sdk` (disponible para Python, Rust, C/C++, Node.js y WebAssembly) y no como pesos abiertos en formato safetensors o GGUF. Ofrece 30 ms de latencia, no requiere GPU ni dependencia de ONNX, y esta pensado para despliegues de produccion en tiempo real. La model card lo posiciona como superior a Silero VAD en precision, equilibrio y fiabilidad.

Es relevante ahora porque los agentes de voz en produccion necesitan distinguir de forma fiable al usuario principal de otras voces del entorno, y VAD Voice Focus resuelve ese problema sin encadenar un modelo de aislamiento de voz con un VAD multiparlante. La version referenciada en el ejemplo de uso es `vad-vf-2.1-s-16khz`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de deteccion de actividad vocal propietario) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (procesa bloques de audio en streaming) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | independiente del idioma (language-agnostic) |
| Licencia | ai-coustics-model-license (propietaria, uso bajo terminos) |
| Formato de pesos | artefacto propietario descargable via `aic.Model.download`, no safetensors/GGUF |
| Frecuencia de muestreo | 16 kHz (version `vad-vf-2.1-s-16khz`); soporta multiples frecuencias de entrada |
| Latencia | 30 ms |
| Requiere GPU | no |
| Dependencia ONNX | no |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atencion). La model card describe unicamente su comportamiento funcional: deteccion de actividad vocal del hablante principal sobre audio de microfono ruidoso, con capacidad de ignorar voces competidoras y habla de fondo. No se especifican volumen de datos de entrenamiento, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable es el enfoque en *primary-speaker turn-taking*: el modelo integra implicitamente la seleccion de hablante principal en la propia deteccion de voz, de modo que sustituye la cadena convencional de aislamiento de voz (Quail Voice Focus) seguida de un VAD multiparlante (VAD Multi Speaker). El procesamiento es por bloques de audio en streaming con una latencia de 30 ms y expone parametros de ajuste de comportamiento (sensibilidad, duracion minima de habla, duracion de retencion del habla) y la probabilidad VAD cruda por bloque.

## Capacidades

- Deteccion de actividad vocal del hablante principal sobre audio de microfono ruidoso.
- Ignora voces competidoras y habla de fondo al decidir si el hablante primario esta hablando.
- Funciona sin denoiser separado, en paralelo o independiente a la mejora de voz.
- Procesamiento en streaming por bloques con 30 ms de latencia.
- Independiente del idioma (language-agnostic).
- Soporte de multiples frecuencias de muestreo de entrada.
- Parametros ajustables de turn-taking: sensibilidad (umbral de probabilidad 0.0-1.0), duracion minima de habla y duracion de retencion del habla.
- Expone la probabilidad VAD cruda por bloque y el retardo de prediccion en muestras para alinear decisiones con la linea temporal del audio.
- No modifica el audio, solo lo analiza.
- Ejecucion sin GPU y sin dependencia de ONNX.
- SDK disponible para Python, Rust, C/C++, Node.js y WebAssembly.

## Casos de uso

- Agentes de voz en tiempo real: el modelo decide cuando el usuario principal toma la palabra con 30 ms de latencia, permitiendo interrupciones naturales y turn-taking fluido en asistentes conversacionales.
- Deteccion de turno en pipelines de voz con LiveKit o Pipecat: se integra como componente VAD en quickstarts oficiales para construir agentes de voz sobre frameworks de comunicacion en tiempo real.
- Filtrado de habla de fondo en entornos ruidosos: al ignorar voces competidoras, evita que el agente responda a conversaciones ajenas captadas por el microfono.
- Sustitucion de cadenas denoiser + VAD: reemplaza la combinacion de Quail Voice Focus con VAD Multi Speaker por un unico modelo, reduciendo complejidad y latencia del pipeline.
- Ejecucion en paralelo con mejora de voz: se alimenta el audio original al VAD mientras el procesador de enhancement trabaja sobre el mismo bloque, sin interferencias.
- Despliegue en dispositivos sin GPU: al no requerir GPU ni ONNX, puede ejecutarse en entornos de borde o servidores modestos, incluyendo WebAssembly en navegador.
- Prototipado rapido mediante agentes de codigo con IA: el servidor MCP de ai-coustics permite obtener un token temporal, documentacion y ficheros del modelo sin registro previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card afirma que el modelo supera a Silero VAD en precision, equilibrio y fiabilidad, pero no se aportan cifras concretas (accuracy, false positive rate, etc.) que permitan una comparacion cuantitativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo no requiere GPU.
- GPU recomendadas: no necesarias; ejecucion en CPU.
- Cabe en GPU consumer: irrelevante al no requerir GPU.
- Opciones de despliegue: paquete `aic-sdk` para Python, Rust, C/C++, Node.js y WebAssembly; integracion con LiveKit y Pipecat; servidor MCP para agentes de codigo.
- Latencia: 30 ms por decision de deteccion.
- Throughput: no disponible en la informacion proporcionada.
- Dependencias: sin ONNX; requiere una SDK key de ai-coustics (prueba gratuita de 30 dias).

## Comparativa con modelos similares

| Modelo | Tipo | Latencia | GPU requerida | Licencia | Enfoque |
|---|---|---|---|---|---|
| VAD Voice Focus (ai-coustics) | VAD hablante principal | 30 ms | No | ai-coustics-model-license | Turn-taking de hablante primario en agentes de voz |
| VAD Multi Speaker (ai-coustics) | VAD multiparlante | no disponible | No | ai-coustics-model-license | VAD robusto al ruido para cualquier hablante |
| Silero VAD | VAD generico | no disponible | No | MIT (segun conocimiento publico; no confirmado en la informacion) | Deteccion de voz generica |

La model card indica que VAD Voice Focus supera a Silero VAD en precision, equilibrio y fiabilidad, y que es preferible a encadenar Quail Voice Focus con VAD Multi Speaker para turn-taking de hablante principal. No se dispone de datos cuantitativos de comparacion en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es propietario y su licencia (ai-coustics-model-license) impone terminos de uso; es necesario revisar el enlace de licencia para uso comercial.
- Requiere una SDK key de ai-coustics para funcionar; no es un modelo de uso libre sin registro.
- No se dispone de informacion sobre sesgos, tasas de alucinacion o comportamiento en dominios especificos.
- La deteccion esta optimizada para el hablante principal; en escenarios con multiples hablantes relevantes podria no ser adecuada (para ello existe VAD Multi Speaker).
- No se detalla el rendimiento en idiomas concretos mas alla de la afirmacion de ser independiente del idioma.
- No se especifican los formatos de pesos ni la posibilidad de ejecucion local sin la SDK; el modelo se descarga como artefacto propietario.
- La version referenciada es `vad-vf-2.1-s-16khz` a 16 kHz; otras frecuencias de muestreo estan soportadas pero no se detallan las variantes disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-coustics/vad-voice-focus
- Documentacion VAD Voice Focus: https://docs.ai-coustics.com/models/voice-activity-detection/vad-voice-focus
- Quickstart del SDK: https://docs.ai-coustics.com/models/get-started/sdk-quickstart
- Documentacion general: https://docs.ai-coustics.com
- Quickstart LiveKit: https://docs.ai-coustics.com/models/get-started/livekit-quickstart
- Ejemplo Pipecat: https://github.com/pipecat-ai/pipecat/blob/main/examples/voice/voice-aicoustics-vad-only.py
- Artefactos y checksums: https://artifacts.ai-coustics.io
- SDK Python en PyPI: https://pypi.org/project/aic-sdk/
- SDK key gratuita: https://developers.ai-coustics.com
- Servidor MCP: https://mcp.ai-coustics.com/mcp
- Licencia del modelo: https://ai-coustics.com/legal/model-license
- Web corporativa: https://ai-coustics.com/
- Modelos relacionados: https://huggingface.co/ai-coustics/quail-voice-focus, https://huggingface.co/ai-coustics/quail-multi-speaker, https://huggingface.co/ai-coustics/rook-multi-speaker, https://huggingface.co/ai-coustics/vad-multi-speaker, https://huggingface.co/ai-coustics/tyto
