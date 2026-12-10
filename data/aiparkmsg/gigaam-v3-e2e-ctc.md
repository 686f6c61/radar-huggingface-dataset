# aiparkmsg/gigaam-v3-e2e-ctc

## Resumen

gigaam-v3-e2e-ctc es un paquete ONNX int8 del modelo GigaAM v3 E2E CTC, un sistema de reconocimiento automatico del habla (ASR) en ruso desarrollado originalmente por Salute Developers (Sber). El modelo base es un Conformer de 16 capas y dimension 768 con cabeza CTC de 257 tokens, entrenado para transcribir audio de 16 kHz mono a texto con puntuacion, mayusculas y numeros normalizados de forma nativa. Este repositorio concreto no contiene el checkpoint original, sino una exportacion preparada por el autor aiparkmsg para el motor movil AIPark sobre sherpa-onnx (NeMo EncDec CTC).

La relevancia del modelo reside en su calidad en ruso: segun el autor, supera a whisper-large-v3 en aproximadamente un 50 % de WER en el benchmark RU, con referencia al paper arXiv:2506.01192. El paquete incluye cuantizacion dinamica int8 (QUInt8) que reduce el modelo a 215 MB, lo que permite ejecucion en CPU y dispositivos moviles con un RTF de 0,03 en workstation de 4 hilos (0,4 s para 15,3 s de audio).

El formato esta pensado para sherpa-onnx offline NeMo CTC con el flag `is_giga_am=1` en los metadatos del ONNX. Se distribuye bajo licencia MIT y solo soporta ruso. El repositorio debe descargarse completo para funcionar a traves de la aplicacion AIPark; los ficheros sueltos no son operativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (16 capas, dimension 768) con cabeza CTC de 257 tokens |
| Parametros totales | no disponible (pesos fp32 de 845 MB; int8 de 215 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio variable; entrada mel-fbank 64) |
| Tipos de cuantizacion | int8 dinamica (QUInt8); fp32 disponible en exportacion |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT (GigaAM / Salute Developers) |
| Formato de pesos | ONNX (`model.int8.onnx`, 215 MB) + `tokens.txt` |
| Entrada de audio | mel-fbank 64, ventana 320, hop 160, HTK, 16 kHz mono |
| Salida | log-probs `[1, T, 257]`, decodificacion greedy CTC |
| Vocabulario | 257 tokens (incluye puntuacion y mayusculas) + `<blk>` blank |
| Motor de inferencia | sherpa-onnx offline NeMo CTC (`is_giga_am=1`) |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo base es un Conformer, una arquitectura hibrida que combina bloques de atencion multi-cabeza con convoluciones depthwise, adecuada para capturar dependencias locales y globales en la senal de audio. La variante `v3_e2e_ctc` incorpora una cabeza CTC que emite directamente texto con puntuacion, mayusculas y numeros normalizados, eliminando la necesidad de un modelo de puntuacion separado. El vocabulario de 257 tokens incluye signos como punto, coma, raya y comillas angulares.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. El autor referencia el paper arXiv:2506.01192 para las cifras de rendimiento en ruso. La exportacion a ONNX se realizo con el script `export-onnx-ctc-v3-punct.py` de sherpa-onnx v1.13.8, aplicando cuantizacion dinamica int8 sobre los pesos fp32 (845 MB) para obtener el modelo final de 215 MB.

## Capacidades

- Transcripcion de voz a texto en ruso con puntuacion, mayusculas y normalizacion de numeros de forma nativa.
- Decodificacion greedy CTC sobre log-probs, sin necesidad de modelo de lenguaje externo.
- Procesamiento offline de audio de 16 kHz mono con entrada mel-fbank de 64 canales.
- Ejecucion en CPU y dispositivos moviles gracias a la cuantizacion int8 y al motor sherpa-onnx.
- Integracion con la aplicacion AIPark mediante descarga completa del repositorio.
- No soporta tool calling, function calling, agentes, vision ni audio multimodal.
- Capacidad multilingue limitada exclusivamente al ruso.

## Casos de uso

- Transcripcion de notas de voz en aplicaciones moviles: el modelo int8 de 215 MB cabe en el almacenamiento de un telefono y se ejecuta en CPU con RTF de 0,03, permitiendo dictado offline sin conexion.
- Subtitulado de reuniones y entrevistas en ruso: la salida CTC ya incluye puntuacion y mayusculas, lo que reduce el postprocesado necesario para generar subtitulos legibles.
- Asistentes de voz integrados en apps de mensajeria: la transcripcion en tiempo casi real (0,4 s para 15,3 s de audio en 4 hilos) permite convertir mensajes de voz en texto antes de enviarlos.
- Sistemas de atencion al cliente con IVR en ruso: el modelo puede transcribir consultas telefonicas grabadas para su clasificacion o enrutamiento posterior.
- Archivado y busqueda de contenido audiovisual en ruso: la transcripcion con puntuacion facilita la indexacion y busqueda semantica de grabaciones.
- Herramientas de accesibilidad para personas con discapacidad auditiva: generacion de transcripciones en vivo de conversaciones o medios en ruso.
- Procesamiento por lotes en servidores sin GPU: al ser ONNX int8 y funcionar en CPU, permite desplegar pipelines de transcripcion masiva sin infraestructura de aceleracion.

## Benchmarks y rendimiento

El autor indica que GigaAM v3 supera a whisper-large-v3 en aproximadamente un 50 % de WER en ruso, con referencia al paper arXiv:2506.01192. No se proporcionan tablas numericas detalladas de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. El unico dato de rendimiento concreto es el RTF de 0,03 en workstation CPU de 4 hilos (0,4 s para 15,3 s de audio).

| Metrica | Valor |
|---|---|
| WER en ruso (vs whisper-large-v3) | mejora de ~50 % segun el autor |
| RTF (CPU, 4 hilos) | 0,03 |
| Tiempo de inferencia (15,3 s audio) | 0,4 s |
| Benchmarks MMLU / HumanEval / GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada: no aplica para el modelo int8 en CPU; en GPU, el modelo de 215 MB requiere menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (RTX 4090, A100, H100) para aceleracion; el modelo esta optimizado para CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU de movil.
- Opciones de despliegue: sherpa-onnx (motor objetivo), ONNX Runtime; no esta preparado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,03 en CPU de 4 hilos; throughput estimado de unas 38 veces tiempo real en ese hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| gigaam-v3-e2e-ctc (este) | no disponible (215 MB int8) | audio variable | ruso | MIT | ONNX int8 |
| whisper-large-v3 | 1550 M | 30 s por ventana | multilingue | MIT | safetensors, GGUF, ONNX |
| GigaAM v3 original (ai-sage/GigaAM-v3) | no disponible | audio variable | ruso | MIT | checkpoint PyTorch |

El autor afirma que GigaAM v3 supera a whisper-large-v3 en ruso en aproximadamente un 50 % de WER. Frente al checkpoint original de ai-sage/GigaAM-v3, este paquete ofrece cuantizacion int8 y formato ONNX listo para sherpa-onnx, a costa de requerir la descarga completa del repositorio y la aplicacion AIPark.

## Limitaciones y advertencias

- Solo soporta ruso; no es multilingue.
- No es el checkpoint original: es una exportacion int8 de terceros (aiparkmsg), no validada oficialmente por Salute Developers.
- El paquete solo funciona descargando el repositorio completo e instalando mediante la aplicacion AIPark; los ficheros sueltos no son operativos.
- La cuantizacion int8 puede introducir una ligera perdida de precision frente al modelo fp32.
- Riesgo de alucinacion y errores en audio con ruido, acentos marcados o vocabulario tecnico no visto en entrenamiento.
- No dispone de tool calling, agentes ni capacidades multimodales.
- La licencia MIT permite uso comercial, pero se recomienda verificar los terminos del checkpoint original y de sherpa-onnx (Apache-2.0).
- No se han publicado resultados de benchmarks detallados en la informacion disponible, lo que limita la evaluacion objetiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aiparkmsg/gigaam-v3-e2e-ctc
- Checkpoint original: https://huggingface.co/ai-sage/GigaAM-v3
- Repositorio GigaAM: https://github.com/salute-developers/GigaAM
- Paper de referencia: https://arxiv.org/abs/2506.01192
- Motor sherpa-onnx: no disponible en la informacion proporcionada (referenciado como sherpa-onnx v1.13.8)
