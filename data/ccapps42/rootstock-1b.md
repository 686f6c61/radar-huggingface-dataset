# ccapps42/Rootstock-1B

## Resumen

Rootstock-1B es un modelo de lenguaje denso de 1.084 millones de parámetros (1.084B) entrenado desde cero por Chad A. Capps (ccapps42) como proyecto unipersonal, empleando una única NVIDIA RTX 3090 de 24 GB. Está orientado a inglés y Python, y su propósito declarado no es competir en conocimiento factual, sino servir como base de investigación sobre dinámicas de entrenamiento y como punto de comparación frente a otros modelos evaluados con presupuestos de tokens equivalentes: vio 46,61B tokens, frente a los ~11T de SmolLM2-1.7B o los 18T de Qwen2.5.

Su rasgo diferencial es una técnica poco habitual de crecimiento en profundidad: el modelo se preentrenó con 24 capas y 681M de parámetros, y posteriormente se insertaron 16 capas nuevas hasta alcanzar las 40 capas y los 1.084M de parámetros, continuando el entrenamiento con 6,76B tokens adicionales. El resultado es un transformer decoder-only denso, con atención grouped-query, QK-norm, RoPE con theta 500.000 y 8.192 tokens de contexto, publicado en bf16 bajo licencia Apache 2.0.

La relevancia actual reside en su transparencia metodológica —el autor documenta ejecuciones fallidas y GPU-horas en un paper en preparación— y en su diseño como "portainjerto" (rootstock) para extenderlo con adaptadores: siete de los 16 tokens especiales reservados están sin usar, lo que permite añadir formatos nuevos sin redimensionar el vocabulario ni los embeddings.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, pre-norm, SwiGLU, GQA, QK-norm, RoPE (theta 500.000) |
| Parámetros totales | 1.084.034.560 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (entrenado hasta ese límite) |
| Tipos de cuantización | Pesos publicados en bf16; no se documentan otras cuantizaciones en la información disponible |
| Idiomas soportados | Inglés; énfasis en Python |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 2,2 GB) |

Datos adicionales de arquitectura: anchura de 1.536, 40 capas, feed-forward con tamaño oculto de 4.096, atención grouped-query con 12 cabezas de consulta y 4 de clave/valor (dimensión de cabeza 128), RMSNorm sin biases en ninguna parte, embeddings de entrada y salida atados, y vocabulario de 50.304 entradas. Tokenizador BPE a nivel de byte entrenado para el proyecto, con patrón GPT-4 (cl100k), dígitos separados individualmente y 16 tokens especiales reservados.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura estándar de transformer decoder-only denso con normalización previa. Combina SwiGLU en las capas feed-forward con atención grouped-query (12Q/4KV), QK-norm aprendible mediante RMSNorm sobre consulta y clave antes de RoPE, y normalización RMSNorm sin sesgos. La posición se codifica con RoPE a theta 500.000, escalado durante la fase de anillado (anneal).

El entrenamiento se estructuró en tres fases sobre una única RTX 3090, con 524.288 tokens por paso:
- Preentrenamiento a 681M de parámetros y 24 capas: 34,08B tokens, 65.000 pasos, warmup de 2.000 pasos y tasa de aprendizaje constante, con contexto de 2.048 tokens.
- Anneal: 5,77B tokens, decaimiento coseno hasta cero, contexto ampliado a 4.096 y luego 8.192 tokens, con aumento del theta de RoPE de 10.000 a 500.000.
- Crecimiento en profundidad hasta 40 capas: 6,76B tokens y 12.900 pasos; se insertó una capa nueva tras cada una de las capas 4 a 19, copiada de la capa anterior con sus proyecciones de salida a cero, con tasa constante hasta el paso 10.000 y decaimiento lineal después, en contexto de 4.096 y 8.192 tokens.

El optimizador Muon (pico 0,02 en preentrenamiento; 0,01 en crecimiento) actualizó las matrices de pesos 2D, mientras que AdamW de 8 bits (3e-4 y luego 1,5e-4) gestionó embeddings y normas. Los pesos publicados son la EMA (decaimiento 0,999) del último paso de crecimiento. El proyecto completo, incluida la evaluación, ejecuciones descartadas y post-entrenamiento, consumió unas 2.689 GPU-horas. Los datos de entrenamiento provienen de swallow-code-v2, swallow-math-v2, finemath, fineweb-edu, Wikipedia, pg19, REDDIT_comments, soda y OpenMathInstruct-2. No se menciona RLHF ni DPO en la información disponible para esta versión base.

## Capacidades

- Generación de texto en inglés con foco en Python: el modelo está entrenado con aproximadamente un 30 % de Python del mix de preentrenamiento.
- Razonamiento matemático básico e intermedio, apoyado por datasets como finemath, swallow-math-v2 y OpenMathInstruct-2.
- Generación y autocompletado de código Python; para buenos resultados en estilo HumanEval se recomienda proporcionar firma y línea de docstring, ya que con solo la firma el modelo puede omitir la indentación.
- Ventana de contexto de 8.192 tokens, ampliada progresivamente durante el anillado y el crecimiento en profundidad.
- Vocabulario y tokenizador propio con 16 tokens especiales reservados; la versión chat usa etiquetas think y tokens de formato de turno, herramienta y resultado de herramienta.
- Base para extensión mediante adaptadores: siete tokens especiales libres permiten añadir formatos de tool calling o chat sin tocar vocabulario ni embeddings.
- No dispone de visión, audio ni capacidades multimodales según la información disponible.
- Soporte de tool calling y agentes: presente a nivel de tokens reservados en el base y documentado en la variante Rootstock-1B-chat, que implementa el formato de prompt y llamadas a herramientas.
- Multilingüe: no disponible; el modelo declara únicamente inglés.

## Casos de uso

- Investigación en dinámicas de entrenamiento: comparar curvas de pérdida y comportamiento frente a modelos de tamaño similar entrenados con presupuestos de tokens muy diferentes, controlar el efecto del crecimiento en profundidad de 24 a 40 capas y reproducir el esquema de optimización Muon + AdamW de 8 bits.
- Estudio de crecimiento en profundidad: el diseño de inserción de capas con proyecciones de salida a cero, y su posterior puesta a punto, puede reutilizarse como referencia para experimentos de arquitecturas expandibles en laboratorios con un único GPU de gama consumidor.
- Base para adaptadores especializados en Python: dado que el 30 % del mix de preentrenamiento es código Python y la tokenización respeta la indentación en un solo token a profundidades comunes, es un sustrato adecuado para LoRA o adaptadores orientados a linters, refactorizadores o generación de docstrings en fragmentos acotados.
- Evaluación de tokenizadores en comparación con cl100k: el tokenizador propio promedio de 3,88 caracteres por token está documentado como un 10,7 % más eficiente en tokens que cl100k con la mitad de vocabulario; útil para reproducir estudios de coste de contexto.
- Prototipado de formatos de chat y de tool calling: los tokens especiales reservados permiten diseñar nuevos esquemas de mensajes sin modificar el vocabulario; útil para experimentar en entornos con 24 GB de VRAM.
- Educación y demostraciones de entrenamiento desde cero: el repositorio y la documentación de GPU-horas (2.689 en un solo GPU) ofrecen un caso de estudio verificable para cursos de LLM con hardware asequible.
- Generación de texto de dominio acotado a partir de prompts cortos en inglés, siempre que no se requiera precisión factual: fact checking fuera de alcance; puede usarse en tareas de estilo, resumen o reescritura con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. La model card menciona que las evaluaciones zero-shot se midieron con un harness propio que emplea LM Evaluation Harness 0.4.11 para las preguntas de opción múltiple, pero el fragmento disponible no incluye las tablas de resultados numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los pesos de 1,084B ocupan alrededor de 2,2 GB; con el KV cache para 8.192 tokens y 40 capas, 4 cabezas KV y dimensión 128, el cache ronda los ~0,34 GB en fp16 para una secuencia completa, por lo que la huella total práctica es de aproximadamente 3–4 GB.
- GPU recomendadas: la propia RTX 3090 (24 GB) empleada para entrenar es sobrada para inferencia; opciones adecuadas incluyen RTX 4090, RTX 3090/3080 (10–12 GB), L4, A10G, A100 y H100.
- Cabe en GPU de consumidor: sí, en cualquier GPU moderna con al menos 4–6 GB de VRAM efectivos; puede ejecutarse incluso en GPU integradas o CPU con cuantización (no documentada oficialmente en la información disponible).
- Opciones de despliegue: transformers ≥4.51 (clase Qwen3ForCausalLM), text-generation-inference (etiqueta text-generation-inference), endpoints compatibles (etiqueta endpoints_compatible). Para llama.cpp, Ollama o vLLM no hay instrucciones oficiales en la información disponible, aunque los formatos habituales podrían generarse a partir de los safetensors bf16.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tokens de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rootstock-1B | 1,084B | 8.192 | 46,61B | Apache 2.0 | Hugging Face (ccapps42) |
| SmolLM2-1.7B | 1,7B | Hasta 8.192 (según versión) | ~11T | Apache 2.0 | Hugging Face (HuggingFaceTB) |
| Qwen2.5-1.5B | 1,54B | 32.768 (base) | ~18T | Apache 2.0 | Hugging Face (Qwen) |
| Llama 3.2 1B | 1,24B | 128K | No disponible en la información | Llama 3.2 Community License | Hugging Face (Meta) |

La comparación cuantitativa de rendimiento no está disponible: no se han publicado resultados de benchmarks de Rootstock-1B en la información proporcionada. La principal diferencia frente a alternativas es el presupuesto de entrenamiento (46,61B tokens frente a billones) y la técnica de crecimiento en profundidad, que no aparece en los modelos comparados.

## Limitaciones y advertencias

- Entrenado con 46,61B tokens, dos órdenes de magnitud por debajo de los modelos open source contemporáneos de su tamaño; el propio autor advierte explícitamente de que no debe usarse como fuente de hechos.
- Riesgo alto de alucinación en conocimiento factual, fechas, nombres y cifras.
- Solo inglés; no hay soporte declarado para castellano ni otros idiomas.
- Capacidad de razonamiento multistep limitada por el presupuesto de entrenamiento y por el tamaño de 1B; no está validado en tareas complejas de agentes.
- En generación de código con una firma sin docstring, el modelo puede omitir la indentación; se recomienda usar prompts de estilo HumanEval.
- El tokenizador antepone el token de fin de texto al inicio de cada entrada por diseño; eliminarlo puede degradar la calidad de la generación.
- Licencia Apache 2.0: permite uso comercial y modificación, con los requisitos habituales de atribución y aviso de licencia; no se identifican restricciones adicionales específicas más allá de las propias de la licencia.
- Requiere transformers 4.51 o posterior para cargar el modelo mediante la clase Qwen3ForCausalLM; la compatibilidad con versiones anteriores no está garantizada.
- El proyecto es unipersonal y el paper está en preparación; la documentación puede cambiar y no hay soporte empresarial ni actualizaciones garantizadas.
- Los pesos publicados son EMA en bf16; la conversión desde fp32 mantuvo la entropía cruzada con una diferencia menor a 0,005 nats por token según el autor, pero no hay validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/ccapps42/Rootstock-1B
- Versión chat: https://huggingface.co/ccapps42/Rootstock-1B-chat
- Paper de referencia archivado en el repo (arXiv): https://arxiv.org/abs/2412.02595
- Dataset tokyotech-llm/swallow-code-v2: https://huggingface.co/datasets/tokyotech-llm/swallow-code-v2
- Dataset tokyotech-llm/swallow-math-v2: https://huggingface.co/datasets/tokyotech-llm/swallow-math-v2
- Dataset HuggingFaceTB/finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset emozilla/pg19: https://huggingface.co/datasets/emozilla/pg19
- Dataset HuggingFaceGECLM/REDDIT_comments: https://huggingface.co/datasets/HuggingFaceGECLM/REDDIT_comments
- Dataset allenai/soda: https://huggingface.co/datasets/allenai/soda
- Dataset nvidia/OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
