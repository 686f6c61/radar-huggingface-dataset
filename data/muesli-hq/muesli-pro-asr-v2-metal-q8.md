# Muesli-HQ/muesli-pro-asr-v2-metal-q8

## Resumen

Muesli Pro ASR v2 (Metal 4 q8) es un paquete de pesos cuantizados en int8 para ejecucion nativa con Metal 4 en Apple Silicon, derivado de Muesli Pro ASR v2, un modelo de reconocimiento automatico del habla basado en un decodificador LFM3-Audio-2B afinado para dictado en ingles con limpieza de texto en una sola pasada. Lo publica Muesli-HQ bajo la licencia LFM Open License v1.0 (identificador `lfm1.0`).

El modelo esta disenado especificamente para macOS 26 o superior sobre chips de Apple, con pesos alineados a pagina (`weights.bin`, 1,73 GB) que permiten ejecucion GPU con `mmap` sin copia y un pico de RAM fisica de aproximadamente 505 MB. Es compatible al 100 % con el `AudioEncoder-fp16.mlmodelc` ya distribuido, manteniendo congelados tanto el `audio_encoder` como el `audio_projector`.

Su relevancia radica en que ofrece una alternativa de inferencia local y de baja huella de memoria para transcripcion de voz en ingles en equipos Apple, con mejoras medibles de WER respecto a la version v1 en conjuntos de evaluacion con ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only basado en LFM3-Audio-2B (fine-tune para ASR) |
| Parametros totales | No disponible (el nombre indica 2B en el backbone; no se detalla el recuento exacto) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 simetrico por fila (`q8`), pesos alineados a pagina |
| Idiomas soportados | Ingles (`en`) |
| Licencia | LFM Open License v1.0 (`lfm1.0`, etiquetada como `other`) |
| Formato de pesos | `weights.bin` (1,73 GB) para Metal 4; audio encoder en `AudioEncoder-fp16.mlmodelc` (Core ML) |

## Arquitectura y entrenamiento

El modelo es un fine-tune decoder-only de LFM3-Audio-2B orientado a reconocimiento automatico del habla, con un encoder de audio y un proyector de audio que permanecen congelados y se comparten con el paquete `FluidInference/lfm3-audio-2b-coreml` (`AudioEncoder-fp16.mlmodelc`, `n96`). La parte decodificadora es la que se cuantiza a int8 en este bundle, lo que reduce el peso a 1,73 GB y permite ejecucion zero-copy mediante `mmap` sobre GPU Metal.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el formato de pesos page-aligned para Metal 4 y la cuantizacion int8 simetrica por fila, que mantiene el pico de RAM fisica en torno a 505 MB y permite ejecucion local en macOS 26+ sobre Apple Silicon.

## Capacidades

- Reconocimiento automatico del habla en ingles en una sola pasada (dictado y limpieza de texto).
- Transcripcion de audio con el encoder congelado `AudioEncoder-fp16.mlmodelc` (`n96`).
- Ejecucion nativa en GPU Metal 4 sobre Apple Silicon con carga zero-copy mediante `mmap`.
- Compatibilidad total con el `audio_encoder` y `audio_projector` ya distribuidos.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni razonamiento multi-paso.

## Casos de uso

- Dictado local en macOS: el modelo transcribe voz a texto en ingles directamente en el equipo, sin enviar audio a la nube, gracias a su ejecucion Metal 4 y su huella de ~505 MB de RAM.
- Limpieza de transcripciones en una sola pasada: al combinar dictado y cleanup en el mismo modelo, se evita un segundo paso de postprocesado para eliminar muletillas y corregir puntuacion.
- Aplicaciones de productividad en Apple Silicon: integrable en apps de notas, correo o editores de texto que necesiten transcripcion offline en portatiles con chip Apple.
- Transcripcion de reuniones en ingles: util en escenarios con audio ruidoso, donde la v2 mejora el WER en `dev_noisy_150` hasta 8,08 % frente al 10,84 % de la v1.
- Prototipado de pipelines ASR en local: al usar un formato `weights.bin` alineado a pagina, sirve para probar inferencia GPU de bajo consumo antes de escalar a produccion.
- Evaluacion comparativa de cuantizacion: util como referencia para medir el impacto de int8 por fila frente a fp16 en tareas de ASR en Apple Silicon.

## Benchmarks y rendimiento

Datos publicados en la model card (Apple Silicon Metal 4, con `AudioEncoder-fp16.mlmodelc` sin modificar):

| Modelo | `dev_noisy_150` WER (real / nTTS, ZER) | `Fresh 40` iWER / wWER | `Voice Arena 151` iWER / wWER (med) |
|---|---|---|---|
| v1 (`v16.1 q8`) | 10,84 % (12,88 % / 9,31 %, 46,7 %) | 1,30 % / 2,34 % | 4,38 % / 9,57 % (0,591 s) |
| v2 (`q8`) | 8,08 % (8,98 % / 7,42 %, 55,3 %) | 1,51 % / 2,49 % | 4,30 % / 9,23 % (0,794 s) |

La v2 mejora el WER en `dev_noisy_150` (8,08 % frente a 10,84 %) y en `Voice Arena 151` (4,30 % / 9,23 % frente a 4,38 % / 9,57 %), con un empeoramiento leve en `Fresh 40` (1,51 % / 2,49 % frente a 1,30 % / 2,34 %). La latencia mediana reportada en `Voice Arena 151` es de 0,794 s para la v2 frente a 0,591 s para la v1.

## Requisitos de hardware

- VRAM/RAM estimada: pico de RAM fisica de aproximadamente 505 MB segun la model card; el archivo `weights.bin` ocupa 1,73 GB en disco.
- GPU recomendadas: chips Apple Silicon con soporte de Metal 4 (macOS 26 o superior).
- Cabe en equipos consumer Apple Silicon (Mac con chip M-series); no se documenta soporte para GPU NVIDIA, AMD ni CPU generica.
- Opciones de despliegue: ejecucion nativa con Metal 4 y `mmap` zero-copy; el encoder de audio se sirve como `AudioEncoder-fp16.mlmodelc` de Core ML. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de 0,794 s en `Voice Arena 151` segun la model card; no se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER `dev_noisy_150` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muesli Pro ASR v2 (Metal 4 q8) | ~2B (backbone LFM3-Audio-2B) | No disponible | 8,08 % | LFM Open License v1.0 | Hugging Face (Metal 4, Apple Silicon) |
| Muesli Pro ASR v1 (`v16.1 q8`) | ~2B (backbone LFM3-Audio-2B) | No disponible | 10,84 % | LFM Open License v1.0 | Hugging Face (Metal 4, Apple Silicon) |
| `FluidInference/lfm3-audio-2b-coreml` (encoder) | No disponible | No disponible | No disponible | No disponible | Hugging Face (Core ML) |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria con datos publicados.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay soporte multilingue documentado.
- Restringido a macOS 26+ sobre Apple Silicon con Metal 4; no es portable a otras plataformas sin reconversion.
- Licencia LFM Open License v1.0 con posibles restricciones de uso comercial; revisar el archivo `LICENSE` antes de produccion.
- No se documentan sesgos conocidos ni tasas de alucinacion; el riesgo de errores de transcripcion existe y se refleja en los WER publicados.
- Requiere el `AudioEncoder-fp16.mlmodelc` de `FluidInference/lfm3-audio-2b-coreml` como dependencia externa.
- No se detallan datos de entrenamiento, composicion del dataset ni proceso de alineacion, lo que limita la evaluacion de robustez fuera de los conjuntos reportados.
- La model card no especifica longitud de contexto, throughput ni comportamiento en audio de larga duracion.

## Enlaces

- Hugging Face: https://huggingface.co/Muesli-HQ/muesli-pro-asr-v2-metal-q8
- Encoder de audio Core ML: https://huggingface.co/FluidInference/lfm3-audio-2b-coreml
- Licencia LFM Open License v1.0: incluida en el repositorio (`LICENSE`)
