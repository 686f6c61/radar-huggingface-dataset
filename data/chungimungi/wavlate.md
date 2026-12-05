# chungimungi/WavLate

## Resumen

WavLate es un modelo de recuperación (retrieval) entre audio y texto basado en interacción tardía (late interaction) y representaciones multi-vector, desarrollado por el usuario chungimungi. Se construye sobre el modelo de texto mLateOn de lightonai (un backbone ModernBERT con capas de proyección ColBERT) y sobre una torre de audio HTS-AT inicializada a partir de MGA-CLAP. La innovación principal es que, en lugar de producir un único vector por clip y por frase, genera un vector de 128 dimensiones por cada 0,31 segundos de audio y por cada token de la leyenda, y puntúa el par mediante MaxSim: cada token de la leyenda busca su mejor momento en el clip y la puntuación final es la media de esas coincidencias.

El modelo resuelve el problema de la búsqueda cruzada audio-texto (text-to-audio y audio-to-text) con un único modelo general, sin ajuste fino específico por conjunto de datos. Según la model card, es el primer modelo abierto de interacción tardía entrenado para recuperación audio-leyenda, y alcanza un R@1 medio de 37,9 sobre las cuatro tareas de recuperación de AudioCaps y Clotho, por delante de los otros ocho modelos abiertos de audio y texto evaluados sobre las mismas muestras de test.

Con 342,8 millones de parámetros totales (de los cuales 197 millones corresponden a la tabla de embeddings de tokens de la torre de texto), licencia MIT e idioma inglés, WavLate es relevante para quienes necesitan indexar grandes colecciones de audio una sola vez y consultarlas después con texto libre, manteniendo la eficiencia de un índice precalculado propia de los modelos bi-encoder, pero con la granularidad de un reranker multi-vector.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Interacción tardía multi-vector: torre de audio HTS-AT (Swin transformer sobre espectrogramas log-mel) + torre de texto ModernBERT con proyecciones ColBERT; puntuación MaxSim media |
| Parametros totales | 342.773.848 (344M según model card; 197M en la tabla de embeddings de tokens del texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio: ventanas de 10 s con 32 vectores por ventana, hasta 30 s por clip; texto: una longitud no especificada explícitamente (backbone ModernBERT) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (repo de 1,4 GB, librería transformers, custom_code) |

## Arquitectura y entrenamiento

WavLate combina dos torres independientes. La torre de audio es HTS-AT (un Swin transformer de 31M de parámetros que opera sobre espectrogramas log-mel) con la salida locality-aware de MGA-CLAP, inicializada desde MGA-CLAP; cada ventana de 10 segundos produce 32 vectores de frame, que pasan por la proyección de frames de MGA-CLAP (768 a 1024) y luego por una proyección lineal a 128 dimensiones con normalización L2. La torre de texto es mLateOn, un backbone ModernBERT con capas de proyección ColBERT (768 a 1536 a 768 a 128); genera un vector unitario de 128 dimensiones por token, con las leyendas prefijadas automáticamente con el marcador `[Q]`. La puntuación es la media de MaxSim desde los tokens de la leyenda hacia los frames de audio.

El modelo se entrena sobre el conjunto de datos chungimungi/WavLate-training-data (referenciado en la model card) y se publica como un único modelo general, sin ajuste fino por conjunto de datos. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. La innovación técnica destacable es la aplicación de interacción tardía multi-vector al dominio audio-texto: como clips y leyendas se codifican de forma independiente, cada clip puede indexarse una sola vez y consultarse después con cualquier leyenda, combinando la eficiencia de un bi-encoder con la granularidad de un reranker. El modelo está asociado al paper arXiv:2403.10146.

## Capacidades

- Recuperación texto-a-audio: dada una leyenda, devuelve los clips de audio más relevantes.
- Recuperación audio-a-texto: dado un clip, devuelve las leyendas más relevantes.
- Representaciones multi-vector: un vector de 128 dimensiones por token de leyenda y 32 vectores por ventana de 10 s de audio.
- Puntuación MaxSim media: cada token de la leyenda se alinea con su mejor momento del clip.
- Codificación independiente de clips y leyendas, lo que permite indexar el corpus de audio una sola vez.
- Procesamiento de audio de cualquier duración: resampleo automático a 32 kHz y conversión a mono; clips de más de 10 s se dividen en ventanas consecutivas conservando todos los frames hasta 30 s.
- Integración con Sentence Transformers (MultiVectorEncoder) y con Transformers (AutoModel con trust_remote_code).
- Capacidades de generación de texto, razonamiento, código o matemáticas: no disponibles (es un modelo de extracción de características, no generativo).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Búsqueda de efectos de sonido en bibliotecas de audio: se indexan una sola vez los clips de una librería (por ejemplo, ESC-50 o un catálogo propio) y se consultan con descripciones en lenguaje natural; la codificación independiente evita reindexar el audio en cada consulta.
- Etiquetado y anotación de archivos de audio: dado un clip, el modelo recupera las leyendas más probables de un conjunto de candidatas, lo que sirve como paso previo a la anotación manual en pipelines de curación de datasets.
- Moderación y filtrado de contenido sonoro: se compara el audio subido por usuarios contra una lista de descripciones de referencia para detectar coincidencias con categorías prohibidas.
- Organización de archivos de podcast o grabaciones: al segmentar el audio en ventanas de 10 s y codificarlas, se pueden recuperar momentos concretos del archivo mediante consultas textuales.
- Aumento de datasets de audio-texto: el modelo permite emparejar clips sin leyenda con leyendas existentes en un corpus, generando pares de entrenamiento para otros modelos.
- Búsqueda multimodal en aplicaciones de accesibilidad: un usuario describe un sonido y el sistema localiza el clip correspondiente en una colección, con el modelo ejecutándose en CPU o GPU modesta gracias a sus 344M de parámetros.
- Evaluación de sistemas de audio: se puede usar como componente de recuperación para medir la coherencia audio-texto en pipelines de generación de audio.

## Benchmarks y rendimiento

Resultados de R@1 / R@10 (%) en AudioCaps test (964 clips, 4.820 leyendas) y Clotho evaluation (1.045 clips, 5.225 leyendas). A2T = audio a texto; T2A = texto a audio. Las negritas marcan el mejor valor de cada columna entre los modelos ejecutados por el autor.

| Modelo | AudioCaps A2T | AudioCaps T2A | Clotho A2T | Clotho T2A | Media |
|---|---|---|---|---|---|
| WavLate | 53,6 / **93,5** | **43,6** / 87,9 | **30,0** / **71,0** | **24,3** / **65,0** | **37,9** / **79,4** |
| M2D-CLAP 2025 | **58,6** / 92,6 | 41,8 / **88,4** | 25,1 / 64,6 | 20,1 / 59,5 | 36,4 / 76,3 |
| MGA-CLAP | 54,7 / 91,5 | 41,6 / 87,1 | 26,1 / 65,0 | 21,2 / 60,9 | 35,9 / 76,1 |
| GLAP (librosa resampling) | 53,8 / 91,7 | 38,9 / 82,0 | 21,4 / 62,1 | 19,3 / 57,9 | 33,4 / 73,4 |
| WavCaps HTSAT-BERT-PT | 51,9 / 89,6 | 38,5 / 85,4 | 23,1 / 62,3 | 19,1 / 57,5 | 33,2 / 73,7 |
| Cacophony | 42,7 / 86,1 | 33,5 / 82,4 | 26,2 / 64,4 | 18,5 / 55,1 | 30,2 / 72,0 |
| LAION-CLAP larger | (truncado en la model card) | — | — | — | — |

## Requisitos de hardware

- El modelo tiene 342,8M de parámetros y el repo pesa 1,4 GB en safetensors; en precisión completa (fp32) la inferencia requiere aproximadamente 1,4 GB de memoria para los pesos, más el overhead de activaciones.
- Cabe con holgura en GPUs de consumo: RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4080 y RTX 4090, así como en GPUs de datacenter A100, H100 y L4.
- También puede ejecutarse en CPU para cargas moderadas, dado el tamaño reducido del modelo.
- Opciones de despliegue: transformers (AutoModel con trust_remote_code) y sentence-transformers (MultiVectorEncoder, requiere sentence_transformers[audio] >= 6.0.0). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, previsiblemente porque es un modelo de extracción de características y no generativo.
- La torre de texto requiere transformers 4.48 o superior (ModernBERT); probado con transformers 5.23 y torch 2.11.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | R@1 medio (AudioCaps + Clotho) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WavLate | 344M | Audio hasta 30 s; texto según ModernBERT | Interacción tardía multi-vector (MaxSim) | 37,9 | MIT | Hugging Face (chungimungi/WavLate) |
| M2D-CLAP 2025 | No disponible | No disponible | Bi-encoder CLAP | 36,4 | No disponible | Checkpoints publicados |
| MGA-CLAP | No disponible | No disponible | Bi-encoder CLAP con salida locality-aware | 35,9 | No disponible | Checkpoints publicados |
| WavCaps HTSAT-BERT-PT | No disponible | No disponible | Bi-encoder audio-texto | 33,2 | No disponible | Checkpoints publicados |

## Limitaciones y advertencias

- Solo soporta inglés; las leyendas en otros idiomas no están cubiertas por el entrenamiento declarado.
- Es un modelo de recuperación, no generativo: no produce texto, código ni respuestas; no dispone de tool calling ni capacidades de agente.
- El audio se procesa en ventanas de 10 s y se limita a 30 s por clip; los clips más largos pierden los frames posteriores a los 30 s.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos en la recuperación: la puntuación MaxSim puede devolver coincidencias espurias cuando la leyenda es ambigua o el audio contiene sonidos solapados.
- Los resultados de benchmarks proceden de la model card del autor y de ejecuciones propias del autor sobre las mismas muestras de test; no se han verificado de forma independiente.
- La model card no detalla la composición del dataset de entrenamiento ni posibles sesgos de dominio (por ejemplo, sobrerrepresentación de ciertas categorías de sonido), por lo que el rendimiento en dominios muy específicos puede degradarse.
- La licencia MIT permite uso comercial, pero el modelo base mLateOn y la inicialización desde MGA-CLAP pueden tener sus propias condiciones que conviene revisar antes de un despliegue en producción.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del modelo; conviene auditar el código antes de usarlo en entornos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chungimungi/WavLate
- Modelo base mLateOn: https://huggingface.co/lightonai/mLateOn
- Dataset de entrenamiento: https://huggingface.co/datasets/chungimungi/WavLate-training-data
- Paper asociado: https://arxiv.org/abs/2403.10146
- Repositorio ESC-50 (usado en los ejemplos): https://github.com/karolpiczak/ESC-50
- Documentación de Sentence Transformers: https://sbert.net
