# amkkk/OLMo-2-0425-1B-Instruct-Plato-v4

## Resumen

OLMo-2-0425-1B-Instruct-Plato-v4 es un checkpoint derivado del modelo instructivo AllenAI OLMo-2-0425-1B-Instruct (1.484.916.736 parámetros) publicado por el usuario amkkk. Se trata de una edición del espacio de pesos sin entrenamiento por gradiente: el autor aplica una técnica denominada "Pure Plato's Key (Plato v4)" mediante programación en el espacio de pesos (weight-space programming), usando como profesor de estilo el modelo amkkk/AMKemma-3.3-Write, a su vez derivado de google/gemma-4-E2B-it.

El objetivo declarado es reducir el "slop" (texto genérico, repetitivo o con marcas estilísticas típicas de modelos ajustados con datos sintéticos) en la generación de texto y mejorar la naturalidad de la escritura conversacional. Según la model card, el proceso es completamente libre de gradientes (cero llamadas a `.backward()`, sin optimizadores y sin datos de estilo en el lado objetivo), y la selección de candidatos se declara "detector-blind".

El checkpoint es relevante para quien investiga técnicas de edición de pesos sin reentrenamiento, control estilístico barato en modelos pequeños y evaluación de sesgo de detección de texto generado. La edición afecta a 37 tensores y 483,50 millones de coordenadas, según los datos del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso post-norm (familia OLMo 2) |
| Parámetros totales | 1.484.916.736 (1,48 B) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible; el ejemplo de la model card carga en bfloat16 |
| Idiomas soportados | no disponibles (no declarados en los metadatos del Hub) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamaño del repo: 3,0 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del OLMo-2-0425-1B-Instruct de AllenAI: un transformer denso con normalización post-norm y 1,48 B de parámetros. El modelo base fue entrenado por AI2; esta variante no reentrena el modelo, sino que aplica una edición directa del espacio de pesos.

El procedimiento descrito en la model card es "Pure Plato's Key" en su variante v4d · v4_r2, con extracción "rmsnorm_pullback" exacta y un límite de paso de 1,5×. La edición se calcula en `@torch.inference_mode()`, sin descenso de gradiente ni optimizadores, y afecta a 37 tensores (483,50 M de coordenadas) con prefijo de patch SHA-256 `2990e273b02ff9de`. Como modelo profesor de estilo se emplea amkkk/AMKemma-3.3-Write. La selección de candidatos se declara sin acceso a los detectores de evaluación. No se aportan datos sobre tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés (idiomas no declarados explícitamente).
- Escritura con estilo ajustado a partir del profesor: la model card reporta mejoras en métricas de "naturalidad" y reducción de marcas de texto generado.
- Razonamiento y matemáticas elementales, con resultados de referencia: GSM8K 68,7 % tras la edición (frente a 69,9 % en el modelo base).
- Conocimiento general en MMLU (25,4 %) y razonamiento en ARC (25,2 %), valores bajos propios de un modelo de 1 B de parámetros.
- Soporte de llamada a herramientas (benchmark BFCL Macro 25,7 %), sin documentación adicional sobre el protocolo de tool calling.
- Capacidad de agente y razonamiento multi-paso: limitada según BFCL, no se detallan ejemplos.
- Modo "thinking": no disponible; la model card indica "Thinking-ON N/A" y describe el modelo como no-pensante.
- No se declaran capacidades de visión ni de audio.

## Casos de uso

- Control estilístico sin reentrenamiento: aplicar una receta de programación en el espacio de pesos para modificar el tono de un modelo instructivo de 1 B sin coleccionar datos de estilo ni ejecutar un proceso de fine-tuning.
- Investigación en edición de pesos: punto de partida reproducible (patch con SHA-256, variante v4_r2) para comparar técnicas gradient-free con controles aleatorios de Haar con la misma norma de Frobenius, como reporta la model card.
- Evaluación de detectores de texto generado: los datos reportados (Unseen EditLens-3B Flag de 75,8 % a 5,6 %, frente a un suelo humano de 5,00 %) sirven de referencia para medir sesgos de detectores.
- Experimentos con modelos ligeros en pipelines de texto de baja latencia: 1,48 B de parámetros permiten inferencia en una sola GPU consumer en bfloat16 o cuantizado.
- Exploración de degradación controlada de capacidades: los benchmarks muestran un pequeño retroceso (MMLU 25,6 → 25,4 %, GSM8K 69,9 → 68,7 %) que resulta útil para estudiar el compromiso entre estilo y capacidades.
- Prototipado de chat puro en inglés con una ventana de contexto no documentada, solo apto si se valida primero el comportamiento real del modelo.

## Benchmarks y rendimiento

La model card publica una tabla comparativa entre el modelo base y esta variante ("Thinking-OFF 8/8"):

| Benchmark | Base | Pure Plato v4 | Notas |
|---|---|---|---|
| MMLU ↑ | 25,6 % | 25,4 % | |
| ARC ↑ | 25,0 % | 25,2 % | |
| GSM8K ↑ | 69,9 % | 68,7 % | |
| BFCL Macro ↑ | 25,5 % | 25,7 % | |
| H2 JSD ↓ | 0,174 | 0,062 | Referencia humana: 0,0477 |
| Bold / Doc ↓ | 16,6 | 0,08 | |
| GingerNut P(H) ↑ | 15,7 % | 59,4 % | Referencia humana: 87,24 % |
| Unseen EditLens-3B Flag ↓ | 75,8 % | 5,6 % | Referencia humana: 5,00 % |

Otras métricas secundarias declaradas: SlopBench de 34,45 a 29,72, distancia AA-21 9,0× más cerca de humano y Self-BLEU sobre FineWeb de 0,416 a 0,226. La model card añade que un control aleatorio de Haar con norma de Frobenius equivalente permanece en 5,93 % (Dev-40 GingerNut) frente al 57,56 % de Pure Plato v4d, lo que el autor presenta como evidencia de especificidad de la edición.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB en bfloat16 o float16 para los pesos; alrededor de 1,5–2 GB en cuantización de 8 bits y cerca de 1 GB en 4 bits, más KV cache dependiente de la longitud de contexto (no documentada).
- GPU recomendadas: cabe holgadamente en RTX 3060 8 GB, RTX 4060, RTX 4070, RTX 4090 o tarjetas integradas con al menos 4–6 GB; para servicio con alto throughput, A100 o H100 solo si se agrupan los lotes.
- Despliegue: transformers (ejemplo oficial en la model card con `torch_dtype=torch.bfloat16` y `device_map="auto"`); compatible con vLLM, llama.cpp u Ollama si se convierte a GGUF, aunque no se aportan artefactos de peso cuantizados en el repositorio.
- Latencia y throughput: no disponibles. Con 1,48 B de parámetros se espera una inferencia muy rápida en GPU consumer, pero no hay medidas publicadas.
- Tamaño del repositorio: 3,0 GB (pesos en safetensors).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OLMo-2-0425-1B-Instruct (base, AI2) | 1,48 B | no disponible aquí | MMLU 25,6 %, GSM8K 69,9 % | no disponible en esta ficha | Hub de Hugging Face |
| OLMo-2-0425-1B-Instruct-Plato-v4 (este) | 1,48 B | no disponible | MMLU 25,4 %, GSM8K 68,7 %, H2 JSD 0,062 | no disponible | Hub de Hugging Face |
| amkkk/AMKemma-3.3-Write (profesor de estilo) | no disponible (deriva de gemma-4-E2B-it) | no disponible | no disponible | no disponible | Hub de Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos de la misma categoría más allá de los anteriores.

## Limitaciones y advertencias

- Licencia no declarada en los metadatos del Hub; antes de cualquier uso comercial debe comprobarse la licencia del modelo base (allenai/OLMo-2-0425-1B-Instruct) y la de gemma-4-E2B-it, dado que la receta se apoya en un profesor derivado de este último.
- Idiomas no especificados: la model card está en inglés y los ejemplos de uso y benchmarks también, por lo que el comportamiento en castellano no está verificado.
- Contexto no documentado: no se publica la longitud máxima efectiva de la ventana; puede diferir de la nominal del modelo base.
- Riesgo de alucinación: con 1,48 B de parámetros y 25,4 % en MMLU, el conocimiento factual es limitado y la tendencia a inventar datos es alta en preguntas cerradas.
- Los benchmarks publicados por el autor no han sido replicados de forma independiente y proceden de su propia metodología (incluidos detectores propios como GingerNut o EditLens-3B).
- El modelo no soporta modo "thinking": no hay razonamiento extendido ni cadena de pensamiento explícita.
- Uso de la etiqueta de chat: es un modelo instructivo, pero no se documenta la plantilla conversacional ni los tokens especiales exactos; conviene cargar el tokenizer del base y validar la plantilla.
- Las métricas de "calidad humana" (H2 JSD, GingerNut) son heurísticas de estilo y no garantizan que el texto sea correcto, fiel a los hechos o adecuado para dominios regulados.
- Repositorio recién creado (25 de diciembre de 2026) con 0 descargas y 0 "likes": no existe evidencia externa de uso o auditoría.

## Enlaces

- Hugging Face: https://huggingface.co/amkkk/OLMo-2-0425-1B-Instruct-Plato-v4
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
- Profesor de estilo: https://huggingface.co/amkkk/AMKemma-3.3-Write
- Colección "UnSlopping AI: WSP & Pure Plato's Key": https://huggingface.co/collections/amkkk/unslopping-ai-wsp-and-pure-platos-key-6b2eab46e7f229f19a120e5c
- Modelo fuente del profesor (referido en la model card): google/gemma-4-E2B-it (sin URL directa en la información proporcionada)
