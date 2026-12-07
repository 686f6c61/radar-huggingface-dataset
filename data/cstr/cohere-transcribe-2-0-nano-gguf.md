# cstr/cohere-transcribe-2.0-nano-GGUF

## Resumen

Cohere Transcribe 2.0 Nano es un modelo compacto de reconocimiento automático del habla (ASR) desarrollado por CohereLabs, con 456 millones de parámetros. Esta ficha concreta corresponde a la versión cuantizada en formato GGUF publicada por el usuario cstr, pensada para ejecutarse en CrispASR, un runtime en C++/ggml que permite inferencia en CPU, Metal, CUDA y Vulkan sin necesidad de Python ni de PyTorch. El modelo base es un checkpoint de tipo FastConformer con decodificador transformer, orientado a transcripción multilingüe con marcas de tiempo a nivel de palabra.

El modelo resuelve el problema de la transcripción de audio en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino), con detección automática de idioma, modos de transcripción verbatim o limpia, y marcas de tiempo de palabra con resolución de 10 ms generadas por cabeceras propias del modelo (CTC y word boundary). Su tamaño reducido (284-919 MB según cuantización) lo hace adecuado para despliegues en hardware modesto, incluidos VPS de cuatro núcleos y equipos Apple Silicon.

La relevancia actual radica en que ofrece una alternativa ligera y de licencia Apache 2.0 a modelos ASR propietarios o de mayor tamaño, con paridad casi exacta respecto a la implementación de referencia de Cohere en F16 (56/58 transcripciones idénticas, CER del 0,019%) y una calidad que se mantiene estable incluso en cuantizaciones agresivas Q4_K (CER del 0,715% respecto a la referencia, WER medio del 11,2-11,3% sobre FLEURS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + decoder transformer con cross-attention; cabeceras CTC y word boundary para timestamps |
| Parametros totales | 456.018.823 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | chunks de audio de hasta 35 s (segmentacion automatica con solapamiento) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K, Q5_0, Q4_K |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14) + deteccion automatica |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El encoder es un FastConformer de 24 bloques con dimensión 768 y 8 cabezas de atención. Cada bloque emplea pre-RMSNorm con FFN macaron de tipo SwiGLU (dimensión 2304), self-attention con RoPE y QK RMSNorm por cabeza, y un módulo convolucional con GLU, convolución depthwise de kernel 9, BatchNorm y SiLU. El front-end procesa log-mel de 128 bins con ventanas de 25 ms y salto de 10 ms, pre-énfasis de 0,97 y normalización por feature; el subsampling es de 8x mediante tres convoluciones stride-2 con SiLU, lo que produce frames de encoder de 80 ms.

El decodificador tiene 4 capas con dimensión 1024, self-attention GQA (8 cabezas de query, 4 de KV, dimensión de cabeza 128) con RoPE y QK-norm, cross-attention con QK-norm, SwiGLU de 3072, RMSNorm y embedding de salida atado, con un vocabulario BPE de 16.384 tokens. El prompt de control incluye etiquetas de contexto, transcripción, puntuación, modo verbatim o clean y idioma. Las marcas de tiempo se obtienen de dos cabeceras: una CTC sobre el bloque 8 del encoder (14.964 piezas más blank, alineadas sobre frames de 80 ms) y una cabecera de frontera de palabra sobre el bloque 18 más log-mel (cuatro bloques convolucionales dilatados) que sitúa inicios y finales de palabra en frames de 10 ms. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Transcripción de audio a texto en 14 idiomas con detección automática de idioma.
- Modo verbatim (conserva muletillas, falsos arranques y repeticiones) y modo clean (los elimina).
- Marcas de tiempo a nivel de palabra con resolución de 10 ms mediante cabeceras propias, exportables a SRT y JSON.
- Modo de timestamps basado solo en CTC (80 ms) como alternativa.
- Búsqueda por haz (beam search) configurable.
- Segmentación automática de audio largo en chunks de 35 s con cortes en los 100 ms más silenciosos de la ventana final, manteniendo continuidad de tiempos entre chunks.
- Ejecución en CPU, Metal, CUDA y Vulkan mediante CrispASR, con CLI, servidor y bindings para Python, Go, Rust, Dart, Java, C#, Ruby.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Subtitulado automático de vídeo y podcast: el modelo genera SRT con marcas de tiempo de palabra a 10 ms, lo que permite crear subtítulos sincronizados sin post-procesado de alineación. Adecuado por su precisión temporal y su bajo coste de cómputo en CPU.
- Transcripción de reuniones y actas: con chunks de 35 s y continuidad de tiempos, puede procesar grabaciones largas en un VPS de cuatro núcleos a 5-9x tiempo real, generando actas con habla limpia en modo clean.
- Indexación y búsqueda de archivos de audio: la salida JSON con timestamps de palabra permite construir índices de búsqueda por término sobre archivos de audio o vídeo, con precisión de 10 ms para saltar al instante exacto.
- Atención al cliente y análisis de llamadas: transcripción multilingüe de grabaciones telefónicas en 14 idiomas con detección automática, útil para analítica de conversaciones y control de calidad.
- Aplicaciones de accesibilidad en tiempo real: al ejecutarse en Apple Silicon a 17-18x tiempo real con Metal, puede alimentar subtítulos en vivo en aplicaciones de escritorio o móviles.
- Procesamiento por lotes en entornos sin GPU: la cuantización Q8_0 (504 MB) ofrece un CER del 0,048% respecto a la referencia y un pico de RSS de 0,68 GB, lo que permite desplegar transcripción masiva en contenedores pequeños sin acelerador.
- Transcripción de contenido educativo y de investigación: el soporte de 14 idiomas y el modo verbatim permiten conservar fielmente el habla espontánea en entrevistas o clases, útil en estudios lingüísticos.

## Benchmarks y rendimiento

Paridad de transcripción respecto a la implementación de referencia de Cohere (conjunto de 58 clips de prueba: 28 clips FLEURS, 2 por idioma, en modos verbatim y clean, más un clip con disfluencias en inglés):

| Archivo | Tamano | Transcripciones exactas (de 58) | CER vs Cohere | Tiempos de palabra identicos (de 953) |
|---|---|---|---|---|
| F16 | 919 MB | 56/58 | 0,019% | 934/953 (951 dentro de 10 ms) |
| Q8_0 | 504 MB | 55/58 | 0,048% | 928/953 (948) |
| Q6_K | 398 MB | 48/58 | 0,135% | 883/953 (911) |
| Q5_K | 339 MB | 51/58 | 0,222% | 837/953 (871) |
| Q5_0 | 339 MB | 47/58 | 0,203% | 880/953 (923) |
| Q4_K | 284 MB | 31/58 | 0,715% | 767/953 (816) |

Calidad sobre FLEURS: WER medio normalizado del 11,2-11,3% en los idiomas con separación de palabras, sin diferencias significativas entre cuantizaciones.

Rendimiento en CPU x86 AVX512 (4 hilos, clip alemán de 25 s, VPS compartido con carga 4-5, variación esperada de ±20%):

| Archivo | Encoder | Decode | ms/token | Timestamps | Total | x tiempo real | RSS pico |
|---|---|---|---|---|---|---|---|
| F16 | 2,9 s | 0,61 s | 11,7 | 0,16 s | 3,7 s | 6,8x | 1,08 GB |
| Q8_0 | 4,4 s | 0,48 s | 9,3 | 0,19 s | 5,1 s | 4,9x | 0,68 GB |
| Q6_K | 3,1 s | 0,42 s | 8,1 | 0,16 s | 3,8 s | 6,7x | 0,58 GB |
| Q5_K | 3,4 s | 0,43 s | 8,3 | 0,18 s | 4,0 s | 6,2x | 0,52 GB |
| Q4_K | 2,2-2,5 s | 0,34-0,48 s | 6,6-9,1 | 0,17 s | 2,7-3,2 s | 7,9-9,3x | 0,58 GB |
| PyTorch fp32 eager (referencia) | 2,1 s | 2,4 s | 45 | — | 4,5 s | 5,6x | 1,5 GB |

Rendimiento en Metal (Apple M1, 8 núcleos, 16 GB, macOS 26.2, mismo clip, máquina compartida con carga 40-60, valores como cota inferior):

| Archivo | Encoder | Decode | ms/token | Total | x tiempo real | RSS pico |
|---|---|---|---|---|---|---|
| F16 | 0,80 s | 0,47 s | 9,1 | 1,38 s | 18,2x | 1,06 GB |
| Q8_0 | 0,91 s | 0,46 s | 8,9 | 1,47 s | 17,1x | 0,67 GB |
| Q6_K | 1,05 s | 0,43 s | 8,2 | — | — | — |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 0,52-0,68 GB de RSS pico en cuantizaciones Q4_K a Q8_0; 1,06-1,08 GB en F16.
- GPU recomendadas: cualquier GPU con soporte CUDA o Vulkan con al menos 1 GB de memoria; en la práctica, el modelo cabe en GPUs de gama baja. Para máximo rendimiento en Apple Silicon, Metal.
- Cabe en cualquier GPU consumer: GTX 1050 Ti, RTX 3050, RTX 4090, Apple M1 en adelante, e incluso en CPU sin acelerador.
- Opciones de despliegue: CrispASR (CLI, servidor y bindings para Python, Go, Rust, Dart, Java, C#, Ruby). No se menciona soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: en CPU x86 AVX512 de 4 hilos, 2,7-5,1 s para un clip de 25 s (4,9-9,3x tiempo real); en Apple M1 con Metal, 1,38-1,47 s (17-18x tiempo real). El decodificador con KV cache es 4-6x más rápido que PyTorch eager.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada. La model card únicamente compara con la implementación de referencia de Cohere (PyTorch fp32 eager), no con otros modelos ASR. Como referencia cualitativa, el modelo base CohereLabs/cohere-transcribe-2.0-nano (mismo tamaño, 0,45B) y su variante de 2B mencionada en la model card son los únicos comparadores citados, pero no se aportan métricas cruzadas de WER ni de velocidad entre ellos. Para alternativas como Whisper (OpenAI) o Parakeet (NVIDIA), no hay datos en la información disponible.

## Limitaciones y advertencias

- El modelo se distribuye únicamente como pesos GGUF para CrispASR; no se proporcionan pesos en safetensors ni integración con frameworks estándar como transformers o NeMo en este repositorio.
- El chunk máximo es de 35 s; audios más largos requieren segmentación, lo que puede introducir errores en fronteras si el corte no cae en silencio.
- La cuantización Q4_K reduce drásticamente la paridad de transcripción (31/58 exactas, CER del 0,715%), aunque el WER sobre FLEURS se mantiene dentro del ruido. Para producción se recomienda Q8_0.
- Los benchmarks de velocidad se midieron en máquinas compartidas con carga alta, con variación declarada de ±20% en CPU y valores considerados cota inferior en Metal.
- No hay información sobre sesgos demográficos, acentos o variedades dialectales en la información disponible.
- Riesgo de alucinación inherente a los modelos ASR: posibilidad de generar texto no presente en el audio, especialmente en segmentos con ruido o silencio.
- Los idiomas soportados son 14; no se cubren lenguas como el catalán, el gallego o el euskera.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base (CohereLabs/cohere-transcribe-2.0-nano) para obligaciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cstr/cohere-transcribe-2.0-nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
