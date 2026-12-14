# msan2000/Qwen4-35B-A3B-OrcaRouter-NVFP4-FP8-Attn

## Resumen

Qwen4-35B-A3B-OrcaRouter-NVFP4-FP8-Attn es una cuantización comunitaria e independiente del checkpoint abliterado `orcarouter/Qwen4-35B-A3B-abliterated`, a su vez derivado de la arquitectura Qwen4-35B-A3B de Alibaba Qwen. El autor, msan2000, aplica un esquema híbrido de cuantización (NVFP4 para los expertos MoE enrutados, FP8 por bloques de 128×128 para atención densa, GDN y expertos compartidos, y FP8 E4M3FN para los embeddings Engram/PLE) con el objetivo de que el modelo quepa y se ejecute de forma eficiente en hardware NVIDIA Blackwell de consumo profesional, concretamente una única GB10 (Lenovo ThinkStation PGX / DGX Spark).

El modelo conserva la arquitectura MoE de Qwen4 con 35B parámetros totales y 3B activos por token, además del codificador de visión en BF16, los pesos nativos de Multi-Token Prediction (MTP) y el pipeline image-text-to-text. La ventana de contexto configurada alcanza 1.048.576 tokens. El checkpoint físico ocupa aproximadamente 42,39 GiB, lo que lo hace viable en un único dispositivo GB10 con 128 GB de memoria unificada.

Su relevancia actual reside en dos factores: por un lado, demuestra un flujo de cuantización reproducible con `llmcompressor` sobre arquitecturas MoE híbridas con atención lineal (Gated DeltaNet) y visión; por otro, ofrece un modelo "abliterated" (sin rechazos entrenados) cuantizado para el stack vLLM optimizado de DGX Spark, un nicho con pocas alternativas publicadas. Es una pieza de infraestructura más que un modelo de propósito general listo para producción sin evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención densa + Gated DeltaNet), con codificador de visión y MTP nativo |
| Parametros totales | 35B (según nomenclatura del modelo base; alcance no verificado) |
| Parametros activos | 3B (MoE, según nomenclatura del modelo base) |
| Longitud de contexto | 1.048.576 tokens (configurado) |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados), FP8 E4M3 por bloques 128×128 (atención densa, GDN, expertos compartidos), FP8 E4M3FN (embeddings Engram/PLE); BF16 preservado en visión, MTP, LM head, embeddings de tokens, routers, layer norms |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), con `model_mtp.safetensors` separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4-35B-A3B: un transformer MoE con 40 capas de expertos enrutados, proyecciones de atención densa combinadas con capas Gated DeltaNet (atención lineal), expertos compartidos y un codificador de visión para entrada image-text-to-text. Incluye además pesos nativos de Multi-Token Prediction (MTP), lo que habilita decodificación especulativa con un draft model externo (`RadixArk/Qwen4-35B-A3B-Dflash2`). El checkpoint original fue sometido a un proceso de "abliteration" por OrcaRouter que elimina el comportamiento de rechazo aprendido durante el alineamiento.

La cuantización se realizó con `llmcompressor` en modo secuencial capa por capa, con offloading a disco y checkpoints reanudables. La calibración usó 256 muestras de `HuggingFaceH4/ultrachat_200k` (split `train_sft`), semilla 42, longitud máxima 2048. Los expertos MoE enrutados se cuantizaron a NVFP4 con grupo 16, escalas de grupo FP8 E4M3 y escalas globales FP32, usando el observer `nvfp4_expanded_imatrix`. Las 160 capas lineales de atención, GDN y expertos compartidos se cuantizaron a FP8 por bloques 128×128 con escalas BF16 y cuantización dinámica de activaciones; el autor documenta que `llmcompressor` cayó a MSE uniforme para este grupo porque `imatrix_mse` no soporta la estrategia de bloques. Los embeddings Engram/PLE se convirtieron a FP8 E4M3FN en un paso posterior de dos pasadas por shard. En tiempo de ejecución sobre GB10, vLLM ejecuta los expertos enrutados mediante el kernel Marlin weight-only (W4A16 efectivo), no como cómputo FP4 de activaciones.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 1.048.576 tokens.
- Razonamiento matemático: GSM8K al 98,5% en modo Low con 4K de contexto según el autor.
- Seguimiento de instrucciones: IFEval con 80,6% de precisión de prompt y 86,6% de precisión de instrucción.
- Tool calling y function calling: Tool-Eval-Bench al 89,91% y tool calling estándar al 92,03%.
- Capacidades de agente y razonamiento multi-paso, apoyadas por el formato de tool calling y el contexto largo.
- Visión image-text-to-text mediante codificador visual preservado en BF16 (smoke test superado según el autor).
- Decodificación especulativa mediante pesos MTP nativos y draft model Dflash2.
- Modo "abliterated": ausencia de rechazos entrenados, respuestas sin filtros de seguridad del alineamiento original.
- Capacidades multilingües: no disponible (no se documentan idiomas).

## Casos de uso

- Despliegue en DGX Spark o ThinkStation PGX: el checkpoint está estructurado para el stack vLLM optimizado de GB10, con 42,39 GiB físicos que caben en los 128 GB de memoria unificada del dispositivo. Es el escenario principal para el que fue construido.
- Procesamiento de documentos largos: con 1.048.576 tokens de contexto se pueden ingerir libros completos, expedientes o bases de código en una sola pasada para resumen, extracción estructurada o preguntas y respuestas sobre el contenido.
- Agentes con tool calling: el 92,03% en tool calling estándar y el 89,91% en Tool-Eval-Bench lo hacen adecuado para orquestación de herramientas en pipelines de automatización, aunque requiere validación propia en producción.
- Asistente de código y matemáticas: GSM8K al 98,5% y buen seguimiento de instrucciones permiten usarlo para generación de código, explicación de errores y resolución de problemas cuantitativos en entornos de desarrollo.
- Investigación sobre alineamiento y seguridad: al ser un modelo abliterated, sirve para estudiar comportamiento sin rechazos, medir sesgos residuales y comparar con la versión alineada de Qwen4.
- Evaluación de cuantización: el checkpoint documenta con detalle la metodología (grupos, observers, calibración) y los resultados en MMLU, GSM8K, IFEval y tool calling, lo que lo convierte en una referencia para reproducir flujos NVFP4+FP8 con `llmcompressor` sobre arquitecturas MoE híbridas.
- Procesamiento multimodal en local: el codificador de visión en BF16 permite tareas image-text-to-text en hardware de una sola GPU, útil para inspección de imágenes, OCR asistido o descripción de capturas en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Resultados publicados por el autor (modo Low, contexto 4K):

| Benchmark | Resultado |
|---|---|
| MMLU | 88,2% (441/500) |
| GSM8K | 98,5% (197/200) |
| IFEval precisión de prompt | 80,6% (436/541) |
| IFEval precisión de instrucción | 86,6% (722/834) |
| Tool-Eval-Bench | 89,91% (196/218) |
| Tool calling estándar | 92,03% (127/138) |
| Throughput especulativo medio | 112,9 tokens/s |
| Throughput especulativo máximo | 188,7 tokens/s |

No se han publicado comparaciones directas con otros modelos en la información disponible. El throughput corresponde a benchmarks especulativos y el propio autor advierte que no equivale a la velocidad conversacional de una petición única.

## Requisitos de hardware

- VRAM estimada: el checkpoint físico ocupa aproximadamente 42,39 GiB (42,33 GiB de datos tensoriales). En GB10 con memoria unificada de 128 GB hay margen para KV cache de contexto largo.
- GPU validadas: una única NVIDIA GB10 (Lenovo ThinkStation PGX / DGX Spark). Los tags mencionan también GB10 y Blackwell como plataformas objetivo.
- GPU de consumo: no se documenta funcionamiento en RTX 4090 u otras GPU consumer; el esquema NVFP4 requiere kernels y soporte de Blackwell para ejecutarse según lo validado.
- Opciones de despliegue: vLLM con el stack optimizado de Djordje Stojanovic (`dgx-spark-inferencetune`, commit `b3db979`), usando kernels MarlinExperts para NVFP4 y DeepGemmFp8BlockScaledMMKernel para FP8 por bloques. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: 112,9 tokens/s de media y 188,7 tokens/s de pico en benchmark especulativo con decodificación MTP/Dflash2 sobre GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (msan2000) | 35B totales / 3B activos | 1.048.576 | NVFP4 + FP8 + BF16 parcial | Apache 2.0 | Hugging Face, 60 descargas |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face (modelo base) |
| kenwaylabs/Qwen4-35B-A3B-NVFP4-FP8-Attn | 35B totales / 3B activos | no disponible | NVFP4 + FP8 | Apache 2.0 | Hugging Face (referencia de layout) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face (modelo original) |

La diferencia principal frente al modelo base es el tamaño (42,39 GiB frente al checkpoint BF16) y la orientación a GB10; frente a la cuantización de kenwaylabs, este checkpoint preserva los pesos abliterated de OrcaRouter y el codificador de visión en BF16. No hay datos de rendimiento de las alternativas en la información disponible para comparar benchmarks.

## Limitaciones y advertencias

- Es una cuantización comunitaria independiente: no está respaldada por Qwen, OrcaRouter ni Kenwaylabs, y no debe presentarse como release oficial.
- El proceso de abliteration elimina los rechazos entrenados; el modelo puede generar contenido dañino, sesgado o inseguro sin las salvaguardas del alineamiento original. No es adecuado para aplicaciones orientadas al público sin capas de moderación externas.
- La cuantización NVFP4+FP8 introduce degradación respecto al BF16 original; los benchmarks publicados son del autor, sin verificación independiente, y en modo Low con solo 4K de contexto.
- El throughput reportado es especulativo y no representa la latencia conversacional real.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y la responsabilidad sobre el comportamiento del modelo recae en quien lo despliega.
- El soporte está validado únicamente en GB10; no hay evidencia de funcionamiento correcto en otras GPU, incluido hardware consumer.
- Riesgo de alucinación propio de los modelos de lenguaje, agravado por el contexto extremadamente largo: la ventana de 1M tokens no garantiza recuperación fiable de información en posiciones intermedias.
- No se documentan idiomas soportados ni evaluación multilingüe.
- El calibrado de las capas FP8 usó MSE uniforme en lugar de imatrix por una limitación de `llmcompressor`, lo que puede afectar la calidad de esas capas.

## Enlaces

- Hugging Face: https://huggingface.co/msan2000/Qwen4-35B-A3B-OrcaRouter-NVFP4-FP8-Attn
- Modelo base abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Cuantización de referencia: https://huggingface.co/kenwaylabs/Qwen4-35B-A3B-NVFP4-FP8-Attn
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Draft model especulativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Optimizaciones vLLM para DGX Spark: https://github.com/Djordje-Stojanovic/dgx-spark-inferencetune
