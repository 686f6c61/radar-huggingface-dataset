# debdut/cohere-transcribe-2.0-nano-gguf-q8

## Resumen

`debdut/cohere-transcribe-2.0-nano-gguf-q8` es una conversión a formato GGUF (cuantización `q8_0`) del modelo de reconocimiento automático de voz `CohereLabs/cohere-transcribe-2.0-nano`, publicada por el usuario `debdut`. Se trata de un modelo de transcripción de audio a texto (ASR) con arquitectura `cohere_v2`, pensado para ejecutarse en runtimes compatibles con GGML/`transcribe.cpp` en lugar de requerir el stack original de PyTorch.

El modelo pesa 442.533.392 parámetros y el archivo GGUF `cohere-transcribe-2.0-nano-q8_0.gguf` ocupa 451,1 MB, lo que lo sitúa en una categoría claramente orientada a inferencia local y dispositivos con recursos limitados. Incluye un frontend de extracción de características integrado (log-mel de 128 bins a 16 kHz) y un vocabulario BPE de 16.384 tokens embebido en el propio archivo.

Su relevancia es práctica: permite transcribir audio en 14 idiomas (más detección automática de idioma) mediante un único archivo GGUF, sin dependencias de frameworks pesados, lo que facilita su integración en aplicaciones de escritorio, pipelines de transcripción offline o entornos embebidos. La ficha se basa únicamente en la información disponible en el Hub, que es muy escasa en cuanto a benchmarks, licencia y detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_v2` (familia de transcripción de audio de Cohere) |
| Parametros totales | 442.533.392 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q8_0` (incluye tensores `F32` y `Q8_0`) |
| Idiomas soportados | 14 + detección automática: `ar`, `de`, `el`, `en`, `es`, `fr`, `it`, `ja`, `ko`, `nl`, `pl`, `pt`, `vi`, `zh` (más `unklang`) |
| Licencia | no disponible |
| Formato de pesos | GGUF (`cohere-transcribe-2.0-nano-q8_0.gguf`, 451,1 MB) |

## Arquitectura y entrenamiento

La model card indica únicamente que la arquitectura declarada en el GGUF es `cohere_v2` y que el archivo contiene 834 tensores: 499 en `F32` y 335 en `Q8_0`. El modelo es una conversión directa del checkpoint `CohereLabs/cohere-transcribe-2.0-nano`, por lo que la arquitectura subyacente corresponde al diseño del modelo original de Cohere, aunque no se detallan en la información disponible ni el tipo exacto de encoder/decoder ni las capas internas.

El frontend de audio está integrado en el modelo: extracción de características log-mel de 128 bins a 16 kHz con `n_fft=512`, ventana de 400 muestras, salto de 160 y preénfasis de 0,97. El tokenizador BPE de 16.384 tokens incluye tokens de control específicos: `<|verbatim|>`, `<|clean|>`, `<|pnc|>` y `<|unklang|>`, que permiten controlar el estilo de transcripción (literal frente a limpia, con o sin puntuación) y la detección automática de idioma. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Transcripción de audio a texto en 14 idiomas (`ar`, `de`, `el`, `en`, `es`, `fr`, `it`, `ja`, `ko`, `nl`, `pl`, `pt`, `vi`, `zh`).
- Detección automática de idioma mediante el token `unklang`.
- Control del estilo de salida mediante tokens especiales: modo literal (`<|verbatim|>`), modo limpio (`<|clean|>`) y puntuación (`<|pnc|>`).
- Extracción de características de audio integrada (log-mel 128 bins, 16 kHz), lo que simplifica el pipeline de inferencia.
- Ejecución en runtimes GGML/`transcribe.cpp` compatibles con la arquitectura `cohere_v2`.
- No se documentan capacidades de tool calling, agentes, visión, razonamiento multi-paso ni generación de texto general: el modelo es específicamente de transcripción de voz.

## Casos de uso

- **Transcripción offline de reuniones y entrevistas**: el modelo puede procesar audio en 14 idiomas sin conexión a servicios en la nube, usando el token `<|verbatim|>` para obtener transcripciones literales o `<|clean|>` para actas legibles. Su tamaño (451 MB en `q8_0`) permite ejecutarlo en portátiles.
- **Subtitulado de vídeo con puntuación**: el token `<|pnc|>` habilita salida con puntuación, adecuada para generar subtítulos automáticos en pipelines de postproducción donde se requiere texto legible por humanos.
- **Aplicaciones de escritorio y herramientas de accesibilidad**: al distribuirse como un único archivo GGUF con frontend de audio embebido, puede integrarse en apps de dictado o lectores de pantalla que necesiten transcripción local sin dependencias de Python.
- **Procesamiento de audio multilingüe en servidores ligeros**: con detección automática de idioma (`unklang`), un servicio puede recibir audios en cualquiera de los 14 idiomas soportados y transcribirlos sin seleccionar manualmente el idioma, usando `transcribe.cpp` o un runtime GGML.
- **Pipelines de análisis de contenido y moderación**: transcripción de audio de usuario en plataformas para indexación, búsqueda o moderación, aprovechando que el modelo es pequeño y puede desplegarse en CPU/GPU modestas.
- **Investigación en ASR y evaluación de cuantizaciones**: al estar en formato GGUF con tensores `Q8_0` y `F32` inspeccionables mediante `gguf.GGUFReader`, sirve como base para estudios de calidad de transcripción frente al modelo original y para pruebas de rendimiento en distintos runtimes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el archivo GGUF `q8_0` ocupa 451,1 MB, por lo que la inferencia requiere aproximadamente 0,5–1 GB de memoria, dependiendo del runtime y del tamaño de los buffers de audio.
- **GPU recomendadas**: al ser un modelo de ~443 M de parámetros, no necesita GPUs de datacenter; funciona en cualquier GPU consumer con al menos 1–2 GB de VRAM libre (por ejemplo, GTX 1050 Ti, RTX 3050, RTX 4060), así como en CPU.
- **Cabe en consumer GPU**: sí, ampliamente; también es viable en CPU y en dispositivos embebidos con memoria suficiente.
- **Opciones de despliegue**: runtimes GGML/`transcribe.cpp` compatibles con la arquitectura `cohere_v2`; inspección de tensores con `gguf.GGUFReader` en Python. No se documentan integraciones con vLLM, Ollama o TGI (no son aplicables a un modelo ASR).
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `debdut/cohere-transcribe-2.0-nano-gguf-q8` | 442.533.392 | no disponible | 14 + auto | no disponible | GGUF (`Q8_0`) |
| `CohereLabs/cohere-transcribe-2.0-nano` (original) | no disponible | no disponible | 14 + auto (según conversión) | no disponible | safetensors (presumible) |
| Whisper small (referencia ASR) | ~244 M | 30 s de audio | multilingüe | MIT | múltiples (GGUF, safetensors, etc.) |

La comparativa con Whisper small se incluye como referencia de categoría (ASR de tamaño pequeño), pero no se dispone de datos de rendimiento del modelo Cohere que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La licencia no está indicada en la información disponible; antes de usar el modelo en producción o comercialmente debe verificarse la licencia del modelo original `CohereLabs/cohere-transcribe-2.0-nano`.
- No se han publicado benchmarks ni evaluaciones de calidad de transcripción (WER, etc.), por lo que no hay evidencia cuantitativa del rendimiento frente al modelo original o a alternativas.
- Al ser una cuantización `Q8_0`, es esperable una ligera pérdida de precisión respecto al checkpoint original en `F32`/`BF16`, aunque no se documenta la magnitud.
- El modelo es exclusivamente de transcripción de audio; no debe esperarse generación de texto, razonamiento ni otras capacidades.
- La información sobre longitud de contexto de audio (duración máxima procesable) no está disponible.
- El repositorio tiene 0 descargas y 0 likes, y fue creado recientemente; no hay evidencia de validación por parte de la comunidad.
- La arquitectura `cohere_v2` requiere un runtime específico (`transcribe.cpp`/GGML compatible); no funcionará en runtimes GGUF genéricos como llama.cpp sin soporte para esta arquitectura.
- Riesgo de errores en idiomas con menos recursos del conjunto soportado y en audio con ruido, solapamiento de hablantes o acentos no representados en el entrenamiento; no se documenta el dataset de entrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/debdut/cohere-transcribe-2.0-nano-gguf-q8
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
