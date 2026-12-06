# coder543/cohere-transcribe-coreai

## Resumen

Cohere Transcribe Core AI es una conversión del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-03-2026, publicada por el usuario coder543 para el runtime Glade sobre Core AI de Apple. No se trata de un modelo nuevo entrenado desde cero, sino de una cuantización y reempaquetado de los pesos originales de Cohere, fijados a la revisión `76b8b23e8607f35f0265a23d481b338fb0e26aea`, con grafos especializados para ejecutarse en la Neural Engine (ANE) de silicio Apple.

El modelo resuelve transcripción de voz offline (no streaming) en 14 idiomas, con un encoder de 48 capas y un decoder autorregresivo de 8 capas en cuantización W8A16. La innovación principal es el despliegue: los grafos no aceptan audio en bruto, sino que el host Glade aporta el frontend log-mel, el prompt de idioma, los embeddings de tokens y la gestión de caché autorregresiva, lo que permite una transcripción muy rápida en hardware de consumo Apple.

Es relevante ahora porque demuestra que un modelo ASR de tamaño medio puede ejecutarse íntegramente en la Neural Engine de un MacBook Air con 16 GB, alcanzando velocidades de 48× a 91× en tiempo real según la duración del audio, con un WER normalizado de Whisper del 1,89% en inglés sobre el discurso de JFK. La licencia Apache 2.0 facilita su integración comercial, aunque el ecosistema de despliegue es muy específico (macOS 27 / iOS 27 y runtime Glade).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (48 capas encoder, 8 capas decoder), conversión para Core AI |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; chunks de audio de hasta 35 segundos con contexto bidireccional completo por chunk |
| Tipos de cuantizacion | W8A16 en encoder y decoder, con proyecciones de posición relativa y salidas de convolución seleccionadas en FP16; embeddings del host en FP32 |
| Idiomas soportados | en, fr, de, es, it, pt, nl, pl, el, ar, ja, zh, vi, ko (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos Core AI (`.aimodel`), `metadata.json`, `decoder-graph.json`, `prompts.json`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder-decoder para ASR. El encoder tiene 48 capas y procesa cada chunk de audio con contexto bidireccional completo; cuatro de sus etapas emplean la formulación completa de posición relativa de Fourier. El decoder tiene 8 capas y es autorregresivo, con tamaños de lote compartidos de 1 y 8, y capacidades de caché de 64, 128, 256, 512 y 1024 tokens. La cuantización es W8A16 en ambos componentes, con proyecciones de posición relativa y ciertas salidas de convolución retenidas en FP16 para preservar precisión. Las tablas de embeddings del host se mantienen en FP32.

No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, ni si hubo RLHF o DPO en la model card proporcionada. La conversión no reentrena el modelo: solo especializa los grafos para el runtime Core AI de Apple. El runtime calificado usa dos peticiones de encoder en vuelo, hasta ocho chunks decodificados de forma independiente, buffers de salida reutilizados y chunks de frontera silenciosa de como máximo 35 segundos, reteniendo todas las muestras de entrada sin descartar palabras ni posiciones de atención.

## Capacidades

- Transcripción de voz offline en 14 idiomas: inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, griego, árabe, japonés, chino, vietnamita y coreano.
- Procesamiento de audio largo mediante chunking con fronteras silenciosas de hasta 35 segundos por chunk.
- Contexto bidireccional completo dentro de cada chunk en el encoder, lo que mejora la coherencia de la transcripción frente a modelos causales puros.
- Decodificación autorregresiva con gestión de caché de hasta 1024 tokens.
- No soporta tool calling ni function calling: es un modelo ASR puro.
- No soporta agentes ni razonamiento multi-paso.
- No proporciona marcas de tiempo por palabra (word timings).
- No acepta audio en bruto directamente: requiere que el host aporte el frontend log-mel, el prompt de idioma, los embeddings y la tokenización.
- Ejecución preferente en Neural Engine (ANE), con trazas que muestran 756 predicciones en ANE y cero intervalos de GPU en el proceso medido.

## Casos de uso

- Transcripción de reuniones y entrevistas en local: el modelo procesa grabaciones largas por chunks de hasta 35 segundos y, en un M3 MacBook Air, transcribe 18 minutos de audio en 11,949 segundos, lo que lo hace adecuado para actas automáticas sin enviar audio a la nube.
- Subtitulado offline de vídeo en 14 idiomas: la velocidad de 48× a 91× en tiempo real permite generar subtítulos de forma más rápida que la reproducción, integrándose en pipelines de postproducción.
- Dictado y notas de voz en aplicaciones iOS 27: el runtime Glade y la especialización para ANE permiten integrar transcripción en apps móviles de Apple con latencia baja y sin conexión.
- Archivado y búsqueda de contenido audiovisual: la transcripción de grabaciones de 18 minutos en menos de 12 segundos facilita indexar grandes volúmenes de audio para búsqueda posterior.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en entornos macOS/iOS, con soporte multilingüe para contenido en árabe, japonés, chino o coreano.
- Investigación en ASR multilingüe: el modelo sirve como referencia cuantizada para comparar el impacto de W8A16 frente a FP32 en calidad de transcripción, dado que el WER normalizado coincide con la referencia FP32 en la validación en inglés.
- Transcripción de reuniones internacionales: al cubrir 14 idiomas, un mismo despliegue puede gestionar contenido en varias lenguas sin cambiar de modelo, útil en organizaciones multinacionales.

## Benchmarks y rendimiento

Los datos publicados se centran en velocidad y calidad de transcripción, no en benchmarks académicos estándar como MMLU o HumanEval (no aplicables a un modelo ASR).

| Prueba | Hardware | Resultado |
|---|---|---|
| Transcripción de 20 s (JFK) | M3 MacBook Air 16 GB, macOS 27 | 0,411 s; 48,6× tiempo real |
| Transcripción de 18 min 15 s (JFK, 36 chunks) | M3 MacBook Air 16 GB, macOS 27 | 11,949 s; 91,7× tiempo real |
| WER normalizado Whisper (18 min, inglés) | M3 MacBook Air | 42/2.220 (1,89%), coincide con referencia FP32 |
| Transcripción completa (JFK) | MacBook Pro M5 Max, 18 CPU / 40 GPU / 64 GB, macOS 27.2.1 | 8,874 s; 123,4× tiempo real (mediana de 3 pasadas CLI) |
| Preparación completa del bundle (caché invalidada) | M3 MacBook Air | 3 min 0,5 s |
| Preparación con caché posterior | M3 MacBook Air | 0,110 s |

No se han publicado resultados de benchmarks estándar (tipo MMLU, GSM8K o HumanEval) en la información disponible, ya que no son aplicables a la tarea ASR. La validación de calidad se limita al inglés (JFK); el resto de idiomas no ha sido cualificado según la model card.

## Requisitos de hardware

- Hardware obligatorio: silicio Apple físico (Apple silicon) con macOS 27 o iOS 27 y el runtime host específico de Glade. No funciona en GPU NVIDIA, AMD ni CPU x86.
- VRAM/memoria: el bundle del repositorio ocupa 2,2 GB; se ha medido en un MacBook Air con 16 GB de memoria unificada. No se especifica el consumo exacto de memoria en ejecución.
- GPU recomendadas: no aplica GPU discreta; el modelo prefiere la Neural Engine (ANE). Se ha validado en M3 (8 núcleos de CPU/GPU según el modelo base) y en M5 Max con 18 núcleos de CPU y 40 de GPU.
- Cabe en hardware de consumo Apple: sí, validado en MacBook Air M3 de 16 GB.
- Opciones de despliegue: exclusivamente el runtime Glade sobre Core AI de Apple. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,411 s para 20 s de audio (48,6×) y 11,949 s para 18 min 15 s (91,7×) en M3; 8,874 s (123,4×) en M5 Max. La primera preparación puede tardar varios minutos (3 min 0,5 s medidos); las ejecuciones posteriores con caché tardan 0,110 s en preparar.
- La especialización de los archivos `.aimodel` depende del dispositivo; cambios de sistema operativo, dispositivo o aplicación, o la evicción de caché, pueden requerir una nueva especialización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Cohere Transcribe Core AI (esta ficha) | no disponible | chunks de hasta 35 s | 14 | Apache 2.0 | Core AI / Glade en Apple silicon |
| CohereLabs/cohere-transcribe-03-2026 (original) | no disponible | no disponible | 14 | Apache 2.0 | Framework estándar (no especificado) |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s por ventana | ~99 | MIT | CPU, GPU, llama.cpp, faster-whisper |
| Whisper large-v3-turbo | 809 M | 30 s por ventana | ~99 | MIT | CPU, GPU, llama.cpp, faster-whisper |

La comparación con Whisper es pertinente por tarea (ASR multilingüe) y por el uso del WER normalizado de Whisper como métrica de referencia en la model card. Sin embargo, no se dispone de datos de WER comparativos entre Cohere Transcribe y Whisper en la información proporcionada, por lo que no es posible establecer una comparación de calidad. La principal diferencia es el ecosistema: Whisper se despliega en múltiples runtimes, mientras que esta conversión está atada a Apple silicon y al runtime Glade.

## Limitaciones y advertencias

- Solo funciona en silicio Apple con macOS 27 o iOS 27 y el runtime host de Glade; no es portable a otros entornos.
- La validación de calidad se ha realizado únicamente en inglés (discurso de JFK); los otros 13 idiomas no han sido cualificados y su calidad es desconocida.
- No proporciona marcas de tiempo por palabra, lo que limita su uso en subtitulado sincronizado fino.
- Es transcripción offline, no streaming: el encoder procesa chunks completos con contexto bidireccional, lo que impide uso en tiempo real continuo.
- No acepta audio en bruto: requiere que el host implemente el frontend log-mel, el prompt de idioma, los embeddings y la tokenización, lo que añade complejidad de integración.
- La primera preparación puede tardar varios minutos (3 min 0,5 s medidos) y puede repetirse si cambia el sistema operativo, el dispositivo o la aplicación, o si se evicta la caché.
- El estado de la caché de ANE no es completamente observable; los tiempos medidos no garantizan tiempos de instalación limpia en todos los dispositivos.
- Riesgo de alucinación inherente a los modelos ASR: posibles omisiones, repeticiones o transcripciones incorrectas en audio con ruido, acentos o solapamientos de habla.
- Sesgos: no se documentan sesgos específicos, pero al ser un modelo entrenado por Cohere, puede heredar sesgos del dataset original, no disponible en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime Glade y de Core AI de Apple puede imponer restricciones prácticas de distribución y plataforma.
- El repositorio tiene solo 139 descargas y 1 like, lo que sugiere una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/coder543/cohere-transcribe-coreai
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Revisión fijada del modelo base: `76b8b23e8607f35f0265a23d481b338fb0e26aea`
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
