# GetmanY1/wav2vec2-base-ebranch-12l-fi-471k-finetuned

## Resumen

El modelo `GetmanY1/wav2vec2-base-ebranch-12l-fi-471k-finetuned` es un sistema de reconocimiento automático del habla (ASR) para finlandés desarrollado por Yaroslav Getman y colaboradores del grupo de investigación en tecnología del habla de la Universidad Aalto, en colaboración con el Instituto de Artes y Cultura de Finlandia. Se trata de un modelo wav2vec 2.0 Base cuyo encoder Transformer ha sido sustituido por un E-Branchformer de 12 capas, preentrenado de forma autosupervisada sobre 471.000 horas de audio finlandés y posteriormente ajustado con CTC para transcripción.

El modelo forma parte de una familia de modelos publicados junto al artículo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL", que explora el preentrenamiento a gran escala sobre audio de radiodifusión finlandés y compara arquitecturas (Transformer, Conformer y E-Branchformer) con presupuestos de parámetros equivalentes. Con 97,75 millones de parámetros, es un modelo compacto pensado para despliegue eficiente en producción.

Su relevancia radica en que demuestra que un E-Branchformer de 12 capas puede igualar o superar a arquitecturas más profundas en un idioma con recursos limitados como el finlandés, y en que libera tanto los pesos en formato `safetensors` como el checkpoint original de fairseq, lo que facilita la reproducibilidad. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 con encoder E-Branchformer (12 capas) |
| Parametros totales | 97.751.138 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; ventana efectiva condicionada por el encoder convolucional y la atencion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y checkpoint fairseq; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | finlandés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y `fairseq/checkpoint.pt` (fairseq) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura wav2vec 2.0, en la que un extractor convolucional de características procesa audio mono a 16 kHz y un encoder contextual genera representaciones. En este caso, el encoder Transformer original se ha reemplazado por un E-Branchformer de 12 capas con dimensión de modelo 576 y dimensión feed-forward 1280, lo que resulta en 98,4 millones de parámetros según la tabla del artículo (97,75 millones según los pesos publicados). El E-Branchformer combina atención global con conexiones de agregación de ramas, lo que permite capturar dependencias locales y globales con menos capas que un Transformer puro.

El preentrenamiento autosupervisado se realizó sobre 471.000 horas de audio finlandés procedente del Archivo de Radio y Televisión de la Agencia Finlandesa de Arte y Cultura (KUVI/KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandés y Lahjoita puhetta. El pipeline de filtrado incluyó detección de actividad de voz, deduplicación basada en transcripciones y filtrado por confianza ASR con umbral τ = −0,10 sobre un total de 2,1 millones de horas de audio bruto. El preentrenamiento se ejecutó durante 125.000 actualizaciones con learning rate 6e-4 sobre 512 GPUs.

El ajuste fino se realizó con CTC sobre 4.600 horas de habla transcrita (Parlamento finlandés y Lahjoita puhetta) durante 16.000 actualizaciones sobre 128 GPUs, congelando el encoder convolucional de características. El modelo emplea código de modelado personalizado para reproducir el encoder de fairseq, por lo que requiere `trust_remote_code=True` al cargarse con transformers.

## Capacidades

- Reconocimiento automático del habla (ASR) en finlandés con salida a nivel de carácter mediante CTC.
- Transcripción de audio mono a 16 kHz; requiere normalización previa externa (`do_normalize=False` en el processor).
- Manejo de habla espontánea y de radiodifusión, incluyendo dominios como parlamento, podcast y audio de archivo.
- Robustez ante audio del mundo real (emisiones de radio y televisión) gracias al filtrado por confianza ASR durante el preentrenamiento.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente acústico.
- No soporta visión, audio generativo ni modo thinking.
- Capacidad multilingüe limitada al finlandés; no se documenta transferencia a otros idiomas.

## Casos de uso

- Transcripción de archivos audiovisuales: el modelo está entrenado sobre audio de radiodifusión finlandés, por lo que es adecuado para digitalizar y transcribir fondos de archivo de radio y televisión con WER en torno al 22,9 % en el conjunto KAVI.
- Subtitulado automático de contenido finlandés: su tamaño compacto (98 M de parámetros) permite procesar horas de audio en CPU o GPU modesta, generando transcripciones alineadas a nivel de carácter que después pueden segmentarse para subtítulos.
- Análisis de sesiones parlamentarias: el ajuste fino incluye el corpus del Parlamento finlandés, lo que lo hace idóneo para transcribir debates políticos y generar actas buscables con WER cercano al 7,8–10,1 % en los conjuntos FP'16 y FP'20.
- Investigación en tecnologías del habla: sirve como baseline reproducible para comparar arquitecturas (Transformer, Conformer, E-Branchformer) en finlandés, con código y configuraciones publicados en el repositorio de aalto-speech.
- Asistentes de voz para finlandés: puede integrarse como módulo ASR en pipelines de asistentes conversacionales o de dictado, dado su bajo coste computacional y su licencia Apache 2.0.
- Accesibilidad y documentación: transcripción de reuniones, entrevistas o material educativo en finlandés para generar actas o subtítulos accesibles, con la ventaja de que el modelo puede ejecutarse en una sola GPU consumer.
- Preentrenamiento como base para otros dominios: al estar disponible el checkpoint de fairseq y el código de modelado, puede reutilizarse como inicialización para ajustes finos en dominios específicos (médico, legal) en finlandés.

## Benchmarks y rendimiento

Resultados de WER (%) en test de los modelos Base ajustados (Tabla III del artículo). LP = Lahjoita puhetta, FP = Parlamento finlandés, CV = Common Voice 16.1, KAVI = habla de radiodifusión real.

| Modelo | Params | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer, 12 capas (baseline previo, 158K h) | 95,0M | 22,27 | 10,92 | 8,42 | 10,61 | 13,27 | 27,45 |
| Transformer, 12 capas | 95,0M | 22,28 | 10,72 | 8,70 | 9,74 | 13,02 | 24,85 |
| Transformer, 18 capas | 95,1M | 21,33 | 10,64 | 8,66 | 8,99 | 12,71 | 23,91 |
| Conformer, 12 capas | 96,7M | 18,89 | 10,08 | 8,07 | 6,46 | 11,20 | 23,71 |
| Conformer, 17 capas | 96,5M | 18,50 | 9,83 | 7,94 | 5,69 | 10,56 | 22,71 |
| E-Branchformer, 12 capas (este modelo) | 98,4M | 19,14 | 10,10 | 7,80 | 6,91 | 11,53 | 22,89 |
| E-Branchformer, 17 capas | 96,6M | 18,80 | 9,54 | 7,85 | 6,19 | 11,09 | 22,44 |

El modelo obtiene el mejor resultado en FP'20 (7,80 %) y queda muy cerca del mejor en KAVI (22,89 % frente a 22,44 % del E-Branchformer de 17 capas), con solo 12 capas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 (98 M de parámetros × 4 bytes) más activaciones; en la práctica, menos de 2 GB para audios de duración moderada.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para transcripciones por lotes.
- Cabe en GPU consumer sin problema, incluso en GPUs integradas o en CPU con latencia aceptable para lotes pequeños.
- Opciones de despliegue: transformers con `AutoModelForCTC` y `trust_remote_code=True`; también puede cargarse con fairseq usando el checkpoint original. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a ASR CTC de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto/entrada | WER KAVI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E-Branchformer 12 capas (este modelo) | 98,4M | audio 16 kHz | 22,89 | Apache 2.0 | Hugging Face + fairseq |
| Conformer 17 capas (misma familia) | 96,5M | audio 16 kHz | 22,71 | Apache 2.0 | Hugging Face |
| E-Branchformer 17 capas (misma familia) | 96,6M | audio 16 kHz | 22,44 | Apache 2.0 | Hugging Face |
| Transformer 12 capas (baseline previo) | 95,0M | audio 16 kHz | 27,45 | Apache 2.0 | Hugging Face |

No se dispone de comparación con modelos ASR finlandeses de otros autores (por ejemplo, variantes de Whisper ajustadas a finlandés) en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo reconoce finlandés; no se ha evaluado su comportamiento en otros idiomas.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos no representados o solapamiento de hablantes; los WER publicados oscilan entre el 5,7 % y el 22,9 % según el dominio.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar el código antes de desplegarlo en producción.
- El processor se configura con `do_normalize=False`; si se aplica normalización externa incorrecta, el rendimiento puede degradarse.
- No incluye puntuación, capitalización ni marcas de tiempo; la salida CTC es a nivel de carácter y requiere postprocesado para aplicaciones finales.
- Sesgos conocidos: el entrenamiento se apoya en audio de radiodifusión y corpus parlamentarios finlandeses, lo que puede infrarrepresentar variedades dialectales, habla infantil o registros informales.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda citar el artículo y revisar los términos de los corpus de origen (KUVI/KAVI, VoxPopuli, Lahjoita puhetta) si se redistribuyen derivados.
- No se documentan resultados de robustez ante audio telefónico de banda estrecha ni ante muestras a frecuencias distintas de 16 kHz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-ebranch-12l-fi-471k-finetuned
- Modelo base (preentrenado): https://huggingface.co/GetmanY1/wav2vec2-base-ebranch-12l-fi-471k
- Artículo: https://arxiv.org/abs/2610.13102
- Repositorio de código y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Fork de fairseq: https://github.com/Getmany1/fairseq
- Perfil del autor: https://huggingface.co/GetmanY1
