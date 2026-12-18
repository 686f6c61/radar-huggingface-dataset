# debdut/visai-openspeech-offline-flash-preview-fp16

## Resumen

VISAI OpenSpeech Offline Flash Preview (MLX FP16) es una conversión a MLX en precisión FP16 del modelo de reconocimiento automático de voz (ASR) VISAI-AI/visai-openspeech-offline-flash-preview, desarrollado originalmente por VISAI-AI y convertido por el usuario debdut. Se trata de un modelo FastConformer con cabeza CTC orientado a transcripción offline multilingüe en tailandés, inglés y chino, con 263,36 millones de parámetros y un vocabulario SentencePiece de 21.885 tokens.

La relevancia de esta versión concreta radica en su formato MLX, que permite ejecutar inferencia optimizada sobre hardware Apple Silicon sin cuantización adicional (FP16 puro), manteniendo intactas las capacidades del modelo original: marcas de tiempo a resolución de 80 ms, frontend mel Slaney con pre-énfasis y soporte para tres idiomas con alfabetos distintos. El repositorio ocupa aproximadamente 0,5 GB y el archivo `model.safetensors` pesa 528,06 MB.

El modelo está pensado para pipelines de transcripción offline donde se prioriza el rendimiento (RTFx) y la portabilidad en equipos locales con chips Apple, y se distribuye bajo licencia CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + CTC (subsampling-8) |
| Parametros totales | 263.364.872 (263,36 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana dependiente del audio de entrada) |
| Tipos de cuantizacion | FP16 sin cuantizar (conversion MLX); no se documentan otras variantes en este repo |
| Idiomas soportados | tailandes (th), ingles (en), chino (zh) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (MLX, FP16); tamano `model.safetensors` 528,06 MB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer, una variante de Conformer con subsampling de factor 8 que reduce la secuencia de entrada y permite obtener marcas de tiempo de tokens a resolución de 80 ms. La cabeza de salida es CTC (Connectionist Temporal Classification), lo que simplifica el decodificado y favorece la inferencia offline de baja latencia. El vocabulario es SentencePiece con 21.885 tokens (`text0=888`, `blank=0`), compartido entre los tres idiomas.

El frontend de audio es un extractor mel Slaney con pre-énfasis (`preemph=0.97`), frecuencia de muestreo de 16 kHz, `n_fft=512`, `win_length=400`, `hop_length=160` y 80 bandas mel. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente a ASR CTC). La innovacion destacable de esta conversion es la preservacion exacta del frontend y del esquema de timestamps del modelo original, junto con una implementacion autocontenida en `infer_mlx.py` con API `Model.load(...)` y `m.transcribe(wav)`.

## Capacidades

- Reconocimiento automatico de voz offline en tailandes, ingles y chino con un unico modelo y vocabulario compartido.
- Generacion de marcas de tiempo por token a resolucion de 80 ms, devueltas en segundos en el campo `tokens` junto con el texto completo.
- Decodificacion CTC sin necesidad de modelo de lenguaje externo en el pipeline basico.
- Procesamiento de audio a 16 kHz con frontend mel Slaney y pre-énfasis integrados.
- Ejecucion local en Apple Silicon mediante MLX, con carga rapida del modelo (0,107 s segun la model card).
- API Python sencilla (`Model.load`, `transcribe`) y CLI (`infer_mlx.py`).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y notas de voz en dispositivos Apple: el modelo se ejecuta en local via MLX con carga en ~0,1 s y RTFx superior a 80x, lo que permite transcribir grabaciones largas en tiempo muy inferior al real sin enviar audio a la nube.
- Subtitulado con marcas de tiempo: la salida por token a 80 ms permite generar subtitulos sincronizados (SRT/VTT) directamente desde `res["tokens"]`, util para contenido en tailandes, ingles o chino.
- Archivado y busqueda de audio historico: transcripcion offline de grabaciones en los tres idiomas para indexar y buscar por texto, aprovechando que no requiere conexion.
- Atencion al cliente multilingue en el sudeste asiatico: transcripcion de llamadas o mensajes de voz en tailandes e ingles para alimentar sistemas de analitica o resumen posterior.
- Pipelines de accesibilidad: conversion de voz a texto en tiempo casi real en portatiles con chip Apple para personas con discapacidad auditiva, con latencia baja gracias al RTFx elevado.
- Procesamiento por lotes en servidores con hardware Apple: transcripcion masiva de corpus de audio en tailandes, ingles y chino para entrenamiento de otros modelos o analisis de datos, con throughput de ~86x en tiempo real.

## Benchmarks y rendimiento

La model card reporta resultados sobre 8 muestras de FLEURS por idioma (8 en, 8 th, 8 zh):

| Metrica | Global | en | th | zh |
|---|---|---|---|---|
| Tiempo de carga | 0,107 s | - | - | - |
| RTFx | 86,27x | 72,02x | 80,57x | 105,41x |
| WER | 35,16% | 10,26% | - | - |
| CER | 9,55% | 5,24% | 7,38% | 27,11% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 0,5 GB para los pesos FP16, mas el overhead de activaciones y del runtime MLX (del orden de 1 a 2 GB en total en funcion de la duracion del audio).
- GPU recomendadas: chips Apple Silicon (serie M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX; el modelo esta disenado especificamente para este ecosistema.
- Cabe en equipos consumer con Apple Silicon de gama base; no esta orientado a GPU NVIDIA en este formato (seria necesario reconvertir a otro runtime).
- Opciones de despliegue: MLX (libreria nativa), script `infer_mlx.py` incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput: RTFx global de 86,27x segun la model card, con carga del modelo en 0,107 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/idiomas | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VISAI OpenSpeech Offline Flash Preview (MLX FP16) | 263,36 M | th, en, zh; timestamps 80 ms | RTFx 86,27x; WER en 10,26%; CER th 7,38%, zh 27,11% | CC BY-SA 4.0 | Hugging Face (repo debdut) |
| Whisper (large-v3) | ~1.550 M | ~99 idiomas | no disponible en esta informacion | MIT | Hugging Face / OpenAI |
| Whisper (small) | ~244 M | ~99 idiomas | no disponible en esta informacion | MIT | Hugging Face / OpenAI |
| wav2vec2 / MMS | variable | multilingue (MMS) | no disponible en esta informacion | variable (MIT/Apache segun variante) | Hugging Face |

La comparativa se ofrece a nivel de categoria (ASR multilingue) con datos de parametros y licencia; no se dispone de cifras de rendimiento de los modelos alternativos en la informacion proporcionada, por lo que no se comparan numericamente.

## Limitaciones y advertencias

- El CER en chino es notablemente alto (27,11%) frente a tailandes (7,38%) e ingles (5,24% CER / 10,26% WER), lo que sugiere menor precision en chino.
- El tamano de la evaluacion es reducido (8 muestras por idioma en FLEURS), por lo que las cifras pueden no ser representativas de dominios reales.
- Riesgo de alucinacion y errores en audio ruidoso o con acentos no cubiertos por el entrenamiento; no se documenta robustez frente a ruido.
- El modelo solo cubre tailandes, ingles y chino; no soporta otros idiomas.
- Licencia CC BY-SA 4.0: permite uso comercial pero exige atribucion y compartir obra derivada bajo la misma licencia, lo que puede ser restrictivo en productos propietarios.
- Formato MLX: requiere hardware Apple Silicon; no es directamente desplegable en GPU NVIDIA sin reconversion.
- No se documentan mecanismos de puntuacion, normalizacion de texto ni modelo de lenguaje para corregir errores CTC.
- No hay informacion sobre sesgos demograficos o de dominio del modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/debdut/visai-openspeech-offline-flash-preview-fp16
- Modelo original: https://huggingface.co/VISAI-AI/visai-openspeech-offline-flash-preview
- Libreria MLX: https://github.com/ml-explore/mlx
- No se encontraron papers, blogs ni demos adicionales en la informacion proporcionada.
