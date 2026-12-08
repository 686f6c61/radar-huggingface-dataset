# GetmanY1/wav2vec2-base-conformer-17l-fi-471k-finetuned

## Resumen

wav2vec2-base-conformer-17l-fi-471k-finetuned es un modelo de reconocimiento automatico del habla (ASR) para fines, desarrollado por Yaroslav Getman y colaboradores del grupo de investigacion en voz de la Universidad de Aalto (Finlandia). Se trata de un modelo wav2vec 2.0 con encoder Conformer de 17 capas y 96,2 millones de parametros, preentrenado de forma auto-supervisada sobre 471.000 horas de audio en fines y posteriormente ajustado con CTC para transcripcion.

El modelo resuelve el problema de la transcripcion de voz en fines con un rendimiento competitivo a escala "base", superando a los transformers clasicos de wav2vec 2.0 con el mismo numero de parametros. Es relevante porque forma parte de una linea de investigacion que escala el preentrenamiento auto-supervisado a 2,1 millones de horas de audio de radiodifusion en crudo, aplicando filtrado por confianza de ASR y analisis arquitectonico sistematico (Transformer, Conformer y E-Branchformer).

La arquitectura combina el extractor de caracteristicas convolucional de wav2vec 2.0 con un encoder Conformer, lo que mejora la captura de dependencias locales y globales en la senal de audio. El modelo se distribuye bajo licencia Apache 2.0 y requiere `trust_remote_code=True` para cargar el codigo de modelado personalizado que reproduce el encoder de fairseq.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 con encoder Conformer (17 capas, dim. 512, FFN 1536) |
| Parametros totales | 96.223.394 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz; ventana dependiente de la implementacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | fines (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); checkpoint fairseq original en `fairseq/checkpoint.pt` |

## Arquitectura y entrenamiento

El modelo sigue el esquema wav2vec 2.0: un extractor de caracteristicas convolucional que procesa audio mono a 16 kHz y un encoder de 17 capas Conformer con dimension de modelo 512 y dimension feed-forward 1536. El preentrenamiento auto-supervisado se realizo durante 125.000 actualizaciones con learning rate 6e-4, procesando aproximadamente 3 minutos de audio por GPU en 512 GPUs. Los datos de preentrenamiento consisten en 471.000 horas de voz en fines procedentes del Archivo de Radio y Television de la Agencia Finlandesa de Arte y Cultura, KUVI (antiguo Instituto Audiovisual Nacional, KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandes y Lahjoita puhetta. El corpus bruto de 2,1 millones de horas paso por deteccion de actividad vocal, deduplicacion basada en transcripciones y filtrado por confianza de ASR (tau = -0,10).

El ajuste fino se realizo con CTC sobre 4.600 horas de voz transcrita (Parlamento finlandes y Lahjoita puhetta) durante 16.000 actualizaciones, aproximadamente 2,5 minutos de audio por GPU en 128 GPUs, con el encoder convolucional de caracteristicas congelado. El modelo emplea codigo de modelado personalizado para reproducir el encoder de fairseq, por lo que es necesario cargarlo con `trust_remote_code=True`. La entrada debe ser audio mono a 16 kHz con `do_normalize=False`.

## Capacidades

- Reconocimiento automatico del habla (ASR) en fines con salida CTC a nivel de caracter.
- Transcripcion de audio mono a 16 kHz, incluyendo voz de radiodifusion y habla parlamentaria.
- Manejo de habla espontanea y de dominio publico (Parlamento, Lahjoita puhetta, Common Voice).
- Buen rendimiento en audio de radiodifusion del mundo real (conjunto KAVI).
- No soporta tool calling ni function calling (es un modelo puramente acustico).
- No dispone de modo de razonamiento multi-paso ni capacidades de agente.
- Capacidad multilingue limitada exclusivamente al fines.
- No incluye vision ni audio generativo; solo transcripcion.

## Casos de uso

- Transcripcion de archivos de radiodifusion finlandeses: el modelo esta entrenado sobre audio de radio y television del archivo KUVI y obtiene WER de 22,71% en el conjunto KAVI, lo que lo hace adecuado para digitalizar y transcribir material audiovisual historico.
- Subtitulado automatico de contenido en fines: puede integrarse en pipelines de generacion de subtitulos para videos y programas, dado su rendimiento en Common Voice 16.1 (5,69% WER).
- Transcripcion de sesiones parlamentarias: el ajuste fino incluye el corpus del Parlamento finlandes, con WER de 9,83% en FP'16 y 7,94% en FP'20, apropiado para actas y registros oficiales.
- Investigacion en ASR de bajos recursos: sirve como linea base reproducible para comparar arquitecturas (Transformer, Conformer, E-Branchformer) a escala de 96M de parametros.
- Sistemas de dictado y notas de voz en fines: con 96M de parametros y pesos safetensors, puede desplegarse en servidores modestos para transcripcion de audio de usuarios.
- Analisis de corpus linguisticos: permite transcribir grandes volumenes de audio para estudios de linguistica y mineria de datos en fines.
- Evaluacion comparativa de modelos ASR: util para medir el impacto del filtrado por confianza y del diseno arquitectonico en el rendimiento final.

## Benchmarks y rendimiento

Resultados de WER (%) en test de los modelos Base ajustados (Tabla III del paper). LP = Lahjoita puhetta, FP = Parlamento finlandes, CV = Common Voice 16.1, KAVI = voz de radiodifusion real.

| Modelo | Parametros | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer, 12 capas (linea base previa, 158K h) | 95,0M | 22,27 | 10,92 | 8,42 | 10,61 | 13,27 | 27,45 |
| Transformer, 12 capas | 95,0M | 22,28 | 10,72 | 8,70 | 9,74 | 13,02 | 24,85 |
| Transformer, 18 capas | 95,1M | 21,33 | 10,64 | 8,66 | 8,99 | 12,71 | 23,91 |
| Conformer, 12 capas | 96,7M | 18,89 | 10,08 | 8,07 | 6,46 | 11,20 | 23,71 |
| **Conformer, 17 capas (este modelo)** | 96,5M | **18,50** | 9,83 | 7,94 | **5,69** | **10,56** | 22,71 |
| E-Branchformer, 12 capas | 98,4M | 19,14 | 10,10 | **7,80** | 6,91 | 11,53 | 22,89 |
| E-Branchformer, 17 capas | 96,6M | 18,80 | **9,54** | 7,85 | 6,19 | 11,09 | **22,44** |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 para los 96M de parametros, mas el overhead de activaciones y del procesador; en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes y permiten procesar lotes grandes.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: transformers con `AutoModelForCTC` y `trust_remote_code=True`; tambien es posible exportar a ONNX o usar fairseq con el checkpoint original. No se documentan integraciones con vLLM, llama.cpp ni Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo de 96M de parametros, la inferencia es rapida en GPU y viable en CPU para audio de duracion moderada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | WER (CV) | WER (KAVI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Conformer 17 capas (este modelo) | 96,5M | audio 16 kHz | 5,69 | 22,71 | Apache 2.0 | Hugging Face |
| Conformer 12 capas | 96,7M | audio 16 kHz | 6,46 | 23,71 | Apache 2.0 (misma familia) | Hugging Face |
| E-Branchformer 17 capas | 96,6M | audio 16 kHz | 6,19 | 22,44 | Apache 2.0 (misma familia) | Hugging Face |
| Transformer 12 capas (linea base previa) | 95,0M | audio 16 kHz | 10,61 | 27,45 | Apache 2.0 (misma familia) | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo esta entrenado principalmente con audio de radiodifusion, parlamento y corpus publicos finlandeses; puede tener un rendimiento inferior en acentos regionales, habla infantil o audio con ruido no representado en el corpus.
- Riesgo de alucinacion: como todo modelo CTC, puede producir transcripciones incorrectas o saltarse segmentos en audio de baja calidad; no genera texto libre, por lo que el riesgo se limita a errores de transcripcion.
- Limitaciones de contexto o idioma: solo soporta fines; no es multilingue. El rendimiento depende de la calidad y duracion del audio de entrada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el codigo de modelado personalizado requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar dicho codigo antes de desplegarlo en produccion.
- Caveats para produccion: es necesario usar audio mono a 16 kHz con `do_normalize=False`; el checkpoint fairseq original requiere el fork del autor para cargarse; no se documentan cuantizaciones oficiales, por lo que el despliegue en entornos con memoria muy limitada requeriria conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-conformer-17l-fi-471k-finetuned
- Modelo base: https://huggingface.co/GetmanY1/wav2vec2-base-conformer-17l-fi-471k
- Paper: https://arxiv.org/abs/2610.13102
- Codigo y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Fork de fairseq: https://github.com/Getmany1/fairseq
- Perfil de Yaroslav Getman: https://huggingface.co/GetmanY1
- Perfil de Tamas Grosz: https://huggingface.co/Grosy
