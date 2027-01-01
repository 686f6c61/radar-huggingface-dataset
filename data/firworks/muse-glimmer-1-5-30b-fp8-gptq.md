# Firworks/Muse-Glimmer-1.5-30B-fp8-gptq

## Resumen
Muse-Glimmer-1.5-30B-fp8-gptq es una cuantización W8A8 en formato FP8_BLOCK del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por Firworks en Hugging Face. Se trata de un modelo image-text-to-text con unos 29.776 millones de parámetros, orientado a tareas conversacionales, razonamiento, código, matemáticas y comprensión de imágenes en inglés. La cuantización reduce el checkpoint de 59,55 GB en BF16 a 34,40 GB, aproximadamente un 42,2 % menos de tamaño.

La publicación es relevante porque demuestra que una cuantización FP8 con bloques de 128×128 combinada con SmoothQuant e imatrix_mse puede conservar una fidelidad muy alta frente al modelo original. De hecho, la variante aplica técnicas de GPTQ secuencial por capas y mantiene el encoder de visión, el embedding y la cabeza de salida en BF16 para no degradar la calidad multimodal ni la fidelidad de logits.

El modelo está pensado para despliegue en entornos de producción con vLLM y transformers, con soporte nativo de FP8 en GPUs Blackwell, Hopper y Ada, y ejecución W8A16 mediante Marlin en GPUs Ampere. La licencia heredada del modelo base es Apache 2.0.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text con decoder de 52 capas y encoder de visión ViT de 50 capas |
| Parametros totales | 29.776.626.688 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada; se mencionan evaluaciones con contexto largo de 4K tokens |
| Tipos de cuantizacion | FP8_BLOCK W8A8 con bloques de pesos 128×128 y activaciones dinámicas FP8 group-128; capas lineales del decoder en float8_e4m3fn; escalas en float32; encoder de visión, embeddings, lm_head y RMSNorms en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (8 shards, 1.852 tensores, 34,40 GB) |

## Arquitectura y entrenamiento
El modelo base es un transformer multimodal para entrada de imagen y texto, con un decoder de lenguaje de 52 capas y un encoder de percepción ViT de 50 capas. La cuantización afecta únicamente a 416 capas lineales del decoder de texto: q/k/v/o_proj, self_attn.gate_proj y mlp.{gate,up,down}_proj de las 52 capas. Los pesos se almacenan en FP8 E4M3 con bloques de 128×128 y escalas float32. Las activaciones se cuantizan dinámicamente por grupos de 128 en FP8. El encoder de visión, el adaptador y la proyección visual, embed_tokens, lm_head y todas las RMSNorms se mantienen en BF16.

La construcción se realizó en una NVIDIA A100-SXM4-80GB aplicando cuantización secuencial por capas con propagación real de error W8A8 sobre 262.144 tokens de calibración. La mezcla de calibración es multidisciplinar: 30 % de trayectorias de razonamiento y programación generadas on-policy del propio modelo, 25 % de Magicoder-OSS-Instruct-75K, 20 % de NuminaMath-CoT sin GSM8K, 15 % de ultrachat_200k y 10 % de fineweb-edu. Antes de cuantizar cada capa se optimiza un suavizado de canales sin pérdida en cuatro fronteras arquitectónicas, seguido de GPTQ con Hessian completo amortiguado y reoptimización de escalas imatrix_mse por bloque. No hay datos sobre el entrenamiento original del modelo base ni sobre si se usó RLHF o DPO.

## Capacidades
- Generación de texto conversacional multi-turno en inglés.
- Razonamiento y respuesta a preguntas con contexto largo, con pruebas realizadas en ventanas de 4K tokens.
- Comprensión de imagen y texto combinados, con pipeline image-text-to-text y QA multimodal.
- Capacidades de programación y matemáticas, según los conjuntos de evaluación Code+Math y los datos de calibración.
- Soporte de inferencia en vLLM con el formato compressed-tensors float-quantized.
- Ejecución con transformers 5.27.1, incluyendo visión y QA multimodal.
- No se documenta tool calling ni function calling en la información disponible.
- No se documenta modo de razonamiento explícito, audio ni otras modalidades.

## Casos de uso
- Asistente multimodal de atención al cliente: el modelo puede responder consultas en inglés combinando texto e imagen, por ejemplo para interpretar capturas o fotografías enviadas por el usuario y resolver dudas en conversaciones de varios turnos.
- Análisis de documentos con imágenes y preguntas abiertas: permite extraer información de capturas, diagramas o figuras y responder preguntas asociadas, usando el encoder ViT de 50 capas y el decoder de texto en un único pipeline.
- Generación y revisión de código: la evaluación Code+Math y la inclusión de Magicoder en la calibración lo hacen adecuado para tareas de programación en inglés; puede integrarse en un servicio de asistencia a desarrolladores.
- Resolución de problemas matemáticos: la calibración con NuminaMath-CoT y la evaluación sobre GSM8K y MBPP indican uso en razonamiento matemático paso a paso, aunque sin garantía de exactitud.
- Despliegue en producción con vLLM: el modelo está verificado en vLLM 0.36.0 con 28,84 GiB de VRAM y 669,7 tok/s, por lo que encaja en servicios de inferencia de alto rendimiento.
- Evaluación y prototipado de cuantización: sirve como referencia reproducible para equipos que necesiten comparar técnicas FP8 aplicadas a un modelo multimodal de aproximadamente 30B en GPUs NVIDIA.
- Aplicaciones de análisis visual en inglés: clasificación o descripción de imágenes acompañadas de instrucciones textuales, siempre que no se requieran idiomas distintos del inglés.

## Benchmarks y rendimiento
Los datos publicados comparan la cuantización con el modelo base BF16 y con otras variantes FP8 sobre tres conjuntos de evaluación distintos. La tabla siguiente recoge las métricas de fidelidad W8A8 indicadas en la model card.

| Variante | WikiText-2 PPL / KL / Top-1 | Code+Math PPL / KL / Top-1 | Long-Context 4K PPL / KL / Top-1 |
|---|---|---|---|
| Modelo base BF16 | 8,5886 / 0,00000 / 100,00 % | 2,8530 / 0,00000 / 100,00 % | 1,8271 / 0,00000 / 100,00 % |
| FP8_BLOCK SmoothQuant + Seq FP8-GPTQ (este modelo) | 8,6360 / 0,00612 / 96,68 % | 2,8558 / 0,00208 / 98,53 % | 1,8279 / 0,00137 / 99,06 % |
| FP8_BLOCK SmoothQuant + imatrix_mse RTN | 8,6202 / 0,00646 / 96,86 % | 2,8606 / 0,00273 / 98,28 % | 1,8277 / 0,00189 / 98,81 % |
| FP8_BLOCK imatrix_mse RTN baseline | 8,6270 / 0,00650 / 96,59 % | 2,8584 / 0,00274 / 98,31 % | 1,8285 / datos parciales no disponibles |

Según el autor, frente a la línea base RTN FP8_BLOCK con el mismo tamaño de 34,40 GB, esta versión reduce la KL de Code+Math un 23,9 % en W8A8 y un 32,6 % en W8A16, la KL de contexto largo 4K un 25,4 % en W8A8 y un 43,1 % en W8A16, y la KL de WikiText-2 un 5,8 % en W8A8 y un 9,1 % en W8A16. No se incluyen resultados de benchmarks estándar como MMLU, HumanEval o GSM8K con métricas de exactitud.

## Requisitos de hardware
- VRAM estimada: 28,84 GiB cargados en vLLM 0.36.0; el repositorio ocupa 34,40 GB en disco, con 30,55 GB correspondientes al payload de texto y 3,84 GB al encoder de visión.
- GPUs recomendadas: NVIDIA Blackwell (GB10, B100, B200, RTX 50xx), Hopper (H100, H200) y Ada (RTX 4090, L40S) con FP8 nativo.
- GPUs Ampere: RTX 3090 y A100 ejecutan W8A16 mediante Marlin en vLLM. En SGLang, la ruta Marlin FP8 de Ampere no soporta actualmente strategy=block.
- Cabe en GPU de consumo con 24 GB o más solo si se reduce memoria adicional o se usa W8A16 con cuantización y offload; la cifra verificada de 28,84 GiB en vLLM supera los 24 GB de una RTX 4090, por lo que requiere una GPU de al menos 32 GB o más.
- Opciones de despliegue: vLLM 0.36.0 y transformers 5.27.1 verificados. No se documenta soporte de llama.cpp, Ollama o TGI.
- Throughput: 669,7 tok/s en vLLM 0.36.0, con ratio de tokens de 0,96× y retención de paso BF16 de 30/32 (93,75 %) y 30/31.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-fp8-gptq (este modelo) | 29,78B | No disponible; evaluado a 4K | Apache 2.0 | Hugging Face, vLLM, transformers | Cuantización W8A8 FP8_BLOCK de 34,40 GB |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 29,78B | No disponible | Apache 2.0 | Hugging Face | Modelo base sin cuantizar, 59,55 GB |
| FP8_BLOCK SmoothQuant + imatrix_mse RTN | 29,78B | No disponible | Apache 2.0 | Variante de cuantización | Mismo tamaño, mayor KL en Code+Math y contexto largo |
| Otros modelos multimodales de tamaño similar | No disponible | No disponible | No disponible | No disponible | Sin datos suficientes en la información proporcionada |

## Limitaciones y advertencias
- El modelo solo declara soporte de inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No se dispone de datos sobre sesgos del modelo base ni de evaluaciones de seguridad específicas.
- Existe riesgo de alucinación inherente a los modelos generativos; la cuantización introduce además una pérdida de fidelidad medida en KL y Top-1, especialmente en WikiText-2, donde el Top-1 baja al 96,68 %.
- La ventana de contexto exacta no se indica en la información disponible, aunque se han evaluado muestras de 4K tokens.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a la model card original para detalles de capacidad, seguridad y licencia.
- El despliegue con FP8 nativo requiere GPUs Blackwell, Hopper o Ada; en Ampere se usa W8A16 con Marlin, y SGLang no soporta correctamente FP8 con bloques en esa ruta.
- El tamaño verificado en vLLM es de 28,84 GiB, por lo que no cabe en GPUs de 24 GB sin técnicas adicionales de reducción de memoria.
- No se documenta soporte de tool calling, agentes o razonamiento multi-paso explícito; deben validarse antes de usarlos en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Firworks/Muse-Glimmer-1.5-30B-fp8-gptq
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio y documentación de transformers: no disponible
- Paper o blog técnico: no disponible
- Demo: no disponible
