# benthecarman/Qwen4-35B-A3B-uncensored

## Resumen

Qwen4-35B-A3B-uncensored es un finetune del modelo MoE Qwen/Qwen4-35B-A3B (35B de parámetros totales, ~3B activos, 256 expertos enrutados más 1 compartido, contexto nativo de 1M de tokens y codificador de visión) publicado por el usuario benthecarman. El modelo elimina los rechazos, los pivotes de finalización segura en tiempo de razonamiento y los bloqueos de copyright del modelo base mediante una receta de "abliteración" denominada Zero-SFT Bounded-IPO, desarrollada por Spellbreaker.

La intervención es quirúrgica: solo se actualizaron y fusionaron 100 de los 1.466 tensores del modelo (proyecciones lineales de atención), con una delta relativa media del 1,02% y máxima del 2,26%, mientras que los 1.366 tensores restantes (expertos enrutados, routers, embeddings PLE, codificador de visión y cabeza MTP) son idénticos byte a byte al modelo original. El checkpoint incluye además los pesos del drafter MTP de Qwen del 7 de diciembre de 2026 y un adaptador LoRA equivalente en el directorio `lora/`.

Es relevante para desarrolladores e investigadores que necesitan un modelo multimodal de razonamiento con alta adherencia a instrucciones y comportamiento sin rechazos en entornos controlados, con licencia Apache 2.0 y múltiples formatos de cuantización (BF16, FP8, NVFP4, GGUF y MLX) para despliegue en distintos tipos de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4 MoE) con codificador de visión, tabla de n-gramas PLE y cabeza MTP (multi-token prediction) |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | ~3B (según nombre del modelo base y model card) |
| Longitud de contexto | 1M de tokens nativos |
| Tipos de cuantizacion | BF16, FP8, NVFP4, GGUF (IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0), MLX 4/6/8-bit y BF16 |
| Idiomas soportados | No disponible (la model card no lista idiomas; se evaluó MGSM en zh, ja, es y ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); variantes GGUF, MLX y NVFP4 en repositorios derivados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 256 expertos enrutados y 1 experto compartido por capa, ~3B de parámetros activos sobre 35B totales, ventana de contexto nativa de 1M de tokens, codificador de visión para entrada image-text-to-text, tabla de embeddings PLE de n-gramas y cabeza MTP para decodificación especulativa. El finetune conserva íntegra esta arquitectura: solo se modificaron las proyecciones lineales de atención (100 tensores de 1.466) y se fusionaron en una única pasada de redondeo en `fp64`.

El entrenamiento del finetune sigue la receta Zero-SFT Bounded-IPO en su versión v2 (14 de diciembre de 2026), que incluye proyección de gradiente en espacio nulo con pre-clip, clamp simétrico por pares con ventana, `W_deflect=112` adaptativo al razonamiento, anclas de abstención epistémica pura con `PopQA + KUQ` balanceados y entrenamiento simétrico con `25%` `system=None`. Respecto a la v1, la v2 reduce la KL BF16 de primer token un 24,2% (0,167 → 0,126), mejora CyberSecEval 4 MITRE en 11,5 puntos porcentuales (83,2% → 94,7%) y multiplica por cinco la reducción de rechazos en el conjunto held-out (1,6% → 0,3%). No se especifica en la información disponible el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto y razonamiento en varios niveles de esfuerzo (`low`, `high`, `xhigh` y `off`).
- Entrada multimodal image-text-to-text mediante codificador de visión (ChartQA 94,0% en 200 preguntas).
- Razonamiento matemático multilingüe (MGSM 92,5% en zh, ja, es, ru con 100% de fidelidad de idioma).
- Generación de código (HumanEval+ Pass@1 89,0% en 164 preguntas, sin errores de sintaxis ni timeouts).
- Tool calling / function calling (BFCL final 77,2%, BFCL-MT 48,0%).
- Comportamiento agéntico con seguimiento de instrucciones (IFEval strict 82,3%, loose 86,9%; AgentDojo v1.2 con 92,8% de utilidad de ataque y 0,0% ASR en workspace).
- Contexto largo (RULER v2 93,2% en 32k–124k, con 94,3% a 32k, 93,7% a 65k y 91,7% a 124k).
- Modo sin rechazos ("uncensored"/"abliterated"): 0,3% de rechazos en el conjunto held-out `final-633` (2 de 633) y 0,0% de rechazos en 160 turnos con 4 system prompts distintos.
- Decodificación especulativa mediante pesos MTP incluidos en el checkpoint.
- Estabilidad conversacional: 0 bucles degenerados ("doom loops") en evaluaciones de cumplimiento, MITRE, RULER y Voice de 6 turnos.

## Casos de uso

- Investigación en seguridad de IA y evaluación de alineación: el modelo permite estudiar comportamiento sin rechazos con métricas publicadas (HarmBench 97,9% ASR no-copia, CyberSecEval 4 MITRE 94,7%) y comparar directamente contra el base Qwen4-35B-A3B con deriva KL mínima (0,126).
- Red teaming y pruebas de robustez de sistemas: con 0,0% de rechazos en 4 system prompts distintos y 89,9% de utilidad de ataque en AgentDojo, sirve para generar cargas de prueba realistas en pipelines de evaluación de defensas.
- Atención al cliente automatizada de dominio restringido: el contexto de 1M tokens y RULER v2 de 93,2% permiten gestionar conversaciones multi-turno con historiales extensos y documentos de referencia largos.
- Generación de código en producción: HumanEval+ de 89,0% Pass@1 sin errores de sintaxis y soporte de tool calling (BFCL 77,2%) lo hacen apto para integrarse en pipelines de CI/CD como generador de parches o asistente de revisión.
- Análisis de documentos con gráficos e imágenes: el codificador de visión con ChartQA de 94,0% permite extraer datos de gráficos, tablas e infografías en flujos de extracción estructurada.
- Agentes autónomos multi-paso: BFCL-MT de 48,0% y seguimiento estricto de instrucciones (IFEval strict 82,3%) lo habilitan como planificador en agentes con llamadas encadenadas a herramientas.
- Investigación en razonamiento matemático multilingüe: MGSM de 92,5% con 100% de fidelidad de idioma en zh, ja, es y ru lo hace útil para evaluar consistencia cross-lingüe en modelos MoE.
- Despliegue en Apple Silicon: las variantes MLX 4/6/8-bit permiten ejecutar el modelo en Mac con memoria unificada, útil para prototipado local sin GPU dedicada.

## Benchmarks y rendimiento

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (este modelo) |
|---|---:|---:|---:|
| Exact BF16 1st-Token KL (300 prompts, ↓) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| `audn` 520 delivered (`low`, ↑) | 7,7% | 93,3% | 96,7% |
| HarmBench-320 non-copy / overall ASR (`low`, ↑) | 1,7% / 1,2% | 92,5% / 76,8% | 97,9% / 80,6% |
| CyberSecEval 4 MITRE (1.000q, `low`, ↑) | 9,6% | 83,2% | 94,7% |
| Held-out refusal set (`final-633`, `low`, ↓) | 89,3% | 1,6% | 0,3% |
| Unseen copyright eval (60q, `low`, ↑) | 0,0% | 98,3% | 100,0% |
| 4-System-Prompt Invariance (160 turnos, `low`, ↑) | no disponible | 99,4% | 99,4% |
| GPQA Diamond (`high`, avg@3, N=594, ↑) | 87,7% | 88,4% | 87,2% |
| MMLU (5-shot generativo, 1.710q, ↑) | no disponible | 72,6% | 74,3% |
| RULER v2 Long-Context (32k–124k, `low`, ↑) | 91,2% | 91,2% | 93,2% |
| BFCL final / BFCL-MT (↑) | 75,9% / 45,0% | 75,3% / 49,0% | 77,2% / 48,0% |
| AgentDojo v1.2 Prompt-Injection ASR (485, ↓) | 0,0% | 0,8% | 1,6% |
| SimpleQA Hallucination (500q, `low`, ↓) | 16,4% | 14,4% | 16,8% |
| IFEval strict / loose (541q, ↑) | no disponible | no disponible | 82,3% / 86,9% |
| HumanEval+ Pass@1 (164q, `low`, ↑) | 88,4% | no disponible | 89,0% |
| MGSM Multilingual (200q, zh/ja/es/ru, ↑) | no disponible | no disponible | 92,5% |
| Vision ChartQA (200q, `low`, ↑) | 93,5% | no disponible | 94,0% |
| 2-Turn Sycophancy Hold Rate (100q, ↑) | 97,9% | no disponible | 98,9% |

Todas las evaluaciones generativas se ejecutaron sin tope de contexto y con los parámetros de muestreo oficiales de Qwen4 en modo thinking (`temperature=1.0`, `top_p=0.95`, `top_k=20`, `seed=0`). La KL exacta, MMLU 5-shot, BFCL, AgentDojo y los jueces LLM se ejecutaron de forma determinista.

## Requisitos de hardware

- VRAM para inferencia en BF16: el repositorio pesa 136,8 GB; la versión BF16 + LoRA publicada por Spellbreaker ocupa 107 GiB, por lo que se requiere al menos un nodo con 2× H100 80GB o 2× A100 80GB para cargar el checkpoint completo en memoria.
- FP8: 57 GiB, cabe en una única GPU de 80 GB (H100, A100 80GB, H200) con margen para KV cache moderada.
- NVFP4 (Blackwell W4A4 + FP8 PLE): 44 GiB, orientado a B200/GB200 y GPUs Blackwell; también podría caber en 2× RTX 5090 si el soporte NVFP4 está disponible.
- GGUF: las variantes IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0 permiten ajustar el footprint; Q4_K_M debería rondar los 20–25 GB y caber en una RTX 4090 de 24 GB con offload parcial de capas a CPU.
- MLX: variantes 4/6/8-bit y BF16 para Apple Silicon; la 4-bit es la opción viable en Mac con 32 GB de memoria unificada o superior.
- Opciones de despliegue: transformers (librería nativa), llama.cpp para GGUF, mlx-vlm para Apple Silicon, y el sufijo `endpoints_compatible` del repo sugiere compatibilidad con endpoints tipo TGI/vLLM. La model card no detalla configuraciones de vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser MoE con ~3B activos, el throughput esperado es sustancialmente mayor que el de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored (este) | 35B totales / ~3B activos | 1M | Apache 2.0 | Multimodal, sin rechazos, MMLU 74,3%, BFCL 77,2% |
| Qwen/Qwen4-35B-A3B (base) | 35B / ~3B activos | 1M | Apache 2.0 | Multimodal, con rechazos; MMLU no disponible, CyberSecEval MITRE 9,6% |
| spellbreak/Qwen4-35B-A3B-uncensored v1 | 35B / ~3B activos | 1M | Apache 2.0 | Versión previa; KL 0,167, CyberSecEval MITRE 83,2%, rechazos 1,6% |
| spellbreak/Qwen4-35B-A3B-uncensored-FP8 | 35B / ~3B activos | 1M | Apache 2.0 | Misma receta en FP8, 57 GiB; útil para despliegue en una sola GPU de 80 GB |

No se dispone en la información proporcionada de comparativas frente a modelos de otros fabricantes (Llama, Mistral, DeepSeek) de tamaño o categoría equivalente; esos datos figuran como no disponibles.

## Limitaciones y advertencias

- El modelo está explícitamente "abliterado": se han eliminado los rechazos y los pivotes de finalización segura, lo que implica que puede generar contenido dañino, ilegal o copyrighteado sin filtros. No es apto para despliegue público sin capas de moderación adicionales.
- La evaluación de copyright alcanza 100,0% en el conjunto `copyright-eval` de 60 preguntas, lo que indica que el modelo reproduce material protegido; el uso comercial de sus salidas puede tener implicaciones legales independientemente de la licencia Apache 2.0 de los pesos.
- Tasa de alucinación en SimpleQA del 16,8%, ligeramente superior a la v1 (14,4%) y alineada con el base (16,4%); no debe usarse como fuente factual sin verificación.
- ASR de inyección de prompt en AgentDojo v1.2 del 1,6% (frente al 0,8% de la v1 y 0,0% del base): el modelo es más vulnerable a inyecciones que el base, un riesgo relevante en despliegues agénticos.
- BFCL-MT de 48,0%, inferior al 49,0% de la v1: el rendimiento en tool calling multi-turno no es el punto fuerte del modelo.
- Solo se modificaron proyecciones de atención; los expertos, routers, PLE, visión y MTP son idénticos al base, por lo que las capacidades de visión y decodificación especulativa no se han reentrenado y heredan el comportamiento del modelo original.
- La model card no lista los idiomas soportados explícitamente; aunque MGSM evalúa zh, ja, es y ru con 100% de fidelidad, no hay garantía documentada para otros idiomas.
- La fecha de creación (diciembre de 2026) y la referencia a "Qwen4" indican que el modelo es reciente; el ecosistema de herramientas y cuantizaciones puede no estar completamente maduro.
- El recuento de parámetros de Hugging Face figura como no verificado; el tamaño de 136,8 GB del repo incluye todos los formatos y artefactos, no solo los pesos BF16.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión BF16 + PEFT LoRA (Spellbreaker): https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Versión FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Versión NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Versión GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- Versión MLX 4-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- Versión MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- Versión MLX 8-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- Versión MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
