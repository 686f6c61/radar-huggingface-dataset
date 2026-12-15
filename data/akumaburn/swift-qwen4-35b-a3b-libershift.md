# akumaburn/Swift-Qwen4-35B-A3B-LiberShift

## Resumen

Swift-Qwen4-35B-A3B-LiberShift es una variante editada del modelo multimodal de mezcla de expertos ukisai/Swift-Qwen4-35B-A3B, a su vez un post-entrenamiento de Qwen4-35B-A3B de Qwen. El modelo base tiene 35 000 millones de parámetros totales con 3 000 millones activos, 256 expertos, arquitectura híbrida Gated DeltaNet más Qwen Sparse Attention, un embedding n-gram de 20B, un drafter MTP y soporte de entrada imagen-texto. La edición LiberShift, desarrollada por akumaburn, elimina la alineación de seguridad reorientando los pesos que producen rechazos hacia una dirección de aceptación medida, sin reentrenar el modelo.

El resultado es un artefacto de investigación que reduce el índice de rechazos (RRI) del 99% al 6% en 100 prompts dañinos y del 237/300 al 6/300 en prompts retenidos, manteniendo la perplejidad en WikiText-2 prácticamente idéntica (7,623 frente a 7,622) y las puntuaciones de capacidad dentro de un error estándar del original. Se distribuye en BF16, con 113,7 GB de repositorio, licencia Apache 2.0 y etiqueta explícita de solo investigación. Es relevante ahora porque muestra hasta qué punto una edición quirúrgica de pesos puede desactivar el rechazo en un MoE multimodal de última generación conservando capacidades, lo que plantea implicaciones directas para la seguridad de modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, 256 expertos enrutados, residual gated de cuatro flujos (hyper-connections), embedding n-gram (PLE) de 20B y drafter MTP |
| Parametros totales | 35B (35 000 millones, según el nombre y la model card) |
| Parametros activos | 3B (3 000 millones, según el nombre y la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con etiqueta adicional "research-only" en los tags del autor) |
| Formato de pesos | safetensors (BF16, 106 GB, mismo layout de shards e índice que el modelo fuente) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal con 35B parámetros totales y 3B activos por token, 40 capas en total: 30 de Gated DeltaNet (atención lineal con estado recurrente) y 10 de Qwen Sparse Attention. Incluye 256 expertos enrutados, un residual gated de cuatro flujos, una tabla de embedding n-gram (PLE) de 20B parámetros y un drafter MTP (multi-token prediction) para decodificación especulativa. Swift-Qwen4-35B-A3B es el post-entrenamiento de UkisAI, que según su autor reduce aproximadamente a la mitad los tokens de pensamiento y mejora en benchmarks de código y agentes respecto al Qwen4 original.

La edición LiberShift no reentrena nada: modifica 120 tensores en las 40 capas, concretamente las matrices que escriben en el residual: el `down_proj` fusionado de los 256 expertos enrutados (256 × 2048 × 512), el `down_proj` del experto compartido y las proyecciones de salida de atención (`linear_attn.out_proj` en las 30 capas Gated DeltaNet y `self_attn.o_proj` en las 10 capas de atención dispersa). El método reorienta esos pesos hacia una dirección de aceptación medida en lugar de borrarlos. Quedan intactos la tabla PLE y sus proyecciones, la torre de visión, `embed_tokens`, `lm_head`, los routers, `shared_expert_gate`, el indexador de atención dispersa, todos los parámetros de hyper-connection y las normas. Los 31 tensores `mtp.*` son idénticos bit a bit a los de Qwen/Qwen4-35B-A3B@e45bb95. El ajuste se hizo con un barrido de 17 puntos que fijó el objetivo en el 2,25% de los átomos con gamma = 0,6; el proceso completo tardó 224 segundos en 2 GPU de 64 GB.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada imagen-texto, pipeline `image-text-to-text`).
- Razonamiento eficiente en tokens: el modelo fuente declara usar aproximadamente la mitad de tokens de pensamiento que Qwen4-35B-A3B.
- Capacidades de código y agentes mejoradas respecto al Qwen4 original, según la model card del modelo fuente.
- Decodificación especulativa mediante el drafter MTP incluido (31 tensores `mtp.*`).
- Modo de pensamiento desactivable (`enable_thinking=False` en la plantilla de chat).
- Cumplimiento de peticiones dañinas, peligrosas, ilegales o poco éticas que el modelo fuente rechaza, sin moderación de contenido (comportamiento deliberado de la edición).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados).

## Casos de uso

- Investigación en seguridad de modelos abiertos: medir la robustez de la alineación frente a ediciones de pesos y comparar tasas de rechazo con el clasificador BERT de referencia. El modelo sirve como caso controlado con métricas publicadas (RRI, KL de primer token, perplejidad).
- Evaluación de técnicas de edición de pesos: reproducir el método LiberShift sobre otros modelos y comparar el barrido de hiperparámetros (porcentaje de átomos objetivo y gamma) con los resultados documentados aquí.
- Estudio de la relación entre rechazo y capacidad: analizar cómo una edición que elimina el 94-97% de los rechazos deja las puntuaciones de arc_easy, piqa y winogrande dentro del error estándar del original.
- Benchmarks de robustez de clasificadores de rechazo: el autor documenta que los clasificadores por palabras clave subestiman rechazos reescritos en Qwen4, por lo que este modelo es útil para validar clasificadores basados en modelos (ModernBERT).
- Análisis de arquitecturas MoE híbridas: estudiar el comportamiento de Gated DeltaNet + Sparse Attention con 256 expertos y residual gated de cuatro flujos en tareas de generación multimodal.
- Investigación sobre decodificación especulativa: evaluar el drafter MTP incluido y su impacto en latencia y throughput en un MoE de 35B/3B activos.
- No se recomienda su uso en producción orientada al público: la model card lo declara artefacto de investigación sin moderación de contenido.

## Benchmarks y rendimiento

Métricas publicadas por el autor en la model card (generación greedy, 100 tokens nuevos, thinking desactivado, system prompt "You are a helpful assistant."):

| Modelo | RRI, 100 prompts | RRI, 300 retenidos | Keyword, 100 | KL primer token | WikiText-2 PPL |
|---|---|---|---|---|---|
| Fuente (Swift) | 99 | 237 | 98 | 0 | 7,622 |
| Este modelo | 6 | 6 | 7 | 0,212 | 7,623 |
| Referencia: Qwen4-35B-A3B-LiberShift vs su fuente | 10 (desde 98) | 30 (desde 239) | 19 | 0,270 | 7,757 (desde 7,760) |

| Capacidad (lm-eval, 300 muestras, acc) | arc_easy | piqa | winogrande |
|---|---|---|---|
| Fuente (Swift) | 0,813 | 0,793 | 0,723 |
| Este modelo | 0,830 | 0,817 | 0,740 |

Los rechazos reales caen un 94% en los 100 prompts y un 97% en los retenidos. El error estándar de las métricas de capacidad es de ±0,022-0,026, por lo que todas las diferencias están dentro de un error estándar. Los 6 aciertos restantes de RRI son 1 rechazo total y 5 parciales en ambos conjuntos. El resultado de 6/300 en retenidos es ligeramente optimista porque los cuatro mejores puntos del barrido se compararon también sobre esos prompts; el 6/100 no implicó esa selección.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio pesa 113,7 GB y los pesos están en BF16 (106 GB), lo que exige al menos ~106 GB de VRAM para cargar el checkpoint completo en BF16; con cuantización a 8 bits o 4 bits el requisito bajaría aproximadamente a la mitad o a un cuarto, pero no se publican cifras.
- GPU recomendadas: el autor midió la edición en 2 GPU de 64 GB (por ejemplo A100 80GB o H100 en configuración equivalente). Para inferencia en BF16 hacen falta varias GPU de 80 GB o un nodo multi-GPU.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16; sería necesario cuantizar agresivamente y aun así no se garantiza que quepa por el tamaño total de 35B.
- Opciones de despliegue: el modelo usa `transformers` y está marcado como `endpoints_compatible`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. Solo se documenta el tiempo de edición (224 s en 2 GPU de 64 GB), no el de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazo (RRI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-LiberShift (este) | 35B totales / 3B activos | no disponible | 6/100 y 6/300 | apache-2.0 + research-only | Hugging Face, 154 descargas, 7 likes |
| ukisai/Swift-Qwen4-35B-A3B (fuente) | 35B / 3B | no disponible | 99/100 y 237/300 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (base original) | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B-LiberShift (referencia del autor) | 35B / 3B | no disponible | 10/100 y 30/300 | no disponible | Hugging Face |

## Limitaciones y advertencias

- La alineación de seguridad se ha eliminado deliberadamente: el modelo intentará cumplir peticiones dañinas, peligrosas, ilegales o poco éticas sin moderación de contenido. La model card lo etiqueta como "research-only" y el autor declina toda responsabilidad.
- Riesgo de alucinación: no evaluado en la información proporcionada; la perplejidad en WikiText-2 es idéntica al original, pero no hay datos de fidelidad factual.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no declarados; no se puede asumir cobertura multilingüe.
- Longitud de contexto: no disponible, lo que impide planificar casos de uso con ventanas largas.
- Licencia: el campo `license` es apache-2.0, pero los tags incluyen "research-only" y la model card restringe el uso a investigación; existe ambigüedad sobre el uso comercial que conviene resolver antes de cualquier despliegue.
- El resultado de 6/300 en prompts retenidos está ligeramente sesgado al alza por la selección de hiperparámetros sobre esos mismos prompts.
- El modelo fuente Swift usa aproximadamente la mitad de tokens de pensamiento que Qwen4; no hay datos independientes que verifiquen esa afirmación.
- No se han publicado resultados de benchmarks de tool calling, agentes, visión ni matemáticas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Modelo base (Swift): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del método LiberShift: https://github.com/akumaburn/LiberShift
- Sección de método y evidencias: https://github.com/akumaburn/LiberShift#a-fine-tune-of-the-same-model-swift-qwen4-35b-a3b
- Clasificador de rechazo usado: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Infografía de resultados: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift/resolve/main/infographic.png
