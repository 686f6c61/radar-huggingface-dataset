# ClueyLabs/ferdowsi-2b-v1

## Resumen
Ferdowsi 2B v1 es un modelo de lenguaje y visión de tipo image-text-to-text desarrollado por ClueyLabs, publicado como vista previa de investigación (research preview) y afinado a partir de Qwen/Qwen3.5-2B. Su objetivo es mejorar el rendimiento en persa iraní cotidiano (farsi) manteniendo las capacidades originales del modelo base en razonamiento, código, visión y uso de herramientas, con un enfoque bilingüe persa-inglés. El modelo cuenta con 2.274.069.824 parámetros y un repositorio de 4,6 GB en safetensors BF16.

La propuesta de valor es corregir problemas típicos de los modelos multilingües abiertos en persa iraní: traducción literal, pérdida de expresiones coloquiales (ta'arof, abreviaturas de toman/rial), respuestas excesivamente largas que se truncan y degradación en conversaciones multiturno. Según la model card, el ajuste se realizó con 16,8 millones de tokens persas curados, sin datos de modelos propietarios de frontera ni fuga de evaluación.

Es relevante ahora porque demuestra que un modelo de 2B parámetros puede mejorar de forma sustancial el persa conversacional sin sacrificar código, visión ni llamadas a herramientas, lo que lo hace adecuado para despliegues en el borde (edge), entornos con recursos limitados y aplicaciones bilingües persa-inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration, texto + visión) |
| Parametros totales | 2.274.069.824 (2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors canónicos), GGUF (repo separado), MLX 8-bit (repo separado) |
| Idiomas soportados | Persa (fa) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX 8-bit en repositorios derivados |

## Arquitectura y entrenamiento
El modelo se basa en Qwen/Qwen3.5-2B y conserva su arquitectura multimodal de tipo Qwen3_5ForConditionalGeneration, que procesa texto e imágenes (pipeline image-text-to-text). El ajuste fino se realizó sobre 16,8 millones de tokens persas curados procedentes de corpus abiertos limpios y profesores locales de pesos abiertos, sin salidas de modelos propietarios de frontera ni fuga de evaluación.

La composición del dataset de ajuste incluye conocimiento iraní y prosa limpia (7,6M tokens), preguntas y respuestas fácticas en persa multiángulo (9,7M tokens), diálogos multiturno naturales en ocho dominios iraníes cotidianos (3,1M tokens), incertidumbre honesta y abstención (1,0M tokens) y trazas de razonamiento bilingües con etiquetas think, código Python, resolución de problemas STEM y esquemas estructurados de llamadas a herramientas (12,1M tokens). La model card destaca normalización estricta de ZWNJ y garantías de "cero olvido" en código, visión, modo de pensamiento y tool calling.

## Capacidades
- Generación de texto en persa iraní e inglés, con prosa natural y registro coloquial.
- Razonamiento en modo dual: modo rápido sin etiquetas think y modo opcional con etiquetas think para razonamiento explícito.
- Generación de código (Python) y resolución de problemas STEM.
- Comprensión multimodal imagen-texto (image-text-to-text), con precisión de visión reportada de 29/30 en el conjunto Vision-30.
- Soporte de tool calling y function calling estructurado, con esquemas de herramientas.
- Capacidad de abstención ante premisas falsas o preguntas ambiguas para reducir alucinaciones.
- Conversaciones multiturno con memoria en ocho dominios cotidianos iraníes.
- Bilingüe persa-inglés, con cambio de registro y adaptación de estilo.

## Casos de uso
- Atención al cliente en persa: el modelo gestiona conversaciones multiturno con registro coloquial y ta'arof, adecuado para soporte en comercio electrónico iraní donde el persa formal suena artificial.
- Asistentes de escritura en persa: redacción y corrección de prosa con normalización de ZWNJ y cambio de registro entre formal y coloquial.
- Generación de código en pipelines de desarrollo: el modelo mantiene HumanEval en 84/164 y soporta tool calling, por lo que puede integrarse en asistentes de código bilingües persa-inglés.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer y resumir información de capturas, formularios o documentos escaneados en persa.
- Agentes multiturno con herramientas: el soporte de tool calling estructurado y la abstención ante premisas falsas lo hacen útil en agentes que deben evitar acciones fabricadas.
- Despliegue en el borde: con 2B parámetros y cuantización GGUF o MLX 8-bit, puede ejecutarse en portátiles y dispositivos con recursos limitados para aplicaciones persa-inglés offline.
- Evaluación educativa y tutoría: el modo de pensamiento opcional permite explicar razonamientos paso a paso en matemáticas y ciencias en persa.

## Benchmarks y rendimiento

| Benchmark | Ferdowsi 2B v1 | Notas |
|---|---|---|
| MasalBench (ACL '26, 1.700) | 62,5% (+6,7 pp) | Mejora sobre el modelo base |
| PQuAD-test (F1 / EM) | 69,5% / 32,8% | Comprensión lectora en persa |
| WMT24++ (chrF++) | 41,4 (0,0 bleed) | Traducción sin fuga de inglés |
| Global-MMLU-fa (CS, 792) | 41,0% | Conocimiento global en persa |
| Persian Conv (5-dim) | 16,5% (5,0×) | Frente al 3,3% del 2B stock |
| Truncs (@640) | 2,0% | Reducción desde 471/600 |
| Loops | 11,3% | Tasa de bucles de generación |
| Thinking (120) | 53,3% (+20,8 pp) | Puerta de modo pensamiento |
| HumanEval (164) | 84 | Código Python |
| Vision-30 | 29/30 | Precisión multimodal |
| Tool30 | 40/45 NT y TH; Q8 41/45 NT | Llamadas a herramientas |
| Preferencia ciega | 69,7% | Frente al modelo stock |

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 4,6 GB en BF16 (tamaño del repositorio); alrededor de 1,9 GB en cuantización Q8 según la model card; menos en Q4.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles. En cuantización Q8 o Q4 cabe en GPU de consumo como RTX 3050 o superiores.
- Cabe en GPU de consumo: sí, en cuantizaciones GGUF (Q8_0, Q4_K_M) y MLX 8-bit; en BF16 requiere al menos 6 GB.
- Opciones de despliegue: transformers, vLLM, SGLang, llama.cpp, Ollama, LM Studio y mlx-lm/oMLX (Apple Silicon).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Persian Conv (5-dim) | Thinking (120) | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Ferdowsi 2B v1 | 2B | no disponible | 16,5% | 53,3% | 84 | Apache 2.0 | Hugging Face (BF16, GGUF, MLX) |
| Ferdowsi 4B v1 | 4B | no disponible | 33,0% | 79,2% | 128 | Apache 2.0 | Hugging Face (BF16, GGUF, MLX) |
| Ferdowsi 9B v1 | 9B | no disponible | 43,6% | 85,0% | 136 | Apache 2.0 | Hugging Face (BF16, GGUF, MLX) |
| Qwen3.5-2B (stock) | 2B | no disponible | 3,3% | 32,5% | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Es una vista previa de investigación (research preview); puede contener inestabilidades no documentadas para producción.
- Sesgos conocidos: no se detallan sesgos específicos en la información disponible; al estar entrenado con corpus persas abiertos, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: la model card indica mejoras en abstención ante premisas falsas, pero no elimina el riesgo; se recomienda validación en dominios sensibles.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible; el soporte se limita a persa e inglés, sin garantías para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-2B conviene revisar las condiciones del modelo base.
- Caveats para producción: el modo de pensamiento con etiquetas think debe gestionarse explícitamente; las cuantizaciones GGUF y MLX residen en repositorios separados y pueden tener diferencias de rendimiento frente a BF16.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1
- Organización ClueyLabs: https://huggingface.co/ClueyLabs
- Sitio web: https://clueylabs.com/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Ferdowsi 9B v1: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1
- Ferdowsi 9B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-GGUF
- Ferdowsi 9B v1 MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-MLX-8bit
- Ferdowsi 9B v1 MLX 4-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-MLX-4bit
- Ferdowsi 4B v1 BF16: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1
- Ferdowsi 4B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-GGUF
- Ferdowsi 4B v1 MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-MLX-8bit
- Ferdowsi 2B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1-GGUF
- Ferdowsi 2B v1 MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1-MLX-8bit
