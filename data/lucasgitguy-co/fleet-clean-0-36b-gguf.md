# Lucasgitguy-co/Fleet-Clean-0.36B-GGUF

## Resumen

Fleet-Clean-0.36B-GGUF es la distribucion en formato GGUF del modelo Fleet-Clean-0.36B, desarrollado por Lucasgitguy-co. Se trata de un sistema de dos etapas orientado a transcripcion de voz y limpieza de texto: un modelo speech-to-text basado en la arquitectura Cactus Whistle (Fleet-2) que convierte audio en texto, y un etiquetador de limpieza basado en un encoder modern-bert (mmBERT) que clasifica tokens para eliminar disfluencias, muletillas y ruido del transcript.

El modelo cuenta con 306.939.648 parametros totales (aproximadamente 0,36B) y soporta ocho idiomas: ingles, aleman, frances, espanol, italiano, neerlandes, polaco y coreano. Su relevancia radica en que permite ejecutar el pipeline completo de transcripcion y limpieza sin depender de Cactus ni de PyTorch, usando `whistle-cli` (un port en C++ del modelo JAX abierto de Cactus) y `llama.cpp` para el encoder del etiquetador.

La distribucion incluye el modelo de voz en F32 y F16, el encoder del tagger en Q8_0 y F16, y una cabeza de clasificacion 768→10 en GGUF. Esta publicada bajo licencia Apache-2.0 y esta pensada para despliegues ligeros en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: speech-to-text Cactus Whistle (Fleet-2) + encoder modern-bert (mmBERT) para etiquetado |
| Parametros totales | 306.939.648 (aproximadamente 0,36B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio de hasta 30 s por clip en `whistle-cli`) |
| Tipos de cuantizacion | F32, F16 (modelo de voz); Q8_0 y F16 (encoder del tagger); F16 (cabeza del tagger) |
| Idiomas soportados | en, de, fr, es, it, nl, pl, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El sistema combina dos componentes. El primero es Fleet-2, un modelo speech-to-text de la arquitectura Cactus Whistle, portado a C++ en `whistle/whistle.cpp` a partir del modelo JAX abierto de Cactus. El segundo es un etiquetador de limpieza cuyo encoder es un modern-bert (mmBERT) que produce representaciones de tokens, seguido de una cabeza lineal 768→10 que asigna etiquetas de limpieza a cada token. Los pesos GGUF de voz se obtuvieron por dequantizacion de los ficheros `whistle.cact` originales, con verificacion del mapeo de tensores.

Los datos de entrenamiento no se detallan en la informacion proporcionada, aunque se citan como datasets asociados `Lucasgitguy-co/fleet-clean-tags`, `amaai-lab/DisfluencySpeech`, `facebook/voxpopuli`, `Bingsu/zeroth-korean` y `google/fleurs`. El repositorio incluye directorios `calibration/` y `training/` con explicaciones sobre calibracion, entrenamiento y fine-tuning, y la herramienta externa `lvw-calibrate`. No se especifica el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto (speech-to-text) en ocho idiomas: en, de, fr, es, it, nl, pl, ko.
- Eliminacion de disfluencias y muletillas del transcript mediante el etiquetador modern-bert (etiquetas por token, cabeza 768→10).
- Procesamiento de audio WAV de 16 kHz, con soporte para PCM de 16, 24 y 32 bits o float, hasta 30 segundos por clip en `whistle-cli`.
- Decodificacion greedy en `whistle-cli`, coherente con el decodificador de referencia de Cactus.
- Extraccion de caracteristicas (feature-extraction) mediante el encoder modern-bert en `llama.cpp` con `--embeddings --pooling none`.
- Ejecucion sin Cactus ni PyTorch: el pipeline completo se puede correr con `whistle-cli` (C++) y `llama.cpp`.
- No se documenta soporte de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo convierte audio de hasta 30 s por clip en texto y aplica la limpieza de disfluencias, util para generar actas legibles sin muletillas.
- Limpieza de transcripciones existentes: la opcion `--text` permite pasar texto ya transcrito por el etiquetador para eliminar "um", "you know" y repeticiones, sin volver a procesar el audio.
- Subtitulado y postproduccion: el pipeline speech-to-text mas limpieza reduce el trabajo manual de edicion de subtitulos en contenido en ingles, espanol, frances, aleman, italiano, neerlandes, polaco y coreano.
- Procesamiento local en macOS y Linux: al compilar `whistle-cli` con Accelerate (macOS) u OpenBLAS/C++ (otras plataformas) y usar `llama.cpp`, se puede desplegar en equipos sin GPU dedicada ni dependencias de PyTorch.
- Pipelines de analisis de llamadas o atencion al cliente: la transcripcion limpia facilita el analisis posterior de conversaciones y la extraccion de entidades sobre texto sin ruido.
- Integracion en herramientas de accesibilidad: dictado por voz con limpieza automatica de muletillas para generar texto utilizable en editores o formularios.
- Evaluacion comparativa de motores: el repositorio incluye comprobaciones de paridad (`parity/`) que permiten validar la fidelidad de la portacion frente al modelo JAX abierto en distintos backends.

## Benchmarks y rendimiento

La model card publica tasas de error (WER, salvo coreano en CER) comparando el motor nativo `whistle.cact` con los GGUF abiertos:

| Idioma | Clips | `whistle.cact` (motor nativo) | `whistle-fleet2-F32/F16.gguf` (modelo abierto) |
|---|---:|---:|---:|
| Ingles | 100 | 14,5% | 17,6% |
| Aleman | 100 | 22,0% | 25,1% |
| Frances | 30 | 27,4% | 30,7% |
| Espanol | 30 | 11,3% | 12,5% |
| Italiano | 30 | 18,6% | 19,3% |
| Neerlandes | 30 | 32,5% | 36,6% |
| Polaco | 30 | 43,2% | 48,6% |
| Coreano | 30 | 34,4% CER | 45,3% CER |

Comprobaciones de paridad frente al modelo JAX abierto:

| Fichero | Transcripciones identicas | Incluido |
|---|---:|---:|
| `whistle-fleet2-F32.gguf` | 380/380 | si |
| `whistle-fleet2-F16.gguf` | 378/380 | si |
| `whistle-fleet2-Q8_0.gguf` | 344/380 | no (no supera la puerta de calidad) |

| Fichero del tagger | Etiquetas de palabra identicas a PyTorch | Desajustes de token-id | Incluido |
|---|---:|---:|---:|
| `fleet-clean-tagger-F16.gguf` | 99,99% | 0 | si |
| `fleet-clean-tagger-Q8_0.gguf` | 99,82% | 0 | si |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 306.939.648 parametros, el modelo de voz en F16 ocupa aproximadamente 0,6 GB y en F32 alrededor de 1,2 GB; el encoder del tagger en Q8_0 y F16 es de tamano reducido. El repositorio completo pesa 1,3 GB.
- GPU recomendadas: no se especifican. El diseno esta orientado a ejecucion en CPU mediante `whistle-cli` (Accelerate en macOS, OpenBLAS o C++ plano en otras plataformas) y `llama.cpp`.
- Cabe en GPU consumer: si, por el reducido tamano de los pesos, aunque no se documentan pruebas en GPU concretas.
- Opciones de despliegue: `whistle-cli` (compilado con `sh whistle/build.sh`) para el modelo de voz; `llama-server --embeddings --pooling none` de `llama.cpp` para el encoder del tagger; `fleet_clean_gguf.py` con numpy para la cabeza de clasificacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia interna, la unica comparacion publicada es entre el motor nativo `whistle.cact` y los GGUF abiertos del mismo modelo, con diferencias de WER de entre 0,7 y 10,9 puntos porcentuales segun el idioma (ver tabla de benchmarks).

## Limitaciones y advertencias

- La precision de los GGUF es inferior a la de `whistle.cact` con el motor nativo: el WER empeora entre 0,7 y 10,9 puntos porcentuales segun el idioma, y en coreano el CER pasa de 34,4% a 45,3%. La causa se atribuye al motor, no a los pesos.
- No existe ningun runtime GGUF estandar que soporte la arquitectura Whistle; es necesario usar `whistle-cli`, un port en C++ del modelo JAX abierto de Cactus.
- El fichero `whistle-fleet2-Q8_0.gguf` no se incluye porque no supera la puerta de calidad (al menos 95% de transcripciones identicas y WER no mas de 0,5 puntos peor).
- En F16, algunos tokens con activaciones atipicas ("I", ".") alcanzan aproximadamente 0,98 de similitud coseno frente a PyTorch en todos los backends, aunque la media es mayor o igual a 0,9999.
- El tagger GGUF usa los ficheros de tokenizer originales de `jhu-clsp/mmBERT-base`, porque los re-guardados por transformers 5 son rechazados por `llama.cpp`.
- `whistle-cli` procesa clips de hasta 30 segundos; audios mas largos requeriran segmentacion previa.
- Las tasas de error son elevadas en polaco (43,2-48,6%), neerlandes (32,5-36,6%) y coreano (34,4-45,3% CER), por lo que su uso en produccion para esos idiomas requiere validacion adicional.
- No se documentan sesgos conocidos ni restricciones adicionales de licencia; Apache-2.0 permite uso comercial, y `whistle/whistle.cpp` es un port de codigo Apache-2.0 de Cactus (ver `NOTICE`).

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Fleet-Clean-0.36B-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/Fleet-Clean-0.36B
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Dataset de etiquetas: https://huggingface.co/datasets/Lucasgitguy-co/fleet-clean-tags
- Dataset DisfluencySpeech: https://huggingface.co/datasets/amaai-lab/DisfluencySpeech
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Dataset Zeroth-Korean: https://huggingface.co/datasets/Bingsu/zeroth-korean
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
