# GetmanY1/wav2vec2-large-conformer-36l-fi-471k-finetuned

## Resumen

wav2vec2-large-conformer-36l-fi-471k-finetuned es un modelo de reconocimiento automatico del habla (ASR) para fines, desarrollado por Yaroslav Getman y colaboradores del grupo de investigacion en tecnologia del habla de la Universidad Aalto (equipo de Mikko Kurimo). Se trata de un modelo wav2vec 2.0 Large con encoder Conformer de 36 capas, preentrenado de forma auto-supervisada sobre 471.000 horas de audio en fines y posteriormente ajustado con CTC para transcripcion. Forma parte de la familia de modelos publicada junto al articulo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL".

El modelo resuelve el problema de la transcripcion de voz en fines en dominios diversos: parlamentario, conversacional espontaneo, lectura y emisiones de radio y television del mundo real. Su relevancia radica en la escala del preentrenamiento (471K horas, extraidas de un corpus bruto de 2,1 millones de horas mediante deteccion de actividad vocal, deduplicacion por transcripcion y filtrado por confianza de ASR) y en el analisis arquitectonico comparativo que acompana su publicacion.

Con 315,9 millones de parametros totales segun los pesos safetensors y una dimension de modelo de 640 con feed-forward de 2048, es un modelo monolingue especializado que compite con variantes Transformer, E-Branchformer y Conformer de distinto numero de capas dentro del mismo rango de parametros. Su licencia Apache 2.0 facilita el uso comercial y la adaptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 Large con encoder Conformer (36 capas, dim. modelo 640, feed-forward 2048) |
| Parametros totales | 315.917.858 (317,1M segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz; sin limite de contexto textual definido) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | fines (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y checkpoint fairseq original (`fairseq/checkpoint.pt`) |
| Entrada | audio mono a 16 kHz, `do_normalize=True` |
| Tamano del repositorio | 2,5 GB |
| Requiere codigo remoto | si (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un wav2vec 2.0 Large cuyo encoder ha sido sustituido por un Conformer de 36 capas con dimension de modelo 640 y dimension feed-forward 2048. El codigo de modelado es personalizado para reproducir el encoder de fairseq, por lo que la carga requiere `trust_remote_code=True`. El preentrenamiento auto-supervisado se realizo durante 167.000 actualizaciones con tasa de aprendizaje 4e-4, procesando aproximadamente 2 minutos de audio por GPU en 512 GPUs.

Los datos de preentrenamiento consisten en 471.000 horas de voz en fines procedentes del archivo de radio y television de la Agencia Finlandesa de Arte y Cultura, KUVI (antes Instituto Audiovisual Nacional, KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandes y Lahjoita puhetta. El corpus bruto de 2,1 millones de horas se filtro mediante deteccion de actividad vocal, deduplicacion basada en transcripcion y filtrado por confianza de ASR con umbral tau = -0,10. El ajuste fino se hizo con CTC sobre 4.600 horas de voz transcrita (Parlamento finlandes y Lahjoita puhetta) durante 25.000 actualizaciones en 128 GPUs, con el codificador de caracteristicas CNN congelado.

## Capacidades

- Reconocimiento automatico del habla en fines con salida de caracteres via CTC.
- Transcripcion de audio mono a 16 kHz con normalizacion de entrada.
- Buen rendimiento en dominios diversos: parlamentario, conversacional, lectura y emisiones de radio y television reales.
- Modelo monolingue: no soporta otros idiomas.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento, vision ni audio generativo.
- Inferencia batch mediante `processor.batch_decode` sobre los logits del modelo.

## Casos de uso

- Transcripcion de sesiones parlamentarias: el modelo esta ajustado sobre el corpus del Parlamento finlandes y obtiene un WER del 8,16% en FP'16, lo que lo hace adecuado para digitalizar y buscar actas parlamentarias.
- Subtitulado de emisiones de radio y television: entrenado con audio de difusion real (KAVI), puede transcribir contenido audiovisual con WER en torno al 21% en ese dominio, util para archivos de medios.
- Investigacion en tecnologia del habla en fines: sirve como linea base reproducible para comparar arquitecturas (Transformer, Conformer, E-Branchformer) con el mismo numero de parametros.
- Transcripcion de entrevistas y corpus conversacionales: su WER del 16,36% en Lahjoita puhetta lo hace util para investigacion sociolinguistica y transcripcion de entrevistas.
- Reconocimiento de voz para Common Voice: con WER del 4,28% en CV 16.1, es adecuado para evaluacion comparativa y para aplicaciones de dictado en fines.
- Evaluacion multilingue: con WER del 9,43% en FLEURS, permite medir el rendimiento en un conjunto de evaluacion estandar para fines.
- Pipeline de ASR en produccion: al estar disponible en transformers con safetensors y licencia Apache 2.0, puede integrarse en servicios de transcripcion autoalojados.

## Benchmarks y rendimiento

Resultados de WER (%) en test de los modelos Large ajustados (Tabla III del articulo), con recuentos de parametros equivalentes. LP = Lahjoita puhetta, FP = Parlamento finlandes, CV = Common Voice 16.1, KAVI = voz de difusion real.

| Modelo | Parametros | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer, 24 capas (linea base previa, 158K horas) | 317,4M | 16,86 | 8,29 | 6,94 | 5,86 | 10,69 | 23,60 |
| Transformer, 24 capas | 317,4M | 16,78 | 8,41 | 6,77 | 6,20 | 10,42 | 21,02 |
| Conformer, 24 capas | 317,2M | 16,46 | 8,58 | **6,71** | 4,52 | 9,69 | **19,86** |
| **Conformer, 36 capas (este modelo)** | 317,1M | 16,36 | 8,16 | 6,81 | **4,28** | 9,43 | 21,02 |
| E-Branchformer, 24 capas | 317,1M | 16,30 | 8,22 | 6,84 | 4,33 | 9,59 | 20,01 |
| E-Branchformer, 36 capas | 317,4M | **16,11** | **8,15** | 6,88 | 5,24 | **9,30** | 20,09 |

Este modelo obtiene el mejor resultado en Common Voice (4,28%) y el segundo mejor en FLEURS (9,43%) y FP'16 (8,16%), pero no lidera en KAVI (21,02% frente al 19,86% del Conformer de 24 capas).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en fp16 (317M parametros), en torno a 0,7 GB en int8 y 0,35 GB en int4 (estimaciones teoricas; no se han publicado mediciones oficiales).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM en fp16; A100, H100, RTX 4090, RTX 3090, RTX 3060 y superiores son suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 20xx en adelante) e incluso en CPU para uso no interactivo.
- Opciones de despliegue: transformers con `AutoModelForCTC` y `trust_remote_code=True`, o fairseq con el fork del autor. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no a CTC de audio).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER CV | WER FLEURS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Conformer, 36 capas (este modelo) | 317,1M | audio 16 kHz | 4,28 | 9,43 | Apache 2.0 | Hugging Face |
| Conformer, 24 capas | 317,2M | audio 16 kHz | 4,52 | 9,69 | Apache 2.0 | Hugging Face (familia) |
| E-Branchformer, 36 capas | 317,4M | audio 16 kHz | 5,24 | 9,30 | Apache 2.0 | Hugging Face (familia) |
| Transformer, 24 capas (linea base previa, 158K horas) | 317,4M | audio 16 kHz | 5,86 | 10,69 | Apache 2.0 | Hugging Face (familia) |

Las alternativas comparables pertenecen a la misma familia publicada por el mismo equipo; no se dispone de datos de otros modelos ASR en fines de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo monolingue: solo transcribe fines; no soporta otros idiomas.
- Riesgo de alucinacion y errores de transcripcion, especialmente en audio ruidoso o de difusion real (WER del 21,02% en KAVI).
- Requiere codigo remoto (`trust_remote_code=True`), lo que implica ejecutar codigo del autor; conviene auditar el codigo antes de desplegarlo en produccion.
- El checkpoint original depende de un fork de fairseq del autor para cargarse correctamente.
- No se han documentado sesgos especificos, pero al entrenarse con audio de radio y television finlandesa puede reflejar sesgos dialectales, de genero o de registro de esas fuentes.
- Rendimiento inferior al Conformer de 24 capas en el dominio de difusion real (KAVI), por lo que la eleccion de arquitectura debe considerar el dominio de despliegue.
- No se dispone de informacion sobre cuantizacion ni sobre latencia en produccion.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia alguna por parte de los autores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-large-conformer-36l-fi-471k-finetuned
- Modelo base (preentrenado): https://huggingface.co/GetmanY1/wav2vec2-large-conformer-36l-fi-471k
- Articulo: https://arxiv.org/abs/2610.13102
- Codigo y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Fork de fairseq del autor: https://github.com/Getmany1/fairseq
- Perfil de Yaroslav Getman: https://huggingface.co/GetmanY1
- Perfil de Tamas Grosz: https://huggingface.co/Grosy
