# givia/whisper-large-v3-turbo-persian-gguf

## Resumen

Whisper large-v3-turbo Persian GGUF es una distribucion cuantizada del modelo de reconocimiento automatico del habla (ASR) de OpenAI Whisper large-v3-turbo, afinado para persa (farsi) por el usuario givia y empaquetado en formato GGUF para su uso con transcribe.cpp. El modelo resuelve la transcripcion de audio en persa irani con una tasa de error por palabra (WER) competitiva, ofreciendo variantes cuantizadas que van desde 536 MB hasta 1,6 GB, lo que permite desplegarlo en hardware modesto.

La relevancia de esta ficha radica en que la version v4 (28 de noviembre de 2026) corrige un problema grave de la v3: la generacion de palabras inventadas sobre musica, aplausos y silencios. En la v4, sobre 153 clips de audio no vocal, el modelo no escribe ninguna palabra, frente al 98 % de clips con palabras inventadas en la v3. Las cuantizaciones Q8_0 y Q4_K_M apenas pierden precision respecto a F16 (diferencia media de WER de aproximadamente 0,7 puntos), lo que convierte a Q4_K_M en una opcion por defecto muy razonable.

El modelo base tiene 808.904.208 parametros y se distribuye bajo licencia CC-BY-4.0. Esta pensado exclusivamente para persa irani y no ha sido probado en otras variantes del idioma. La ficha se centra en los archivos GGUF, aunque el autor mantiene tambien los pesos originales en transformers y un archivo GGML para whisper.cpp en el repositorio principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.904.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Persa (fa), solo persa irani probado |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (tambien existen pesos transformers y GGML en el repo principal) |

## Arquitectura y entrenamiento

El modelo es un Whisper large-v3-turbo, es decir, la variante "turbo" de Whisper large-v3 con un decoder reducido a 4 capas (frente a las 32 del large-v3 original), lo que reduce el numero de parametros a aproximadamente 809 millones y acelera la inferencia manteniendo la calidad del encoder. La arquitectura es un transformer encoder-decoder con atencion completa, disenado para transcripcion y traduccion de voz, con ventanas de audio de 30 segundos procesadas de forma secuencial.

El afinamiento a persa se realizo sobre datos con licencia CC-BY, segun indica el autor: FLEURS (Google, CC-BY-4.0), YODAS2 (ESPnet/CMU, CC-BY-3.0) y videos y subtitulos de 96 canales de YouTube con licencia Creative Commons, con horas de audio de entrenamiento detalladas por canal en la model card principal. No se especifica en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion. La conversion a GGUF se realizo con el script `convert-whisper.py` de transcribe.cpp y la cuantizacion con `transcribe-quantize`.

## Capacidades

- Transcripcion de voz a texto en persa (farsi) con salida de texto plano.
- Deteccion automatica de idioma (aunque se recomienda forzar `-l fa` en clips cortos o ruidosos).
- Segmentacion por pausas y procesamiento de audio de larga duracion (el autor evalua un podcast de 70 minutos).
- Manejo robusto de audio no vocal: la v4 no genera palabras sobre musica, aplausos o silencios.
- Procesamiento por lotes mediante `transcribe-cli` clip a clip.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo ASR puro).
- No soporta vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de podcasts en persa: el modelo esta evaluado especificamente sobre un podcast de 70 minutos no visto durante el entrenamiento, con un WER de 11,5-12,3 % en las variantes cuantizadas, lo que lo hace adecuado para generar transcripciones editables de episodios completos.
- Subtitulado de videos de YouTube en persa: el modelo fue afinado con subtitulos de canales de YouTube y alcanza un WER de 16,5-17,5 % en ese dominio, por lo que puede integrarse en pipelines de generacion de subtitulos automaticos.
- Transcripcion de reuniones y entrevistas: con Q4_K_M en CPU transcribe aproximadamente 8 veces mas rapido que tiempo real en un procesador de escritorio, lo que permite procesar grabaciones de forma local sin GPU.
- Archivado y busqueda de contenido audiovisual: al transcribir audio a texto se puede indexar y buscar en bibliotecas de video o audio en persa, usando la ventana de 30 segundos por segmento para alinear marcas temporales.
- Investigacion linguistica y sociolinguistica: el modelo permite transcribir corpus de habla persa para analisis de vocabulario, frecuencia de terminos o estudio de variantes, aunque solo se ha probado persa irani.
- Atencion al cliente basada en voz: transcripcion de llamadas o mensajes de voz en persa para su posterior analisis o enrutamiento, aprovechando el bajo coste de la cuantizacion Q4_K_M (536 MB) para despliegue en servidores modestos.
- Accesibilidad: generacion de subtitulos para contenido en persa dirigido a personas con discapacidad auditiva, con la ventaja de que la v4 no inventa texto en pasajes musicales o silencios.

## Benchmarks y rendimiento

Tasa de error por palabra (WER, %, menor es mejor) sobre los mismos subconjuntos de test fijos de la model card principal. Cada conjunto se ejecuto con `transcribe-cli` clip a clip.

| Archivo | Tamano | FLEURS | YouTube | YODAS2 | Neyshekar | Media | Podcast |
|---|---|---|---|---|---|---|---|
| Modelo transformers (referencia) | 1,6 GB | 6,9 | 14,3 | 22,5 | 5,7 | 12,4 | 11,8 |
| F16.gguf | 1,6 GB | 6,7 | 16,5 | 28,7 | 5,7 | 14,4 | 12,2 |
| Q8_0.gguf | 886 MB | 6,8 | 16,6 | 30,9 | 5,9 | 15,1 | 11,7 |
| Q6_K.gguf | 693 MB | 6,7 | 17,5 | 30,2 | 5,7 | 15,0 | 12,2 |
| Q5_K_M.gguf | 620 MB | 6,7 | 17,0 | 29,7 | 6,0 | 14,9 | 11,5 |
| Q4_K_M.gguf | 536 MB | 6,9 | 17,0 | 30,1 | 6,1 | 15,0 | 12,3 |

Observaciones del autor: las cuantizaciones se mantienen dentro de aproximadamente 0,7 puntos de WER medio respecto a F16; los archivos GGUF quedan unos 2 puntos por detras del modelo transformers, principalmente en audio conversacional ruidoso (YODAS2), y el autor atribuye la diferencia a la decodificacion de transcribe.cpp, no a la conversion ni a la cuantizacion. Sobre 153 clips de musica, aplausos y silencio, la v4 Q8_0 no escribio ninguna palabra, mientras que la v3 Q8_0 escribio palabras en el 98 % de los clips (5,8 palabras por clip).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB para F16, 886 MB para Q8_0, 693 MB para Q6_K, 620 MB para Q5_K_M y 536 MB para Q4_K_M (tamano de los pesos; el consumo real anade overhead de runtime).
- GPU recomendadas: cualquier GPU NVIDIA con al menos 2-4 GB de VRAM para las variantes cuantizadas; el build de transcribe.cpp admite `-DTRANSCRIBE_CUDA=ON` para NVIDIA. No se especifican modelos concretos de GPU en la informacion disponible.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna puede ejecutar las variantes Q4_K_M y Q8_0.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`, con soporte CUDA opcional); el autor tambien menciona whisper.cpp/FFmpeg GGML y pesos transformers en el repositorio principal.
- Latencia y throughput: en CPU, Q4_K_M transcribe aproximadamente 8 veces mas rapido que tiempo real en un procesador de escritorio. No se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER persa (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| givia/whisper-large-v3-turbo-persian-gguf (Q4_K_M) | 808,9 M | 30 s por segmento | 15,0 media (FLEURS 6,9; YouTube 17,0; YODAS2 30,1; Neyshekar 6,1) | CC-BY-4.0 | GGUF, transformers, GGML |
| givia/whisper-large-v3-turbo-persian (transformers) | 808,9 M | 30 s por segmento | 12,4 media (FLEURS 6,9; YouTube 14,3; YODAS2 22,5; Neyshekar 5,7) | CC-BY-4.0 | transformers |
| Whisper large-v3-turbo original (OpenAI) | 809 M | 30 s por segmento | no disponible para persa en la informacion | MIT | transformers, whisper.cpp, GGML |

La comparativa se limita a las variantes del mismo modelo base y al Whisper large-v3-turbo original, ya que no se han proporcionado datos de benchmarks de otros modelos ASR en persa. El modelo transformers del mismo autor es la referencia de mayor precision; los GGUF sacrifican aproximadamente 2 puntos de WER medio a cambio de un despliegue mas ligero y local.

## Limitaciones y advertencias

- El habla ruidosa, con solapamientos o muy rapida es mas dificil de transcribir; el WER en YODAS2 (audio conversacional ruidoso) supera el 28 % en los GGUF.
- Los nombres poco frecuentes y el vocabulario literario o tecnico concentran la mayor parte de los errores.
- Los numeros se escriben de forma inconsistente, alternando digitos y palabras.
- Solo se ha probado persa irani; no hay garantias para otras variantes del persa (dari, tayiko) ni para otros idiomas.
- La deteccion automatica de idioma puede fallar en clips cortos o ruidosos; se recomienda forzar `-l fa`.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero obliga a citar la autoria y mantener la licencia en obras derivadas; conviene revisar las obligaciones de atribucion de los datos de entrenamiento (FLEURS, YODAS2 y canales de YouTube).
- Riesgo de alucinacion: aunque la v4 corrige la invencion de palabras en musica y silencios, el autor advierte que pasajes largos de musica aun pueden producir alguna palabra suelta.
- Los archivos GGUF pierden aproximadamente 2 puntos de WER medio frente al modelo transformers; para maxima precision debe usarse el modelo transformers.
- El autor pide a los titulares de derechos que contacten via discussion si creen que su material se uso incorrectamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/givia/whisper-large-v3-turbo-persian-gguf
- Modelo base (transformers): https://huggingface.co/givia/whisper-large-v3-turbo-persian
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- FLEURS (Google): no disponible como enlace directo en la informacion
- YODAS2 (ESPnet/CMU): no disponible como enlace directo en la informacion
