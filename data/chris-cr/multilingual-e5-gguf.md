# chris-cr/multilingual-e5-gguf

## Resumen

multilingual-e5-gguf es una conversión al formato GGUF de los modelos de embeddings intfloat/multilingual-e5-small y intfloat/multilingual-e5-base, publicada por el usuario chris-cr. No se trata de un modelo nuevo: los pesos y el tokenizador son idénticos a los originales, pero empaquetados para su uso directo con llama.cpp y herramientas compatibles. El problema que resuelve es concreto: otras conversiones GGUF de e5-small asignaban al modelo el vocabulario BERT en inglés en lugar de su vocabulario multilingüe XLM-R, lo que convertía la mayoría de palabras en `[UNK]` en cualquier idioma. Esta versión fuerza el vocabulario XLM-R correcto en e5-small y conserva el de e5-base.

El modelo original es un encoder transformer derivado de XLM-R, especializado en generar embeddings de frases para búsqueda semántica y similitud entre textos. e5-small produce vectores de 384 dimensiones (277 millones de parámetros) y e5-base de 768 dimensiones, ambos con una ventana de contexto de 512 tokens. La relevancia actual de esta ficha radica en que permite desplegar recuperación multilingüe ligera en entornos locales o con recursos limitados, sin depender de PyTorch ni de infraestructura GPU, manteniendo la fidelidad numérica respecto al modelo de referencia.

La conversión declara una similitud coseno de 0,9999 (small) y 0,9997 (base) frente a las salidas del modelo PyTorch original, verificada con el commit `6d0716c` de llama.cpp. Es, por tanto, una alternativa práctica para pipelines de RAG y búsqueda semántica en los que se quiera evitar la dependencia de frameworks de deep learning pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-R / BERT multilingüe), modelo de embeddings |
| Parametros totales | 277.451.520 (e5-small; e5-base no disponible en la información) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (valor estándar de la familia e5; no confirmado explícitamente en la model card) |
| Tipos de cuantizacion | Q8_0 (única cuantización publicada) |
| Idiomas soportados | multilingüe (vocabulario XLM-R); lista concreta no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

Otros datos concretos de los artefactos publicados:

| Fichero | Tamano | Dimension del embedding | SHA-256 |
|---|---|---|---|
| `multilingual-e5-small-q8_0.gguf` | 132 MB | 384 | `0c8121ff78e59b264eff9e4744898d1f870e10387acbacc68a2ba0124a220635` |
| `multilingual-e5-base-q8_0.gguf` | 303 MB | 768 | `63c4f7760afd8fb4e972c28500e533f31db134d20742bfc4cb463fb8b8ab8430` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo original multilingual-e5, un encoder transformer basado en XLM-R con vocabulario multilingüe. El modelo no genera texto: produce un vector denso por secuencia mediante mean pooling sobre las representaciones del encoder, seguido de normalización L2. La conversión a GGUF no altera ni los pesos ni el tokenizador; únicamente cambia el contenedor y, en el caso de e5-small, corrige el vocabulario para que coincida con el XLM-R original en lugar del vocabulario BERT inglés que arrastraban otras conversiones.

Los detalles de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) no están disponibles en la información proporcionada; la model card remite al informe técnico original, *Multilingual E5 Text Embeddings: A Technical Report* (arXiv:2402.05672), para esos datos. La innovación destacable de esta publicación es la corrección del vocabulario en e5-small y la verificación numérica de equivalencia con PyTorch (coseno 0,9999 y 0,9997), además de una prueba de recuperación sobre pasajes de Wikipedia en francés.

## Capacidades

- Generación de embeddings de frases y pasajes para similitud semántica y búsqueda (feature-extraction, sentence-similarity).
- Recuperación multilingüe: el vocabulario XLM-R permite procesar texto en múltiples idiomas sin degradación a `[UNK]`.
- Convención de prefijos: las consultas se prefijan con `query: ` y los documentos con `passage: `, requisito del modelo original para un rendimiento correcto.
- Pooling configurable en llama.cpp: la model card indica `--pooling mean` y `--embd-normalize 2` (normalización L2).
- Uso como backend de embeddings en pipelines de RAG, búsqueda semántica y deduplicación de textos.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un modelo de representación.

## Casos de uso

- Búsqueda semántica multilingüe local: indexar documentos en varios idiomas y consultar con `query: `, usando e5-small (132 MB) para latencias mínimas en CPU o e5-base (303 MB) cuando se requiera mayor calidad de recuperación.
- RAG ligero en el borde o en portátiles: integrar el GGUF en una aplicación con llama.cpp para generar embeddings de los fragmentos recuperados sin instalar PyTorch ni depender de una GPU.
- Deduplicación y agrupación de textos: calcular similitud coseno entre documentos (se esperan puntuaciones entre 0,7 y 1,0 según la FAQ del modelo original) para detectar duplicados o clústeres temáticos.
- Filtrado y enrutado de consultas: clasificar tickets o mensajes de soporte comparando su embedding con prototipos de cada categoría, con coste computacional muy bajo.
- Búsqueda en bases de conocimiento internas: desplegar un servicio de embeddings en contenedores sin CUDA, aprovechando el tamaño reducido de los ficheros Q8_0.
- Prototipado rápido de sistemas de recomendación por contenido: vectorizar catálogos de artículos y calcular vecinos más cercanos para sugerencias basadas en descripción textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, MTEB, etc.) en la información disponible. La model card únicamente reporta la fidelidad de la conversión: similitud coseno de 0,9999 frente al modelo PyTorch original para e5-small y 0,9997 para e5-base, con el commit `6d0716c` de llama.cpp, y una prueba de recuperación sobre pasajes de Wikipedia en francés.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en ambos casos (132 MB para small Q8_0 y 303 MB para base Q8_0), más el overhead del runtime de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; no requiere A100 ni H100. Funciona igualmente en CPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, e incluso iGPU) y en hardware de gama baja.
- Opciones de despliegue: llama.cpp mediante `llama-embedding` (comando documentado en la model card), y servidores compatibles con la API de embeddings de llama.cpp. vLLM, TGI u Ollama no están mencionados en la información disponible.
- Latencia y throughput: no disponibles de forma numérica; por el tamaño del modelo, se espera un coste por embedding muy bajo en CPU y prácticamente despreciable en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| multilingual-e5-small (GGUF, esta ficha) | 277 M | 384 | 512 | GGUF Q8_0 | MIT | Vocabulario XLM-R corregido |
| multilingual-e5-base (GGUF, esta ficha) | no disponible | 768 | 512 | GGUF Q8_0 | MIT | Conversión sin necesidad de corrección |
| Otras conversiones GGUF de e5-small | 277 M | 384 | 512 | GGUF | MIT (heredada) | Vocabulario BERT inglés: la mayoría de tokens pasan a `[UNK]` |
| Modelos de embeddings multilingües de mayor tamaño (p. ej., e5-large) | no disponible | no disponible | no disponible | no disponible | no disponible | No evaluados en la información proporcionada |

## Limitaciones y advertencias

- Es un modelo de embeddings, no un modelo generativo: no responde preguntas ni produce texto.
- El rendimiento depende del uso correcto de los prefijos `query: ` y `passage: `; omitirlos degrada la calidad de recuperación.
- La ventana de contexto es de 512 tokens (valor estándar de la familia e5, no confirmado explícitamente en la model card); los textos más largos deben truncarse o dividirse.
- Solo se publica cuantización Q8_0; no hay versiones Q4, F16 ni otras en la información disponible.
- La conversión no está afiliada ni respaldada por los autores originales; la verificación se limita a una prueba de recuperación en francés y a la similitud coseno reportada.
- Riesgo de sesgos y alucinación heredado del modelo original: los embeddings pueden reflejar sesgos del corpus de entrenamiento y producir similitudes engañosas en dominios no vistos; los detalles de entrenamiento no están disponibles en esta ficha.
- Licencia MIT, que permite uso comercial según la declaración de las model cards originales; conviene conservar el fichero `LICENSE` incluido en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chris-cr/multilingual-e5-gguf
- Modelo base e5-small: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo base e5-base: https://huggingface.co/intfloat/multilingual-e5-base
- Informe técnico: https://arxiv.org/abs/2402.05672
- llama.cpp (conversión y ejecución): https://github.com/ggerganov/llama.cpp
