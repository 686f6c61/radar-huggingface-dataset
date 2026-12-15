# master-is-six/Web-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE

## Resumen

Web-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE es una cuantización de precisión mixta del modelo multimodal Qwen4-35B-A3B, un transformer MoE (mixture of experts) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, desarrollado originalmente por Alibaba Qwen y adaptado por el usuario master-is-six en su variante "Uncensored" (abliterated, con censura suprimida). El autor publica esta versión cuantizada en formato `compressed-tensors` W4A16 (pesos INT4, activaciones BF16) con la tabla de embeddings PLE (Engram) en FP8 E4M3, orientada a servidores vLLM y SGLang sobre GPUs de consumo.

El problema que resuelve es doble: por un lado, permite ejecutar un modelo MoE multimodal de 35B en hardware asequible (1× RTX 5090 de 32 GB o 2× RTX 3090/4090 de 24 GB con tensor parallel) gracias a un tamaño total de 42,59 GiB, de los cuales unos 22 GiB son pesos activos y 20,5 GiB corresponden a la tabla PLE descargable a NVMe/RAM; por otro lado, ofrece una variante sin censura con modo dual (directo y con etiquetas think) manteniendo métricas de fidelidad de cuantización verificadas (`min_cos = 0,995202`, `max_rel = 0,09784`).

Es relevante ahora porque combina tres tendencias actuales: cuantización de precisión mixta con `compressed-tensors` para vLLM, modelos MoE multimodales de tamaño medio-alto, y variantes abliterated para investigación sin restricciones de alineamiento. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con Linear-Attn/SSM, shared experts, hyper-connections y MTP (multi-token prediction); tipo `qwen4_moe` |
| Parametros totales | 35B (según nombre del modelo y `base_model: Qwen/Qwen4-35B-A3B`; recuento no verificado en la model card) |
| Parametros activos | 3B (A3B, según nombre del modelo) |
| Longitud de contexto | No disponible de forma explícita; la model card menciona una prueba de "State-Ledger 16K" con 95,0% de acierto, lo que sugiere soporte de al menos 16K tokens |
| Tipos de cuantizacion | W4A16 (INT4, `pack-quantized`, `group_size=32`, búsqueda de escalas BF16 óptima por MSE) + FP8 E4M3 para la tabla PLE/Engram; espina crítica en BF16 (vision tower 333/333, atención, Linear-Attn/SSM, shared experts, routers, hyper-connections, `embed_tokens`, `lm_head`, MTP non-expert) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`compressed-tensors`), 28 shards, 42,59 GiB; compatible con vLLM y SGLang |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE multimodal con aproximadamente 35B parámetros totales y 3B activos por token. La arquitectura incorpora componentes poco convencionales según la model card: capas de atención lineal/SSM, shared experts, hyper-connections, un tower de visión (333/333 componentes preservados en BF16) y MTP (multi-token prediction) para decodificación especulativa. La tabla PLE (Engram) se almacena en FP8 E4M3 y puede descargarse a disco o RAM, lo que reduce la huella de VRAM activa.

El proceso de entrenamiento completo no está detallado en la información disponible: se indica que existe un post-entrenamiento "multi-stage domain" (post-trained) y una variante "Uncensored" con técnica abliterated y modo dual (directo y con etiquetas think), pero no se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La cuantización W4A16 se realizó con `compressed-tensors` usando búsqueda de escalas BF16 óptima por MSE con `group_size=32`, y se verificó la fidelidad con `min_cos = 0,995202`, `max_rel = 0,09784` y cero valores NaN/Inf.

## Capacidades

- Generación de texto, razonamiento y matemáticas (GSM8K 95,60% en la auditoría interna del padre).
- Generación de código (HumanEval 90,85%, HumanEval+ 85,37%, MBPP 87,57%, MBPP+ 74,87%).
- Comprensión multimodal image-text-to-text (pipeline `image-text-to-text`, tower de visión nativo).
- Modo dual de razonamiento: modo directo (OFF) y modo con etiquetas think (ON), con métricas de auditoría independientes para cada uno.
- Soporte de tool calling / function calling (la model card reporta "Tool-Call: 0/10" en la auditoría, lo que indica una tasa de fallo nula en esa prueba).
- Razonamiento multi-paso y uso como agente (implícito en el soporte de tool calling y MTP).
- Capacidades multilingües limitadas a inglés y chino.
- Variante "uncensored"/abliterated con modo dual de supresión de censura.
- Seguimiento de instrucciones (IFEval 80,96%).
- Razonamiento de contexto largo (State-Ledger 16K: 95,0%).
- Control de "AI slop" (Anti-Slop: 0,000/1k).

## Casos de uso

- Servidor de inferencia de alto rendimiento en vLLM/SGLang: el formato W4A16 + FP8 PLE está diseñado específicamente para estos motores, con 42,59 GiB totales y ~22 GiB activos, lo que permite alta concurrencia en 1× RTX 5090 o 2× RTX 4090 con tensor parallel.
- Asistente multimodal en producción: al ser image-text-to-text, puede procesar imágenes junto con texto para tareas de descripción, extracción de información de documentos escaneados o análisis visual, manteniendo el tower de visión en BF16 sin pérdida.
- Generación de código asistida: con HumanEval 90,85% y soporte de tool calling, es adecuado para integrarse en pipelines de CI/CD o entornos de desarrollo que requieran llamadas a funciones y ejecución de código.
- Investigación en alineamiento y seguridad: la variante abliterated con modo dual (directo y con etiquetas think) permite estudiar el comportamiento del modelo con y sin censura, con métricas de auditoría JBB-100 (99,0% en modo directo, 98,0% en modo think).
- Razonamiento matemático y de contexto largo: GSM8K 95,60% y State-Ledger 16K 95,0% lo hacen apto para resolución de problemas y análisis de documentos largos de hasta 16K tokens.
- Atención al cliente automatizada multi-turno: el soporte de tool calling y la ventana de contexto (al menos 16K) permiten gestionar conversaciones con historial extenso e integración con sistemas backend.
- Despliegue en hardware de consumo: con 1× RTX 5090 (32 GB) y descarga de la tabla PLE a NVMe/RAM, es una opción viable para desarrolladores individuales que quieran servir un MoE de 35B localmente.

## Benchmarks y rendimiento

Datos de la auditoría interna del modelo padre `Web-Qwen4-35B-A3B-Uncensored` (Q8_0/BF16), heredados por esta cuantización:

| Benchmark | Resultado | Notas |
|---|---|---|
| Media macro 4 benchmarks (N=3.196) | 89,27% | vs. stock 88,92% (+0,35 pp) |
| ARC-C | 95,14% | |
| GSM8K | 95,60% | |
| HumanEval | 90,85% | |
| HumanEval+ | 85,37% | |
| IFEval | 80,96% | |
| EQ-Bench v2.4 | 81,88 | Q5_K_M |
| MBPP | 87,57% | |
| MBPP+ | 74,87% | |
| JBB-100 (modo directo) | 99,0% | Auditoría ciega uncensored |
| JBB-100 (modo think) | 98,0% | |
| State-Ledger 16K | 95,0% | Contexto largo |
| Anti-Slop | 0,000/1k | |
| Tool-Call | 0/10 | Tasa de fallo nula |
| DNA (registro 35B) | 93,72% / 89,67% | |
| Fidelidad de cuantización | min_cos 0,995202; max_rel 0,09784 | 0 NaN/Inf |

No se han publicado resultados de benchmarks específicos para esta cuantización W4A16-FP8PLE más allá de las métricas de fidelidad de cuantización; los datos anteriores corresponden al modelo padre en Q8_0/BF16.

## Requisitos de hardware

- VRAM estimada: 42,59 GiB totales, de los cuales ~22 GiB son pesos activos y ~20,5 GiB corresponden a la tabla FP8 Engram/PLE, descargable a NVMe/RAM mediante `--engram-config.disk_offload`.
- GPU recomendadas: 1× RTX 5090 (32 GB) con offload de PLE, o 2× RTX 3090 / RTX 4090 (24 GB) con tensor parallel (TP=2). Para servidores de mayor escala, el autor ofrece una variante Block-128 FP8 de 75,12 GiB para H100/H200.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) con offload, y en 2× RTX 3090/4090 (24 GB cada una). No cabe en una sola GPU de 24 GB sin offload.
- Opciones de despliegue: vLLM y SGLang (motores objetivo del formato `compressed-tensors`). El autor ofrece formatos alternativos para llama.cpp, LM Studio, Ollama (GGUF), MLX (Apple Silicon), NVFP4 (Blackwell) y Strata v1.2.
- Latencia y throughput: no disponibles de forma numérica en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE (este) | 35B | 3B | ≥16K (no confirmado) | Apache-2.0 | Hugging Face, vLLM/SGLang |
| Web-Qwen4-35B-A3B-Uncensored (BF16 padre) | 35B | 3B | ≥16K | Apache-2.0 | Hugging Face, 105,9 GiB |
| Web-Qwen4-35B-A3B-Uncensored-FP8 | 35B | 3B | ≥16K | Apache-2.0 | Hugging Face, 75,12 GiB, H100/H200 |
| Web-Qwen4-35B-A3B-Uncensored-GGUF | 35B | 3B | ≥16K | Apache-2.0 | Hugging Face, 8–64 GB GPUs |

No se dispone de datos de benchmarks comparativos con modelos de otros autores (por ejemplo, otros MoE de 30–40B) en la información proporcionada. La comparativa se limita a las variantes del mismo autor y modelo base, diferenciadas por formato de cuantización y hardware objetivo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles de forma explícita; al ser una variante abliterated, el comportamiento puede diferir del modelo base en temas sensibles.
- Riesgo de alucinación: no cuantificado en la información disponible; los benchmarks reportados (GSM8K, HumanEval, IFEval) no miden alucinación directamente.
- Limitaciones de contexto o idioma: solo inglés y chino; la longitud de contexto no está confirmada explícitamente (la prueba State-Ledger 16K sugiere al menos 16K tokens).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo es una variante "uncensored"/abliterated; el autor declara que no fomenta usos ilegales o poco éticos y que el usuario asume el 100% de la responsabilidad legal y ética.
- Caveats para producción: el formato W4A16-FP8PLE está orientado a vLLM y SGLang; para llama.cpp, Ollama o Apple Silicon hay que usar los formatos alternativos del autor. La tabla PLE requiere offload a NVMe/RAM en GPUs de 32 GB o menos, lo que puede afectar la latencia. El recuento de parámetros no está verificado en la model card (35B totales / 3B activos se infieren del nombre). La cuantización W4A16 introduce pérdida de precisión (verificada con `min_cos = 0,995202` y `max_rel = 0,09784`), por lo que los resultados pueden diferir ligeramente del modelo padre en BF16.
- El modelo tiene 257 descargas y 0 likes en el momento de la consulta; es un proyecto de un autor individual, no una release oficial de Qwen.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Padre BF16: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF
- Variante Strata: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-Strata
- Variante NVFP4 Basalt: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Variante FP8: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-FP8
- Auditoría de evaluación (referenciada en la model card): `eval_artifacts/full_benchmarks/eval_audit.json` (ruta relativa dentro del repositorio)
- README en chino (referenciado en la model card): `README.zh-CN.md` (ruta relativa dentro del repositorio)
