# kakaocorp/kanana-2-audio-encoder-tiny

## Resumen

kanana-2-audio-encoder-tiny es un codificador de audio (audio encoder) desarrollado por Kakao Corp dentro de su familia Kanana-2, orientada a modelos de audio-lenguaje. Con 121,6 millones de parámetros, convierte audio mono a 16 kHz en una secuencia de características de 512 dimensiones que sirven como entrada a tareas posteriores de comprensión y reconocimiento de voz. No genera texto ni audio: es un modelo exclusivamente de extracción de características (feature-extraction).

El modelo combina un frontend convolucional acústico con el LLM Kanana-2-0.9B de Kakao, que actúa como núcleo de la arquitectura pero no está publicado de forma independiente. Su rasgo técnico más destacable es el soporte unificado de inferencia en streaming y no streaming mediante atención block-causal, con tamaños de chunk configurables que controlan el contexto bidireccional dentro de cada bloque. Además, alterna capas de Sliding Window Attention (SWA) con capas de atención completa para reducir coste computacional.

Es relevante para quien construya pipelines de ASR o modelos de audio-lenguaje, especialmente en coreano, donde la serie declara capacidades fuertes. Su tamaño reducido (repo de 0,2 GB) lo hace adecuado para despliegues con requisitos de latencia ajustados y para experimentación con extracción de representaciones de audio en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con frontend convolucional acústico, atención block-causal, combinación de Sliding Window Attention y atención completa; núcleo basado en el LLM Kanana-2-0.9B |
| Parametros totales | 121.617.024 (121,6 M) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en tokens; admite clips de 80 ms a 5 minutos; chunks de atención configurables (p. ej. 375 tokens ≈ 30 s, 1 token ≈ 80 ms) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card usa bfloat16) |
| Idiomas soportados | no disponible de forma explícita; la model card destaca capacidades fuertes en coreano y reporta resultados en inglés y coreano |
| Licencia | kanana-open-license (license: other) |
| Formato de pesos | safetensors (requiere trust_remote_code en transformers) |

## Arquitectura y entrenamiento

La arquitectura parte de un frontend convolucional acústico que procesa audio mono a 16 kHz y produce tokens de audio (un token por cada 8 frames mel, según la documentación de despliegue). Estos tokens se procesan con un transformer que emplea atención block-causal: cada bloque tiene un contexto bidireccional interno cuyo tamaño se controla con el parámetro `attention_chunk_size`. Ajustando ese valor se pasa de inferencia no streaming (chunks grandes, como 375 tokens para 30 s) a streaming (chunks de 1 token, equivalentes a 80 ms). El modelo intercala capas de Sliding Window Attention con capas de atención completa para contener el coste de atención en secuencias largas.

El backbone es el LLM Kanana-2-0.9B de Kakao, que no está publicado de forma independiente, por lo que no es posible reutilizar o auditar esa parte por separado. La salida es un tensor de forma (batch, num_audio_tokens, 512), es decir, características de 512 dimensiones por token de audio. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; al ser un encoder de características, es esperable un entrenamiento supervisado o contrastivo orientado a representaciones, pero no se confirma.

## Capacidades

- Extracción de características de audio: convierte audio mono a 16 kHz en secuencias de embeddings de 512 dimensiones para tareas posteriores.
- Streaming y no streaming unificados: el mismo modelo sirve para procesamiento en tiempo real (chunks de 80 ms) y por lotes (chunks de 30 s) sin cambiar de pesos.
- Reconocimiento de voz: la model card reporta WER en inglés y CER en coreano, lo que indica que las representaciones son útiles para ASR.
- Comprensión de audio: orientado a tareas downstream de comprensión de habla y audio, no solo transcripción.
- Capacidad multilingüe: resultados publicados en inglés y coreano; el coreano se presenta como punto fuerte de la serie.
- No incluye generación: es un modelo de feature-extraction; no genera texto ni audio por sí mismo.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; esas capacidades corresponderían al modelo de lenguaje que consuma las características.

## Casos de uso

- ASR en producción con streaming: integrado en un pipeline de reconocimiento de voz en tiempo real, el modelo procesa chunks de 80 ms y entrega características que un decodificador convierte en transcripciones, con una latencia de bloque muy baja.
- Transcripción por lotes de llamadas o reuniones: con chunks de atención de 30 s (375 tokens) se obtiene contexto bidireccional amplio, adecuado para audio de hasta 5 minutos por clip.
- Modelos de audio-lenguaje: las características de 512 dimensiones sirven como entrada a un LLM multimodal para tareas de comprensión de audio, preguntas y respuestas sobre habla o resumen de conversaciones.
- Servicios de atención al cliente en coreano: la serie declara buen rendimiento en coreano (CER de 7,01 % a 30 s en este modelo), lo que lo hace apto para transcribir y analizar interacciones en ese idioma.
- Indexación y búsqueda de audio: extraer embeddings de fragmentos de audio para búsqueda semántica o clustering de contenidos sonoros en archivos multimedia.
- Detección de palabras clave y moderación: procesar audio en streaming para identificar términos o patrones en locuciones, aprovechando el modo de chunks pequeños.
- Investigación en representaciones de audio: modelo pequeño (121,6 M de parámetros) y repo ligero (0,2 GB) para experimentar con atención block-causal y SWA en tareas de habla.
- Preprocesado en pipelines de subtitulado: generar características para un decodificador de subtítulos con ventanas de contexto configurables según la latencia exigida.

## Benchmarks y rendimiento

Resultados publicados en la model card. Las cifras de parámetros se refieren solo al encoder de audio. El mejor resultado de cada fila aparece en negrita en la fuente original; aquí se reproduce la tabla completa.

| Chunk size | Qwen3-ASR-1.7B (0.3B enc.) | Qwen3-ASR-0.6B (0.2B enc.) | Whisper-medium (0.3B enc.) | Kanana-2-audio-encoder-small (0.2B enc.) | Kanana-2-audio-encoder-tiny (0.1B enc.) |
|---|---|---|---|---|---|
| **Inglés — WER (%) ↓** | | | | | |
| 80 ms | – | – | – | 3,43 | 4,41 |
| 1 s | 2,92 | 4,20 | – | 3,03 | 3,82 |
| 8 s | 2,51 | 3,33 | – | – | – |
| 30 s | – | – | 4,92 | 2,80 | 3,49 |
| **Coreano — CER (%) ↓** | | | | | |
| 80 ms | – | – | – | 6,88 | 7,69 |
| 1 s | 11,40 | 14,91 | – | 6,49 | 7,20 |
| 8 s | 9,65 | 12,08 | – | – | – |
| 30 s | – | – | 14,97 | 6,33 | 7,01 |

En inglés, el modelo tiny queda por detrás de Qwen3-ASR-1.7B (3,82 frente a 2,92 a 1 s) pero supera a Qwen3-ASR-0.6B a 1 s (3,82 frente a 4,20) y a Whisper-medium a 30 s (3,49 frente a 4,92). En coreano, la serie Kanana domina claramente: el tiny obtiene 7,01 % de CER a 30 s frente al 14,97 % de Whisper-medium, y a 1 s mejora a Qwen3-ASR-1.7B (7,20 frente a 11,40).

## Requisitos de hardware

- VRAM estimada para inferencia: con 121,6 M de parámetros en bfloat16, los pesos ocupan aproximadamente 0,25 GB; el consumo real depende del tamaño de lote y de la longitud del audio (hasta 5 minutos por clip). En la práctica, menos de 2 GB de VRAM para lotes pequeños.
- GPU recomendadas: cualquier GPU con soporte de bfloat16. Una RTX 4090, A100 o H100 ofrecen margen de sobra; también es viable en GPUs consumer de gama media.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2-4 GB de VRAM libre, incluidas RTX 3060 o superiores.
- Opciones de despliegue: transformers (>=5.5,<6) con `trust_remote_code=True`, junto con torch y librosa para la carga de audio. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al ser un encoder de características esas herramientas no aplican directamente.
- Latencia y throughput: no se publican cifras. El modo streaming con chunks de 80 ms está diseñado para baja latencia, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros del encoder | Contexto / chunk | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-audio-encoder-tiny | 0,1 B (121,6 M) | Clips de 80 ms a 5 min; chunks configurables | WER 3,49 % (inglés, 30 s); CER 7,01 % (coreano, 30 s) | kanana-open-license | Pesos en Hugging Face |
| kanana-2-audio-encoder-small | 0,2 B | Chunks configurables | WER 2,80 % (inglés, 30 s); CER 6,33 % (coreano, 30 s) | kanana-open-license | Pesos en Hugging Face |
| Qwen3-ASR-0.6B | 0,2 B | Chunks de 1 s y 8 s reportados | WER 4,20 % (inglés, 1 s); CER 14,91 % (coreano, 1 s) | no disponible en la información | no disponible en la información |
| Qwen3-ASR-1.7B | 0,3 B | Chunks de 1 s y 8 s reportados | WER 2,92 % (inglés, 1 s); CER 11,40 % (coreano, 1 s) | no disponible en la información | no disponible en la información |
| Whisper-medium | 0,3 B | Ventana de 30 s | WER 4,92 % (inglés, 30 s); CER 14,97 % (coreano, 30 s) | no disponible en la información | no disponible en la información |

La comparación se limita a los datos publicados por Kakao en la model card; no se dispone de información independiente sobre licencias ni disponibilidad de los modelos de referencia.

## Limitaciones y advertencias

- No genera texto ni audio: es un encoder de características; requiere un decodificador o un LLM multimodal para producir transcripciones o respuestas.
- El backbone Kanana-2-0.9B no está publicado: no se puede auditar ni reutilizar de forma independiente, y el comportamiento del encoder depende de un componente opaco.
- Licencia kanana-open-license (license: other): es necesario revisar los términos del archivo LICENSE antes de cualquier uso comercial; no es una licencia estándar tipo Apache o MIT.
- Idiomas: no hay una lista oficial de idiomas soportados; los resultados se limitan a inglés y coreano, y el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación: al no generar texto, el riesgo se traslada al decodificador que consuma las características; errores de representación pueden propagarse a transcripciones incorrectas.
- Sesgos: no se documentan evaluaciones de sesgo, robustez ante ruido, acentos o audio de baja calidad.
- Límites de entrada: los clips deben estar entre 80 ms y 5 minutos y en mono a 16 kHz; fuera de ese rango el ejemplo de la model card lanza un error.
- Requiere `trust_remote_code=True`: implica ejecutar código personalizado del repositorio, lo que añade un riesgo de seguridad en entornos de producción.
- Sin datos de benchmarks independientes: todas las cifras provienen del propio autor, sin verificación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Modelo mediumplus: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-mediumplus
- Blog técnico de Kakao: https://tech.kakao.com/posts/851
- Licencia: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny/blob/main/LICENSE
