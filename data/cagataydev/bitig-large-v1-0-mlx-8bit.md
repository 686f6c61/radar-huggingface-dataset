# cagataydev/bitig-large-v1.0-mlx-8bit

## Resumen

Bitig large v1.0 MLX 8-bit es una conversión cuantizada del modelo de reconocimiento automático del habla (ASR) turco `turkish-sa-asr/bitig-large-v1.0`, adaptada al framework MLX de Apple para su ejecución en hardware Apple Silicon (Macs con chip M-series e, indirectamente, dispositivos iOS). La conversión y cuantización la firma el usuario `cagataydev`, no los autores originales del modelo base. El objetivo es ofrecer un ASR especializado en turco que pueda ejecutarse localmente en hardware de Apple con un peso de tan solo 1645 MB, frente al modelo original sin cuantizar.

El modelo hereda la arquitectura del base, que según los tags de Hugging Face corresponde a Whisper (familia `whisper`, librería `mlx-audio`), y está afinado específicamente para turco. No es un modelo multilingüe de propósito general: la model card indica explícitamente que fue entrenado solo en turco, aunque conserva cierta capacidad residual en inglés, claramente inferior a Whisper large v3. Su relevancia actual radica en la posibilidad de desplegar ASR turco de calidad en local, sin depender de servicios en la nube, sobre todo en entornos Apple.

La ficha se centra en esta variante cuantizada a 8 bits; cualquier dato no presente en la model card o en los metadatos de Hugging Face se marca como no disponible. Existe también una variante de 4 bits (878 MB) publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (modelo base `turkish-sa-asr/bitig-large-v1.0`), convertido a MLX y cuantizado a 8 bits |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta version); existe variante de 4 bits (878 MB) |
| Idiomas soportados | Turco (entrenamiento); ingles con capacidad residual debil |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 1.6 GB (pesos cuantizados: 1645 MB) |
| Libreria / runtime | mlx, mlx-audio |
| Tarea | automatic-speech-recognition (speech-to-text) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper, un transformer encoder-decoder para reconocimiento de voz, tal como indican los tags del repositorio (`whisper`). Esta variante concreta no ha sido reentrenada: se ha convertido el checkpoint original a formato MLX y se ha cuantizado a 8 bits, reduciendo el peso a 1645 MB. No se dispone de información sobre el número de parámetros, la longitud de contexto de audio ni la composición exacta del dataset de entrenamiento del modelo base.

Según la model card, el modelo original fue afinado únicamente en turco y sus autores lo entrenaron sobre partes de FLEURS y Common Voice. Esa elección de datos implica que los resultados en audio limpio y de lectura pueden ser optimistas respecto al uso cotidiano. No se documentan detalles de RLHF, DPO ni innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información disponible. La model card menciona que el modelo detecta el idioma por sí mismo en las pruebas realizadas.

## Capacidades

- Transcripción de voz a texto (speech-to-text) en turco, con detección automática del idioma en las evaluaciones realizadas.
- Capacidad residual de transcripción en inglés, aunque la model card advierte que es más débil que Whisper large v3.
- Manejo de audio de lectura limpia (FLEURS) con baja tasa de error.
- Robustez moderada ante audio más difícil: frases cortas (Common Voice), YouTube (MediaSpeech) y salas con ruido/eco simulado, con degradación progresiva.
- Ejecución local en hardware Apple Silicon mediante MLX y la librería mlx-audio.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción local de reuniones en turco: el modelo puede procesar grabaciones de voz y generar texto sin enviar audio a la nube, lo que resulta adecuado para entornos con requisitos de privacidad, aunque la model card advierte de un error del 20,7% en inglés sobre AMI (reuniones) y no reporta la cifra equivalente en turco.
- Subtitulado de vídeos en turco: útil para generar subtítulos de contenido de YouTube, con una tasa de error de palabras del 10,6% en el conjunto MediaSpeech según la model card.
- Dictado y notas de voz en aplicaciones iOS/macOS: al estar empaquetado para MLX, puede integrarse en apps de Apple Silicon para convertir voz en texto en local.
- Transcripción de audio de lectura o locución: para audiolibros, podcasts guionizados o material de formación en turco, donde el error medido es del 4,3% en FLEURS.
- Preprocesado de datos de voz para pipelines de NLP en turco: convertir corpus de audio a texto antes de tareas posteriores (búsqueda, análisis, etiquetado).
- Transcripción de frases cortas en asistentes de voz: con un error del 6,5% en Common Voice 17 en turco, es viable para comandos y consultas breves.
- Prototipado e investigación en ASR turco: sirve como baseline ligero (1,6 GB) para experimentos que requieran ejecución en un Mac sin GPU dedicada.

## Benchmarks y rendimiento

La model card reporta la tasa de palabras erróneas (WER, aunque expresada como "share of words that were wrong"), medida con mlx-audio 0.6.10 sobre los primeros 100 clips de cada conjunto de test de FLEURS, ignorando mayúsculas y puntuación, con idioma detectado por el modelo. El autor advierte que con 100 clips las diferencias de aproximadamente un punto pueden deberse al azar.

| Version | Turco | Ingles |
|---|---|---|
| 8-bit (esta) | 4,3% | 4,6% |
| 4-bit | 4,7% | 4,3% |

Rendimiento de esta versión de 8 bits en grabaciones más difíciles:

| Tipo de grabacion | Turco | Ingles |
|---|---|---|
| Lectura en voz alta (FLEURS, 100 clips) | 4,3% | 4,6% |
| Frases cortas (Common Voice 17, 200 turco / 150 ingles) | 6,5% | 18,4% |
| YouTube (MediaSpeech, 150) | 10,6% | no disponible |
| Reuniones (AMI, 150) | no disponible | 20,7% |
| Sala ruidosa (FLEURS con eco, ruido y voces simulados, 100) | 23,8% | 26,2% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo ASR.

## Requisitos de hardware

- Peso de los pesos cuantizados: 1645 MB (8 bits); la variante de 4 bits ocupa 878 MB.
- VRAM/RAM estimada para inferencia: no disponible de forma oficial; por el tamaño de los pesos, el modelo requiere al menos ~1,7 GB de memoria para cargar los pesos, más el overhead del runtime MLX (no cuantificado en la información disponible).
- GPU recomendadas: hardware Apple Silicon (chips M-series) mediante MLX; no se documenta compatibilidad con GPU NVIDIA ni CUDA.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no se especifican modelos concretos ni mínimos.
- Opciones de despliegue: MLX y mlx-audio (librería oficial del repositorio). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bitig large v1.0 MLX 8-bit (esta) | no disponible | no disponible | WER 4,3% turco / 4,6% ingles en FLEURS (100 clips) | Apache 2.0 | Hugging Face, MLX |
| Bitig large v1.0 MLX 4-bit | no disponible | no disponible | WER 4,7% turco / 4,3% ingles en FLEURS (100 clips) | Apache 2.0 | Hugging Face, MLX |
| Whisper large v3 | no disponible en la informacion | no disponible | La model card indica que el ingles de Bitig es mas debil, sin cifras | no disponible en la informacion | Hugging Face |

No se dispone de datos suficientes para comparar con otras alternativas ASR turcas en parámetros, contexto o rendimiento; esa comparación se marca como no disponible.

## Limitaciones y advertencias

- Entrenado solo en turco: el rendimiento en otros idiomas, incluido el inglés, es notablemente inferior (18,4% en Common Voice inglés frente a 6,5% en turco).
- Sesgo de datos: el modelo base se entrenó con partes de FLEURS y Common Voice, por lo que las puntuaciones en audio limpio y de lectura pueden ser optimistas frente al uso real.
- Degradación clara en condiciones difíciles: 23,8% de error en turco con ruido, eco y voces simulados, y 10,6% en YouTube.
- Riesgo de alucinación y errores de transcripción, especialmente en audio ruidoso o con acentos no representados en el entrenamiento; no se documentan evaluaciones específicas de sesgos demográficos.
- La cuantización a 8 bits introduce una ligera pérdida frente al modelo original (no cuantificada de forma directa en la model card).
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los términos del modelo base original (`turkish-sa-asr/bitig-large-v1.0`), que la model card indica como los mismos.
- Dependencia de MLX: no es directamente portable a entornos CUDA o CPU sin conversión adicional; el despliegue en producción fuera de Apple Silicon requeriría otra variante.
- El autor advierte que las diferencias de ~1 punto en las métricas con 100 clips pueden ser ruido estadístico.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/bitig-large-v1.0-mlx-8bit
- Variante de 4 bits: https://huggingface.co/cagataydev/bitig-large-v1.0-mlx-4bit
- Modelo base original: https://huggingface.co/turkish-sa-asr/bitig-large-v1.0
- Librería mlx-audio: no disponible enlace directo en la información proporcionada
