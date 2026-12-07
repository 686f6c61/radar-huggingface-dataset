# GetmanY1/wav2vec2-large-ebranch-24l-fi-471k

## Resumen

wav2vec2-large-ebranch-24l-fi-471k es un modelo de representacion del habla (speech SSL, self-supervised learning) para finlandes desarrollado por Yaroslav Getman y colaboradores del grupo de investigacion en tecnologia del habla de la Universidad Aalto, en colaboracion con el Instituto Nacional de Audiovisual de Finlandia (KAVI) y otros organismos. Sustituye el encoder Transformer estandar de wav2vec 2.0 Large por un encoder E-Branchformer de 24 capas y 317 millones de parametros, manteniendo el mismo presupuesto de parametros que las lineas base Transformer y Conformer.

El modelo se preentrena de forma auto-supervisada sobre 471 000 horas de audio de habla finlandesa, extraidas de un corpus bruto de 2,1 millones de horas de emision publica (archivo de radio y television, VoxPopuli finlandes, corpus del Parlamento y Lahjoita puhetta) tras aplicar deteccion de actividad vocal, deduplicacion basada en transcripciones y filtrado por confianza de ASR. No es un modelo de reconocimiento automatico del habla listo para usar: no incluye tokenizer ni cabeza CTC, y esta pensado como extractor de caracteristicas o como base para fine-tuning en tareas de habla.

Su relevancia radica en que demuestra, a escala de 471 000 horas, que un encoder E-Branchformer iguala o supera ligeramente a Conformer y Transformer con el mismo numero de parametros en tareas de ASR finlandes, y en que libera tanto los pesos en safetensors como el checkpoint original de fairseq, lo que facilita la reproducibilidad. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E-Branchformer (encoder hibrido de atencion global y convoluciones locales), 24 capas, dimension de modelo 768, dimension feed-forward 1592 |
| Parametros totales | 315 791 616 (317,1 M segun la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo procesa audio a 16 kHz; la ventana efectiva depende del padding y de la memoria disponible, no se especifica un limite) |
| Tipos de cuantizacion | no disponible (no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,5 GB) y checkpoint original de fairseq (`fairseq/checkpoint.pt`) |

## Arquitectura y entrenamiento

El encoder es un E-Branchformer de 24 capas con dimension de modelo 768 y feed-forward de 1592, que combina atencion global con ramas convolucionales locales en cada bloque, un diseno que en ASR ha mostrado mejoras sobre Conformer y Transformer puros. La entrada es audio mono a 16 kHz con `do_normalize=True`. El modelo se preentrena con el objetivo wav2vec 2.0 (enmascaramiento y prediccion contrastiva sobre representaciones cuantizadas) durante 167 000 actualizaciones, con tasa de aprendizaje 4e-4 y aproximadamente 2 minutos de audio por GPU en 512 GPUs.

Los datos de preentrenamiento proceden de 471 000 horas de habla finlandesa: el archivo de radio y television de la Agencia Finlandesa de Artes y Cultura (KUVI, antes KAVI), los conjuntos de entrenamiento de VoxPopuli finlandes, el corpus del Parlamento finlandes y Lahjoita puhetta. El corpus bruto de 2,1 millones de horas se filtro mediante deteccion de actividad vocal, deduplicacion basada en transcripciones y filtrado por confianza de ASR con umbral tau = -0,10. No se menciona RLHF ni DPO, ya que es un modelo puramente auto-supervisado sin etapa de alineamiento. El codigo y las configuraciones estan en el repositorio `aalto-speech/large-scale-monolingual-speech-foundation-models`.

## Capacidades

- Extraccion de representaciones del habla (feature extraction) a partir de audio finlandes a 16 kHz.
- Base para fine-tuning en reconocimiento automatico del habla (ASR): existe una version ya ajustada en `GetmanY1/wav2vec2-large-ebranch-24l-fi-471k-finetuned`.
- Aprendizaje auto-supervisado: no requiere transcripciones para el preentrenamiento, lo que permite aprovechar audio sin etiquetar.
- Capacidad de modelar habla espontanea y de emision (radio, television, parlamento) gracias a la composicion del corpus.
- No incluye tokenizer ni cabeza CTC: no genera texto directamente sin fine-tuning.
- Soporte de tool calling / function calling: no aplica (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: limitadas al finlandes; no se documenta transferencia a otras lenguas.
- Capacidad especial: encoder E-Branchformer con atencion global y convoluciones locales, disenado para capturar dependencias de corto y largo plazo en audio.

## Casos de uso

- Reconocimiento automatico del habla en finlandes: partir de este checkpoint y anadir una cabeza CTC o un decodificador para transcribir audio de dominios como radio, television o parlamento, aprovechando que el preentrenamiento ya cubre esos registros.
- Transcripcion de archivos audiovisuales: usar el modelo como extractor de caracteristicas en un pipeline de ASR para digitalizar y buscar en el archivo de radio y television finlandes, donde el modelo fue preentrenado.
- Subtitulado automatico de contenido en finlandes: fine-tuning sobre pares audio-texto para generar subtitulos en emisiones y videos, con la ventaja de que el encoder maneja habla espontanea y ruido de emision.
- Investigacion en tecnologias del habla: servir como linea base reproducible para comparar arquitecturas (Transformer, Conformer, E-Branchformer) con el mismo presupuesto de parametros, tal como hace el paper asociado.
- Extraccion de embeddings para tareas downstream: clasificacion de emociones, deteccion de idioma o diarizacion, usando las representaciones del encoder como entrada a clasificadores ligeros.
- Sistemas de busqueda por voz en finlandes: indexar embeddings de audio para recuperacion por similitud en archivos de habla, sin necesidad de transcripcion previa.
- Fine-tuning para dominios especializados: adaptar el modelo a jerga medica, legal o parlamentaria finlandesa con relativamente pocas horas etiquetadas, gracias al preentrenamiento a gran escala.

## Benchmarks y rendimiento

Resultados de WER (%) de los modelos Large ajustados para ASR (tabla III del paper), con recuentos de parametros equiparables. LP = Lahjoita puhetta, FP = Parlamento finlandes, CV = Common Voice 16.1, KAVI = habla de emision real.

| Modelo | Parametros | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer, 24 capas (linea base previa, 158K horas) | 317,4M | 16,86 | 8,29 | 6,94 | 5,86 | 10,69 | 23,60 |
| Transformer, 24 capas | 317,4M | 16,78 | 8,41 | 6,77 | 6,20 | 10,42 | 21,02 |
| Conformer, 24 capas | 317,2M | 16,46 | 8,58 | **6,71** | 4,52 | 9,69 | **19,86** |
| Conformer, 36 capas | 317,1M | 16,36 | 8,16 | 6,81 | **4,28** | 9,43 | 21,02 |
| **E-Branchformer, 24 capas (este modelo)** | 317,1M | 16,30 | 8,22 | 6,84 | 4,33 | 9,59 | 20,01 |
| E-Branchformer, 36 capas | 317,4M | **16,11** | **8,15** | 6,88 | 5,24 | **9,30** | 20,09 |

Los resultados corresponden a la version ajustada para ASR, no al checkpoint base de esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 317 M de parametros; en fp32 ocupa aproximadamente 1,3 GB de pesos, en fp16 unos 0,65 GB. Con activaciones y overhead de extraccion de caracteristicas, cabe holgadamente en GPUs de 8 GB o incluso en CPU para audio corto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; para procesar grandes volumenes de audio en paralelo se recomiendan A100 o H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers con `trust_remote_code=True` (obligatorio por el codigo de modelado personalizado que reproduce el encoder de fairseq); el checkpoint original requiere el fork de fairseq en `github.com/Getmany1/fairseq`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El paper menciona aproximadamente 2 minutos de audio por GPU durante el preentrenamiento en 512 GPUs, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / datos | Rendimiento (WER medio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E-Branchformer 24L (este modelo) | 317,1M | 471K horas de finlandes | Mejor en LP (16,30); competitivo en CV y FLEURS | Apache 2.0 | Hugging Face + fairseq |
| Conformer 24L (mismo paper) | 317,2M | 471K horas de finlandes | Mejor en FP'20 y KAVI; similar en el resto | Apache 2.0 (segun el paper) | Hugging Face |
| Transformer 24L (mismo paper) | 317,4M | 471K horas de finlandes | Peor en LP, CV y FLEURS; mejor en KAVI que la linea base previa | Apache 2.0 (segun el paper) | Hugging Face |
| wav2vec 2.0 Large original (Meta) | 317M | 960 horas de ingles (LibriSpeech) | No comparable directamente (otro idioma y corpus) | MIT / Apache 2.0 | Hugging Face |

La comparacion mas justa es con las variantes Transformer y Conformer del mismo paper, ya que comparten corpus, presupuesto de parametros y protocolo de evaluacion.

## Limitaciones y advertencias

- El modelo base no transcribe audio por si solo: carece de tokenizer y de cabeza CTC, por lo que requiere fine-tuning para ASR.
- Esta especializado en finlandes; su rendimiento en otras lenguas no esta documentado y probablemente sea deficiente.
- Riesgo de sesgo hacia los dominios del corpus de preentrenamiento (radio, television, parlamento), con posible peor comportamiento en habla coloquial, acentos regionales o audio con ruido no representado.
- No se han publicado analisis de sesgos demograficos ni de robustez ante acentos o condiciones acusticas adversas.
- El uso de `trust_remote_code=True` implica ejecutar codigo personalizado del autor; conviene revisar el codigo antes de desplegarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantias y el autor no ofrece soporte.
- El repositorio tiene solo 57 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.
- No se publican resultados de benchmarks para el checkpoint base (solo para la version ajustada), por lo que su calidad como extractor de caracteristicas debe validarse en la tarea concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-large-ebranch-24l-fi-471k
- Version ajustada para ASR: https://huggingface.co/GetmanY1/wav2vec2-large-ebranch-24l-fi-471k-finetuned
- Paper: https://arxiv.org/abs/2610.13102
- Codigo y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Fork de fairseq para el checkpoint original: https://github.com/Getmany1/fairseq
- Perfil del autor en Hugging Face: https://huggingface.co/GetmanY1
- Perfil de LinkedIn del autor: https://www.linkedin.com/in/yaroslav-getman/
- Perfil de LinkedIn de Tamas Grosz: https://www.linkedin.com/in/tam%C3%A1s-gr%C3%B3sz-950a049a/
