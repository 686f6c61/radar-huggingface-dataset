# justin0711/LFM3-VL-2B-TW-GGUF

## Resumen

LFM3-VL-2B-TW-GGUF es una versión cuantizada en formato GGUF del modelo `justin0711/LFM3-VL-2B-TW-BF16`, un ajuste fino mediante LoRA del modelo multimodal `LiquidAI/LFM3-VL-2B` de Liquid AI. El objetivo del ajuste es reforzar la expresión en chino tradicional (variante de Taiwán) y el vocabulario local, manteniendo las capacidades de comprensión visual (VQA), tool calling nativo y razonamiento multi-paso. Lo publica el usuario `justin0711` bajo la licencia LFM Open License v1.0.

El modelo cuenta con aproximadamente 1.728 millones de parámetros (etiquetado comercialmente como "2B", aunque el autor indica 1,92B en la model card), una arquitectura híbrida de 24 capas que combina convolución, sliding attention y full attention, y una longitud de contexto declarada de 128.000 tokens en el modelo base. Esta versión GGUF incluye diez niveles de cuantización (de Q8_0 a Q4_0) más un proyector visual en F16, lo que permite desplegarlo en hardware de consumo y en dispositivos de borde.

Su relevancia radica en ser una de las pocas alternativas ligeras orientadas específicamente al chino tradicional de Taiwán con capacidades multimodales y de tool calling, empaquetada para `llama.cpp`. No obstante, el propio autor advierte de limitaciones severas de fiabilidad factual en dominios como derecho o geografía, por lo que su uso responsable exige integración con sistemas de recuperación (RAG) y verificación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3VlForConditionalGeneration (híbrida: conv + sliding_attention + full_attention, 24 capas, con codificador visual) |
| Parametros totales | 1.728.801.600 (aprox. 1,73B; el autor indica 1,92B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (modelo base); el ejemplo de despliegue usa 8.192 |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_1, Q5_K_M, Q5_K_S, Q5_0, Q4_1, Q4_K_M, Q4_K_S, Q4_0; proyector visual en F16 |
| Idiomas soportados | zh (chino tradicional, variante Taiwán), en |
| Licencia | LFM Open License v1.0 (uso comercial restringido para entidades con ingresos anuales superiores a 10 millones de USD) |
| Formato de pesos | GGUF (llama.cpp), más mmproj F16 para visión |

## Arquitectura y entrenamiento

El modelo base es `LiquidAI/LFM3-VL-2B`, un transformer multimodal de 24 capas con arquitectura híbrida que alterna capas convolucionales, de atención deslizante (sliding attention) y de atención completa (full attention), junto con un codificador visual y un proyector `lfm3vl`. El ajuste fino se realizó mediante LoRA con r=32, lora_alpha=32, learning rate 5e-5, warmup_ratio=0.08, max_seq_len=2048 y 750 pasos, aplicado a todas las capas lineales del backbone lingüístico y posteriormente fusionado en pesos BF16. La comparación tensor a tensor con los pesos originales muestra que 82 de los 132 tensores del codificador visual difieren del modelo base, así como los pesos `linear_1` y `linear_2` del proyector, por lo que la parte visual no está completamente congelada; en cambio, `embed_tokens` y las convoluciones depthwise permanecen idénticas.

El dataset de entrenamiento consta de 11.284 conversaciones válidas (10.884 de entrenamiento y 400 de evaluación), todas validadas contra la plantilla oficial `chat_template.jinja` de LiquidAI. La composición es: 5.200 ejemplos de chino tradicional cotidiano y razonamiento de alta lógica (procedentes de Magpie-Qwen2-Pro-200K-Chinese y Chinese-DeepSeek-R1-Distill-data-110k-SFT, normalizados con OpenCC `s2twp` y tablas de vocabulario taiwanés), 2.495 de derecho taiwanés (36 códigos legales), 2.364 de geografía natural de Taiwán y del mundo (Wikipedia zh-tw), 625 de tool calling y agentes multi-paso (siguiendo el esquema XML nativo `<tool_call>` de LFM3) y 600 de replay visual (OCR-VQA, ChartQA, DocVQA, TextVQA de The Cauldron). No se menciona en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en chino tradicional (Taiwán) e inglés.
- Comprensión de imágenes y respuesta a preguntas visuales (VQA), incluyendo OCR, gráficos y documentos.
- Tool calling nativo mediante el esquema XML `<tool_call>` de LFM3.
- Razonamiento agéntico multi-paso con encadenamiento de herramientas (clima, cálculo, consulta legal, horarios de tren, conversión de divisas).
- Capacidad multilingüe limitada a chino (tradicional) e inglés.
- Modo de razonamiento con etiquetas think (heredado del dataset DeepSeek-R1 distill, con extracción de la conclusión limpia).
- Conversación multi-turno con plantilla de chat integrada en el GGUF.
- Soporte de inferencia tanto en modo texto como multimodal (requiere el archivo `mmproj`).

## Casos de uso

- Atención al cliente en chino tradicional: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 8.192 tokens en el ejemplo de despliegue y llamar a herramientas para consultar pedidos o estado de envíos, gracias a su soporte nativo de `<tool_call>`.
- Asistente documental con RAG: al combinarse con un sistema de recuperación externa, puede responder preguntas sobre documentos escaneados o gráficos (DocVQA, ChartQA) sin depender de su memoria paramétrica, mitigando sus conocidas alucinaciones.
- Automatización de soporte legal de primer nivel: con la base de 2.495 ejemplos de derecho taiwanés y llamadas a un buscador de legislación, puede prefiltrar consultas y derivar a un profesional, siempre que se valide la respuesta con fuentes oficiales.
- Extracción de información de imágenes en flujos de digitalización: OCR sobre facturas, formularios o tickets mediante el proyector visual F16 y el modelo Q4_K_M, adecuado para dispositivos de borde.
- Agente de consulta de transporte y divisas: encadenamiento de dos herramientas (por ejemplo, horarios de tren y conversión de moneda) en un único turno, un patrón incluido explícitamente en el dataset de entrenamiento.
- Despliegue en hardware de consumo o embebido: con Q4_K_M (1,10 GB) o Q4_0 (1,05 GB) puede ejecutarse en CPU o GPUs de gama baja mediante `llama.cpp` u Ollama, sirviendo como asistente local de bajo coste.
- Prototipado de aplicaciones multimodales en taiwanés: API compatible con OpenAI mediante `llama-server`, útil para pruebas de concepto antes de migrar a modelos mayores.

## Benchmarks y rendimiento

El autor publica una evaluación interna muy reducida (4 preguntas de derecho, 4 de geografía, 3 de conversación diaria, 3 de tool calling y 3 de visión, una muestra por pregunta, temperatura 0,1, top_k 50, repetition_penalty 1,1, max_new_tokens 256), comparando el modelo base con el ajuste BF16. No es una evaluación rigurosa y no se ha replicado sobre cada cuantización GGUF.

| Metrica | Base | v2 (BF16 ajustado) | Observacion |
|---|---:|---:|---|
| Cobertura de palabras clave legales (4 preguntas) | 20,8% | 8,3% | Retroceso; en la pregunta sobre mayoría de edad civil, base responde 18 años y v2 responde "más de cincuenta años" |
| Cobertura de palabras clave geográficas (4 preguntas) | 14,6% | 20,8% | Diferencia equivalente a una palabra clave más; persisten errores factuales (sitúa el río Zhuoshui en California) |
| Longitud media de respuesta en chino tradicional (caracteres) | 244,8 | 285,2 | Solo mide longitud, no calidad |
| Tasa de contaminación por caracteres simplificados | 2,075% | 5,733% | Métrica automática con OpenCC `s2twp`; sobreestima por diferencias ortográficas (台/臺) |
| Tool calling automático (3 preguntas) | 2/3 | 2/3 | Aciertos en clima y normativa en un turno |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB con Q4_K_M, 1,3 GB con Q5_K_M, 1,5 GB con Q6_K y 1,9 GB con Q8_0; añadir 0,38 GB del proyector `mmproj` si se usa visión.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM libre es suficiente; funcionan RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin aprovechar su capacidad, por lo que el despliegue en GPU de datacenter solo tiene sentido por agregación de muchas instancias.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 2 GB de VRAM; también en CPU y en dispositivos de borde tipo Raspberry Pi o mini-PC.
- Opciones de despliegue: `llama.cpp` (versión reciente con soporte `lfm3` y `lfm3vl`), `llama-server` con API compatible con OpenAI, `llama-mtmd-cli` para multimodal, `llama-cli` para texto; el autor no menciona soporte de vLLM, TGI ni Ollama, aunque el formato GGUF es compatible con Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (1,7B) se espera decodificación en tiempo real incluso en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-TW (este) | ~1,73B | 128.000 (base) | LFM Open License v1.0 | GGUF en HF, autor individual | Ajuste en chino tradicional de Taiwán con visión y tool calling |
| LiquidAI/LFM3-VL-2B | ~1,73B (no confirmado) | 128.000 | LFM Open License v1.0 | Pesos en HF, oficial | Modelo base sin ajuste en taiwanés |
| Qwen2-VL-2B | ~2B | no disponible en la información | Apache 2.0 (no confirmado) | Pesos en HF, oficial | Alternativa multimodal ligera, sin especialización en chino tradicional |
| SmolVLM-2B | ~2B | no disponible en la información | Apache 2.0 (no confirmado) | Pesos en HF, oficial | Enfoque en eficiencia multimodal, sin tool calling nativo documentado |

Los datos de los modelos comparables no proceden de la información proporcionada y se indican como no confirmados; se recomienda verificar las fichas oficiales antes de decidir.

## Limitaciones y advertencias

- Alucinación factual severa en dominios especializados: el propio autor documenta errores graves en derecho (mayoría de edad civil incorrecta, identificación errónea del órgano de control de constitucionalidad) y geografía (ubica el río Zhuoshui en California).
- El ajuste LoRA empeoró la cobertura de palabras clave legales respecto al modelo base (de 20,8% a 8,3%), por lo que no debe usarse como fuente de autoridad legal ni factual.
- Tasa de contaminación por caracteres simplificados del 5,7% según la métrica del autor, con presencia de caracteres simplificados en las salidas.
- Cobertura lingüística limitada a chino tradicional e inglés; no se documenta soporte de castellano ni de otros idiomas.
- Licencia LFM Open License v1.0 con restricción comercial para entidades con ingresos anuales superiores a 10 millones de USD; es obligatorio revisar el archivo LICENSE antes de un uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria ni mantenimiento conocido.
- Requiere una versión reciente de `llama.cpp` con soporte `lfm3`/`lfm3vl`; versiones antiguas no cargarán el modelo.
- La evaluación publicada es de 17 preguntas con una sola muestra, sin significación estadística; no hay benchmarks estándar.
- El modelo base declara 128.000 tokens de contexto, pero el ajuste se entrenó con max_seq_len=2048, por lo que el rendimiento más allá de esa longitud no está validado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/justin0711/LFM3-VL-2B-TW-GGUF
- Modelo BF16 de origen: https://huggingface.co/justin0711/LFM3-VL-2B-TW-BF16
- Modelo base oficial: https://huggingface.co/LiquidAI/LFM3-VL-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia LFM Open License v1.0: https://huggingface.co/justin0711/LFM3-VL-2B-TW-GGUF/blob/main/LICENSE
- Dataset Magpie-Qwen2-Pro-200K-Chinese: https://huggingface.co/datasets/Magpie-Align/Magpie-Qwen2-Pro-200K-Chinese
- Dataset Chinese-DeepSeek-R1-Distill-data-110k-SFT: https://huggingface.co/datasets/Congliu/Chinese-DeepSeek-R1-Distill-data-110k-SFT
- Dataset ipfs_taiwan_laws: https://huggingface.co/datasets/endomorphosis/ipfs_taiwan_laws
- Dataset wikipedia-zh-tw: https://huggingface.co/datasets/yuhuanstudio/wikipedia-zh-tw
- Dataset glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Dataset The Cauldron: https://huggingface.co/datasets/HuggingFaceM4/the_cauldron
