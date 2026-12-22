# nativ-community/embeddinggemma-biomed-5bit

## Resumen

EmbeddingGemma Biomed 5-bit es una conversión cuantizada del modelo de embeddings multimodales google/embeddinggemma-biomed, publicada por la comunidad nativ-community para su ejecución local en Apple Silicon mediante MLX-VLM. El modelo original lo desarrolla Google DeepMind y está orientado a tareas biomédicas: búsqueda de pasajes de investigación, emparejamiento de figuras con pies de foto y representación conjunta de varias modalidades (texto, imagen, audio y vídeo) en un único vector.

La conversión aplica cuantización afín de 5 bits (group size 64) únicamente a las 219 matrices del codificador de texto, dejando en BF16 los 1.157 tensores restantes, incluidos los codificadores de visión y audio. El resultado ocupa 1,133 GB en disco y produce un vector normalizado de 768 dimensiones por entrada, con un presupuesto de 8.192 tokens según las indicaciones de Google.

Su relevancia actual radica en que permite desplegar un modelo de embeddings biomédicos multimodal en portátiles con chip de Apple, algo inviable con el checkpoint original en BF16, manteniendo una alta fidelidad numérica frente a la versión FP32 (coseno mínimo de 0,993 en texto y 0,997 en imagen según la validación del autor de la conversión).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | embedding_gemma2 (codificador de texto con proyecciones de visión y audio; multimodal) |
| Parámetros totales | Aproximadamente 740M |
| Parámetros activos | No es MoE; el autor indica 440M activos con imágenes y 270M solo texto |
| Longitud de contexto | 8.192 tokens (presupuesto de entrada, según Google) |
| Tipos de cuantización | 5 bits afín (group size 64) en el codificador de texto; resto de tensores en BF16 |
| Idiomas soportados | Multilingüe |
| Licencia | Health AI Developer Foundations (other) |
| Formato de pesos | MLX / safetensors (1,133 GB en disco) |

## Arquitectura y entrenamiento

El modelo base es google/embeddinggemma-biomed, un modelo de embeddings de la familia EmbeddingGemma de Google DeepMind adaptado al dominio biomédico. La arquitectura combina un codificador de texto con proyecciones de entrada para visión y audio, de modo que varias modalidades pueden mapearse a un espacio vectorial común de 768 dimensiones normalizadas. El autor de la conversión indica que el codificador de texto tiene 219 matrices de pesos cuantizadas en afín de 5 bits con group size 64, mientras que los 1.157 tensores restantes (codificadores de visión y audio y sus proyecciones de entrada) conservan precisión BF16.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El autor señala explícitamente que el codificador de audio heredado no tiene adaptación biomédica. La conversión se realizó directamente desde los pesos originales con MLX-VLM y MLX 0.33.0, y se validó comparando 13 vectores normalizados frente al checkpoint original en Transformers 5.22.1 en CPU con float32.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y similitud de frases (pipeline feature-extraction y sentence-similarity).
- Extracción de características de imagen (image-feature-extraction), incluyendo figuras biomédicas sin prefijo de texto.
- Representación conjunta de imagen y texto en un único vector.
- Soporte de múltiples imágenes en una misma entrada.
- Soporte de audio y vídeo (dos fotogramas) a través de los codificadores heredados, sin adaptación biomédica en audio.
- Capacidad multilingüe.
- Salida de un vector normalizado de 768 dimensiones por entrada.
- Reducción de dimensión recomendada por el autor: conservar los primeros 512 o 256 componentes y renormalizar en float32 para índices más pequeños.
- No se menciona soporte de tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Búsqueda de pasajes de investigación biomédica: indexar un corpus de artículos con el modelo y codificar consultas con el mismo modelo y dimensión; el ejemplo de la model card ordena pasajes sobre estudios de sueño y demuestra que la recuperación funciona con prompts de tarea tipo "task: search result | query: ...".
- Emparejamiento de figuras con pies de foto: codificar imágenes de figuras y textos de leyendas por separado y comparar por similitud coseno para vincular automáticamente cada figura con su descripción.
- Representación multimodal de registros clínicos: combinar varias vistas de imagen y texto asociado en un único vector para sistemas de recuperación de casos similares.
- Indexación de literatura con reducción de dimensión: guardar los primeros 256 o 512 componentes de cada vector y renormalizar en float32 para reducir el tamaño del índice en un entorno local.
- Búsqueda de similitud de frases en aplicaciones de salud: usar la salida de 768 dimensiones para agrupar o deduplicar descripciones de estudios y protocolos.
- Prototipado en Apple Silicon: ejecutar el modelo en un Mac con MLX-VLM para experimentar con recuperación biomédica sin depender de GPU dedicada.
- Filtrado de contenido audiovisual: aprovechar los codificadores de audio y vídeo (aunque el de audio no esté adaptado al dominio biomédico) para tareas exploratorias de recuperación multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una validación numérica de la conversión frente al checkpoint original en FP32:

| Entrada | Coseno mínimo frente a FP32 |
|---|---:|
| Texto, incluido el ejemplo de recuperación | 0,993299 |
| Imagen | 0,997316 |
| Imagen con texto | 0,996104 |
| Dos imágenes juntas | 0,996922 |
| Audio | 0,994110 |
| Vídeo | 0,997195 |

El propio autor advierte que estas comprobaciones miden la concordancia numérica en ejemplos pequeños y que la calidad de recuperación, el rendimiento clínico y el comportamiento con contexto completo requieren evaluación independiente.

## Requisitos de hardware

- VRAM estimada: no se indica de forma explícita; el repo ocupa 1,2 GB y los pesos 1,133 GB en disco, por lo que la inferencia cabe holgadamente en memoria unificada de Apple Silicon.
- GPU recomendadas: el autor valida la ejecución en un Apple M5 Max con MLX-VLM; no se mencionan GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no hay datos para GPU de consumo NVIDIA.
- Opciones de despliegue: MLX-VLM 0.8.6 con MLX 0.33.0 y Transformers 5.22.1 (entorno probado por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Precisión de cómputo recomendada: mantener el cálculo en BF16 o float32; el autor advierte que float16 puede desbordar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nativ-community/embeddinggemma-biomed-5bit | ~740M totales (440M activos con imagen, 270M solo texto) | 8.192 tokens | 5 bits afín (texto) y BF16 (resto) | Health AI Developer Foundations | Hugging Face, librería MLX |
| google/embeddinggemma-biomed | No disponible en la información proporcionada | 8.192 tokens | No disponible | Health AI Developer Foundations | Hugging Face |
| Otros modelos de embeddings biomédicos | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa documentada es frente al checkpoint original google/embeddinggemma-biomed, del que esta conversión deriva y con el que mantiene una concordancia coseno mínima de 0,993 en texto y 0,997 en imagen.

## Limitaciones y advertencias

- El autor declara que es una herramienta de investigación y desarrollo y que no debe usarse directamente para diagnóstico, tratamiento o gestión de pacientes.
- La licencia Health AI Developer Foundations incluye restricciones vinculantes en la sección 3.2 y una política de usos prohibidos; es obligatorio leer los términos antes de cualquier uso o redistribución.
- El codificador de audio heredado no tiene adaptación biomédica.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al tratarse de un modelo de embeddings, el riesgo se traslada a la calidad de la recuperación.
- La validación publicada se limita a 13 vectores normalizados en ejemplos pequeños; no se ha evaluado la calidad de recuperación ni el comportamiento con contexto completo.
- El cálculo en float16 puede desbordar; usar BF16 o float32.
- La dimensión de salida es fija en 768; para reducir el índice hay que truncar componentes y renormalizar en float32.
- El recuento de parámetros indicado por el autor está sin verificar y no debe usarse para inferir el tamaño de los pesos ni la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/nativ-community/embeddinggemma-biomed-5bit
- Modelo base: https://huggingface.co/google/embeddinggemma-biomed
- Mejores prácticas de entrada del modelo base: https://huggingface.co/google/embeddinggemma-biomed#best-practices
- Uso y limitaciones del modelo base: https://huggingface.co/google/embeddinggemma-biomed#usage-and-limitations
- Pesos originales: https://huggingface.co/google/embeddinggemma-biomed/tree/a25d1dc4e8aa30d1c18f0dec5562e8fdeb08ef56
- MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- MLX-VLM (commit usado): https://github.com/Neywa-Labs/mlx-vlm/tree/3786ac2fe3112c4e424bcfde8126ab1b061a898f
- Términos de la licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Nativ: https://runnativ.ai/
- Registro de modificaciones: ./MODIFICATIONS.txt (en el repositorio)
- Política de usos prohibidos: ./PROHIBITED_USE_POLICY.txt (en el repositorio)
- Aviso requerido: ./NOTICE (en el repositorio)
