# AmaLS367/Qwen3-TTS-12Hz-0.6B-CustomVoice-AmaFloat

## Resumen

Qwen3-TTS-12Hz-0.6B-CustomVoice-AmaFloat es una republicación del modelo de síntesis de voz Qwen3-TTS-12Hz-0.6B-CustomVoice del equipo Qwen, en la que únicamente se ha modificado el formato de almacenamiento de los pesos. El autor, AmaLS367, aplica AmaFloat, un esquema de compresión sin pérdida que reduce el tamaño de los ficheros alrededor de un 30 % manteniendo la reconstrucción byte a byte de los pesos originales en BF16.

El modelo resuelve la síntesis de voz multilingüe con voces predefinidas y clonación de voz personalizada, con un tokenizador de voz a 12 Hz que reduce la tasa de tramas respecto a los diseños habituales. Incluye nueve voces listas para usar (aiden, dylan, eric, ono_anna, ryan, serena, sohee, uncle_fu y vivian) y cubre diez idiomas: chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.

Su relevancia práctica es que permite ejecutar TTS neuronal de calidad en GPUs de consumo modestas: según el autor, alcanza 2,8 veces el tiempo real en una RTX 3050 Laptop de 4 GB con los pesos comprimidos, frente a 2,5 veces en BF16, con una primera salida de audio de 261 ms en modo streaming. La contrapartida es que depende de un runtime propio en Rust con CUDA y no carga directamente en `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de texto a voz basado en Qwen3-TTS con tokenizador de voz a 12 Hz; detalles internos (transformer, codec, etc.) no disponibles en la informacion proporcionada |
| Parametros totales | 0,6B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No es cuantizacion: compresion sin perdida AmaFloat (formato `.amaf`) sobre pesos BF16 y F32; el autor indica que `--hz` y BF16 producen el mismo audio byte a byte |
| Idiomas soportados | zh, en, ja, ko, de, fr, ru, pt, es, it |
| Licencia | Apache-2.0 |
| Formato de pesos | `.amaf` (formato propietario AmaFloat); los safetensors originales se recuperan con `amafloat decompress` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mas alla de su identificador: un sistema de texto a voz Qwen3-TTS de 0,6B de parametros con tokenizador de voz a 12 Hz. El repositorio de AmaFloat no realiza ningun ajuste fino ni entrenamiento adicional: es una transformacion del formato de almacenamiento de los pesos. El autor lo declara explicitamente como "not a finetune and not a quantization", y verifica que los ficheros originales se recuperan byte a byte tras la descompresion.

La innovacion tecnica de esta publicacion es el propio esquema AmaFloat, un formato de compresion sin perdida para pesos en punto flotante. Los datos aportados por el autor indican que el fichero `model` en BF16 pasa de 1,812 GB a 1,219 GB (67,3 % del original) y el `speech_tokenizer/model` en F32 de 0,682 GB a 0,516 GB (75,6 %), con un total conjunto de 2,49 GB a 1,73 GB (69,5 %). En ejecucion, el peso residente en VRAM baja de 1056 MiB a 725 MiB (−31 %). No se proporcionan datos sobre el dataset de entrenamiento del modelo base, ni sobre si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Sintesis de voz (text-to-speech) en diez idiomas: chino, ingles, japones, coreano, aleman, frances, ruso, portugues, espanol e italiano.
- Nueve voces predefinidas listas para usar: aiden, dylan, eric, ono_anna, ryan, serena, sohee, uncle_fu y vivian.
- Clonacion de voz personalizada, segun se deduce del sufijo CustomVoice del modelo base.
- Generacion en streaming con primera salida de audio en 261 ms en el hardware de referencia del autor.
- Servidor HTTP compatible con el endpoint `/v1/audio/speech` de la API de OpenAI (`amafloat-serve`).
- Tokenizador de voz a 12 Hz, que reduce el numero de tramas por segundo frente a codecs de mayor tasa.
- No se indica soporte de tool calling, razonamiento multi-paso, vision ni audio de entrada en la informacion disponible.

## Casos de uso

- Narracion de contenido largo en varios idiomas: el modelo cubre diez idiomas con nueve voces fijas, lo que permite generar audiolibros, articulos o guiones con una voz consistente sin entrenar un modelo propio.
- Asistentes de voz en aplicaciones de escritorio: con 725 MiB de pesos en VRAM y 2,8 veces el tiempo real en una RTX 3050 Laptop, es viable integrar TTS local en un portatil con GPU de 4 GB sin depender de servicios en la nube.
- Generacion de audio bajo demanda mediante API compatible con OpenAI: `amafloat-serve` expone `/v1/audio/speech`, de modo que se puede sustituir un proveedor externo de TTS por un despliegue local sin reescribir el cliente.
- Locucion de respuestas en un chatbot o agente conversacional: la latencia de primera salida de 261 ms en streaming permite empezar a reproducir audio antes de completar la frase, lo que reduce la sensacion de espera en turnos conversacionales.
- Prototipado de productos multilingues: al soportar espanol, frances, aleman, italiano, portugues, ruso, japones, coreano y chino ademas de ingles, un mismo despliegue sirve para validar experiencias de voz en varios mercados.
- Sistemas de accesibilidad: lectura en voz alta de notificaciones, correos o documentos en local, sin enviar texto a terceros, algo relevante cuando el contenido es sensible.
- Evaluacion y benchmarking de compresion de pesos: el repositorio sirve como caso de prueba reproducible para comparar el rendimiento de AmaFloat frente a BF16 con salida de audio identica byte a byte.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son medidas de eficiencia en una RTX 3050 Laptop de 4 GB, no benchmarks de calidad de sintesis (MOS, WER ni similares):

| Metrica | BF16 | `--hz` (AmaFloat) | Variacion |
|---|---:|---:|---:|
| Pesos en VRAM (MiB) | 1056 | 725 | −31 % |
| Velocidad (x tiempo real) | 2,5 | 2,8 | +12 % |
| Primera salida de audio en streaming (ms) | 279 | 261 | −18 ms |

| Fichero | Original (GB) | `.amaf` (GB) | Ratio |
|---|---:|---:|---:|
| `model` (BF16) | 1,812 | 1,219 | 67,3 % |
| `speech_tokenizer/model` (F32) | 0,682 | 0,516 | 75,6 % |
| Total | 2,49 | 1,73 | 69,5 % |

El autor afirma que `--hz` y BF16 producen el mismo audio byte a byte. No se han publicado resultados de benchmarks de calidad (MOS, similitud de voz, WER) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 725 MiB de pesos con `--hz` y 1056 MiB en BF16, segun las mediciones del autor; el consumo total debe sumar activaciones y buffers del runtime, que no se detallan.
- GPU recomendadas: el autor solo documenta una RTX 3050 Laptop de 4 GB; no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, con al menos 4 GB de VRAM segun la referencia del autor.
- Opciones de despliegue: runtime propio en Rust con CUDA (`amafloat-tts` para CLI y `amafloat-serve` para servidor HTTP); la version 0.3.0 publicada no incluye sintesis de voz, por lo que hay que compilar desde el codigo fuente con `--features cuda`.
- No es compatible con `transformers`, `qwen-tts`, vLLM, llama.cpp, Ollama ni TGI mientras los pesos esten en formato `.amaf`; es necesario descomprimirlos antes.
- Latencia y throughput: 2,8 veces el tiempo real y 261 ms hasta la primera salida de audio en streaming en la RTX 3050 Laptop de 4 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-CustomVoice-AmaFloat | 0,6B | no disponible | 2,8x tiempo real en RTX 3050 Laptop; sin benchmarks de calidad publicados | Apache-2.0 | Hugging Face; requiere runtime AmaFloat con CUDA |
| Qwen3-TTS-12Hz-0.6B-CustomVoice (modelo base) | 0,6B | no disponible | 2,5x tiempo real; 1056 MiB en BF16 segun el autor | Apache-2.0 | Hugging Face; carga via `qwen-tts`/`transformers` |
| Alternativas de TTS de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente al modelo base: mismo audio, un 31 % menos de VRAM y un 12 % mas de velocidad, a cambio de perder la compatibilidad directa con `transformers` y exigir CUDA.

## Limitaciones y advertencias

- Solo CUDA: no hay soporte documentado para CPU, Apple Silicon ni ROCm.
- Los ficheros en formato `.amaf` no cargan en `transformers` ni en `qwen-tts`; hay que descomprimirlos primero con `amafloat decompress`.
- La version 0.3.0 publicada de AmaFloat no incluye sintesis de voz: el uso requiere compilar desde el codigo fuente.
- El repositorio es un cambio de formato, no un reentrenamiento: hereda todas las caracteristicas, sesgos y limitaciones del modelo base.
- Riesgo de alucinacion y sesgos: no hay informacion proporcionada sobre sesgos en voces, idiomas o datos de entrenamiento del modelo base.
- Voces limitadas a nueve predefinidas y diez idiomas; no se documenta cobertura de dialectos ni variantes regionales del espanol.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones comerciales adicionales documentadas por el autor.
- El proyecto es muy reciente (creado el 31 de diciembre de 2026) y con cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria independiente.
- No hay benchmarks de calidad de sonido publicados; las cifras del autor son solo de velocidad y memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmaLS367/Qwen3-TTS-12Hz-0.6B-CustomVoice-AmaFloat
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Repositorio AmaFloat: https://github.com/AmaLS367/AmaFloat
- Documentacion del runtime de voz: https://github.com/AmaLS367/AmaFloat/blob/master/docs/speech.md
- Muestra de audio en ingles: https://huggingface.co/AmaLS367/Qwen3-TTS-12Hz-0.6B-CustomVoice-AmaFloat/resolve/main/assets/ryan-en.wav
- Muestra de audio en ruso: https://huggingface.co/AmaLS367/Qwen3-TTS-12Hz-0.6B-CustomVoice-AmaFloat/resolve/main/assets/ryan-ru.wav
