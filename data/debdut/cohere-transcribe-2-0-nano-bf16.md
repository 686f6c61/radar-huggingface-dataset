# debdut/cohere-transcribe-2.0-nano-bf16

## Resumen

`debdut/cohere-transcribe-2.0-nano-bf16` es una conversión a formato MLX en precisión bfloat16 del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, desarrollado por Cohere Labs. El modelo original está orientado a transcripción multilingüe de audio y esta variante empaqueta los pesos en `safetensors` para su ejecución sobre Apple Silicon mediante el framework MLX.

El modelo cubre 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi y zh) más detección automática de idioma (`unklang`), y ofrece dos modos de transcripción: `verbatim` (conserva muletillas y disfluencias) y `clean` (elimina ruido conversacional). Soporta streaming de tokens, troceado de audio en segmentos de 35 s con solapamiento de 5 s y condicionamiento mediante prompt de contexto.

Con 442.463.232 parámetros y un tamaño en disco de 885 MB, es un modelo compacto que prioriza eficiencia en inferencia local: el autor reporta un RTFx de 94,4x y un pico de memoria Metal de 1299,7 MB en su evaluación de 36 muestras sobre 14 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de pipeline `cohere_asr_v2`; modelo de reconocimiento del habla) |
| Parametros totales | 442.463.232 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana de audio de 35 s con solapamiento de 5 s) |
| Tipos de cuantizacion | bfloat16 (bf16) en formato MLX |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (+ deteccion automatica `unklang`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (conversion MLX, bfloat16) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de encoder/decoder, mecanismo de atención o estrategia de entrenamiento). La etiqueta de pipeline del Hub es `cohere_asr_v2`, lo que indica que se trata de un modelo de reconocimiento automático del habla de la segunda generación de Cohere. El repositorio es una conversión de pesos a MLX en bfloat16 del modelo original `CohereLabs/cohere-transcribe-2.0-nano`, no un entrenamiento nuevo.

Los datos de entrenamiento (número de tokens de audio, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. Como innovaciones funcionales destacables, la model card menciona el troceado de audio en ventanas de 35 s con 5 s de solapamiento, el streaming de tokens durante la decodificación, el condicionamiento mediante prompt de contexto y la detección automática de idioma.

## Capacidades

- Transcripción de voz a texto en 14 idiomas con detección automática de idioma (`unklang`) o selección explícita mediante `--lang <code>`.
- Dos modos de transcripción: `verbatim` (por defecto, conserva muletillas y disfluencias) y `clean` (elimina ruido conversacional).
- Streaming de tokens de salida (`--stream`), adecuado para transcripción en tiempo real.
- Procesamiento de audio largo mediante troceado en segmentos de 35 s con solapamiento de 5 s.
- Condicionamiento con prompt de contexto (`--context`) para sesgar la transcripción hacia vocabulario o dominio específico.
- Ejecución local sobre Apple Silicon mediante MLX, con carga rápida (0,08 s reportados) y bajo consumo de memoria Metal (1299,7 MB de pico).
- No se mencionan capacidades de visión, tool calling, agentes ni razonamiento multi-paso; el modelo es exclusivamente de ASR.

## Casos de uso

- Transcripción de reuniones y llamadas en tiempo real: el streaming de tokens y el troceado de audio de 35 s con solapamiento permiten emitir texto conforme llega el audio, con continuidad en los límites de segmento.
- Subtitulado multilingüe de vídeo: con 14 idiomas y detección automática, el modelo puede generar subtítulos en el idioma detectado sin configuración previa, y el modo `clean` reduce muletillas en el resultado final.
- Dictado local en macOS sobre Apple Silicon: al ejecutarse con MLX y un pico de memoria Metal de 1299,7 MB, cabe en portátiles con GPU integrada de Apple y permite dictado sin conexión.
- Limpieza de transcripciones de entrevistas y podcasts: el modo `verbatim` conserva el texto fiel para análisis lingüístico y el modo `clean` produce una versión legible para publicación.
- Transcripción condicionada por dominio: el prompt de contexto (`--context`) permite sesgar el reconocimiento hacia jerga técnica, nombres propios o vocabulario de un sector concreto.
- Procesado por lotes de archivos de audio: con un RTFx reportado de 94,4x, el modelo puede transcribir horas de audio en minutos en un equipo local, útil para archivado o indexación de grabaciones.
- Integración en pipelines de accesibilidad: generación de transcripciones para contenido de audio en aplicaciones de accesibilidad, con soporte para 14 idiomas y detección automática.

## Benchmarks y rendimiento

El autor reporta una evaluación sobre 36 muestras en 14 idiomas con las siguientes métricas globales:

| Metrica | Valor |
|---|---|
| WER global | 1,26 % |
| CER global | 0,27 % |
| RTFx | 94,4x |
| Tiempo de carga | 0,08 s |
| Pico de memoria Metal | 1299,7 MB |
| Tamano en disco (`model.safetensors`) | 885,0 MB |

Desglose por idioma (WER % / CER %):

| ar | de | el | en | es | fr | it | ja | ko | nl | pl | pt | vi | zh |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 3,7/0,8 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 0,0/0,0 | 57,1/4,5 |

Advertencia: la evaluación es de solo 36 muestras en total, por lo que los valores de 0,0 % en la mayoría de idiomas reflejan un conjunto de test muy pequeño y no deben interpretarse como rendimiento perfecto. El chino (`zh`) muestra un WER de 57,1 % con CER de 4,5 %, lo que sugiere que la métrica de WER por palabras no es adecuada para idiomas sin separación de palabras y que el CER es la referencia más fiable en ese caso.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: alrededor de 1,3 GB de pico en Metal según el autor (1299,7 MB), con pesos de 885 MB en disco.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), al ser una conversión MLX. No se indica soporte para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; el pico de memoria de ~1,3 GB es inferior a la memoria unificada de cualquier configuración base.
- Opciones de despliegue: MLX mediante el script `infer_mlx.py` y la clase `CohereAsrV2MLX` del paquete `cohere_mlx_infer`; descarga con `hf download` (la model card muestra un ejemplo con endpoint local). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 94,4x reportado por el autor, es decir, aproximadamente 94 segundos de audio transcritos por segundo de cómputo en su entorno de evaluación; tiempo de carga de 0,08 s.

## Comparativa con modelos similares

No se han publicado en la información disponible datos comparativos con otros modelos ASR (por ejemplo, Whisper o Parakeet). Los únicos datos propios son las métricas de la sección anterior. Como referencia estructural, el modelo original `CohereLabs/cohere-transcribe-2.0-nano` sería el comparable directo, pero no se dispone de sus especificaciones en la información proporcionada.

## Limitaciones y advertencias

- La evaluación reportada es de solo 36 muestras en 14 idiomas; los WER de 0,0 % en la mayoría de idiomas no son estadísticamente significativos y probablemente no se generalizan a audio real con ruido, acentos o solapamiento de hablantes.
- El WER de 57,1 % en chino indica que la métrica de palabras no es apropiada para ese idioma; conviene usar CER (4,5 %) como referencia.
- La licencia no está disponible en la información proporcionada; antes de uso comercial es necesario consultar la licencia del modelo original `CohereLabs/cohere-transcribe-2.0-nano`.
- La conversión está empaquetada para MLX, por lo que su uso está restringido a hardware Apple Silicon; no se indica compatibilidad con CUDA ni con otros runtimes.
- No se detalla la arquitectura ni los datos de entrenamiento, lo que dificulta evaluar sesgos, cobertura de acentos o robustez ante dominios específicos.
- El condicionamiento por contexto (`--context`) y el modo `clean` pueden introducir modificaciones en la transcripción; para usos legales o periciales conviene usar el modo `verbatim`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-18; es una conversión reciente y sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/cohere-transcribe-2.0-nano-bf16
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
