# bboborjan/cohere-transcribe-2.0-bnb-nf4

## Resumen

`bboborjan/cohere-transcribe-2.0-bnb-nf4` es una cuantizacion en 4 bits (formato NF4 de bitsandbytes) del modelo de reconocimiento automatico del habla Cohere Transcribe 2, desarrollado originalmente por Cohere Labs. El autor del repositorio, `bboborjan`, no entrena ni modifica la arquitectura: solo reempaqueta los pesos del modelo base en un checkpoint estandar de `transformers` que se carga con `from_pretrained` sin codigo personalizado.

El problema que resuelve es de despliegue: el modelo original en bf16 exige mas VRAM de la que tienen las GPU de consumo pequenas. Esta version ocupa aproximadamente 1,6 GB en disco y unos 1,5 GB en memoria, y el autor la ha probado en una GTX 1050 Ti de 4 GB con un pico de unos 3,4 GB de VRAM procesando fragmentos de audio de 60 segundos. Mantiene las capacidades del modelo base: transcripcion, deteccion de idioma, modos verbatim y limpio, y marcas de tiempo por palabra con resolucion de 10 ms.

Es relevante porque permite ejecutar un sistema ASR multilingue (14 idiomas) en hardware muy modesto, con una perdida de precision reportada como nula en la prueba privada del autor (WER del 10,5 % tanto en NF4 como en bf16 sobre una grabacion conversacional en ingles de 3 minutos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_asr_v2` (modelo de secuencia a secuencia para ASR; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; el procesador divide audio largo en ventanas de hasta 35 s |
| Tipos de cuantizacion | 4 bits NF4 (bitsandbytes), con capas no lineales (norms, embeddings y heads) en bf16 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de `transformers`, configuracion de cuantizacion en `config.json`) |

Configuracion de cuantizacion exacta:

```python
BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.float32,
    bnb_4bit_use_double_quant=False,
)
```

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `cohere_asr_v2`, un modelo de reconocimiento automatico del habla de tipo secuencia a secuencia con soporte de alineamiento para marcas de tiempo por palabra. La informacion disponible no detalla el numero de capas, dimensiones, mecanismo de atencion ni el esquema de entrenamiento del modelo base; esos datos deben consultarse en la model card de `CohereLabs/cohere-transcribe-2.0`.

Lo que si se documenta es el proceso de cuantizacion: los pesos de las capas lineales se convierten a NF4 de 4 bits usando `transformers` 5.27.1, `bitsandbytes` 0.51.0 y `torch` 2.8 con CUDA 12.8, cargando con `use_kernels=False`. Las capas no lineales (normalizaciones, embeddings y cabezas) permanecen en bf16, tal como las deja bitsandbytes. No se modifica la arquitectura, ni los tokenizadores, ni los ficheros del procesador. El tokenizador de alineamiento para marcas de tiempo se incluye empaquetado en el directorio `alignment_tokenizer/`, lo que permite generar timestamps sin conexion.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Deteccion automatica del idioma del audio.
- Dos modos de transcripcion: verbatim y limpio.
- Marcas de tiempo por palabra con resolucion de 10 ms mediante logits de alineamiento (`return_alignment_logits=True` y `align_word_timestamps`).
- Segmentacion de audio largo en puntos de silencio, con ventanas de hasta 35 s.
- Carga directa con `AutoModelForSpeechSeq2Seq` y `AutoProcessor` de `transformers`, sin codigo personalizado.
- Funcionamiento totalmente offline una vez descargado el repositorio, incluido el tokenizador de alineamiento.
- No se documentan capacidades de traduccion, diarizacion de hablantes, vision, audio generation ni tool calling; no disponibles.

## Casos de uso

- Subtitulado y transcripcion de video en produccion: el modelo genera marcas de tiempo por palabra con resolucion de 10 ms, lo que permite construir ficheros SRT o VTT alineados directamente con el audio sin post-procesado de alineamiento externo.
- Actas y notas de reuniones en equipos multilingues: los 14 idiomas cubiertos y la deteccion automatica de idioma permiten transcribir grabaciones de reuniones en las que se alternan lenguas, con la opcion de modo limpio para eliminar muletillas.
- Despliegue en hardware de borde o GPU de consumo: al ocupar unos 1,5 GB en memoria y caber en una GPU de 4 GB, es adecuado para estaciones de trabajo modestas, portatiles con GPU o entornos donde no hay aceleradores de datacenter.
- Procesado por lotes de archivos de audio en pipelines de datos: la carga estandar de `transformers` facilita integrarlo en scripts de transcripcion masiva de llamadas, entrevistas o archivos de atencion al cliente.
- Indexacion y busqueda de contenido hablado: las marcas de tiempo por palabra permiten enlazar fragmentos de transcripcion con el instante exacto del audio, util para sistemas de busqueda sobre archivos de audio o video.
- Prototipado e investigacion en ASR: al ser una cuantizacion fiel del modelo base con licencia Apache 2.0, sirve para evaluar el modelo en entornos sin GPU grande antes de invertir en hardware para la version bf16.
- Sistemas de accesibilidad: transcripcion en tiempo casi real de audio en directo en equipos economicos, con el limite de procesar fragmentos de 60 s o menos en GPUs de 4 GB.

## Benchmarks y rendimiento

Los unicos datos de evaluacion disponibles son los reportados por el autor de la cuantizacion:

| Prueba | bf16 | NF4 (4 bits) | Notas |
|---|---|---|---|
| WER en grabacion conversacional en ingles de 3 minutos | 10,5 % | 10,5 % | Audio privado, no publicado |
| Clip LibriVox de dominio publico (60 s, discurso de Gettysburg) | no disponible | Transcripcion correcta, 134 palabras con timestamp | Pico de unos 1,9 GB de VRAM en una GPU mayor |
| Pico de VRAM en GTX 1050 Ti (4 GB) con fragmentos de 60 s | no disponible | unos 3,4 GB | Prueba del autor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER sobre Common Voice o FLEURS) en la informacion disponible. Para evaluaciones del modelo base, la model card remite a la de `CohereLabs/cohere-transcribe-2.0`.

## Requisitos de hardware

- VRAM estimada en inferencia: unos 1,5 GB en memoria para los pesos; pico medido de unos 3,4 GB en una GTX 1050 Ti con fragmentos de audio de 60 s, y unos 1,9 GB de pico en una GPU mayor con un clip de 60 s.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA y al menos 4 GB de VRAM; el autor la ha probado en una GTX 1050 Ti. En GPUs mayores (por ejemplo A100, H100 o RTX 4090) se pueden pasar entradas de audio mas largas, ya que la VRAM crece con la cantidad de audio enviada en una sola llamada a `generate`.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB o mas. En tarjetas de 4 GB hay que alimentar el audio en piezas de 60 s o menos, una llamada por pieza, y desplazar las marcas de tiempo de cada pieza por su instante de inicio.
- Opciones de despliegue: `transformers` (requiere `transformers>=5.27.0`, `bitsandbytes` y GPU CUDA), cargando con `use_kernels=False`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bboborjan/cohere-transcribe-2.0-bnb-nf4` | no disponible | Ventanas de hasta 35 s; fragmentos de 60 s recomendados en 4 GB | 4 bits NF4 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes en el momento de la consulta |
| `CohereLabs/cohere-transcribe-2.0` (modelo base) | no disponible | Ventanas de hasta 35 s | bf16 | Apache 2.0 | Hugging Face |
| Otras alternativas de ASR multilingue | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos de ASR (por ejemplo, Whisper u otros) en parametros, contexto, rendimiento o disponibilidad. La unica comparacion documentada es frente al modelo base en bf16, con igual WER en la prueba privada del autor.

## Limitaciones y advertencias

- La evaluacion de precision se basa en una unica grabacion privada de 3 minutos y en un clip de LibriVox; no hay evaluacion publica reproducible del impacto de la cuantizacion en el WER por idioma.
- El autor advierte de que la precision puede diferir ligeramente de la del modelo original; la cuantizacion NF4 afecta solo a las capas lineales, pero no se cuantifica el efecto sobre idiomas distintos del ingles.
- En GPUs de 4 GB es obligatorio trocear el audio en fragmentos de 60 s o menos y desplazar manualmente las marcas de tiempo; pasar audio mas largo puede agotar la VRAM.
- Las marcas de tiempo pueden fallar con un error de tokenizador ausente si la primera carga se hace sin conexion y la cache esta incompleta; se recomienda una primera carga online.
- Requiere `transformers>=5.27.0`, `bitsandbytes` y una GPU CUDA; no funciona en CPU ni en entornos sin bitsandbytes segun la informacion disponible.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de idioma mas alla de los 14 idiomas listados.
- La licencia Apache 2.0 permite uso comercial, pero la atribucion corresponde a Cohere Labs como creador del modelo base; el repositorio de cuantizacion solo reempaqueta los pesos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente de su funcionamiento.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/bboborjan/cohere-transcribe-2.0-bnb-nf4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- bitsandbytes: https://github.com/bitsandbytes-foundation/bitsandbytes
- Audio de ejemplo usado en la model card: https://huggingface.co/datasets/hf-internal-testing/dummy-audio-samples/resolve/main/fleurs_en_us_test_0346.wav
