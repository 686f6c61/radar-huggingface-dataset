# flickwise/whisper-hinglish-preview-ggml

## Resumen

`flickwise/whisper-hinglish-preview-ggml` es una conversión al formato GGML para whisper.cpp del modelo de reconocimiento automático del habla `Trelis/whisper-hinglish-preview`, especializado en hinglish (mezcla de hindi y english en la misma frase). El modelo base deriva de OpenAI Whisper large-v3, ajustado por Trelis sobre datos que incluyen ARTPARK-IISc Vaani, y está pensado para transcribir audio donde se mezclan hindi y english. El autor, flickwise, lo publica cuantizado en q5_0 para su uso en la aplicación FlickWise (subtítulos con IA para hindi).

La relevancia práctica es que ofrece un modelo Whisper ajustado para code-switching hindi/english en un único fichero de 1,08 GB, ejecutable con whisper.cpp en hardware modesto. La conversión elimina el token especial `<|mixedcode|>` del modelo original (vocabulario 51.867) para que whisper.cpp infiera los tokens especiales al estilo de large-v3 (51.866), de modo que el modelo sigue escribiendo el english en alfabeto latino con `-l hi`. Es un artefacto de formato, no un nuevo entrenamiento.

Advertencia importante: el modelo no produce timestamps utilizables, por lo que debe alimentarse con fragmentos cortos de audio. La licencia es Apache 2.0, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) de OpenAI, fine-tune de large-v3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de audio estándar de Whisper large-v3, 30 s) |
| Tipos de cuantizacion | q5_0 (GGML); otros tipos no disponibles en este repo |
| Idiomas soportados | hi, en (hindi y english, con code-switching hinglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML (`ggml-whisper-hinglish-preview-q5_0.bin`) |

## Arquitectura y entrenamiento

Es un modelo de reconocimiento automático del habla basado en la arquitectura Whisper de OpenAI (encoder-decoder transformer), concretamente un fine-tune de Whisper large-v3. El ajuste lo realizó Trelis sobre datos que incluyen el corpus ARTPARK-IISc Vaani, orientado a audio con mezcla de hindi y english. El modelo original tiene un vocabulario de 51.867 tokens, con un token especial adicional `<|mixedcode|>`.

La conversión a GGML se realizó con `models/convert-h5-to-ggml.py` de whisper.cpp y posteriormente se aplicó `whisper-quantize ... q5_0`. Como whisper.cpp deduce los tokens especiales a partir del tamaño del vocabulario, la fila correspondiente a `<|mixedcode|>` se eliminó de la capa de embeddings y de la capa de salida, y el modelo se convirtió con el vocabulario de large-v3 (51.866). Por tanto, `<|mixedcode|>` no está disponible en esta versión, aunque el modelo sigue escribiendo el english en alfabeto latino cuando se usa `-l hi`.

## Capacidades

- Transcripción de audio a texto (ASR) con soporte de code-switching hindi/english (hinglish).
- Escritura del hindi en devanagari y del english hablado dentro del hindi en alfabeto latino (por ejemplo, "हमने तो बचपन से यही सुना था कि life एक race है").
- Funciona con `-l hi` en whisper.cpp.
- No dispone del token `<|mixedcode|>` del modelo original.
- No genera timestamps utilizables.
- No se documentan capacidades de traducción, tool calling, agentes ni visión en la información disponible.

## Casos de uso

- Subtitulado automático de contenido hindi/english: la aplicación FlickWise lo usa para generar subtítulos con IA de audio en hindi, aprovechando que escribe el english en latín y el hindi en devanagari en la misma línea.
- Transcripción de entrevistas y podcasts con code-switching: se alimenta con fragmentos cortos de audio y se obtiene texto legible para revisión humana, sin necesidad de GPU de gama alta gracias a la cuantización q5_0.
- Generación de subtítulos para vídeo en redes sociales: al ejecutarse con whisper.cpp en CPU, puede integrarse en un pipeline local sin depender de servicios en la nube.
- Procesamiento de audio de atención al cliente en India: transcripción de llamadas donde el hablante alterna hindi y english, útil para análisis de calidad y búsqueda posterior en el texto.
- Investigación en ASR multilingüe y code-switching: sirve como referencia práctica de un fine-tune de Whisper sobre Vaani en formato GGML para experimentación reproducible.
- Integración en aplicaciones de escritorio o móviles: el fichero único GGML de 1,08 GB y la inferencia con whisper.cpp permiten despliegue embebido sin servidor.
- Transcripción de reuniones y notas de voz personales en hindi/english: con piezas cortas de audio se obtiene texto para actas o resúmenes posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero q5_0 ocupa 1.081.140.203 bytes (aproximadamente 1,08 GB), por lo que el peso en memoria ronda ese orden más el overhead de whisper.cpp.
- GPU recomendadas: no disponibles en la información proporcionada. Al ser whisper.cpp/GGML, puede ejecutarse en CPU y en GPU compatibles con los backends de whisper.cpp.
- Cabe en GPU de consumo: no confirmado en la información disponible; el tamaño del fichero (≈1,08 GB) sugiere que puede caber en GPUs de consumo con suficiente memoria, pero no se aportan datos concretos.
- Opciones de despliegue: whisper.cpp (`whisper-cli -m ggml-whisper-hinglish-preview-q5_0.bin -f audio.wav -l hi -nt`). No se documentan otras opciones (vLLM, Ollama, TGI) para este artefacto GGML.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| flickwise/whisper-hinglish-preview-ggml | no disponible | ventana Whisper large-v3 (30 s) | hi, en (hinglish) | Apache 2.0 | GGML q5_0 | Sin timestamps; sin token `<|mixedcode|>` |
| Trelis/whisper-hinglish-preview | no disponible | ventana Whisper large-v3 (30 s) | hi, en (hinglish) | Apache 2.0 | safetensors (Hugging Face) | Modelo original, con token `<|mixedcode|>` (vocab 51.867) |
| OpenAI Whisper large-v3 | no disponible | ventana 30 s | multilingüe (incluye hi, en) | MIT | safetensors, GGML | Base del fine-tune; no específico de hinglish |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No produce timestamps utilizables; hay que alimentarlo con fragmentos cortos de audio.
- El token especial `<|mixedcode|>` del modelo original no está disponible en esta conversión; se eliminó de embeddings y capa de salida.
- Solo se ofrece cuantización q5_0 en este repositorio.
- Idiomas limitados a hi y en; no se documenta soporte para otros idiomas.
- Riesgo de alucinación y errores de transcripción propio de los modelos Whisper, especialmente en audio ruidoso o con mezcla de idiomas; no se aportan métricas de error (WER) en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base (Whisper large-v3 es MIT) y del dataset Vaani.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- El modelo se publica para la app FlickWise; no se documenta soporte ni mantenimiento fuera de ese contexto.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/flickwise/whisper-hinglish-preview-ggml
- Modelo base: https://huggingface.co/Trelis/whisper-hinglish-preview
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Trelis (autor del modelo original): https://huggingface.co/Trelis
