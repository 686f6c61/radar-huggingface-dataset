# Hebrish/Sabich-asr4all-M

## Resumen

Sabich-asr4all-M es un modelo de reconocimiento automatico del habla (ASR) desarrollado por el usuario Hebrish, un fine-tuning del modelo base futo-org/asr4all-m. Su particularidad es que esta especializado en dictado y transcripcion con cambio de codigo (code-switching) entre ingles y hebreo, con enfasis en vocabulario tecnico y en variantes como el irlandes-ingles. Emplea una cabeza CTC sobre una arquitectura transformer y esta disenado tanto para inferencia por lotes como para streaming y ejecucion on-device.

Con aproximadamente 55,7 millones de parametros y un repositorio de 0,4 GB, es un modelo compacto orientado a despliegues ligeros, donde la latencia y el consumo de recursos importan mas que la cobertura masiva de idiomas. Incorpora funcionalidades declaradas de adaptacion al hablante (speaker adaptation) y extraccion de caracteristicas, lo que lo hace util en pipelines de transcripcion personalizados.

Su relevancia actual radica en el nicho que cubre: ASR bilingue ingles-hebreo con terminologia tecnica, un caso poco atendido por los modelos generalistas. La licencia es la futo-model-weights-ethical-use-1.0, y el acceso al modelo esta restringido en Hugging Face (gated), por lo que es necesario aceptar las condiciones antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza CTC (base: futo-org/asr4all-m) |
| Parametros totales | 55.770.225 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y ONNX) |
| Idiomas soportados | ingles (en), hebreo (he); cambio de codigo en-he; irlandes-ingles |
| Licencia | futo-model-weights-ethical-use-1.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de futo-org/asr4all-m y se presenta como un fine-tuning con cabeza CTC (Connectionist Temporal Classification), una eleccion habitual en ASR por su alineamiento implicito y su idoneidad para decodificacion en streaming. La informacion disponible indica soporte de feature-extraction y adaptacion al hablante, lo que sugiere un pipeline que combina representaciones acusticas con mecanismos de personalizacion por hablante.

Los datos de entrenamiento declarados incluyen los conjuntos danielrosehill/Read-Aloud-Voice-Sentences y openslr/librispeech_asr. No se especifican el numero total de horas de audio, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (en ASR no es lo habitual). Tampoco se detalla la innovacion tecnica concreta mas alla del enfoque CTC, el streaming y la adaptacion al hablante. Cualquier dato adicional sobre el proceso de entrenamiento debe considerarse no disponible.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) mediante decodificacion CTC.
- Soporte de streaming, adecuado para transcripcion en tiempo real.
- Ejecucion on-device, gracias a su tamano reducido (55,7 M de parametros).
- Adaptacion al hablante (speaker adaptation) para mejorar la precision en voces concretas.
- Extraccion de caracteristicas (feature-extraction) ademas de la transcripcion.
- Manejo de cambio de codigo ingles-hebreo y de vocabulario tecnico.
- Cobertura de irlandes-ingles y de tareas de dictado.
- No se declaran capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso; es un modelo puramente ASR.

## Casos de uso

- Dictado tecnico bilingue: transcripcion de notas de voz o reuniones donde se alterna ingles y hebreo con terminologia de ingenieria, aprovechando el enfasis del modelo en vocabulario tecnico y code-switching.
- Subtitulado en streaming: integracion en pipelines de transcripcion en vivo gracias al soporte de streaming y a la baja huella computacional del modelo.
- Asistentes de voz on-device: despliegue en dispositivos con recursos limitados (moviles, equipos embebidos) para dictado local sin depender de la nube.
- Personalizacion por hablante: adaptacion del modelo a la voz de un usuario concreto para mejorar la precision en entornos de dictado recurrente.
- Extraccion de caracteristicas para downstream: uso de las representaciones acusticas del modelo como entrada para clasificadores o sistemas de diarizacion.
- Transcripcion de contenido en irlandes-ingles: cobertura de una variante linguistica poco atendida en modelos ASR generalistas.
- Procesamiento por lotes de audios cortos: al ser un modelo pequeno, permite transcribir grandes volumenes con coste reducido en CPU o GPU modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 55,7 M de parametros, la inferencia en FP32 ocupa del orden de 0,2 GB de pesos, y menos aun en cuantizacion o en formato ONNX.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutarlo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: transformers (libreria declarada), ONNX Runtime para inferencia optimizada; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sabich-asr4all-M | 55,7 M | no disponible | en, he | futo-model-weights-ethical-use-1.0 | Gated en HF |
| Whisper (small) | ~244 M | 30 s de audio | multilingue | MIT | Abierto |
| Wav2Vec2 base | ~95 M | no disponible | depende del fine-tuning | Apache 2.0 / MIT | Abierto |

La comparativa se ofrece a titulo orientativo: no se dispone de datos de rendimiento de Sabich-asr4all-M que permitan una comparacion cuantitativa con Whisper o Wav2Vec2. Su ventaja diferencial es el nicho ingles-hebreo con code-switching y su tamano reducido; su desventaja es la cobertura limitada de idiomas y la licencia restrictiva.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face antes de su descarga.
- Licencia futo-model-weights-ethical-use-1.0: no es una licencia permisiva estandar; conviene revisar las condiciones de uso comercial y etico antes de desplegarlo en produccion.
- Cobertura limitada de idiomas: solo ingles y hebreo (con irlandes-ingles), por lo que no es adecuado para otros idiomas sin fine-tuning adicional.
- Riesgo de alucinacion y errores de transcripcion: como todo modelo ASR, puede generar texto incorrecto en audio ruidoso, con acentos no vistos o con terminologia fuera de dominio.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de un fine-tuning sobre datasets concretos, puede heredar sesgos acusticos y lexicales de esos datos.
- Datos de entrenamiento incompletos: no se especifican horas de audio ni composicion, lo que dificulta evaluar su robustez fuera de dominio.
- Sin benchmarks publicados: la ausencia de metricas (WER, etc.) impide validar su calidad frente a alternativas.
- Restricciones de contexto: se desconoce la longitud maxima de audio o contexto que admite, lo que limita su uso en audios muy largos sin segmentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hebrish/Sabich-asr4all-M
- Modelo base: https://huggingface.co/futo-org/asr4all-m
- Dataset Read-Aloud-Voice-Sentences: https://huggingface.co/datasets/danielrosehill/Read-Aloud-Voice-Sentences
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- DOI del modelo: https://doi.org/10.57967/hf/11176
