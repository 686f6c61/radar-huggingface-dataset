# Anonymous4953/looped-shared-kv

## Resumen

`looped-shared-kv` es un repositorio anónimo de pesos y datos de entrenamiento asociado al artículo "Enabling DRAM- and Energy-Efficient Pipelined Self-Speculative Decoding of Looped Transformers on an Edge GPU". No es un modelo único, sino un conjunto de cuatro checkpoints derivados mediante fine-tuning de la familia de transformers con bucles (looped transformers) de ByteDance Ouro: Ouro-1.4B, Ouro-2.6B y Ouro-1.4B-Thinking. El objetivo es habilitar decodificación autoespeculativa en pipelines sobre GPU de borde (NVIDIA Jetson AGX Thor) reduciendo el uso de DRAM y energía.

La contribución técnica central es compartir una única caché KV entre todas las iteraciones de bucle del transformer (ventana de 128 tokens más 4 tokens sink) y aplicar cuantización consciente del entrenamiento (QAT) con precisión mixta: pesos de 6,5 bits (o 8 bits en la variante Thinking), activaciones de 8 bits y caché KV de 4 bits en las iteraciones de bucle 1 a 3 y de 6 bits en la iteración 4. Los pesos se distribuyen en formato Hugging Face Transformers (safetensors en BF16, con las matrices ya situadas en la rejilla de cuantización) y en un formato específico para los kernels CUDA propios del artículo.

Su relevancia es fundamentalmente de investigación: el repositorio está marcado como copia anónima para revisión doble ciega, no tiene descargas ni likes, y los pesos solo reproducen los resultados del artículo si se usan con el código de inferencia del repositorio asociado, ya que el código estándar de Ouro mantiene una caché KV distinta por iteración de bucle.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer con iteraciones de bucle reutilizando bloques); basado en ByteDance Ouro |
| Parámetros totales | No disponible de forma explícita; los modelos base son Ouro-1.4B (aproximadamente 1.400 millones) y Ouro-2.6B (aproximadamente 2.600 millones) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible; la caché KV compartida usa una ventana de 128 tokens más 4 tokens sink |
| Tipos de cuantización | Pesos de 6,5 bits (full_system, ouro26_kv4446) u 8 bits (thinking_kv4446_w8); activaciones de 8 bits; caché KV de 4 bits en iteraciones de bucle 1 a 3 y 6 bits en la iteración 4; variante BF16 sin cuantizar (shared_w128_s4) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (la de los modelos base) |
| Formato de pesos | safetensors (BF16 en el repositorio principal, con matrices ya cuantizadas en los modelos cuantizados); formato propio para kernels CUDA en `thor/` (`config.json`, `model.safetensors` y `codes.pt`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de los looped transformers de Ouro, en la que un mismo bloque se ejecuta repetidamente (iteraciones de bucle, LI) en lugar de apilar capas independientes. Sobre esa base, este trabajo introduce una caché KV única compartida entre iteraciones con ventana de 128 tokens y 4 tokens sink, junto con cuantización consciente del entrenamiento (QAT) y precisión mixta por iteración de bucle. El sistema completo añade selección de páginas y decodificación autoespeculativa en pipeline para GPU de borde.

El entrenamiento de cada checkpoint consistió en una ejecución de 1146 pasos (3 épocas) —1147 pasos en la variante Thinking— de fine-tuning sobre datos generados y públicos. Los conjuntos de datos son matrices de tokens del tokenizador de Ouro: `mix1/` combina respuestas de Ouro-1.4B a prompts de matemáticas, código y chat con texto público de chat, web, libros, matemáticas y código; `mix1_ouro26/` y `mix1_thinking/` replican esas fuentes con respuestas de Ouro-2.6B y Ouro-1.4B-Thinking respectivamente; `mix2/` añade preguntas de ciencia y se usó para el QAT de otros modelos cuantizados del artículo no incluidos en el repositorio. Cada carpeta incluye `train/` y `val/` con tokens, índices, particiones y metadatos de fuente y licencia.

## Capacidades

- Generación de texto, razonamiento, código, matemáticas y chat, heredadas de los modelos base Ouro (los datos de entrenamiento cubren matemáticas, código, chat, ciencia y texto web/libros).
- Modo de razonamiento extendido en la variante derivada de Ouro-1.4B-Thinking (etiquetas think).
- Decodificación autoespeculativa en pipeline con selección de páginas, diseñada para reducir accesos a DRAM y consumo energético en GPU de borde.
- Caché KV compartida entre iteraciones de bucle con ventana deslizante de 128 tokens más 4 tokens sink.
- Cuantización mixta por iteración de bucle (4 y 6 bits en la caché KV) con kernels CUDA propios para NVIDIA Jetson AGX Thor.
- Soporte de tool calling, function calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación en decodificación autoespeculativa: el repositorio permite reproducir los resultados del artículo sobre transformers con bucles, comparando la caché KV compartida y la cuantización mixta frente a la línea base BF16 (`shared_w128_s4/`).
- Despliegue en dispositivos de borde con memoria limitada: los checkpoints cuantizados (6,5 bits de pesos, 8 bits de activaciones, caché KV de 4-6 bits) están pensados para ejecutarse en una NVIDIA Jetson AGX Thor con los kernels CUDA incluidos en `thor/`, reduciendo la huella de DRAM.
- Evaluación de eficiencia energética: el formato de precisión mixta por iteración de bucle permite medir el compromiso entre calidad y consumo en pipelines de inferencia en GPU de borde.
- Estudio de compresión de caché KV: la ventana de 128 tokens con 4 tokens sink y la caché compartida entre iteraciones sirven como caso de estudio para técnicas de compresión de contexto en transformers recurrentes.
- Fine-tuning posterior sobre datos propios: al estar en formato Transformers con licencia Apache-2.0, los checkpoints pueden partirse como base para ajuste en tareas de matemáticas, código o chat, siempre que se respete la ventana de caché compartida.
- Reproducción de experimentos de QAT: los archivos `qflow_recipe.json` y `training_meta.json` documentan el formato de cuantización de cada matriz y los ajustes que lee el código de evaluación, útiles para replicar el proceso de cuantización consciente del entrenamiento.
- Benchmarking de transformers con bucles: los cuatro checkpoints (1.4B, 2.6B y 1.4B-Thinking) permiten comparar el efecto de la escala y del modo de razonamiento bajo las mismas técnicas de caché y cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las tablas del artículo (por ejemplo, la Tabla IV para los modelos `ouro26_kv4446` y `thinking_kv4446_w8`), pero los valores numéricos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, los modelos base son de 1.4B y 2.6B parámetros; en BF16 el de 1.4B ocuparía del orden de 2,8 GB de pesos y el de 2.6B del orden de 5,2 GB, a lo que habría que sumar la caché KV compartida (ventana de 128 tokens más 4 tokens sink, 4-6 bits por iteración de bucle) y las activaciones de 8 bits. Son estimaciones derivadas del tamaño, no datos publicados.
- GPU recomendadas: NVIDIA Jetson AGX Thor, para la que se proporcionan kernels CUDA específicos en la carpeta `thor/`. No se indican otras GPU en la información disponible.
- GPU de consumo: no disponible; no se confirma compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: el código de inferencia del repositorio asociado (https://anonymous.4open.science/r/looped-shared-kv-F549/), que implementa la caché KV compartida, la precisión por iteración de bucle y la selección de páginas. El código estándar de Ouro no reproduce los resultados del artículo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Técnica destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `looped-shared-kv` (full_system, sobre Ouro-1.4B) | ~1.4B | No disponible (ventana KV de 128 tokens + 4 sink) | Caché KV compartida entre iteraciones de bucle, QAT 6,5 bits, decodificación autoespeculativa | Apache-2.0 | Repositorio anónimo, 0 descargas |
| `looped-shared-kv` (ouro26_kv4446, sobre Ouro-2.6B) | ~2.6B | No disponible | Igual que el anterior, sobre Ouro-2.6B | Apache-2.0 | Repositorio anónimo, 0 descargas |
| `looped-shared-kv` (thinking_kv4446_w8, sobre Ouro-1.4B-Thinking) | ~1.4B | No disponible | Igual que el anterior, con pesos de 8 bits y modo de razonamiento | Apache-2.0 | Repositorio anónimo, 0 descargas |
| ByteDance/Ouro-1.4B (base) | ~1.4B | No disponible en la información proporcionada | Transformer con bucles, una caché KV por iteración | Apache-2.0 (según la model card) | Público en Hugging Face |
| ByteDance/Ouro-2.6B (base) | ~2.6B | No disponible en la información proporcionada | Transformer con bucles | Apache-2.0 (según la model card) | Público en Hugging Face |
| ByteDance/Ouro-1.4B-Thinking (base) | ~1.4B | No disponible en la información proporcionada | Transformer con bucles con modo de razonamiento | Apache-2.0 (según la model card) | Público en Hugging Face |

La comparativa con modelos de otras familias (por ejemplo, transformers densos de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los pesos solo reproducen los resultados del artículo con el código de inferencia del repositorio asociado; el código estándar de Ouro mantiene una caché KV por iteración de bucle y no da los mismos resultados.
- Repositorio anónimo para revisión doble ciega: 0 descargas y 0 likes, sin pipeline declarado ni idiomas especificados; no hay garantía de mantenimiento ni de soporte.
- La ventana de la caché KV compartida es de 128 tokens más 4 tokens sink, lo que limita el contexto efectivo en las iteraciones de bucle; no se especifica la longitud de contexto máxima del modelo.
- Los modelos cuantizados tienen los pesos ya situados en la rejilla de cuantización y requieren los archivos `qflow_recipe.json` y `training_meta.json` para la evaluación; usarlos fuera de ese flujo puede degradar la calidad.
- Los idiomas soportados no están documentados, por lo que no se puede asumir cobertura multilingüe.
- Riesgo de alucinación y sesgos conocidos: no documentados en la información proporcionada; al derivar de modelos base de 1.4B-2.6B, cabe esperar las limitaciones típicas de ese tamaño, pero no hay datos publicados.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento en `data/` provienen de conjuntos públicos con sus propias licencias, detalladas en el `meta.json` de cada carpeta; es responsabilidad del usuario verificar su compatibilidad.
- El tamaño del repositorio es de 22,9 GB, lo que incluye pesos en varios formatos y los datos de entrenamiento; la descarga selectiva por carpeta es necesaria para un uso práctico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Anonymous4953/looped-shared-kv
- Código del artículo (repositorio anónimo): https://anonymous.4open.science/r/looped-shared-kv-F549/
- Modelo base ByteDance/Ouro-1.4B: https://huggingface.co/ByteDance/Ouro-1.4B (referenciado en la model card)
- Modelo base ByteDance/Ouro-2.6B: https://huggingface.co/ByteDance/Ouro-2.6B (referenciado en la model card)
- Modelo base ByteDance/Ouro-1.4B-Thinking: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking (referenciado en la model card)
