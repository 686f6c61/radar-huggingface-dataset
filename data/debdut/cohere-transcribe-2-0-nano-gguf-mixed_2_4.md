# debdut/cohere-transcribe-2.0-nano-gguf-mixed_2_4

## Resumen

`cohere-transcribe-2.0-nano-gguf-mixed_2_4` es una conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, publicada por el usuario debdut. El modelo original es un modelo de transcripción de audio desarrollado por Cohere Labs, y esta variante empaqueta los pesos en un único fichero GGUF de 175,1 MB con arquitectura `cohere_v2`, pensado para ejecutarse en runtimes basados en GGML como `transcribe.cpp`.

La relevancia de esta publicación es práctica: permite ejecutar un modelo de transcripción multilingüe (14 idiomas más detección automática) en entornos locales con cuantización mixta (Q4_K y Q2_K combinados con tensores en F32), reduciendo el peso total a unos 175 MB. El modelo incluye su propio frontend de extracción de características (log-mel de 128 bins a 16 kHz) y un vocabulario BPE embebido de 16.384 tokens con tokens especiales para control de formato de salida.

No obstante, la model card es muy escueta: no documenta el proceso de entrenamiento, los benchmarks, la licencia ni los parámetros exactos del modelo original. Esta ficha refleja únicamente la información disponible y marca explícitamente lo que no se conoce.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_v2` (modelo de transcripción de audio, tipo encoder-decoder ASR; detalles internos no disponibles) |
| Parametros totales | 442.533.392 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: tensores F32 (499), Q4_K (179) y Q2_K (156); 834 tensores en total |
| Idiomas soportados | 14 + autodetección: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh, más `unklang` |
| Licencia | no disponible |
| Formato de pesos | GGUF (fichero `cohere-transcribe-2.0-nano-mixed_2_4.gguf`, 175,1 MB) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `cohere_v2`, pero no describe su estructura interna (número de capas, dimensión del modelo, mecanismo de atención ni configuración del decoder). Tampoco se documentan datos de entrenamiento: ni el número de horas de audio, ni la composición del dataset, ni si se aplicó ajuste fino supervisado o preferencias.

Los elementos técnicos que sí se detallan son los del pipeline de inferencia: un frontend integrado de log-mel de 128 bins a 16 kHz con `n_fft=512`, ventana de 400 muestras, salto de 160 y preénfasis de 0,97; y un tokenizador BPE embebido de 16.384 tokens con tokens especiales `<|verbatim|>`, `<|clean|>`, `<|pnc|>` y `<|unklang|>`. Estos tokens permiten controlar el estilo de transcripción (literal frente a limpia, con o sin puntuación) y activar la detección automática de idioma. La cuantización mixta (Q4_K y Q2_K combinados con F32) es una decisión de empaquetado orientada a reducir el tamaño del fichero manteniendo ciertos tensores en precisión completa.

## Capacidades

- Transcripción de audio a texto (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma mediante el token `unklang`.
- Control del formato de salida: transcripción literal (`verbatim`), transcripción limpia (`clean`) y puntuación y mayúsculas (`pnc`).
- Extracción de características de audio integrada en el propio modelo (log-mel 16 kHz, 128 bins), lo que simplifica el pipeline de inferencia.
- No hay información sobre soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Subtitulado y transcripción de reuniones: el modelo puede transcribir audio de 16 kHz en 14 idiomas y generar salida con puntuación mediante el token `pnc`, adecuado para actas y subtítulos automáticos en local.
- Dictado y entrada de voz en aplicaciones de escritorio: con 175 MB de pesos puede integrarse en aplicaciones locales que no quieran depender de APIs en la nube, usando un runtime GGML.
- Transcripción literal para actas judiciales o periodísticas: el modo `verbatim` permite conservar muletillas y repeticiones cuando la fidelidad literal es un requisito.
- Procesamiento de grabaciones multilingües sin etiquetar: la autodetección con `unklang` evita tener que clasificar previamente el idioma de cada audio.
- Pipelines de análisis de contenido en servidor: la cuantización mixta reduce el consumo de memoria, lo que facilita desplegar la transcripción junto a otros servicios en una máquina modesta.
- Prototipado e investigación en ASR: al ser un GGUF inspeccionable con `gguf.GGUFReader` y ejecutable en `transcribe.cpp`, sirve para experimentar con cuantizaciones y comparar calidad frente a otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 175,1 MB; con la sobrecarga de runtime y el búfer de audio, el consumo debería situarse en torno a unos cientos de MB, aunque no hay cifras oficiales publicadas.
- GPU recomendadas: no disponible; al tratarse de un modelo de menos de 500 millones de parámetros, debería ejecutarse en cualquier GPU consumer moderna e incluso en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1 GB de VRAM, aunque no se documenta soporte CUDA concreto.
- Opciones de despliegue: `transcribe.cpp` u otro runtime GGML compatible con la arquitectura `cohere_v2`; también es posible inspeccionar los tensores con la librería Python `gguf`. No se menciona soporte en vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo original, por lo que no es posible establecer una comparativa rigurosa. Como referencia cualitativa de la categoría (ASR multilingüe de tamaño pequeño), los modelos comparables serían Whisper small/medium de OpenAI, Distil-Whisper o los modelos de transcripción de NVIDIA (NeMo Parakeet), pero no hay información en la model card que permita contrastar parámetros, contexto, benchmarks ni licencia con ellos.

| Modelo | Parametros | Idiomas | Licencia | Formato |
|---|---|---|---|---|
| cohere-transcribe-2.0-nano (GGUF) | 442,5 M | 14 + auto | no disponible | GGUF |
| Whisper small | 244 M | ~99 | MIT | safetensors, GGUF (terceros) |
| Whisper medium | 769 M | ~99 | MIT | safetensors, GGUF (terceros) |
| Distil-Whisper large-v3 | ~756 M | inglés principalmente | MIT | safetensors |

Los datos de Whisper y Distil-Whisper se incluyen solo como referencia de categoría; no provienen de la información proporcionada sobre este modelo.

## Limitaciones y advertencias

- La licencia no está documentada en la model card ni en los metadatos del Hub; antes de un uso comercial es imprescindible consultar la licencia del modelo original `CohereLabs/cohere-transcribe-2.0-nano`.
- No hay benchmarks ni evaluaciones de calidad publicadas para esta conversión GGUF; la cuantización mixta con tensores Q2_K puede degradar la precisión respecto al modelo original en precisión completa.
- No se documenta la longitud máxima de audio procesable ni el contexto del decoder.
- La conversión es de un tercero (debdut) y no está verificada por Cohere Labs; el repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- No se especifican sesgos conocidos ni tasas de alucinación; en ASR, los riesgos habituales incluyen transcripciones inventadas en audio ruidoso o silencioso y errores en idiomas con menos datos.
- El soporte de runtime se limita a `transcribe.cpp`/GGML con arquitectura `cohere_v2`; no hay integración documentada con ecosistemas como Hugging Face Transformers, vLLM u Ollama.
- La model card incluye un ejemplo de descarga con un `HF_ENDPOINT` local (`http://127.0.0.1:8080`) que no es aplicable a un uso estándar del Hub.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/debdut/cohere-transcribe-2.0-nano-gguf-mixed_2_4
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Librería `gguf` para inspección de tensores: no se proporciona enlace en la información disponible
- `transcribe.cpp`: no se proporciona enlace en la información disponible
