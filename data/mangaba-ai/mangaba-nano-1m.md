# mangaba-ai/Mangaba-Nano-1M

## Resumen
Mangaba-Nano-1M es un modelo de lenguaje de 1,41 millones de parámetros entrenado desde cero en portugués de Brasil por Mangaba AI. No parte de ningún modelo base: tanto los pesos como el tokenizador BPE (vocabulario de 4.096 tokens) se inicializaron de forma aleatoria y se entrenaron sobre el mismo corpus en portugués, en GPUs NVIDIA L40S situadas en un centro de datos de Brasil.

Es un modelo de investigación y de borde, concebido para estudiar escalas mínimas, hacer ajuste fino en tareas estrechas (clasificación, autocompletado, extracción simple) o ejecutarse en microcontroladores y navegadores. Ocupa 5,6 MB, funciona en cualquier CPU y utiliza una arquitectura decoder estándar al estilo de Qwen3 y Llama (6 capas, dimensión oculta 128, FFN SwiGLU de 256, GQA con 4 cabezas de query y 2 de key/value, QK-norm, RoPE y contexto de 512 tokens).

El interés actual reside en su receta de entrenamiento: Muon en lugar de AdamW, programación WSD y 2,85.000 millones de tokens en portugués, que le permiten superar a baselines del mismo tamaño con AdamW (Qwen3 y GPT-2) en bits por byte. La versión v2, destilada a partir de Mangaba-Base-91M, mejora ligeramente fuera de dominio pero empeora dentro de él, por lo que la rama principal sigue siendo la v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (estilo Qwen3/Llama), `Qwen3ForCausalLM`; 6 capas, dim. oculta 128, FFN SwiGLU 256, 4 cabezas query / 2 KV (GQA), head_dim 32, QK-norm, RoPE (theta 10.000), RMSNorm pre-capa, embeddings atados |
| Parametros totales | 1.411.072 (~1,41 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF (cuantizaciones disponibles en el repo); no se detallan niveles concretos |
| Idiomas soportados | portugués (pt-PT/PT-BR); entrenado específicamente en portugués de Brasil |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
Se trata de un transformer decoder convencional con los componentes habituales de los modelos modernos: atención con agrupación de key/value (GQA), QK-norm, RoPE con theta 10.000, FFN SwiGLU, RMSNorm pre-capa y embeddings de entrada y salida atados. El vocabulario es de 4.096 tokens BPE entrenado sobre el mismo corpus. Aunque el `config.json` declara `model_type: qwen3` por compatibilidad con la clase de Transformers, ningún peso proviene de Qwen: todos empezaron aleatorios.

El entrenamiento partió de cero con 2,85.000 millones de tokens en portugués de Brasil procedentes de GigaVerbo-v2 y GigaVerbo-v2-synth, usando Muon como optimizador y un plan de tasa de aprendizaje WSD (warmup-stable-decay). Se publican ablaciones que comparan esta receta con baselines de igual tamaño entrenados con AdamW y tasa coseno sobre exactamente los mismos datos y vocabulario, así como un control v2 sin destilación que se desestabilizó a mitad de entrenamiento (Muon sin weight decay en entrenamiento largo). La v2 destilada usa 4,9.000 millones de tokens más destilación desde un profesor propio de 91,25 millones entrenado también desde cero.

## Capacidades
- Generación de texto en portugués de Brasil a nivel de ortografía, morfología y sintaxis; la semántica es muy limitada.
- Autocompletado y continuación de secuencias cortas dentro de un contexto de 512 tokens.
- Base para ajuste fino supervisado en tareas estrechas: clasificación de texto corto, extracción de campos simples, normalización ortográfica.
- Capacidad incipiente de puntuación y modelado de lenguaje probabilístico útil para reordenar o puntuar candidatos por perplejidad.
- Sin soporte de tool calling o function calling.
- Sin soporte de razonamiento multi-paso, agentes ni modo de pensamiento.
- Sin capacidades multimodales (visión, audio).
- Multilingüismo: no soportado; el modelo está pensado solo para portugués.

## Casos de uso
- Investigación en escalas mínimas: punto de partida reproducible para estudiar aprendizaje a 1,4 M de parámetros, comparar optimizadores (Muon frente a AdamW) y analizar fenómenos de ajuste en modelos diminutos.
- Ajuste fino para clasificación de textos muy cortos: entrenando una cabeza de clasificación sobre 512 tokens de contexto, se puede usar como detector de categorías en comentarios o titulares breves, con coste de entrenamiento mínimo en CPU.
- Puntuación de fluidez local: usar la perplejidad o bits por byte para filtrar frases mal formadas o detectar errores ortográficos en portugués en pipelines de limpieza de corpus.
- Despliegue en microcontroladores o navegador: los 5,6 MB de pesos permiten embeber el modelo en aplicaciones web con WebAssembly o en dispositivos con memoria restringida para tareas de texto ultra-ligeras, como autocompletar etiquetas.
- Prototipado rápido de juguetes y demos didácticas: generar continuaciones de palabras o frases para explicar conceptos de tokenización BPE y modelado probabilístico en cursos de PLN.
- Base para comparaciones controladas con modelos similares: sirve como modelo de referencia portugués a 1 M de parámetros en pruebas de ablación de optimizador, vocabulario o receta de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Modelo | Parámetros | Datos | BPB GigaVerbo ↓ | BPB Wikipedia PT ↓ | CALAME-PT ↑ | Story Cloze PT ↑ |
|---|---:|---|---:|---:|---:|---:|
| Mangaba-Nano-1M | 1,41 M | PT-BR, 2,85 B tokens | 1,282 | 1,593 | 17,1 % | 56,2 % |
| Mangaba-Nano-1M v2 (destilado) | 1,41 M | PT-BR, 4,9 B + destilación 91M | 1,296 | 1,569 | 17,8 % | 55,4 % |
| Mangaba-Nano-1M v2 (control sin destilación) | 1,41 M | PT-BR, 33,8 B (inestabilizó) | 1,370 | 1,674 | 11,8 % | 58,0 % |
| Baseline Qwen3 + AdamW | 1,41 M | mismos 2,85 B | 1,323 | 1,635 | 16,2 % | 55,9 % |
| Baseline GPT-2 + AdamW | 1,42 M | mismos 2,85 B | 1,425 | 1,736 | 11,7 % | 56,7 % |
| TinyStories-1M | 3,75 M (~1 M sin embedding) | inglés | 6,407 | 6,273 | 0,0 % | 50,0 % |
| Mangaba-Base-91M (profesor) | 91,25 M | PT-BR, 2,5 B | 0,886 | 1,091 | 45,7 % | 57,8 % |
| Tucano-160m | 162 M | PT-BR (GigaVerbo v1) | 0,929 | 0,955 | 45,6 % | 61,7 % |

Cifras obtenidas con `bench.py` del repositorio, ejecutado en CPU en float32. En Story Cloze PT (1.511 ítems, azar 50 %) la margen de error es de ±2,5 puntos, por lo que los modelos PT de ~1 M empatan estadísticamente. Tamaño del repo en el Hub: 0,0 GB; los pesos ocupan unos 5,6 MB.

## Requisitos de hardware
- Inferencia en CPU: cabe holgadamente en cualquier CPU moderna; el propio autor indica que ocupa 5,6 MB y se ejecuta en cualquier CPU. Con 1,4 M de parámetros en float32, los pesos rondan los 5,6 MB; en quantización GGUF (int8/int4) bajan por debajo de 3 MB.
- VRAM: carga completa en GPU con menos de 100 MB de VRAM si se usa float32; no requiere GPUs de gama alta.
- GPUs recomendadas: cualquier GPU consumer basta (GTX, RTX, incluso GPU integrada); para entrenamiento del tamaño pequeño funcionan desde RTX 4090 hasta L40S, H100 o A100 sin limitaciones de memoria (este modelo se entrenó en NVIDIA L40S).
- Despliegue: compatible con Transformers (`Qwen3ForCausalLM`), llama.cpp, Ollama y TGI (el repo incluye tags `text-generation-inference` y `gguf`); también se puede embeder en navegador y microcontroladores.
- Latencia y throughput: no se publican mediciones; dado el tamaño, la generación en CPU es prácticamente instantánea para secuencias cortas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BPB GigaVerbo ↓ | CALAME-PT ↑ | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Mangaba-Nano-1M | 1,41 M | 512 | 1,282 | 17,1 % | Apache-2.0 | Hugging Face, GGUF |
| Baseline Qwen3 + AdamW (mismo autor) | 1,41 M | 512 | 1,323 | 16,2 % | Apache-2.0 (según repositorio) | no disponible públicamente como repo |
| Baseline GPT-2 + AdamW (mismo autor) | 1,42 M | 512 | 1,425 | 11,7 % | no disponible | no disponible |
| TinyStories-1M | 3,75 M (~1 M sin embedding) | ~512 (no especificado) | 6,407 (en inglés) | 0,0 % | no disponible en la información | Hugging Face |
| Tucano-160m | 162 M | no disponible | 0,929 | 45,6 % | no disponible en la información | Hugging Face |

Las comparativas son orientativas. El TinyStories-1M es un modelo de inglés y sirve como referencia de tamaño, no de idioma; Tucano-160m es más de 100 veces mayor y actúa como techo de rendimiento. Los baselines Qwen3 y GPT-2 del autor son entrenados de forma aislada y no están publicados como modelos autónomos.

## Limitaciones y advertencias
- No es un asistente de chat y no conoce hechos: a 1,41 M de parámetros solo aprende ortografía, morfología y sintaxis del portugués, con nociones semánticas muy superficiales.
- Alta probabilidad de alucinación y de salidas incoherentes en interacciones dialogadas o consultas factuales.
- Ventana de contexto limitada a 512 tokens: no es adecuado para documentos largos, resúmenes extensos ni conversaciones multi-turno largas.
- El idioma soportado es exclusivamente portugués; el rendimiento en castellano o inglés no está documentado y previsiblemente es muy pobre.
- La v2 destilada no reemplaza a la v1: aunque mejora ligeramente fuera de dominio (BPB Wikipedia -1,5 %, CALAME +0,7 puntos, dentro del margen de error), empeora un 1,1 % en la validación del dominio de entrenamiento; por eso la rama principal sigue siendo la v1.
- El control v2 sin destilación se desestabilizó a mitad de entrenamiento debido a Muon sin weight decay en entrenamiento largo; su rendimiento no es representativo.
- Los resultados de benchmark están declarados por el autor y no han sido verificados externamente (`verified: false`).
- Licencia Apache-2.0: permite uso comercial y modificación, pero el modelo no está pensado para aplicaciones de producción con requisitos de fiabilidad. Se debe citar a Mangaba AI en la atribución.
- Los datos de entrenamiento (GigaVerbo-v2 y GigaVerbo-v2-synth) pueden contener sesgos y contenido no filtrado; no se documenta una evaluación de seguridad ni de sesgo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Nano-1M
- Rama v2 destilada: https://huggingface.co/mangaba-ai/Mangaba-Nano-1M/tree/v2-destilado
- Informe técnico completo en Space: https://huggingface.co/spaces/mangaba-ai/mangaba-nano-artigo
- Colección Modelos base do zero: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-base-do-zero-6b0c19c808e24bb8c2fa4471
- Modelo profesor Mangaba-Base-91M: https://huggingface.co/mangaba-ai/Mangaba-Base-91M
- Baseline TinyStories-1M: https://huggingface.co/roneneldan/TinyStories-1M
- Referencia Tucano-160m: https://huggingface.co/TucanoBR/Tucano-160m
- Dataset GigaVerbo-v2: https://huggingface.co/datasets/Polygl0t/gigaverbo-v2
- Dataset GigaVerbo-v2-synth: https://huggingface.co/datasets/Polygl0t/gigaverbo-v2-synth
- Dataset CALAME-PT: https://huggingface.co/datasets/Polygl0t/CALAME-PT
- Dataset Story Cloze PT: https://huggingface.co/datasets/portuguese-benchmark-datasets/story_cloze_pt
