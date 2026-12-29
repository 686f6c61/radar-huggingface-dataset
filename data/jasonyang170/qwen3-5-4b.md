# JasonYANG170/Qwen3.5-4B

## Resumen

Qwen3.5-4B es un modelo causal de lenguaje con codificador de visión, desarrollado por Alibaba Qwen, que integra fusión temprana de tokens multimodales (texto e imagen) en un único modelo base. El repositorio analizado, `JasonYANG170/Qwen3.5-4B`, es un espejo sin modificaciones de los pesos, tokenizador y procesador originales de `Qwen/Qwen3.5-4B`, publicado con el pipeline `image-text-to-text` y licencia Apache 2.0.

El modelo combina una arquitectura híbrida de Gated DeltaNet (atención lineal) y Gated Attention con una FFN de interior 9216, en 32 capas, con una dimensión oculta de 2560 y un vocabulario de 248 320 tokens. Su ventana de contexto es de 262 144 tokens de forma nativa, extensible hasta 1 010 000 tokens, lo que lo sitúa en la franja de los modelos de 4B con contexto extremadamente largo.

La relevancia de esta ficha reside en dos aspectos: por un lado, Qwen3.5 incorpora entrenamiento de refuerzo escalado en entornos multimillonarios de agentes y cobertura de 201 idiomas y dialectos; por otro, la disponibilidad de los pesos en formato Transformers y compatibles con vLLM, SGLang y KTransformers permite desplegar un modelo multimodal de 4B en hardware modesto con contexto muy extendido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de visión; híbrido Gated DeltaNet (atención lineal) y Gated Attention, con FFN |
| Parámetros totales | 4B según model card (4 659 865 088 parámetros de pesos completos en los metadatos del Hub) |
| Parámetros activos | No disponible (la arquitectura híbrida se describe con componentes de atención lineal y atención estándar, pero la model card no detalla parámetros activos de un MoE en esta variante) |
| Longitud de contexto | 262 144 tokens nativos, extensible hasta 1 010 000 tokens |
| Tipos de cuantización | No disponible (el espejo conserva pesos sin cuantizar; los formatos estándar de Transformers no se especifican en la model card) |
| Idiomas soportados | 201 idiomas y dialectos según Qwen3.5 Highlights; el Hub no lista idiomas específicos |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Transformers); compatible con vLLM, SGLang y KTransformers |

Detalles adicionales de arquitectura: dimensión oculta 2560, 32 capas, layout oculto 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128, 16 cabezas de atención para Q y 4 para KV con dimensión de cabeza 256, dimensión de RoPE 64, FFN de dimensión intermedia 9216, embeddings de tokens y salida LM de 248 320 (con pesos atados) y MTP entrenado en múltiples pasos.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida en la que se intercalan capas de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK) con capas de Gated Attention estándar (16 cabezas Q y 4 cabezas KV con dimensión de cabeza 256). Cada bloque se cierra con una FFN de dimensión intermedia 9216. La salida LM está atada a los embeddings de tokens, con un vocabulario de 248 320 entradas. El modelo se entrenó con multi-token prediction (MTP) en múltiples pasos, lo que habilita decodificación especulativa con el propio modelo como verificación.

El entrenamiento incluye preentrenamiento y postentrenamiento, con fusión temprana de tokens multimodales que, según la model card, alcanza paridad con Qwen3 y supera a los modelos Qwen3-VL en razonamiento, programación, agentes y comprensión visual. El entrenamiento de refuerzo se escaló en entornos de millones de agentes con distribuciones de tareas progresivamente más complejas. La model card no detalla el número de tokens, la composición del dataset ni si se emplearon RLHF o DPO en esta variante.

## Capacidades

- Generación de texto multimodal con entrada de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento, conocimiento y STEM: MMLU-Pro de 79,1 según los datos comparativos publicados por Qwen.
- Programación y agentes: la model card declara paridad o mejora frente a Qwen3-VL en benchmarks de coding y agentes.
- Entrada de imágenes y comprensión visual integrada en el mismo modelo base.
- Multi-token prediction (MTP) entrenado en múltiples pasos, orientado a decodificación especulativa.
- Capacidades multilingües ampliadas: 201 idiomas y dialectos.
- Compatibilidad con Hugging Face Transformers, vLLM, SGLang y KTransformers.
- Soporte de tool calling y razonamiento multi-paso orientado a agentes: la model card menciona entrenamiento RL en entornos de millones de agentes y comparativas en tareas de agentes, aunque no detalla la interfaz exacta de function calling.
- No se ha documentado en la información disponible un modo de pensamiento con etiquetas think, ni capacidades de audio o vídeo.

## Casos de uso

- Atención al cliente automatizada con contexto muy largo: con 262 144 tokens nativos y extensión hasta 1 010 000, el modelo puede mantener conversaciones multi-turno con historiales extensos, base documental completa y anexos de imagen (capturas, tickets, formularios) sin truncar el contexto.
- Análisis de documentos extensos con imágenes: informes, papers o expedientes de decenas de miles de tokens junto con figuras, gráficos o fotografías; el modelo procesa ambos en un único pase mediante fusión temprana.
- Agentes de automatización de navegador o escritorio: el entrenamiento RL en entornos multiagente y la compatibilidad con vLLM/SGLang permiten integrarlo como política de un agente que recibe capturas de pantalla y decide la siguiente acción.
- Asistente de programación local con contexto de repositorio: los 262k tokens permiten cargar varios archivos relevantes y dependencias; su tamaño de 4B facilita el despliegue en GPU de consumo con cuantización.
- Extracción estructurada de información multimodal: procesamiento de facturas, albaranes o formularios escaneados junto con reglas en texto, generando JSON estructurado en pipelines de ingesta documental.
- Investigación en modelos híbridos de atención lineal: la combinación de Gated DeltaNet y Gated Attention con contexto largo lo convierte en un banco de pruebas para estudiar el equilibrio entre calidad, memoria y latencia en ventanas de 100k+ tokens.
- Evaluación comparativa de eficiencia energética y latencia: al ser un 4B con arquitectura híbrida, sirve para medir el coste real de inferencia por token frente a transformers densos de tamaño equivalente en entornos de investigación.

## Benchmarks y rendimiento

Los datos disponibles en la model card corresponden a MMLU-Pro, en una tabla comparativa con GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking, Qwen3-30BA3B-Thinking-2507, Qwen3.5-9B y Qwen3.5-4B. El resto de la tabla de benchmarks no está recogido en la información proporcionada.

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |

No se han publicado en la información disponible resultados de benchmarks de programación (HumanEval, SWE-bench), matemáticas (GSM8K, MATH) ni de visión (MMMU, DocVQA) para este modelo concreto.

## Requisitos de hardware

- Tamaño aproximado de los pesos sin cuantizar: 4,66 mil millones de parámetros, lo que equivale a unos 9,3 GB en safetensors en BF16 (tamaño del repositorio: 9,3 GB). Para inferencia se requiere en torno a 10-12 GB de memoria si se mantienen pesos y overhead habituales de runtime en BF16.
- Enámbito de contexto completo (262k tokens), el consumo de KV cache crece de forma significativa; la atención lineal de Gated DeltaNet mitiga este crecimiento frente a una atención estándar, pero la memoria efectiva dependerá de la configuración del runtime.
- GPUs recomendadas: A100 40 GB o H100 para contexto largo sin compromisos; RTX 4090 (24 GB) permite cargar el modelo en BF16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 y A6000 en BF16; en GPUs de 16 GB (RTX 4080, RTX 4070 Ti Super) es necesario cuantizar. En GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070) solo es viable con cuantización agresiva (4-6 bits) y contexto reducido.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y KTransformers, según la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Licencia | Compatibilidad desplegable |
|---|---|---|---|---|---|
| Qwen3.5-4B (objeto de esta ficha) | 4B | 262 144 (ext. 1 010 000) | 79,1 | Apache 2.0 | Transformers, vLLM, SGLang, KTransformers |
| Qwen3.5-9B | 9B | No disponible en la información | 82,5 | No disponible en la información | No disponible en la información |
| GPT-OSS-20B | 20B | No disponible en la información | 74,8 | No disponible en la información | No disponible en la información |
| GPT-058-120B | 120B | No disponible en la información | 80,8 | No disponible en la información | No disponible en la información |
| Qwen3-30BA3B-Thinking-2507 | 30B (A3B) | No disponible en la información | 80,9 | No disponible en la información | No disponible en la información |
| Qwen3-Next-80B-A3B-Thinking | 80B (A3B) | No disponible en la información | 82,7 | No disponible en la información | No disponible en la información |

Con los datos aportados, Qwen3.5-4B obtiene 79,1 en MMLU-Pro, ligeramente por debajo de Qwen3.5-9B (82,5) y ligeramente por encima de GPT-OSS-20B (74,8), con una décima menos que Qwen3-30BA3B-Thinking-2507 (80,9). El dato comparativo más destacable no es la puntuación, sino la combinación de tamaño (4B), contexto nativo (262k) y licencia Apache 2.0, que lo sitúa como la opción más ligera del cuadro publicado.

## Limitaciones y advertencias

- La información disponible no incluye sesgos conocidos, idiomas con rendimiento degradado ni limitaciones específicas de la variante de imagen.
- El modelo es un espejo sin modificar, publicado con 0 descargas y 0 likes en el momento de la redacción; conviene verificar la integridad de los pesos frente al original `Qwen/Qwen3.5-4B` antes de usarlo en producción.
- Riesgo de alucinación inherente a los modelos causales de 4B, agravado en tareas de contexto muy extenso donde la recuperación efectiva puede degradarse; no hay datos publicados sobre degradación con la longitud de ventana.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar las atribuciones del modelo base original y consultar los términos de Qwen.
- La arquitectura híbrida con atención lineal puede no estar soportada por todos los runtimes ni versiones; comprobar compatibilidad de vLLM, SGLang o Transformers antes del despliegue.
- No sese documenta una interfaz formal de function calling en la model card; aunque el modelo se orienta a agentes, la integración de herramientas puede requerir prompts estructurados propios.
- Los 248 320 tokens de vocabulario amplían la memoria de embeddings y atención respecto a vocabularios menores; ajustar el presupuesto de VRAM en consecuencia.

## Enlaces

- Repositorio Hugging Face del espejo: https://huggingface.co/JasonYANG170/Qwen3.5-4B
- Repositorio original: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
