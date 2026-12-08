# GetmanY1/wav2vec2-base-conformer-12l-fi-471k-finetuned

## Resumen

wav2vec2-base-conformer-12l-fi-471k-finetuned es un modelo de reconocimiento automatico del habla (ASR) para finlandes, desarrollado por Yaroslav Getman y colaboradores del grupo de investigacion en tecnologia del habla de la Universidad de Aalto. Se trata de un modelo wav2vec 2.0 de tamano base (96 millones de parametros) que sustituye el encoder Transformer original por un encoder Conformer de 12 capas, preentrenado de forma autosupervisada sobre 471.000 horas de audio finlandes y posteriormente ajustado con CTC para transcripcion.

El modelo forma parte de una familia de modelos publicada junto al articulo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL: Confidence Filtering and Architectural Analysis at Scale" (arXiv:2610.13102), que estudia el efecto del filtrado por confianza del ASR y de distintas arquitecturas de encoder a gran escala. La relevancia principal radica en que demuestra que, con el mismo presupuesto de parametros, un Conformer supera de forma consistente al Transformer clasico en todas las metricas de WER evaluadas, con mejoras especialmente marcadas en Common Voice (6,46 % frente a 9,74 %).

El modelo esta pensado para transcripcion de audio de 16 kHz en finlandes, con un enfoque practico: pesos en safetensors, integracion con la libreria transformers mediante codigo personalizado y licencia Apache 2.0 que permite uso comercial. Es un modelo compacto y especializado, adecuado para despliegues con recursos limitados y para investigacion en ASR de lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 con encoder Conformer (12 capas, dimension de modelo 576, feed-forward 2048) y cabecera CTC |
| Parametros totales | 96.062.306 (96,7 M segun la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; entrada en fragmentos de audio, sin ventana de contexto textual definida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y checkpoint fairseq original (`fairseq/checkpoint.pt`) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma wav2vec 2.0: un encoder convolucional de caracteristicas (CNN) que procesa audio mono a 16 kHz, seguido de un encoder de contexto. En este caso, el encoder de contexto es un Conformer de 12 capas con dimension de modelo 576 y dimension feed-forward 2048, que combina atencion multi-cabeza con convoluciones profundas para capturar dependencias locales y globales. La cabeza de salida es una capa CTC sobre un diccionario de caracteres.

El preentrenamiento autosupervisado se realizo sobre 471.000 horas de habla finlandesa procedente del archivo de radio y television de la Agencia Finlandesa de Arte y Cultura (KUVI, antes KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandes y Lahjoita puhetta. Las 2,1 millones de horas de audio bruto pasaron por deteccion de actividad vocal, deduplicacion basada en transcripciones y filtrado por confianza del ASR (umbral tau = -0,10). El entrenamiento consistio en 125.000 actualizaciones con tasa de aprendizaje 6e-4, procesando unos 3 minutos de audio por GPU en 512 GPUs.

El ajuste fino se hizo con CTC sobre 4.600 horas de habla transcrita (Parlamento finlandes y Lahjoita puhetta) durante 16.000 actualizaciones, con unos 2,5 minutos de audio por GPU en 128 GPUs y el encoder CNN congelado. El modelo requiere `trust_remote_code=True` porque reproduce el encoder de fairseq con codigo de modelado personalizado.

## Capacidades

- Reconocimiento automatico del habla en finlandes a partir de audio mono de 16 kHz.
- Transcripcion con salida a nivel de caracter mediante decodificacion CTC (greedy o con modelo de lenguaje externo, si se integra).
- Manejo de habla espontanea y de dominio amplio (parlamento, donaciones de voz, retransmisiones reales), gracias a la diversidad del corpus de preentrenamiento.
- Robustez relativamente alta en habla de retransmision real (KAVI), donde obtiene 23,71 % de WER.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente acustico de ASR.
- Capacidad multilingue limitada al finlandes; no se documenta transferencia a otras lenguas.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Transcripcion de archivos audiovisuales finlandeses: el modelo puede procesar audio de retransmisiones y archivos historicos con un WER de 23,71 % en el conjunto KAVI, lo que lo hace util para indexacion y busqueda en archivos de radio y television.
- Subtitulado automatico de contenido en finlandes: con 96,7 M de parametros y pesos de menos de 1 GB, se puede desplegar en servidores modestos para generar subtitulos de videos y emitir en directo con latencia baja.
- Actas y transcripciones parlamentarias: el ajuste fino incluye el corpus del Parlamento finlandes, por lo que es adecuado para transcribir sesiones y debates con vocabulario institucional.
- Asistentes de voz para finlandes: integrado en un pipeline de wake-word y ASR, permite construir interfaces por voz en aplicaciones de consumo con recursos limitados.
- Investigacion en ASR de bajos recursos: sirve como punto de partida para fine-tuning en dominios especificos o para comparar arquitecturas Conformer frente a Transformer en igualdad de parametros.
- Analisis de llamadas de atencion al cliente: transcripcion de conversaciones telefonicas en finlandes para mineria de datos, control de calidad y deteccion de temas, con la ventaja de una licencia Apache 2.0 que permite uso comercial.
- Generacion de datos de entrenamiento: las transcripciones pueden alimentar pipelines de anotacion o de sintesis de voz para otras tareas de PLN en finlandes.

## Benchmarks y rendimiento

Resultados de WER (%) en test de los modelos Base ajustados, segun la tabla III del articulo. LP = Lahjoita puhetta, FP = Parlamento finlandes, CV = Common Voice 16.1, KAVI = habla de retransmision real.

| Modelo | Parametros | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer, 12 capas (baseline previo, 158K h) | 95,0 M | 22,27 | 10,92 | 8,42 | 10,61 | 13,27 | 27,45 |
| Transformer, 12 capas | 95,0 M | 22,28 | 10,72 | 8,70 | 9,74 | 13,02 | 24,85 |
| Transformer, 18 capas | 95,1 M | 21,33 | 10,64 | 8,66 | 8,99 | 12,71 | 23,91 |
| Conformer, 12 capas (este modelo) | 96,7 M | 18,89 | 10,08 | 8,07 | 6,46 | 11,20 | 23,71 |
| Conformer, 17 capas | 96,5 M | 18,50 | 9,83 | 7,94 | 5,69 | 10,56 | 22,71 |
| E-Branchformer, 12 capas | 98,4 M | 19,14 | 10,10 | 7,80 | 6,91 | 11,53 | 22,89 |
| E-Branchformer, 17 capas | 96,6 M | 18,80 | 9,54 | 7,85 | 6,19 | 11,09 | 22,44 |

El Conformer de 12 capas supera al Transformer de 12 capas en los seis conjuntos evaluados y mejora de forma notable en Common Voice (6,46 % frente a 9,74 %) y Lahjoita puhetta (18,89 % frente a 22,28 %).

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, unos 0,4 GB para los pesos (96 M de parametros); en FP16, unos 0,2 GB. Con buffers de activacion y procesamiento por lotes, el consumo tipico se situa por debajo de 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se ha entrenado en A100/H100, pero la inferencia funciona en GTX 1650, RTX 3060, RTX 4090, A10, L4, etc.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para audio de duracion moderada.
- Opciones de despliegue: transformers con `AutoModelForCTC` y `trust_remote_code=True`; tambien es posible exportar a ONNX o TorchScript para servir con Triton o FastAPI. No se documenta soporte nativo en vLLM, llama.cpp ni Ollama (no son adecuados para ASR).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera inferencia en tiempo real o mas rapida en GPU consumer, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | WER CV (16.1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Conformer 12 capas (este modelo) | 96,7 M | audio 16 kHz | 6,46 | Apache 2.0 | Hugging Face |
| Transformer 12 capas (misma familia) | 95,0 M | audio 16 kHz | 9,74 | Apache 2.0 (presumible) | Hugging Face |
| E-Branchformer 12 capas (misma familia) | 98,4 M | audio 16 kHz | 6,91 | Apache 2.0 (presumible) | Hugging Face |
| Conformer 17 capas (misma familia) | 96,5 M | audio 16 kHz | 5,69 | Apache 2.0 (presumible) | Hugging Face |

No se dispone de comparacion con modelos ASR finlandeses de otros autores (por ejemplo, wav2vec2 o Whisper ajustados a finlandes) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta finlandes; el rendimiento en otras lenguas no esta documentado y probablemente sea deficiente.
- El WER en habla de retransmision real (KAVI) es de 23,71 %, lo que implica una tasa de error considerable en condiciones acusticas dificiles (ruido, solapamiento de hablantes, musica).
- Riesgo de alucinacion y errores en nombres propios, siglas y terminos tecnicos, habitual en modelos CTC sin modelo de lenguaje externo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo en produccion.
- La entrada debe ser audio mono a 16 kHz con `do_normalize=False`; un preprocesado incorrecto degrada el rendimiento.
- No se documentan sesgos especificos, pero al entrenarse con retransmisiones y corpus parlamentarios puede tener peor rendimiento en variedades dialectales o hablantes infrarrepresentados.
- Licencia Apache 2.0: permite uso comercial y modificacion, con obligacion de mantener el aviso de licencia y atribucion.
- No se han publicado datos de cuantizacion ni de latencia, por lo que el rendimiento en produccion debe medirse en el entorno concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-conformer-12l-fi-471k-finetuned
- Modelo base: https://huggingface.co/GetmanY1/wav2vec2-base-conformer-12l-fi-471k
- Articulo: https://arxiv.org/abs/2610.13102
- Codigo y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Fork de fairseq: https://github.com/Getmany1/fairseq
- Perfil del autor: https://huggingface.co/GetmanY1
- Perfil de LinkedIn del autor: https://www.linkedin.com/in/yaroslav-getman/
- Perfil de LinkedIn de Tamas Grosz: https://www.linkedin.com/in/tam%C3%A1s-gr%C3%B3sz-950a049a/
