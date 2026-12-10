# Hebrish/Sabich-asr4all-S

## Resumen

Sabich-asr4all-S es un modelo de reconocimiento automatico del habla (ASR) desarrollado por el usuario Hebrish, obtenido mediante ajuste fino del modelo base futo-org/asr4all-s. Resuelve el problema del reconocimiento de voz en entornos bilingues ingles-hebreo, con especial atencion al cambio de codigo (code-switching) y al vocabulario tecnico, y esta disenado para inferencia en dispositivo y en modo streaming. Con aproximadamente 28,2 millones de parametros, es un modelo compacto orientado a dictado y transcripcion de bajo coste computacional.

El modelo emplea una arquitectura CTC (Connectionist Temporal Classification) sobre un backbone del proyecto asr4all, con soporte de adaptacion al hablante y exportacion a ONNX ademas de safetensors. Su relevancia actual radica en la combinacion de un tamano muy reducido, capacidades de streaming y soporte para dos idiomas con mezcla de vocabulario tecnico, lo que lo hace adecuado para aplicaciones de dictado en tiempo real en hardware modesto.

El acceso al modelo esta restringido en Hugging Face y requiere aceptar las condiciones de la licencia futo-model-weights-ethical-use-1.0. El repositorio ocupa aproximadamente 0,2 GB y fue publicado en octubre de 2026, con una actualizacion en noviembre del mismo ano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC sobre backbone asr4all (transformer encoder con decodificacion CTC) |
| Parametros totales | 28.169.985 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo con safetensors y ONNX) |
| Idiomas soportados | ingles (en), hebreo (he); menciona irish-english en tags |
| Licencia | futo-model-weights-ethical-use-1.0 (acceso restringido) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en el proyecto asr4all-s de futo-org, un sistema de reconocimiento del habla disenado para despliegue en dispositivo. La cabeza de salida utiliza decodificacion CTC, lo que permite alineamiento sin necesidad de un modelo de lenguaje externo y facilita la inferencia en streaming con baja latencia. El ajuste fino introduce adaptacion al hablante (speaker adaptation) y capacidad de feature extraction, segun los tags del repositorio.

Los datos de entrenamiento incluyen los conjuntos danielrosehill/Read-Aloud-Voice-Sentences y openslr/librispeech_asr, segun los tags del modelo. No se dispone de informacion sobre el numero total de tokens de audio, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente en ASR). La innovacion destacable es la orientacion a streaming y on-device, junto con el soporte de code-switching ingles-hebreo y vocabulario tecnico.

## Capacidades

- Reconocimiento automatico del habla en ingles y hebreo.
- Manejo de cambio de codigo (code-switching) entre ambos idiomas.
- Reconocimiento de vocabulario tecnico especializado.
- Inferencia en modo streaming para transcripcion en tiempo real.
- Ejecucion on-device gracias a su tamano reducido (28,2 M de parametros).
- Adaptacion al hablante (speaker adaptation).
- Extraccion de caracteristicas (feature extraction) ademas de transcripcion.
- Exportacion a ONNX para despliegue multiplataforma.
- Soporte de dictado (dictation) y variante irish-english segun tags.
- No se documenta soporte de tool calling, agentes ni vision (no aplicable a ASR).

## Casos de uso

- Dictado en tiempo real en aplicaciones de escritorio: el modelo, con solo 28,2 M de parametros y soporte de streaming, puede transcribir voz a texto localmente sin conexion, reduciendo la latencia y protegiendo la privacidad del usuario.
- Transcripcion bilingue ingles-hebreo en reuniones: su capacidad de code-switching permite manejar conversaciones donde los hablantes alternan entre ambos idiomas, algo comun en entornos tecnologicos internacionales.
- Reconocimiento de vocabulario tecnico en entornos de desarrollo: el ajuste sobre vocabulario tecnico facilita la transcripcion de terminos de programacion, nombres de APIs y jerga de ingenieria en notas de voz.
- Asistentes de voz on-device: al ser exportable a ONNX y de tamano reducido, puede integrarse en dispositivos con recursos limitados (moviles, Raspberry Pi) para comandos de voz y dictado.
- Subtitulado en directo de bajo coste: el modo streaming y la decodificacion CTC permiten generar subtitulos con latencia contenida en retransmisiones o videollamadas.
- Adaptacion a hablantes concretos: la funcionalidad de speaker adaptation permite ajustar el modelo a la voz de un usuario para mejorar la precision en aplicaciones de dictado personal.
- Procesamiento por lotes de audios multilingues: para pipelines de transcripcion de archivos donde se mezclan segmentos en ingles y hebreo con terminologia tecnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 28,2 M de parametros, el modelo en precision completa ocupa del orden de 110 MB, y en cuantizaciones de 8 o 4 bits cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna es suficiente; tambien es viable en CPU. Para streaming de baja latencia se recomienda al menos una GPU integrada o dedicada de gama baja.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050, RTX 3050, RTX 4090, etc.), asi como en CPU y dispositivos embebidos.
- Opciones de despliegue: transformers, ONNX Runtime (por la exportacion ONNX), y potencialmente llama.cpp/Ollama no aplican por ser un modelo ASR; vLLM y TGI no estan orientados a este tipo de modelo. Se recomienda ONNX Runtime para on-device.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera latencia muy baja en streaming, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sabich-asr4all-S | 28,2 M | no disponible | en, he | futo-model-weights-ethical-use-1.0 | gated en HF |
| Whisper tiny | ~39 M | 30 s de audio | multilingue | MIT | abierto |
| Whisper base | ~74 M | 30 s de audio | multilingue | MIT | abierto |
| futo-org/asr4all-s (base) | no disponible | no disponible | no disponible | futo-model-weights-ethical-use-1.0 | HF |

Sabich-asr4all-S se posiciona por debajo de Whisper tiny en numero de parametros, con la ventaja de estar especializado en ingles-hebreo con code-switching y vocabulario tecnico, frente al enfoque multilingue generico de Whisper. La licencia restrictiva y el acceso gated son desventajas frente a la licencia MIT de Whisper.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar las condiciones en Hugging Face, lo que limita su uso directo en pipelines automatizados sin gestion de credenciales.
- Licencia futo-model-weights-ethical-use-1.0: incluye clausulas de uso etico que pueden restringir ciertos usos comerciales; es necesario revisar los terminos antes de produccion.
- Cobertura limitada a ingles y hebreo (con mencion a irish-english); no es un modelo multilingue general.
- Riesgo de alucinacion y errores en audio con ruido, acentos no vistos o vocabulario fuera del dominio tecnico.
- No se dispone de datos de benchmarks, por lo que el rendimiento real no esta cuantificado publicamente.
- Posibles sesgos derivados de los datasets de entrenamiento (LibriSpeech y Read-Aloud-Voice-Sentences), que pueden no representar todos los acentos y variedades dialectales.
- El modo streaming y la adaptacion al hablante pueden requerir configuracion adicional no documentada en la ficha disponible.
- Modelo de muy bajo numero de descargas (32) y sin likes, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Hebrish/Sabich-asr4all-S
- Modelo base: https://huggingface.co/futo-org/asr4all-s
- Dataset Read-Aloud-Voice-Sentences: https://huggingface.co/datasets/danielrosehill/Read-Aloud-Voice-Sentences
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- DOI: https://doi.org/10.57967/hf/11177
