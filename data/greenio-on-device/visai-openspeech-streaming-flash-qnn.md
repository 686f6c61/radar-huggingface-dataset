# GreenIO-On-Device/visai-openspeech-streaming-flash-qnn

## Resumen

Visai OpenSpeech Streaming Flash QNN es una distribucion optimizada para hardware Qualcomm del modelo de reconocimiento automatico del habla (ASR) de VISAI, empaquetada por GreenIO-On-Device. Se trata de una conversion a formato ONNX con el backend QNN (Qualcomm Neural Network) para ejecutarse sobre el acelerador HTP (Hexagon Tensor Processor) integrado en las NPU de los SoC Snapdragon. El modelo resuelve la transcripcion de voz en tailandes con un enfoque CTC y esta pensado para inferencia en dispositivo (on-device), sin depender de la nube.

El modelo deriva de dos checkpoints de VISAI: `visai-openspeech-streaming-flash-preview` y `visai-openspeech-offline-flash-preview`, lo que sugiere que cubre tanto el modo de transcripcion por streaming como el procesamiento offline de audio completo. El repositorio ocupa 3,3 GB, coherente con pesos en precisiones de 8 o 16 bits para despliegue en NPU. La licencia es CC-BY-SA-4.0, con atribucion y compartir-igual.

Su relevancia actual radica en la escasez de modelos ASR para tailandes optimizados para NPU moviles: la mayoria de alternativas open source estan pensadas para GPU o CPU. Esta ficha documenta una opcion de despliegue en dispositivo para aplicaciones de voz en tailandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC sobre encoder transformer (segun tags del repositorio); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato QNN/ONNX orientado a NPU; precision exacta no indicada) |
| Idiomas soportados | Tailandes (th) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX con backend QNN (Qualcomm HTP); no se listan safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible solo permite confirmar que se trata de un modelo ASR con decodificacion CTC (tag `ctc`) y que el artefacto publicado es una conversion a ONNX para el runtime QNN de Qualcomm, dirigida al HTP de la NPU. No se detalla el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens de audio ni si hubo etapas de ajuste fino supervisado o RLHF. Tampoco se especifica si el encoder es un transformer puro, un conformer o una variante hibrida.

El modelo base procede de VISAI y existe en dos variantes (streaming y offline), lo que indica soporte para transcripcion incremental y para procesamiento por lotes de audio completo. La innovacion principal de esta publicacion no esta en el entrenamiento sino en el empaquetado: la exportacion a ONNX con QNN permite ejecutar el modelo en la NPU de dispositivos Snapdragon, reduciendo consumo energetico frente a CPU o GPU.

## Capacidades

- Reconocimiento automatico del habla en tailandes con salida CTC.
- Modo streaming: transcripcion incremental de audio por fragmentos (heredado del checkpoint `streaming-flash-preview`).
- Modo offline: transcripcion de audio completo (heredado del checkpoint `offline-flash-preview`).
- Ejecucion en NPU Qualcomm HTP mediante ONNX Runtime con el proveedor de ejecucion QNN.
- Inferencia on-device sin conexion a red.
- No se documenta soporte de tool calling, agentes, vision, audio adicional ni razonamiento multi-paso.
- Capacidades multilingues: solo tailandes segun los metadatos.

## Casos de uso

- Subtitulado en tiempo real en tailandes: el modo streaming permite generar subtitulos incrementales en aplicaciones moviles sin enviar audio a la nube, aprovechando la NPU del dispositivo.
- Notas de voz transcritas en local: una app de grabacion puede transcribir reuniones o dictados en tailandes usando el modo offline, manteniendo el audio en el dispositivo por privacidad.
- Asistentes de voz embebidos: integracion como modulo ASR en asistentes de coche o electrodomesticos con SoC Snapdragon, donde el consumo energetico y la latencia baja son criticos.
- Accesibilidad para personas con discapacidad auditiva: conversion de conversaciones presenciales en tailandes a texto en un telefono o tableta, sin coste de API.
- Transcripcion de atencion al cliente en kioscos: procesamiento local de audio de clientes en terminales de autoservicio, reduciendo costes de infraestructura y cumplimiento de datos.
- Analitica de voz en campo: dispositivos IoT o wearables que transcriben comandos o muestras de voz en tailandes y envian solo texto, ahorrando ancho de banda.
- Investigacion en ASR de bajos recursos: uso como base para experimentos de adaptacion o evaluacion de modelos CTC en tailandes sobre hardware movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU Qualcomm HTP (Hexagon Tensor Processor) en SoC Snapdragon; requisito principal del artefacto QNN.
- VRAM estimada para inferencia: no disponible. El modelo esta pensado para memoria unificada de dispositivo movil, no para GPU dedicada.
- GPU recomendadas: no aplica; el artefacto esta compilado para QNN/HTP. Para ejecucion en GPU habria que usar los checkpoints base de VISAI en otro formato.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no es el objetivo de este artefacto.
- Opciones de despliegue: ONNX Runtime con proveedor QNN sobre HTP; los modelos base pueden desplegarse con otros runtimes, pero no se documenta en esta ficha.
- Latencia y throughput estimados: no disponibles.
- Tamano del repositorio: 3,3 GB, lo que condiciona el almacenamiento en el dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|
| Visai OpenSpeech Streaming Flash QNN | no disponible | no disponible | Tailandes | CC-BY-SA-4.0 | ONNX + QNN (NPU Qualcomm) |
| Whisper (OpenAI) | 39M-1,55B segun variante | 30 s de audio | Multilingue (99 idiomas) | MIT | CPU, GPU, ONNX, llama.cpp |
| Wav2Vec2 (Meta) | 95M-317M segun variante | no disponible | Multilingue (segun checkpoint) | MIT / Apache-2.0 segun checkpoint | CPU, GPU, ONNX |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo de VISAI para contrastar calidad ASR. Whisper y Wav2Vec2 son alternativas genericas; ninguno de los dos ofrece un artefacto especifico para NPU Qualcomm con tailandes como idioma principal.

## Limitaciones y advertencias

- Solo soporta tailandes; no se documenta multilingue.
- No se publican metricas de WER, latencia ni consumo, lo que impide evaluar su calidad frente a alternativas.
- Dependencia de hardware Qualcomm: el artefacto QNN no es portable a GPU o CPU sin reconvertir el modelo base.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y obligacion de compartir obras derivadas bajo la misma licencia; revisar implicaciones para productos propietarios.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos CTC, especialmente con ruido de fondo o acentos no representados en el entrenamiento.
- No se documentan sesgos especificos ni composicion del dataset de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por la comunidad.
- Verificar la compatibilidad exacta con la version de QNN y el SoC objetivo antes de integrar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/GreenIO-On-Device/visai-openspeech-streaming-flash-qnn
- Modelo base streaming: https://huggingface.co/VISAI-AI/visai-openspeech-streaming-flash-preview
- Modelo base offline: https://huggingface.co/VISAI-AI/visai-openspeech-offline-flash-preview
