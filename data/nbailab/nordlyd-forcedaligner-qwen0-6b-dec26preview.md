# NbAiLab/nordlyd-forcedaligner-qwen0.6B-dec26preview

## Resumen
Nordlyd Forced Aligner Qwen 0.6B (preview de diciembre de 2026) es un modelo de alineamiento forzado de audio y transcripcion para noruego, desarrollado por la Biblioteca Nacional de Noruega (NbAiLab) como parte de la familia Nordlyd de modelos de voz. Su tarea es tomar un audio y su transcripcion correspondiente y asignar a cada palabra una marca temporal exacta de inicio y fin, algo imprescindible para subtitulado, analisis fonetico y corpus orales anotados. Deriva por ajuste fino del modelo base Qwen/Qwen3-ForcedAligner-0.6B, que emplea una cabeza de clasificacion sobre tramas de 80 ms.

El modelo tiene 917,7 millones de parametros en formato safetensors (repo de 3,7 GB) y trabaja de forma nativa con audios de hasta 300 segundos, con un techo duro del clasificador de 399,92 s. Para grabaciones mas largas debe trocearse. Ademas de las marcas temporales, detecta palabras alucinadas o no alineadas marcandolas con duracion cero, lo que ayuda a filtrar errores tipicos de pipelines ASR.

Es relevante ahora porque cubre un hueco practico: los sistemas ASR de codigo abierto rara vez ofrecen alineamiento a nivel de palabra robusto para lenguas nordicas, y este preview incluye un decodificador Viterbi monotono opcional que corrige inconsistencias de orden temporal del argmax estandar. La licencia Apache 2.0 facilita su integracion, aunque el autor advierte explicitamente que es una version de revision y no debe usarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3-ASR, con cabeza de clasificacion de 5000 clases y resolucion de trama de 80 ms |
| Parametros totales | 917.728.896 (0,6B nominales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio nativo de hasta 300 s (techo del clasificador 399,92 s); audio mayor requiere troceado |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Noruego (`no`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-ForcedAligner-0.6B, un alineador de audio basado en la familia Qwen3-ASR. La entrada es audio mono a 16 kHz junto con la transcripcion noria correspondiente; la salida es una secuencia de tramas de 80 ms etiquetadas por una cabeza de clasificacion de 5000 clases, que se traducen a tiempos de inicio y fin por palabra. El ajuste fino de NbAiLab se realizo sobre datos noruegos y amplia la duracion de entrenamiento hasta 300 s, frente a versiones previas limitadas a 180 s.

Entre las innovaciones destacadas esta el entrenamiento con variantes morfologicas noruegas estrictas 1 a 1 (por ejemplo, formas verbales o de genero alternativas), lo que reduce las caidas falsas de palabras cuando la ortografia del transcript difiere de la inflexion hablada. Tambien se incluye un decodificador Viterbi monotono opcional (`viterbi_decode.py`) que impone una secuencia global de marcas temporales no decreciente y reduce aproximadamente a la mitad las caidas residuales de palabras respecto al argmax estandar. No se detalla en la informacion disponible el volumen exacto de horas de entrenamiento ni la composicion completa del dataset.

## Capacidades
- Alineamiento forzado de palabras: asigna `start_time` y `end_time` en segundos a cada palabra de un transcript noruego sobre audio de hasta 300 s nativos.
- Deteccion de palabras alucinadas o no alineadas: marca con duracion cero (`start_time == end_time`) las palabras sin correspondencia acustica.
- Rechazo de inserciones fantasma: segun la model card, alcanza F1 de 91,07 % en inserciones de una palabra y 96,96 % en rafagas de 2-3 palabras en los conjuntos sinteticos de evaluacion.
- Robustez morfologica: tolera variantes de inflexion noruega en el transcript (por ejemplo, formas alternativas de una misma palabra) sin descartar la palabra.
- Dos modos de inferencia: argmax estandar con `qwen-asr` sin codigo adicional, o decodificacion Viterbi exacta y monotona con el script incluido.
- Integracion con ASR: puede combinarse con Nordlyd ASR (Transformers o vLLM) para anadir marcas temporales a una transcripcion automatica.
- Salida compatible con Praat para inspeccion y edicion manual de alineamientos.
- No soporta tool calling, agentes ni vision; su alcance es exclusivamente audio y texto alineado.

## Casos de uso
- Subtitulado de video en noruego: dado un video con transcript revisado, el modelo genera marcas de inicio y fin por palabra para producir subtitulos con sincronizacion precisa, gracias a su resolucion de 80 ms.
- Anotacion de corpus orales: investigadores pueden alinear entrevistas o grabaciones dialectales con su transcripcion para obtener un corpus con tiempos por palabra listo para analisis fonetico o sociolinguistico.
- Post-procesado de pipelines ASR: combinado con Nordlyd ASR, anade timestamps a nivel de palabra a transcripciones automaticas, y las palabras marcadas con duracion cero senalan posibles errores del ASR que conviene revisar.
- Analisis de discurso parlamentario: el conjunto Rundkast sugiere buen rendimiento en audio de difusion; permite estudiar ritmo, pausas y duracion de intervenciones en sesiones grabadas.
- Verificacion de calidad de transcripciones: las palabras no alineadas funcionan como indicador automatico de errores u omisiones en el transcript, util en control de calidad de servicios de transcripcion.
- Investigacion en fonetica y prosodia: la salida por palabra con marcas temporales y la opcion de exportar a Praat facilita medir duraciones, detectar pausas y estudiar patrones de habla.
- Archivado y busqueda en bibliotecas digitales: la Biblioteca Nacional de Noruega puede indexar grabaciones historicas por palabra y permitir busquedas con salto al instante exacto del audio.

## Benchmarks y rendimiento
La model card cita resultados sobre `NbAiLab/nb-asr-forced-alignment-evaluation` (499 clips de lectura NB Tale, 500 clips parlamentarios/de difusion Rundkast y 464 clips de difusion ruidosa) y sobre suites sinteticas de errores ASR. Los datos concretos disponibles en la informacion proporcionada son los siguientes:

| Metrica | Valor |
|---|---|
| Precision exacta en NB Tale (audio < 30 s, argmax) | 70,15 % |
| Precision exacta en NB Tale (Viterbi) | 70,00 % |
| Precision exacta en Rundkast (argmax) | 73,71 % |
| Precision exacta en Rundkast (Viterbi) | 73,67 % |
| Fronteras de palabra dentro de ±80 ms (NB Tale/Rundkast) | 95,3 %–96,4 % |
| F1 en insercion de 1 palabra (alucinacion) | 91,07 % |
| F1 en rafagas de 2-3 palabras insertadas | 96,96 % |
| Caida falsa de palabras reales en NB Tale | 0,26 % |
| Caida falsa de palabras reales en Rundkast | 0,46 % |

No se dispone de comparaciones numericas con otros alineadores en la informacion proporcionada, salvo las mejoras relativas frente al preview de noviembre de 2026 que la model card menciona de forma cualitativa.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 2 GB en fp16 para los 0,6B parametros, mas el overhead del procesador de audio y del decoder; en la practica, entre 2 y 4 GB segun lote y longitud de audio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060 o superior es suficiente. Para procesar lotes grandes o audio de 5 minutos, se recomienda RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o RTX 4090.
- Opciones de despliegue: la libreria `qwen-asr` (referenciada en la model card), integracion con Transformers y con vLLM para el pipeline ASR combinado. No se mencionan soportes de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Nordlyd Forced Aligner Qwen 0.6B (este) | 917,7 M | 300 s nativos | Noruego | Apache 2.0 | Preview de revision, no para produccion; incluye Viterbi |
| Qwen/Qwen3-ForcedAligner-0.6B (base) | 0,6B | No disponible | No disponible | No disponible | Modelo base sin ajuste fino para noruego |
| Nordlyd ASR Qwen 0.6B (diciembre 2026) | 0,6B | No disponible | Noruego | Apache 2.0 | Modelo hermano de reconocimiento de voz, no de alineamiento |

No se dispone de datos de benchmarks comparativos con otros alineadores forzados (por ejemplo, basados en wav2vec2 o WhisperX) en la informacion proporcionada.

## Limitaciones y advertencias
- Version preview: el autor indica explicitamente que el modelo es solo para revision y que no debe usarse en produccion.
- Solo noruego: no esta entrenado ni evaluado para otras lenguas; su uso en castellano u otros idiomas dara resultados no fiables.
- Dependencia del transcript: la calidad del alineamiento depende de que el transcript coincida razonablemente con el audio; errores graves del ASR degradan la salida.
- Duracion limitada: audios de mas de 300 s deben trocearse, y el techo duro del clasificador es de 399,92 s.
- Riesgo de alucinacion y caidas falsas: aunque el modelo detecta palabras no alineadas, persisten tasas de error (0,26 %–0,46 % de caidas falsas en los conjuntos limpios) y pueden aparecer marcas temporales erroneas en audio ruidoso.
- Sesgos: no se documentan sesgos especificos; al entrenarse con datos noruegos, puede rendir peor en dialectos o acentos poco representados.
- Licencia Apache 2.0: permite uso comercial, pero al ser un preview el autor desaconseja su uso en produccion y no ofrece garantias.
- Sin soporte de cuantizacion documentado: no se detallan variantes GGUF ni int8, lo que limita opciones de despliegue en entornos con poca memoria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/NbAiLab/nordlyd-forcedaligner-qwen0.6B-dec26preview
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6b
- Modelo hermano ASR: https://huggingface.co/NbAiLab/nordlyd-asr-qwen0.6b-dec26preview
- Preview anterior (noviembre 2026): https://huggingface.co/NbAiLab/nordlyd-forcedaligner-qwen06b-nov26preview
- Dataset de evaluacion: https://huggingface.co/datasets/NbAiLab/nb-asr-forced-alignment-evaluation
- Demo interactiva: https://ai.nb.no/asr-demo
