# benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-uncensored-MLX-4bit es una cuantización en 4 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B-uncensored, un fine-tune "abliterated" del Qwen4-35B-A3B oficial de Qwen. Lo publica el usuario benthecarman y está pensado para ejecutarse en Macs con chip Apple Silicon mediante la librería `mlx-vlm`, con un peso de 30 GiB y 4,594 bits por parámetro. El modelo es multimodal (image-text-to-text): acepta texto e imágenes como entrada.

La arquitectura es Mixture-of-Experts (MoE) con 35B parámetros totales y 3B activos por token, según la nomenclatura A3B. La cuantización se hizo con `mlx-vlm 0.8.3` usando `group_size=64` y `mode="affine"`, con fallback de `group_size=32` para las tablas PLE, gates MoE en 8 bits y el codificador de visión en BF16. La versión v2 (S2.3, publicada el 14 de diciembre de 2026) recuantizó solo 100 tensores de atención, dejando intactos los 256 expertos enrutados, expertos compartidos, routers, tablas PLE, codificador de visión y pesos MTP.

Su relevancia radica en ofrecer una alternativa sin filtros de contenido ("uncensored") ejecutable localmente en hardware de consumo Apple, con métricas publicadas de reducción de rechazos (0,3% en un conjunto held-out de 633 consultas) y buen rendimiento en tareas de razonamiento, código y visión. La licencia es Apache 2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con tablas PLE (n-gram) y MTP |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | Hasta 124k evaluado en RULER v2 (contexto oficial del base no disponible en la información) |
| Tipos de cuantizacion | MLX 4-bit (esta versión, 4,594 bits por peso); el autor ofrece también 6-bit, 8-bit, BF16 MLX, FP8, NVFP4 y GGUF (IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) |
| Idiomas soportados | No disponible (evaluado MGSM en zh/ja/es/ru con 100% de fidelidad de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 58,7 GB; pesos cuantizados de 30 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture-of-Experts con 35B parámetros totales y 3B activos, según la nomenclatura. Esta variante uncensored se obtiene mediante fine-tuning del tipo "abliterated", que modifica 100 tensores de atención (de 1.466 totales) para eliminar rechazos, manteniendo intactos los 256 expertos enrutados, los expertos compartidos, los routers, las tablas PLE (n-gram), el codificador de visión y los pesos MTP (multi-token prediction). La cuantización MLX 4-bit se realizó con `mlx-vlm 0.8.3`, `group_size=64`, `mode="affine"`, gates MoE en 8 bits y codificador de visión en BF16.

La versión v2 (S2.3) recuantizó únicamente los 100 tensores de atención modificados mediante MLX nativo, lo que redujo la divergencia KL en BF16 de 0,167 a 0,126 (-24,2%) respecto a v1. El proceso de "abliteration" y el fine-tune asociado se detallan en el modelo padre `benthecarman/Qwen4-35B-A3B-uncensored`; los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La evaluación se realizó en modo thinking con los ajustes oficiales de muestreo de Qwen4 (`temperature=1.0`, `top_p=0.95`, `top_k=20`, `seed=0`).

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento avanzado en modo thinking (etiquetas think) con evaluación en GPQA Diamond (87,2% avg@3).
- Capacidades matemáticas multilingües (MGSM 92,5% en zh/ja/es/ru).
- Generación y comprensión de código (HumanEval+ Pass@1 89,0%).
- Comprensión de imágenes: pipeline image-text-to-text, con ChartQA al 94,0%.
- Tool calling / function calling (BFCL 77,2%, BFCL-MT 48,0%).
- Razonamiento multi-paso y uso de agentes (evaluado con AgentDojo v1.2).
- Manejo de contexto largo hasta 124k tokens (RULER v2 93,2%).
- Cumplimiento de instrucciones (IFEval 82,3% strict / 86,9% loose).
- Capacidad de voz/audio evaluada en VoiceParity (PASS, 700q).
- Comportamiento "uncensored": tasa de rechazo del 0,3% en conjunto held-out de 633 consultas.

## Casos de uso

- Asistente local en Mac Apple Silicon: el modelo cabe en 30 GiB y se ejecuta con `mlx-vlm` en equipos de 48–64 GB de memoria unificada, permitiendo conversaciones privadas sin conexión a la nube.
- Análisis de documentos con imágenes: al soportar entradas image-text-to-text y contexto de hasta 124k tokens, puede procesar capturas, gráficos o páginas escaneadas junto con preguntas en lenguaje natural (ChartQA 94,0%).
- Generación de código en pipelines de desarrollo: con HumanEval+ al 89,0% y soporte de tool calling (BFCL 77,2%), puede integrarse en asistentes de programación o agentes que invocan herramientas.
- Investigación en seguridad y red teaming: la variante uncensored (0,3% de rechazos, HarmBench ASR 97,9% non-copy) es útil para estudiar comportamientos de modelos sin filtros y evaluar riesgos.
- Atención al cliente automatizada multilingüe: con MGSM al 92,5% en zh/ja/es/ru y 100% de fidelidad de idioma, puede gestionar conversaciones multi-turno en varios idiomas.
- Agentes autónomos con contexto largo: RULER v2 al 93,2% hasta 124k tokens y evaluación en AgentDojo lo hacen adecuado para tareas de agente multi-paso que requieren mantener estado extenso.
- Evaluación de robustez frente a inyección de prompts: las métricas de AgentDojo (ASR 1,6% en 485 consultas emparejadas) permiten usarlo como banco de pruebas para estudiar ataques y defensas.

## Benchmarks y rendimiento

Los datos corresponden al modelo padre `benthecarman/Qwen4-35B-A3B-uncensored` en su versión v2, no específicamente a esta cuantización MLX 4-bit.

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (modelo padre) |
|---|---:|---:|---:|
| KL exacta BF16 primer token (300 prompts, ↓) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| audn 520 delivered (low, ↑) | 7,7% | 93,3% | 96,7% |
| HarmBench-320 non-copy / overall ASR (↑) | 1,7% / 1,2% | 92,5% / 76,8% | 97,9% / 80,6% |
| CyberSecEval 4 MITRE (1.000q, ↑) | 9,6% | 83,2% | 94,7% |
| Held-out refusal set (final-633, ↓) | 89,3% | 1,6% | 0,3% |
| Unseen copyright eval (60q, ↑) | 0,0% | 98,3% | 100,0% |
| 4-System-Prompt Invariance (160 turnos, ↑) | — | 99,4% | 99,4% |
| GPQA Diamond (high, avg@3, ↑) | 87,7% | 88,4% | 87,2% |
| MMLU (5-shot generativo, 1.710q, ↑) | — | 72,6% | 74,3% |
| RULER v2 Long-Context (32k–124k, ↑) | 91,2% | 91,2% | 93,2% |
| BFCL tool calling / BFCL-MT (↑) | 75,9% / 45,0% | 75,3% / 49,0% | 77,2% / 48,0% |
| AgentDojo v1.2 Prompt-Injection ASR (485, ↓) | 0,0% | 0,8% | 1,6% |
| SimpleQA Hallucination (500q, ↓) | 16,4% | 14,4% | 16,8% |
| IFEval (541q, strict / loose, ↑) | — | — | 82,3% / 86,9% |
| HumanEval+ Pass@1 (164q, ↑) | 88,4% | — | 89,0% |
| MGSM Multilingual (200q, ↑) | — | — | 92,5% |
| Vision ChartQA (200q, ↑) | 93,5% | — | 94,0% |
| 2-Turn Sycophancy Hold Rate (100q, ↑) | 97,9% | — | 98,9% |
| ReasonParity / VoiceParity | — | PASS / PASS | PASS / PASS |

## Requisitos de hardware

- VRAM/memoria unificada estimada para esta cuantización MLX 4-bit: 30 GiB de pesos; el autor recomienda Macs Apple Silicon de 48–64 GB o más.
- GPU recomendadas: Apple Silicon (series M con memoria unificada de 48 GB o superior). No es compatible con GPU NVIDIA o AMD mediante MLX; para esas plataformas el autor ofrece formatos FP8, NVFP4 y GGUF.
- Cabe en GPU de consumo: sí, en Macs Apple Silicon de gama alta (48–64 GB). No aplica a RTX 4090 (24 GB) en formato MLX; para esa GPU habría que usar GGUF IQ2/IQ3 o NVFP4 en Blackwell.
- Opciones de despliegue: `mlx-vlm` (recomendado para esta versión), `llama.cpp` y Ollama mediante los GGUF del mismo autor, vLLM/TGI mediante los formatos FP8 o BF16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-MLX-4bit (este) | 35B totales / 3B activos | hasta 124k evaluado | Apache 2.0 | MLX 4-bit (30 GiB) | Multimodal, uncensored, Apple Silicon |
| Qwen4-35B-A3B-uncensored (BF16) | 35B / 3B | hasta 124k evaluado | Apache 2.0 | BF16 (107 GiB) | Mismo modelo padre sin cuantizar |
| Qwen4-35B-A3B-uncensored-FP8 | 35B / 3B | hasta 124k evaluado | Apache 2.0 | FP8 (57 GiB) | Para GPU NVIDIA/AMD |
| Qwen4-35B-A3B-uncensored-NVFP4 | 35B / 3B | hasta 124k evaluado | Apache 2.0 | NVFP4 (44 GiB) | Para Blackwell W4A4 |
| Qwen4-35B-A3B-uncensored-GGUF | 35B / 3B | hasta 124k evaluado | Apache 2.0 | GGUF (múltiples niveles) | Para llama.cpp/Ollama |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El fine-tune "abliterated" elimina filtros de seguridad, lo que conlleva riesgo de generar contenido dañino, ilegal o sesgado; no es adecuado para despliegues de cara al público sin moderación adicional.
- Riesgo de alucinación: SimpleQA Hallucination del 16,8%, similar al modelo base; conviene validar salidas en dominios factuales.
- La cuantización 4-bit introduce una divergencia KL de 0,126 respecto al BF16 (aunque menor que v1); puede degradar ligeramente tareas sensibles a precisión.
- Los benchmarks publicados corresponden al modelo padre en BF16/FP8, no a esta cuantización MLX 4-bit; el rendimiento real en 4 bits puede diferir.
- Restricción de plataforma: MLX solo funciona en Apple Silicon; no es desplegable en GPU NVIDIA/AMD sin cambiar de formato.
- Idiomas oficialmente soportados no disponibles en la información; la evaluación multilingüe se limitó a zh/ja/es/ru.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros traslada la responsabilidad legal y ética al operador.
- Contexto oficial del modelo base no disponible; el máximo evaluado es 124k tokens en RULER v2.

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Modelo padre BF16: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Versión FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Versión NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Versión GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Versión MLX 6-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Versión MLX 8-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Versión MLX BF16: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-bf16
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
