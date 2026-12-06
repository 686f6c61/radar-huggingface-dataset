# mekpro/canary_en_261205_full_3e5

## Resumen

mekpro/canary_en_261205_full_3e5 es un ajuste fino (fine-tune) completo del modelo de reconocimiento automatico del habla (ASR) nvidia/canary-180m-flash, desarrollado por el usuario mekpro. Se trata de un modelo especializado en transcripcion de audio en ingles, entrenado durante una epoca completa sobre un corpus interno denominado stt_granary_fixed_261211_2500k, compuesto por 2.519.156 muestras que suman 12.372,79 horas de audio. El entrenamiento se realizo sobre una unica GPU NVIDIA A100-SXM4 de 40 GB.

El modelo parte de la arquitectura Canary de NVIDIA, un sistema ASR de tipo encoder-decoder basado en Conformer con atencion por producto escalar (SDPA) en encoder y decoder, y con aproximadamente 180 millones de parametros (la variante "flash" del modelo base). El ajuste incorpora optimizaciones de kernel propietarias del autor (kernel stack de 2,95x) que incluyen SDPA en BF16, una implementacion Triton de entropia cruzada suavizada fusionada y AdamW fusionado.

La relevancia de esta ficha es doble: por un lado, documenta un caso de fine-tune especializado en un dominio concreto de transcripcion; por otro, sirve como ejemplo de evaluacion incremental por checkpoints, con metricas CER y WER reportadas a lo largo de todo el entrenamiento sobre un conjunto de validacion propio (voxpopuli-en-eval, 625 muestras, 1,95 horas). La licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder Conformer (familia NVIDIA Canary), con SDPA en encoder y decoder |
| Parametros totales | Aproximadamente 180 M (heredados de nvidia/canary-180m-flash) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (modelo ASR; la ventana se define por duracion de audio, no por tokens de texto) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible en la informacion proporcionada (libreria NeMo; el repo ocupa 1,5 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de nvidia/canary-180m-flash, un sistema ASR de la familia Canary de NVIDIA que combina un encoder y un decoder de tipo Conformer. El autor reporta el uso de un "kernel stack optimizado 2,95x" que incluye SDPA en BF16 tanto en encoder como en decoder, una implementacion Triton de entropia cruzada suavizada fusionada y AdamW fusionado. El entrenamiento se ejecuto en una sola NVIDIA A100-SXM4 de 40 GB con precision mixta BF16.

La configuracion de entrenamiento fue: una epoca completa sobre los 504 shards del dataset stt_granary_fixed_261211_2500k (2.519.156 muestras, 12.372,79 horas), con batch_duration de 1200 segundos y acumulacion de gradiente de 2 (2400 segundos efectivos por paso). Se uso el optimizador AdamW con lr=3e-5, 500 pasos de warmup, decaimiento coseno hasta 1e-6, weight_decay=0.1 y grad_clip=1.0. El entrenamiento alcanzo 19.324 pasos de optimizador en la epoca completa. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo esperable en un modelo ASR.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles: transcripcion de audio a texto.
- Generacion de transcripciones con y sin puntuacion y capitalizacion (el autor reporta metricas separadas PnC-raw, PnC-norm y NoPnC).
- Especializacion en el dominio del corpus de entrenamiento stt_granary_fixed_261211_2500k (12.372 horas de audio).
- No se documentan en la informacion disponible capacidades de traduccion, diarizacion, deteccion de idioma, tool calling ni razonamiento multi-paso.
- No se documentan capacidades multimodales mas alla del audio de entrada.

## Casos de uso

- Transcripcion por lotes de audio en ingles: el modelo puede procesar grandes volumenes de grabaciones (reuniones, llamadas, podcasts) gracias a su tamano reducido de 180 M de parametros, que permite alta concurrencia en una sola GPU.
- Subtitulado automatico de contenido audiovisual: la salida con puntuacion y capitalizacion (PnC) reportada por el autor facilita la generacion directa de subtitulos legibles sin post-procesado adicional.
- Voice analytics y mineria de llamadas: transcripcion de conversaciones de atencion al cliente para su posterior analisis de sentimiento, deteccion de temas o cumplimiento normativo.
- Asistentes de voz y dictado: integracion en aplicaciones de dictado o asistentes conversacionales en ingles, donde el bajo coste de inferencia del modelo de 180 M es determinante.
- Generacion de datasets etiquetados: uso del modelo como etiquetador automatico de audio no transcrito para ampliar corpus de entrenamiento de otros sistemas.
- Investigacion en ASR: el modelo y su progresion de checkpoints publicada (10 chunks con metricas CER/WER) sirven como referencia para estudiar el efecto del numero de pasos de entrenamiento en la calidad de transcripcion.
- Despliegue en entornos con recursos limitados: al tratarse de un modelo de 180 M, puede ejecutarse en GPUs de consumo y en CPUs con cuantizacion, aunque la informacion sobre cuantizacion no esta disponible.

## Benchmarks y rendimiento

El autor publica la progresion de metricas sobre el conjunto de validacion mekpro/voxpopuli-en-eval (625 muestras, 1,95 horas). Se muestran el baseline y los checkpoints mas relevantes:

| Checkpoint | Opt step | PnC-raw CER | PnC-raw WER | PnC-norm CER | PnC-norm WER | NoPnC CER | NoPnC WER |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline (nvidia/canary-180m-flash) | 0 | 3,932 % | 10,066 % | 3,012 % | 5,971 % | 2,772 % | 5,660 % |
| chunk_01_of_10 (250k) | 1918 | 3,002 % | 9,722 % | 1,769 % | 3,963 % | 1,697 % | 3,808 % |
| chunk_02_of_10 (500k) | 3836 | 2,956 % | 9,734 % | 1,687 % | 3,831 % | 1,653 % | 3,704 % |
| chunk_05_of_10 (1250k) | 9589 | 3,018 % | 9,934 % | 1,713 % | 3,894 % | 1,658 % | 3,791 % |
| chunk_10_of_10 (2519k) | 19324 | 3,089 % | 10,026 % | 1,783 % | 3,986 % | 1,715 % | 3,929 % |

El mejor resultado en PnC-norm WER se obtiene en el checkpoint chunk_02_of_10 (500k muestras, paso 3836) con 3,831 %, frente al 5,971 % del baseline. A partir de ahi las metricas se estabilizan e incluso empeoran ligeramente, lo que sugiere un posible sobreajuste al corpus de entrenamiento en las ultimas fases. No se han publicado resultados en benchmarks publicos estandar (LibriSpeech, Common Voice, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 180 M en BF16 se estima en torno a 0,4-0,6 GB de pesos, mas memoria para activaciones y buffers de audio.
- GPU recomendadas: el autor entreno en una NVIDIA A100-SXM4 de 40 GB, pero para inferencia es sobredimensionada; cualquier GPU moderna con al menos 2-4 GB de VRAM es suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer reciente (RTX 3060, 4060, 4090, etc.) e incluso en iGPU o CPU con cuantizacion.
- Opciones de despliegue: la libreria indicada es NeMo (NVIDIA). No se documentan en la informacion disponible integraciones con vLLM, llama.cpp, Ollama o TGI (habitualmente orientadas a LLMs, no a ASR).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mekpro/canary_en_261205_full_3e5 | ~180 M | No disponible (ASR) | en | CC-BY-4.0 | Hugging Face |
| nvidia/canary-180m-flash (base) | ~180 M | No disponible (ASR) | en (multilingue en variantes superiores) | CC-BY-4.0 | Hugging Face |
| Whisper small (OpenAI) | ~244 M | Ventana de 30 s | Multilingue | MIT | Hugging Face / OpenAI |
| Whisper base (OpenAI) | ~74 M | Ventana de 30 s | Multilingue | MIT | Hugging Face / OpenAI |

La comparacion con Whisper es orientativa: la informacion disponible no incluye resultados de este fine-tune en benchmarks publicos que permitan una comparacion directa y rigurosa con Whisper u otros sistemas ASR.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en ingles: no soporta otros idiomas segun la informacion disponible.
- Riesgo de sobreajuste al corpus de entrenamiento: las metricas de validacion empeoran ligeramente a partir del checkpoint chunk_02_of_10, lo que sugiere que la epoca completa puede no ser optima para dominios distintos al corpus de entrenamiento.
- El conjunto de validacion (voxpopuli-en-eval, 625 muestras) es pequeno y de un dominio concreto, por lo que las metricas reportadas pueden no generalizar a otros tipos de audio (acentos, ruido, jerga tecnica).
- Riesgo de alucinacion en transcripcion: como todo modelo ASR, puede generar texto plausible no presente en el audio, especialmente en segmentos ruidosos o con silencios.
- Sesgos: no se documentan analisis de sesgo por acento, genero, edad o procedencia; el corpus de entrenamiento no esta descrito en detalle.
- Licencia CC-BY-4.0: permite uso comercial con atribucion al autor y a NVIDIA como autor del modelo base; conviene revisar los terminos del modelo base nvidia/canary-180m-flash por si anaden condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente por parte de la comunidad.
- No se documentan en la informacion disponible los formatos de pesos ni opciones de cuantizacion, lo que puede complicar el despliegue fuera del ecosistema NeMo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mekpro/canary_en_261205_full_3e5
- Modelo base: https://huggingface.co/nvidia/canary-180m-flash
- Conjunto de evaluacion: https://huggingface.co/mekpro/voxpopuli-en-eval
- Documentacion de NVIDIA NeMo (framework de despliegue): https://github.com/NVIDIA/NeMo
- Dataset VoxPopuli (origen del conjunto de validacion): https://github.com/facebookresearch/voxpopuli
