# eliehabib/cohere-transcribe-2.0-localscribe-pro

## Resumen

Local Scribe Pro es un paquete de pesos pre-cuantizados del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 (2.150 millones de parámetros, licencia Apache 2.0), publicado por el usuario eliehabib. El paquete está optimizado específicamente para GPUs Metal de Apple Silicon, con el objetivo de permitir la inferencia local sin Python y sin conversión en tiempo de ejecución, mediante mapeo directo en memoria (mmap) de los ficheros de pesos.

La relevancia de esta ficha reside en que traslada un modelo ASR de tamaño medio a un formato compacto de precisión mixta que reduce el peso en disco un 82,5 % respecto a BF16 (de 4,29 GB a 748,9 MB), manteniendo un WER combinado del 2,54 % sobre un conjunto de validación propio. Es una alternativa orientada a despliegues en Mac con GPU integrada, donde el espacio y el ancho de banda de memoria son limitados.

El modelo base es un sistema ASR con arquitectura encoder-decoder de tipo Conformer, con cabeceras específicas de timestamps a nivel de palabra (CTC y convolucionales) incluidas en el paquete. No se dispone de información pública sobre el pipeline oficial ni sobre los idiomas declarados en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder Conformer (modelo base Cohere Transcribe 2.0) |
| Parámetros totales | 2.150 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mezcla de q2_k64, q3_k64, q4_k64, q4 (g32) y FP16/FP32 en cabeceras de alineamiento |
| Idiomas soportados | no disponible en la model card; validación con inglés (LibriSpeech) y árabe (FLEURS) |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.bin` (formato propietario del bundle, compatible con mmap en Metal) |

## Arquitectura y entrenamiento

El modelo base Cohere Transcribe 2.0 emplea una arquitectura encoder-decoder de tipo Conformer, con un encoder de 48 bloques (numerados `enc.0` a `enc.47`) y un decoder autorregresivo de 8 bloques (`dec.0` a `dec.7`). El encoder incluye un subsampler (`sub.out.w`) y módulos de atención cruzada en el decoder (`dec.*.cross.kv.w`). El paquete añade cabeceras de timestamps a nivel de palabra bajo el directorio `align/`, con una proyección CTC y convoluciones de frontera en FP16/FP32.

El proceso de cuantización aplicado por el autor es una mezcla por capas: las FFN del encoder (45 bloques) usan q2_k64 con super-escalas `u8s` por fila y refinamiento Lloyd-Max por mínimos cuadrados; las capas de atención del encoder, las convoluciones del Conformer y las capas críticas de frontera y CTC (48 bloques más `enc.0.ff1`, `enc.18.ff2` y `enc.47.ff2`) usan q3_k64; el subsampler y las claves/valores de atención cruzada usan q4_k64; el decoder usa q4 con grupo 32 y escalas `u8s`, y el embedding y la cabeza de tokens usan q4 con escalas FP16. No se dispone de información sobre el dataset de entrenamiento original del modelo base, el número de tokens ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés y árabe según la validación del autor, con soporte de otros idiomas no especificado.
- Generación de timestamps a nivel de palabra mediante cabeceras CTC y convolucionales dedicadas.
- Inferencia local en GPUs Metal de Apple Silicon sin dependencia de Python ni de Core ML.
- Carga por mmap de los pesos, sin conversión en tiempo de ejecución.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción local en macOS: el paquete se carga directamente por mmap en una GPU Metal, permitiendo transcribir audio sin enviar datos a la nube y sin instalar Python ni Core ML.
- Subtitulado con marcas temporales: las cabeceras de timestamps a nivel de palabra permiten generar subtítulos sincronizados para vídeo o pódcast en inglés y árabe.
- Procesamiento por lotes de audio de reuniones: la latencia de ~53 ms para un clip de 8,2 s en Metal 4 (unas 153 veces tiempo real) hace viable transcribir horas de audio en minutos en un Mac.
- Asistentes de voz en aplicaciones de escritorio: al ser un bundle compacto de 748,9 MB, puede empaquetarse dentro de una aplicación nativa de macOS sin inflar la distribución.
- Investigación en ASR de bajo recurso: el paquete permite ejecutar el modelo base en hardware de consumo para experimentar con adaptación o evaluación en nuevos idiomas.
- Transcripción de contenido en árabe: la validación reporta un 2,30 % de WER en FLEURS AR, lo que lo hace adecuado para tareas de transcripción en ese idioma con revisión humana ligera.
- Prototipado rápido de pipelines de voz: la ausencia de conversión en tiempo de ejecución simplifica la integración en herramientas de línea de comandos o scripts nativos.

## Benchmarks y rendimiento

| Conjunto de evaluación | WER |
|---|---|
| LibriSpeech EN (30 clips no vistos) | 2,83 % |
| FLEURS AR (30 clips no vistos) | 2,30 % |
| Combinado (473 palabras) | 2,54 % |

| Plataforma | Latencia (clip de 8,2 s en árabe) | Factor tiempo real |
|---|---|---|
| Metal 4 | ~53 ms | ~153x |
| Metal 3.1 | ~80 ms | ~102x |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni otros) en la información disponible. Los datos anteriores son los reportados por el autor del paquete y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: el paquete ocupa 748,9 MB en disco y se carga por mmap, por lo que la memoria unificada necesaria es del orden de 0,7-1 GB, dependiendo del runtime.
- GPU recomendadas: GPUs Metal de Apple Silicon (series M1, M2, M3 y M4); el autor reporta mejor latencia en Metal 4 que en Metal 3.1.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no se documenta soporte para GPUs NVIDIA o AMD.
- Opciones de despliegue: carga directa por mmap en Metal; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: ~53 ms por clip de 8,2 s en Metal 4 y ~80 ms en Metal 3.1, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Local Scribe Pro (este paquete) | 2,15 B | no disponible | 2,54 % combinado (EN+AR, validación propia) | Apache 2.0 | Hugging Face |
| Cohere Transcribe 2.0 (base) | 2,15 B | no disponible | no disponible | Apache 2.0 | Hugging Face (CohereLabs) |
| Nano Q4 (referencia del autor) | no disponible | no disponible | ~40 % más errores en árabe que este paquete | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas ASR de la misma categoría (Whisper, Parakeet u otras) en la información proporcionada.

## Limitaciones y advertencias

- La validación se limita a 30 clips de LibriSpeech EN y 30 de FLEURS AR (473 palabras en total); es una muestra pequeña y no representativa de condiciones reales de audio.
- No se documentan los idiomas oficialmente soportados por el modelo base; el uso en idiomas distintos del inglés y el árabe no está validado.
- El formato de pesos es propietario del bundle y solo es compatible con el runtime Metal del autor; no es portable a otros motores de inferencia.
- La cuantización agresiva (q2_k64 en 45 bloques del encoder) puede degradar la precisión en audio con ruido, acentos marcados o dominios alejados del conjunto de validación.
- El repositorio no tiene descargas ni likes y fue creado y actualizado el mismo día; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Riesgo de alucinación en pasajes de audio ininteligible, habitual en modelos ASR encoder-decoder; se recomienda revisión humana en transcripciones críticas.
- La licencia Apache 2.0 del paquete permite uso comercial, pero conviene verificar las condiciones del modelo base Cohere Transcribe 2.0 antes de desplegarlo.

## Enlaces

- Repositorio del paquete: https://huggingface.co/eliehabib/cohere-transcribe-2.0-localscribe-pro
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
