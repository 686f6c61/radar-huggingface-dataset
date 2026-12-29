# ccapps42/Rootstock-1B

## Resumen

Rootstock-1B (base) es un modelo de lenguaje denso de 1.084.034.560 parámetros, entrenado desde cero por Chad A. Capps (usuario ccapps42) como proyecto individual. Se trata de un transformer decoder-only de arquitectura tipo Qwen3, con 40 capas, anchura de 1.536 y atención grouped-query, especializado en inglés y Python. La particularidad del proyecto es que se entrenó íntegramente en una única NVIDIA RTX 3090 de 24 GB, lo que lo convierte en un caso de estudio sobre dinámica de entrenamiento en presupuestos muy reducidos.

El modelo se preentrenó primero con 681M parámetros y 24 capas sobre 34,08B tokens, y después se hizo crecer en profundidad hasta 40 capas, sumando 6,76B tokens adicionales. En total vio 46,61B tokens, muy por debajo de los billones de tokens de modelos similares como SmolLM2-1,7B o la familia Qwen2.5. Esta es su versión base; la variante instruida se publica por separado como Rootstock-1B-chat.

Su relevancia reside en la reproducibilidad y en la comparación con otros modelos a conteos de tokens equivalentes, no en su rendimiento absoluto. El propio autor advierte que no debe usarse como fuente de hechos. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors en bf16, con soporte de `transformers` 4.51 o superior mediante la clase `Qwen3ForCausalLM`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, pre-norm, con QK-norm (RMSNorm aprendible sobre query y key antes de RoPE) |
| Parametros totales | 1.084.034.560 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (entrenado hasta esa longitud) |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en bf16; repo de 2,2 GB) |
| Idiomas soportados | Inglés (inglés y Python en el entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

Detalles adicionales de arquitectura: anchura 1.536, 40 capas, feed-forward SwiGLU con tamaño oculto 4.096, atención grouped-query con 12 cabezas de query y 4 de key/value de dimensión 128, RoPE con theta 500.000, RMSNorm sin sesgos y embeddings de entrada y salida atados con vocabulario de 50.304 entradas.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con pre-norm y normalización RMSNorm sin sesgos en ninguna parte. Usa SwiGLU en el bloque feed-forward (tamaño oculto 4.096), atención grouped-query (12 cabezas de query, 4 de key/value, dimensión 128) y QK-norm: un RMSNorm aprendible aplicado a query y key de cada cabeza antes de RoPE. Las posiciones se codifican con RoPE de theta 500.000, ampliado desde 10.000 durante la fase de anneal. El tokenizador es un byte-level BPE propio de 50.304 entradas, entrenado sobre una muestra de 6 GB de la mezcla de preentrenamiento (aproximadamente 30% Python de SwallowCode-v2), con el patrón de división de GPT-4 (cl100k), dígitos separados uno a uno y 16 tokens especiales reservados (incluidos tokens de chat y de tool calling). Promedia 3,88 caracteres por token, un 10,7% más de tokens que cl100k con la mitad de vocabulario.

El entrenamiento tuvo tres fases: preentrenamiento de 681M parámetros y 24 capas con 34,08B tokens y 65.000 pasos (contexto 2.048, warmup de 2.000 pasos y tasa constante); anneal con 5,77B tokens y 11.000 pasos (decaimiento coseno hasta cero, contexto ampliado a 4.096 y luego 8.192, theta de RoPE subido a 500.000); y crecimiento en profundidad hasta 40 capas con 6,76B tokens y 12.900 pasos (una capa nueva tras cada una de las capas 4 a 19, copiada de la anterior con sus proyecciones de salida a cero). El optimizador fue Muon (pico 0,02 en preentrenamiento y 0,01 en el crecimiento) para matrices 2D y AdamW de 8 bits (3e-4 y luego 1,5e-4) para embeddings y normas, con 524.288 tokens por paso. Los pesos publicados son el EMA (decay 0,999) del último paso. El proyecto completo, incluidas evaluaciones y ejecuciones descartadas, consumió unas 2.689 GPU-horas en una sola GPU.

Los conjuntos de datos declarados son tokyotech-llm/swallow-code-v2, tokyotech-llm/swallow-math-v2, HuggingFaceTB/finemath, HuggingFaceFW/fineweb-edu, wikimedia/wikipedia, emozilla/pg19, HuggingFaceGECLM/REDDIT_comments, allenai/soda y nvidia/OpenMathInstruct-2. No se menciona RLHF ni DPO en la versión base.

## Capacidades

- Generación de texto en inglés y completado de código en Python.
- Razonamiento básico y tareas de elección múltiple a nivel de modelo pequeño (ver benchmarks).
- Matemáticas elementales, condicionadas por el bajo número de tokens visto.
- Respuesta a preguntas extractiva (SQuAD) con F1 de 61,2.
- Relleno de cuerpos de función en Python: para código conviene dar al menos firma y una línea de docstring, como en los prompts de HumanEval; con solo la firma, el modelo genera el cuerpo sin indentación en las pruebas del autor.
- El tokenizador incluye tokens reservados para chat y tool calling (`<|im_start|>`, `<|im_end|>`, `<|system|>`, `<|user|>`, `<|assistant|>`, `<|tool_call|>`, `<|tool_result|>`), aunque es la versión chat la que los usa en su formato de prompt.
- No dispone de visión, audio ni modo de razonamiento explícito (etiquetas think): no se mencionan en la model card.

## Casos de uso

- Investigación sobre dinámica de entrenamiento: el modelo permite reproducir y analizar el efecto del crecimiento en profundidad (24 a 40 capas con capas copiadas y proyecciones de salida a cero) y el uso de Muon frente a AdamW, comparando curvas con otros modelos entrenados a conteos de tokens similares.
- Estudios de comparación con tokens igualados: sirve como referencia controlada frente a modelos de tamaño parecido entrenados con presupuestos de datos distintos, para separar el efecto de datos frente a arquitectura.
- Análisis del crecimiento por capas: al haber crecido de 24 a 40 capas con un ajuste concreto, es útil para estudiar la transferencia de funciones entre capas y la dinámica de inicialización de capas nuevas.
- Evaluación de tokenizadores: su BPE propio con dígitos separados y patrón cl100k permite medir efectos de tokenización en código Python con un vocabulario de 50.304 entradas.
- Prototipado educativo de pipelines de evaluación: al ser un modelo pequeño y desplegable en una sola GPU consumer, se puede usar para montar arneses de evaluación (LM Evaluation Harness) y comparativas internas sin presupuesto de servidor.
- Completado de código supervisado en entornos cerrados: con prompts que incluyan firma y docstring, puede servir para rellenar funciones simples en scripts internos, siempre que se valide la corrección antes de integrarlo en producción.
- Base para experimentos de fine-tuning de bajo coste: al ser un modelo base con licencia Apache 2.0, es apto para probar técnicas de adaptación (LoRA, SFT) en una GPU consumer antes de escalar a modelos mayores.

## Benchmarks y rendimiento

El autor publica resultados zero-shot con su propio arnés (LM Evaluation Harness 0.4.11 para las tareas de elección múltiple), por lo que las cifras son comparables dentro de la tabla, pero no son puntuaciones de leaderboard. HE y MBPP son pass@1 (%); SQuAD es F1 sobre preguntas respondibles de SQuAD v2.

| Modelo | Tokens (B) | HellaSwag | ARC-E | ARC-C | PIQA | WinoGrande | LAMBADA | HumanEval | MBPP | GSM8K | SQuAD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Rootstock-1B base | 46,6 | 42,3 | 55,7 | 28,4 | 67,9 | 56,4 | 52,4 | 13,4 | 14,2 | 1,5 | 61,2 |

No hay en la información disponible resultados de modelos comparables evaluados con el mismo arnés, así que no se ofrece una segunda fila de comparación.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, unos 2,2 GB de pesos más el overhead de contexto (hasta 8.192 tokens) y el runtime; en una cuantización de 8 bits quedaría alrededor de 1,1-1,3 GB y en 4 bits alrededor de 0,6-0,8 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en bf16; RTX 3090 (la misma usada para entrenar), RTX 4090, A100 o H100 son holgadas. Cabe en GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070.
- Opciones de despliegue: `transformers` 4.51 o superior con `Qwen3ForCausalLM` y `AutoModelForCausalLM`; el repo está etiquetado con `text-generation-inference` y `endpoints_compatible`, lo que apunta a TGI y a Hugging Face Inference Endpoints. No se menciona explícitamente compatibilidad con llama.cpp, Ollama ni vLLM, aunque al usar safetensors de arquitectura Qwen3 debería ser convertible a GGUF con herramientas externas (no confirmado por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota de uso: el tokenizador añade `<|endoftext|>` al inicio de cada entrada; el modelo se entrenó así porque cada documento de preentrenamiento empieza tras ese separador, por lo que conviene mantenerlo.

## Comparativa con modelos similares

| Modelo | Parámetros | Tokens de entrenamiento | Contexto | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Rootstock-1B base | 1,08B | 46,6B | 8.192 | Apache 2.0 | Tabla de benchmarks propia (ver arriba) |
| SmolLM2-1.7B | 1,7B | ~11T | no disponible en la fuente | Apache 2.0 (según model card no incluida) | No evaluado en esta ficha |
| Qwen2.5 (1,5B) | ~1,5B | 18T | no disponible en la fuente | Apache 2.0 (según model card no incluida) | No evaluado en esta ficha |

La comparación cualitativa que sí aporta el autor es la asimetría de presupuesto de datos: Rootstock-1B vio 46,6B tokens frente a los ~11T de SmolLM2-1,7B y los 18T de Qwen2.5. El resto de cifras de esos dos modelos no aparecen en la información disponible.

## Limitaciones y advertencias

- Entrenado con un presupuesto muy bajo de datos (46,6B tokens): el propio autor recomienda no usarlo como fuente de hechos por la alta probabilidad de alucinación y conocimiento poco fiable.
- Solo inglés y Python; no hay soporte multilingüe ni evaluación en otros idiomas.
- GSM8K de 1,5 y HumanEval de 13,4 indican capacidades muy limitadas en matemáticas y generación de código, en línea con el tamaño de datos visto.
- Contexto máximo de 8.192 tokens; el preentrenamiento inicial fue a 2.048 y solo las fases posteriores usaron 4.096 y 8.192, por lo que el comportamiento en longitudes largas no está evaluado en detalle.
- Es la versión base, sin ajuste de instrucciones ni alineación (sin RLHF/DPO): no respeta instrucciones ni formatos de chat de forma fiable; para ello existe Rootstock-1B-chat.
- En generación de código, con solo la firma de la función puede producir el cuerpo sin indentación; hay que aportar docstring o más contexto.
- Licencia Apache 2.0: permite uso comercial, pero el estado del modelo y sus cifras desaconsejan producción sin validación adicional.
- Proyecto individual con un solo GPU: no hay garantía de mantenimiento ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ccapps42/Rootstock-1B
- Versión chat: https://huggingface.co/ccapps42/Rootstock-1B-chat
- Artículos referenciados en los tags del repo: arxiv:2412.02595
- Datasets declarados: tokyotech-llm/swallow-code-v2, tokyotech-llm/swallow-math-v2, HuggingFaceTB/finemath, HuggingFaceFW/fineweb-edu, wikimedia/wikipedia, emozilla/pg19, HuggingFaceGECLM/REDDIT_comments, allenai/soda, nvidia/OpenMathInstruct-2
- Paper del entrenamiento completo: en preparación según la model card (no disponible enlace)
