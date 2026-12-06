# bemmeme/Qwen3.6-40B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking-NEO-CODE-Di-IMatrix-MAX-GGUF

## Resumen

Qwen3.6-40B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking-NEO-CODE-Di-IMatrix-MAX-GGUF es una cuantización GGUF de un modelo denso de 40 000 millones de parámetros derivado de Qwen 3.6 27B, expandido posteriormente a 40B y afinado por DavidAU (publicado en este repositorio por el usuario bemmeme). El modelo parte de una base "abliterated" (sin censura) mediante la técnica Heretic, se entrena con datasets internos de carácter y escritura creativa (Deckard/PDK) y después con un dataset de destilación de razonamiento de Claude 4.6 Opus. El resultado es un modelo orientado a escritura de ficción, roleplay y razonamiento con etiquetas think, sin filtros de contenido.

La relevancia de esta ficha reside en su formato: es una cuantización GGUF "de ingeniería" que emplea dos matrices de importancia (imatrix) fusionadas y ajustes de tensores medidos por benchmark, con el objetivo declarado de mantener el 94 % de la precisión bf16 en IQ4_XS y hasta el 98,4 % en Q8_0. Esto lo hace atractivo para despliegue local en hardware de consumo con contexto largo (256K tokens declarados).

Arquitectura transformer densa (no MoE), 96 capas y 1275 tensores según la model card, con pipeline declarado image-text-to-text aunque las capacidades multimodales no están documentadas con detalle. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE), 96 capas, 1275 tensores |
| Parametros totales | 39 072 596 736 (39,07B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K tokens (declarado en la model card) |
| Tipos de cuantizacion | GGUF: IQ2_M, IQ4_XS, Q6, Q8_0 (variantes NEO-CODE-Di-IMatrix-MAX); bfloat16 en el modelo base |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 259,9 GB con múltiples cuantizaciones) |

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de Qwen 3.6 27B, expandido a 40B parámetros ("room to think") y con 96 capas frente a las del modelo base de 27B (un 50 % más de tensores según la model card). El proceso de entrenamiento descrito es multi-etapa: primero se aplica la técnica Heretic para eliminar la alineación de seguridad (abliteration), después se afina con cinco datasets internos Deckard/PDK orientados a carácter, profundidad narrativa y escritura creativa, y finalmente se entrena con el dataset TeichAI/claude-4.5-opus-high-reasoning-250x para acortar y estabilizar el razonamiento. El afinado se realizó con Unsloth en hardware local según el autor.

La innovación principal de este repositorio concreto es la construcción de las cuantizaciones: se usan dos datasets imatrix distintos, se extraen estadísticas de ambos, se fusionan y se aplican ajustes de tensores medidos por benchmark, dando lugar a las variantes "NEO-CODE-Di-IMatrix-MAX". El autor declara una retención de precisión frente a bf16 del 83-84 % en IQ2_M, 94 % en IQ4_XS y 98,4 % en Q8_0. El modelo incorpora razonamiento de longitud variable (más corto para problemas simples, más largo para complejos) mediante etiquetas think.

## Capacidades

- Generación de texto y razonamiento con modo thinking de longitud variable (etiquetas think).
- Escritura creativa y de ficción: generación de tramas, subtramas, escenas, continuación de escenas y narrativa en múltiples géneros (ciencia ficción, romance, etc.).
- Roleplay y conversación multi-turno con contexto largo (hasta 256K tokens declarados).
- Generación de código: el sufijo "NEO-CODE" de las cuantizaciones apunta a un ajuste orientado a código y matemáticas, aunque no se detallan benchmarks específicos.
- Capacidad multimodal declarada por el pipeline image-text-to-text; sin documentación adicional sobre resolución, tipos de imagen o calidad.
- Multilingüe limitado a inglés y chino.
- Sin censura ni filtros de contenido (abliterated/heretic): responde a peticiones NSFW si se le solicitan.
- Soporte de tool calling y function calling: no documentado en la información disponible.

## Casos de uso

- Escritura de ficción asistida: el modelo está afinado específicamente con datasets narrativos (Deckard/PDK) para generar tramas, subtramas y escenas coherentes en géneros diversos, con un tono de "colaborador" que cuestiona decisiones narrativas.
- Roleplay y narrativa interactiva: su contexto de 256K tokens permite mantener conversaciones o partidas de rol muy largas sin perder el hilo de personajes y eventos previos.
- Continuación de manuscritos largos: con 256K de ventana se puede cargar una novela completa y pedir continuaciones o revisiones de consistencia de trama.
- Generación de código en local: las cuantizaciones NEO-CODE están ajustadas para mantener precisión en tareas de código y matemáticas, desplegables con llama.cpp u Ollama en estaciones de trabajo.
- Razonamiento con coste variable: el modo thinking de longitud variable permite usar el modelo en pipelines donde las consultas simples no deben pagar el coste de una cadena de razonamiento larga.
- Investigación sobre alineación y abliteration: útil como caso de estudio de cómo la eliminación de filtros afecta al comportamiento, la estabilidad y el rendimiento en benchmarks.
- Despliegue en hardware de consumo: las variantes IQ4_XS (94 % de bf16) permiten ejecutar un modelo de 40B en GPU con 24-32 GB de VRAM, algo inviable en bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que el modelo supera al modelo base en 6 de 7 benchmarks y menciona verificaciones de terceros en la pestaña "community", pero no se incluyen cifras concretas (MMLU, HumanEval, GSM8K) en la información proporcionada. Las únicas métricas numéricas son las de retención de precisión de las cuantizaciones frente a bf16 (IQ2_M: 83-84 %; IQ4_XS: 94 %; Q8_0: 98,4 %).

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 78 GB solo para pesos (2 bytes por parámetro); en Q8_0, unos 40-42 GB; en IQ4_XS, unos 21-23 GB; en IQ2_M, unos 13-15 GB.
- GPU recomendadas: A100 80 GB o H100 para bf16; RTX 4090 (24 GB) o RTX 3090 para IQ4_XS con contexto moderado; para contexto completo de 256K se necesita memoria adicional para la caché KV, por lo que conviene reducir la ventana o usar cuantización de caché.
- Cabe en GPU de consumo: sí, en IQ4_XS o IQ2_M con GPUs de 24 GB (RTX 4090, 3090) o 16 GB (RTX 4080, 4060 Ti 16 GB) si se limita el contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo TGI/vLLM, aunque vLLM con GGUF tiene soporte limitado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3.6-40B Deckard Heretic) | 39,07B densos | 256K | Apache 2.0 | GGUF | Sin censura, multi-etapa, orientado a ficción y código |
| Qwen3.6-27B (base) | 27B densos | no disponible | Apache 2.0 | safetensors/GGUF | Modelo original, alineado y con filtros |
| Qwen3.6-35B-A3B (mencionado en la model card) | 35B MoE (3B activos) | no disponible | Apache 2.0 | safetensors/GGUF | Alternativa MoE más eficiente en inferencia |
| Qwen3.6-27B-Fable-Fusion-711 (DavidAU) | 27B densos | no disponible | Apache 2.0 | GGUF | Variante afinada del mismo autor con benchmarks declarados |

No se dispone de datos de benchmarks comparativos verificables en la información proporcionada; la comparación se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- Modelo sin censura (abliterated/heretic): puede generar contenido NSFW, violento u ofensivo si se le solicita; no es apto para despliegues públicos sin moderación externa.
- Riesgo de alucinación elevado en un modelo afinado para ficción y razonamiento creativo; no debe usarse como fuente de verdad sin verificación.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La capacidad multimodal (image-text-to-text) está declarada en el pipeline pero no documentada; no se debe asumir un rendimiento de visión fiable.
- El contexto de 256K es declarado por el autor; la degradación con contextos muy largos no está medida en la información disponible.
- Aunque la licencia es Apache 2.0, el modelo deriva de Qwen y de datasets de destilación de Claude 4.6 Opus; conviene revisar las condiciones de los datasets (TeichAI) antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin verificación independiente de las afirmaciones del autor.
- El tamaño del repo (259,9 GB) implica que descargar todas las cuantizaciones es costoso; conviene bajar solo la variante necesaria.
- El nombre del modelo incluye marcas de terceros (Claude, Opus) que no implican afiliación con Anthropic.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bemmeme/Qwen3.6-40B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking-NEO-CODE-Di-IMatrix-MAX-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.6-40B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking
- Perfil del autor original: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Variante Fable-Fusion-711 (27B): https://huggingface.co/DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF
- Variante Fable-Fusion-6 Core Deckard Eleanor (40B): https://huggingface.co/DavidAU/Qwen3.6-40B-Fable-Fusion-6-Core-Deckard-Eleanor-Heretic-Uncensored-NM-DAU-NEO-MAX-MTP-GGUF
- Dataset de destilación: https://huggingface.co/datasets/TeichAI/claude-4.5-opus-high-reasoning-250x
- Dataset Deckard/PDK: https://huggingface.co/datasets/DavidAU/PkDick-Deckard-5-Datasets
