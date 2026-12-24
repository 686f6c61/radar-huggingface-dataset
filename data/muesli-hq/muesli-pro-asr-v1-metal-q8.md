# Muesli-HQ/muesli-pro-asr-v1-metal-q8

## Resumen

Muesli Pro ASR v1 (Metal 4 q8) es un paquete de pesos cuantizados en formato nativo Metal 4 para macOS 26 o superior sobre Apple Silicon. Se trata de un ajuste fino (fine-tuning) del modelo LFM3-Audio-2B, de unos 2.000 millones de parametros, orientado al reconocimiento automatico del habla (ASR) en ingles para dictado y limpieza de transcripciones ("dictation and cleanup"). Lo publica la organizacion Muesli-HQ en Hugging Face con pipeline `automatic-speech-recognition`.

El paquete destaca por su cuantizacion simetrica `int8` por fila (`q8`) con un archivo `weights.bin` alineado por paginas que permite ejecucion GPU con `mmap` sin copia, reduciendo el pico de memoria fisica a unos 505 MB frente a unos 2,5 GB en la version MLX. El codificador de audio se distribuye aparte en forma de Core ML (`AudioEncoder-fp16.mlmodelc`, `n96`) desde el repositorio `FluidInference/lfm3-audio-2b-coreml`.

Es relevante porque demuestra un despliegue de un modelo de audio de 2B parametros con huella de memoria muy reducida y rutas de inferencia exclusivamente nativas en Apple Silicon, lo que facilita aplicaciones de dictado local en Mac sin dependencias de CUDA ni de entornos Python pesados. El repositorio ocupa 1,8 GB, esta licenciado bajo LFM Open License v1.0 y se actualizo por ultima vez el 20 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | basada en LFM3-Audio-2B (familia de transformers de audio de Liquid AI); detalles internos de la arquitectura no disponibles |
| Parametros totales | aproximadamente 2.000 millones (segun la nomenclatura LFM3-Audio-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 simetrico por fila (`q8`) en `weights.bin`; codificador de audio en fp16 (Core ML) |
| Idiomas soportados | ingles (`en`) |
| Licencia | LFM Open License v1.0 (`lfm1.0`, etiqueta `license:other`) |
| Formato de pesos | bundle nativo Metal 4 (`weights.bin` con mmap); codificador de audio en Core ML (`AudioEncoder-fp16.mlmodelc`) |

## Arquitectura y entrenamiento

Muesli Pro ASR v1 toma como base el modelo LFM3-Audio-2B de aproximadamente 2.000 millones de parametros y lo ajusta con datos orientados a dictado en ingles. La model card menciona dos piezas: un backbone en pesos Metal `q8` y un codificador de audio separado en Core ML (`AudioEncoder-fp16.mlmodelc`, configuracion `n96`), que se ejecuta en paralelo en Apple Silicon. El QQ8 se implementa como cuantizacion simetrica por fila, con el archivo `weights.bin` alineado por paginas para que el driver Metal pueda mapear las paginas en GPU sin copiarlas a memoria intermedia.

El objetivo del ajuste fino es el reconocimiento de voz de pasada ("one-pass dictation"), es decir, transcripcion directa con limpieza de disfluencias y puntuacion, segun la entrada de blog enlazada. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se especifica la arquitectura interna del backbone (transformer, hibrida o MoE); no disponible.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles con un unico paso de transcripcion a texto.
- Limpieza de transcripciones: correccion de muletillas, puntuacion y normalizacion de dictado, segun la descripcion de "dictation and cleanup".
- Funcionamiento en modo "one-pass": el texto se produce sin un paso separado de refinado.
- Ejecucion local en Apple Silicon mediante Metal 4 con pesos `q8` optimizados para GPU.
- Uso con codificador de audio externo en Core ML (`AudioEncoder-fp16.mlmodelc`, `n96`).
- Multi-idioma: solo ingles.
- Tool calling, soporte de agentes, vision u otras modalidades: no disponibles en la documentacion.

## Casos de uso

- **Dictado de texto en macOS**: integrar el bundle en una aplicacion nativa para convertir voz en texto con limpieza y puntuacion en un unico paso, aprovechando que el pico de memoria ronda los 505 MB.
- **Notas y actas de reuniones en local**: transcribir grabaciones de reuniones en ingles sin enviar audio a servicios externos, reduciendo el consumo de memoria en Mac con Apple Silicon.
- **Accesibilidad y entrada por voz**: ofrecer un campo de dictado integrado en editores o terminales con latencia baja y sin dependencia de CUDA.
- **Subtitulado rapido de videos en ingles**: procesar clips individuales con un codificador Core ML optimizado y generar archivos de subtitulos en un pipeline de edicion en Mac.
- **Integracion en flujos de trabajo con macOS 26+**: incrustar el modelo en utilidades de linea de comandos o apps Swift que llamen al codificador Core ML y al bundle Metal directamente.
- **Prototipado de agentes de voz**: emplear el ASR como primera etapa de un pipeline local de voz a accion (transcribir, limpiar, interpretar intencion) en entornos donde el hardware es Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo enlaza a entradas de blog sobre comparativas MLX y Metal 4, pero no proporciona tablas numericas en el repositorio.

## Requisitos de hardware

- **VRAM/RAM estimada**: aproximadamente 505 MB de memoria fisica pico en Metal 4, frente a aproximadamente 2,5 GB en la version MLX equivalente; el codificador de audio Core ML en fp16 anade una carga adicional no cuantificada en la documentacion.
- **GPU compatibles**: Apple Silicon (familias M1 en adelante) con macOS 26+ y soporte de Metal 4.
- **GPU consumer**: si, disenado para Apple Silicon; no hay versiones para GPUs NVIDIA, AMD, TPU u otros aceleradores.
- **Opciones de despliegue**: ejecucion nativa Metal 4 mediante `mmap` sobre `weights.bin`; codificador de audio mediante Core ML (`AudioEncoder-fp16.mlmodelc`); no se documenta soporte para vLLM, llama.cpp, Ollama, TGI u otros servidores de inferencia.
- **Latencia y throughput**: no disponibles numericamente; la informacion solo ofrece la comparativa de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muesli Pro ASR v1 Metal 4 q8 | ~2B (LFM3-Audio-2B) | no disponible | sin benchmarks publicados | LFM Open License v1.0 | Hugging Face, solo Apple Silicon |
| LFM3-Audio-2B (base) | ~2B | no disponible | no disponible | no disponible en esta informacion | modelo base del que deriva |
| Version MLX de Muesli Pro ASR v1 | ~2B | no disponible | no disponible | LFM Open License v1.0 | mencionada en la model card (pico de memoria ~2,5 GB) |

No se dispone de datos de benchmarks ni de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay modelos multilingues ni traduccion.
- Requiere macOS 26+ y Apple Silicon; no es utilizable en Linux, Windows ni con GPUs NVIDIA.
- Depende de un codificador de audio Core ML externo (`FluidInference/lfm3-audio-2b-coreml`), lo que complica el despliegue en multiples plataformas.
- La licencia LFM Open License v1.0 puede imponer restricciones al uso comercial; conviene revisar el archivo `LICENSE` antes de desplegar.
- No se publican benchmarks de WER ni evaluaciones de robustez acustica, por lo que el rendimiento real en entornos ruidosos o con acentos no es verificable.
- No se documentan tasas de alucinacion ni comportamiento con audio de baja calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no existe validacion comunitaria.
- El codigo de version "v1" sugiere un estado inicial sin historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Muesli-HQ/muesli-pro-asr-v1-metal-q8
- Blog sobre benchmarks MLX y Metal 4: https://muesli.works/blog/metal-4-dictation-apple-silicon/
- Blog sobre el ajuste fino para dictado en un paso: https://muesli.works/blog/one-pass-dictation-mac/
- Codificador de audio Core ML: `FluidInference/lfm3-audio-2b-coreml` (referenciado en la model card)
