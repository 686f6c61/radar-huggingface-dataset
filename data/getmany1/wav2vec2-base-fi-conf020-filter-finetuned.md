# GetmanY1/wav2vec2-base-fi-conf020-filter-finetuned

## Resumen

`GetmanY1/wav2vec2-base-fi-conf020-filter-finetuned` es un modelo de reconocimiento automatico del habla (ASR) para finlandes, desarrollado por Yaroslav Getman y colaboradores del grupo de investigacion en voz de la Universidad de Aalto (autores: Getman, Grosz, Lehtonen y Kurimo). Se trata de un checkpoint de wav2vec 2.0 Base (12 capas, 95M parametros) preentrenado sobre un vasto archivo de audio de television y radio finlandesas y posteriormente ajustado con CTC para transcripcion.

El modelo no es un lanzamiento de proposito general, sino una pieza de un ablation study sobre tecnicas de filtrado de datos. Concretamente, este checkpoint corresponde al filtro por confianza de ASR con umbral tau = -0.20, que retiene el 72% de los datos deduplicados (640K horas). Forma parte de la Figura 1 del articulo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL" (arXiv:2610.13102), que analiza como el filtrado de datos afecta al rendimiento final del modelo.

Su relevancia es principalmente metodologica: permite a investigadores comparar el impacto de distintos umbrales de filtrado sobre el WER final. El autor recomienda explicitamente usar los modelos principales del articulo para aplicaciones reales, y reservar este checkpoint para comparaciones dentro del ablation. La licencia Apache 2.0 facilita su reutilizacion, pero su alcance practico esta acotado al finlandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 Base (transformer CNN + encoder, preentrenamiento auto-supervisado) |
| Parametros totales | 94.397.858 (aproximadamente 95M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; ventana dependiente del encoder convolucional) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precision original) |
| Idiomas soportados | finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y checkpoint original en fairseq (`fairseq/checkpoint.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec 2.0 Base: un encoder convolucional que transforma audio mono a 16 kHz en representaciones latentes, seguido de un transformer de 12 capas con dimension de modelo 768 y dimension de feed-forward 3072. El preentrenamiento es auto-supervisado (objetivo contrastivo tipo wav2vec 2.0) sobre 640K horas de audio tras aplicar el filtro de confianza de ASR con umbral tau = -0.20, que retiene el 72% de los datos deduplicados. Las fuentes de audio incluyen el archivo de radio y television de la Agencia Finlandesa de Arte y Cultura (KUVI/KAVI), los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandes y Lahjoita puhetta. Todo el material paso por deteccion de actividad vocal (VAD) y deduplicacion basada en transcripciones antes del filtrado.

El preentrenamiento se ejecuto durante 125K actualizaciones con learning rate 6e-4, sobre 512 GPUs y aproximadamente 3 minutos de audio por GPU. Posteriormente, el modelo se ajusto con CTC sobre 4.6K horas de habla transcrita (Parlamento finlandes y Lahjoita puhetta) durante 16K actualizaciones, congelando el encoder convolucional de caracteristicas. La entrada es audio mono a 16 kHz con `do_normalize=False`. El codigo y las configuraciones estan en el repositorio `aalto-speech/large-scale-monolingual-speech-foundation-models`.

## Capacidades

- Reconocimiento automatico del habla (ASR) en finlandes mediante decodificacion CTC.
- Transcripcion de audio mono a 16 kHz con normalizacion desactivada.
- Manejo de audio de dominio amplio (television, radio, parlamento, donaciones de voz) gracias a la diversidad del preentrenamiento.
- Inferencia via `transformers` con `Wav2Vec2ForCTC` y `Wav2Vec2Processor`.
- Carga del checkpoint original en fairseq con diccionario de caracteres en `fairseq/dict.ltr.txt`.
- No soporta tool calling, function calling, agentes, vision, audio multimodal ni modo de razonamiento extendido.
- Capacidad multilingue limitada exclusivamente al finlandes.

## Casos de uso

- Investigacion en filtrado de datos para SSL de voz: este checkpoint sirve como punto de comparacion dentro del ablation de umbrales de confianza (tau de -0.30 a -0.10), permitiendo medir el impacto del filtrado sobre el WER final.
- Transcripcion de archivos de television y radio finlandeses: el modelo fue preentrenado sobre el archivo KUVI/KAVI, por lo que su dominio se alinea con material broadcast; util para digitalizar y buscar en archivos audiovisuales.
- Subtitulado automatico de contenido en finlandes: la arquitectura CTC permite generar transcripciones alineadas a nivel de caracter, adecuadas para subtitulos con timestamps tras postprocesado.
- Analisis de sesiones parlamentarias: el ajuste fino incluyo el corpus del Parlamento finlandes, lo que lo hace apropiado para transcribir debates politicos y actas.
- Prototipado de pipelines ASR en investigacion: su tamano de 95M parametros y licencia Apache 2.0 permiten integrarlo en experimentos academicos sin coste de licencia.
- Baseline para modelos finlandeses de mayor escala: util como referencia de rendimiento en comparaciones con los modelos principales del articulo (coleccion `wav2vec2-fi-471k`).
- Reproducibilidad de resultados: al publicarse el checkpoint original en fairseq y las configuraciones, permite reproducir las cifras de la Figura 1 del paper.

## Benchmarks y rendimiento

Resultados de WER (%) en validacion tras el ajuste fino sobre 4.6K horas, tal como figuran en la Figura 1 del articulo. LP = Lahjoita puhetta, FP = Parlamento finlandes, CV = Common Voice.

| Filtro de preentrenamiento | Retenido | LP | FP | CV | FLEURS |
|---|---|---|---|---|---|
| Ninguno (VAD + deduplicacion) | 100% | 22.57 | 16.19 | 14.59 | 13.65 |
| Identificacion de idioma | 73% | 20.49 | 15.49 | 12.24 | 12.45 |
| Confianza, tau = -0.30 | 78% | 21.52 | 18.75 | 12.92 | 13.00 |
| Confianza, tau = -0.25 | 76% | 20.50 | 15.14 | 12.70 | 12.59 |
| **Confianza, tau = -0.20 (este modelo)** | **72%** | **20.00** | **15.37** | **12.00** | **12.64** |
| Confianza, tau = -0.15 | 66% | 19.94 | 14.89 | 11.78 | 11.81 |
| Confianza, tau = -0.10 | 53% | 19.92 | 14.34 | 11.70 | 11.67 |

Este checkpoint obtiene WER de 20.00 (LP), 15.37 (FP), 12.00 (CV) y 12.64 (FLEURS). Los mejores resultados del ablation corresponden a tau = -0.10, con un coste de solo el 53% de los datos retenidos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.4 GB en fp32 para los 95M parametros, mas overhead de activaciones; en la practica menos de 2 GB para audio de duracion tipica.
- GPU recomendadas: cualquier GPU moderna es suficiente; A100/H100 no son necesarias. Una RTX 3090/4090 o incluso una GTX 1660 permiten inferencia holgada.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas; tambien en CPU para audio de duracion moderada.
- Opciones de despliegue: `transformers` (PyTorch), fairseq (checkpoint original), y potencialmente ONNX Runtime o TorchScript para produccion; no hay pesos GGUF publicados para llama.cpp/Ollama (no aplica a ASR de todos modos).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER CV (fi) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (wav2vec2-base-fi-conf020) | 95M | no disponible | 12.00 | Apache 2.0 | Hugging Face |
| Modelos principales del paper (wav2vec2-fi-471k) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (coleccion) |
| Filtro tau = -0.10 (mismo ablation) | 95M | no disponible | 11.70 | Apache 2.0 | Hugging Face |

Los modelos comparables mas directos son los demas checkpoints del mismo ablation y los modelos principales del articulo. No se dispone de datos de benchmarks de modelos externos (por ejemplo, Whisper para finlandes) en la informacion proporcionada, por lo que no se incluyen comparaciones adicionales.

## Limitaciones y advertencias

- Modelo de proposito limitado: el autor recomienda usar los modelos principales del paper para uso general; este checkpoint existe para comparacion dentro del ablation.
- Solo finlandes: no soporta otros idiomas.
- Riesgo de alucinacion y errores de transcripcion: como todo ASR, puede producir sustituciones, omisiones e inserciones, especialmente en audio ruidoso o con acentos no representados.
- Sesgos de dominio: el preentrenamiento se basa en archivos de television, radio y parlamento finlandeses, lo que puede sesgar el rendimiento hacia habla formal o de estudio y degradarse en dominios muy distintos (conversacional, telefonico, dialectal).
- Requiere audio mono a 16 kHz y `do_normalize=False`; un preprocesado incorrecto degrada los resultados.
- Sin soporte de cuantizacion documentada: no hay pesos GGUF ni instrucciones de cuantizacion publicadas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no garantiza idoneidad para produccion; conviene validar en el dominio objetivo.
- Modelo de 2026 con pocas descargas (49) y cero likes: ecosistema de soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-fi-conf020-filter-finetuned
- Modelo base: https://huggingface.co/GetmanY1/wav2vec2-base-fi-conf020-filter
- Coleccion de modelos principales: https://huggingface.co/collections/GetmanY1/wav2vec2-fi-471k
- Paper: https://arxiv.org/abs/2610.13102
- Repositorio de codigo y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
