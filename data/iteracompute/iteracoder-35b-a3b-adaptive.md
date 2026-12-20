# IteraCompute/IteraCoder-35B-A3B-Adaptive

## Resumen

IteraCoder-35B-A3B-Adaptive es un modelo MoE disperso de 35.951.822.704 parámetros totales (unos 3B activos por token) desarrollado por IteraCompute como ajuste fino del base Qwen/Qwen3.6-35B-A3B. Está orientado a ingeniería de software agéntica, tool calling determinista en XML y control adaptativo del presupuesto de razonamiento. El problema que aborda es el "overthinking tax" de los modelos MoE de razonamiento frontier: en harnesses de agentes de código, llamadas simples a herramientas o parches Python acotados quedan atrapadas en bucles de razonamiento de 500 a 768 tokens sin cerrar la etiqueta think a tiempo.

El modelo se publica en tres variantes (BF16 nativo, FP8 y GGUF) y se entrenó con un pipeline de post-entrenamiento en tres fases completamente en BF16 nativo sobre una NVIDIA RTX PRO 6000 Blackwell de 96 GB: rsLoRA+ SFT, ORPO monolítico y GRPO-RLVR online con recompensas verificables de ejecución. La arquitectura es híbrida: atención densa en el módulo de lenguaje combinada con Hybrid Gated-DeltaNet y capas MoE con 256 expertos enrutados por capa, más un codificador de visión y cabezas de Multi-Token Prediction (MTP), ambos preservados bit a bit.

Su relevancia actual radica en que demuestra un ajuste quirúrgico de bajo rango (19.169.280 parámetros entrenables, el 0,0546% del total) que no toca los 256 expertos enrutados ni el codificador de visión, manteniendo la precisión de referencia del modelo base mientras mejora el comportamiento agéntico en tareas verificables. La licencia Apache 2.0 y el soporte de vLLM y SGLang lo hacen directamente desplegable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso híbrido (atención densa + Hybrid Gated-DeltaNet + MoE con 256 expertos enrutados por capa + codificador de visión + MTP) |
| Parametros totales | 35.951.822.704 (~35,95B) |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo, FP8 (bloques 128x128, E4M3) y GGUF Q4_K_M / Q6_K |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (26 shards en BF16, 66,97 GiB), FP8 (35,67 GiB), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un MoE disperso de 35B totales con ~3B activos por token. La arquitectura combina atención densa en el módulo de lenguaje con capas Hybrid Gated-DeltaNet (proyecciones `in_proj_qkv`, `in_proj_z`, `out_proj` y compuertas recurrentes `in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`) y capas MoE con 256 expertos enrutados. Además incorpora un codificador de visión (333 tensores) y 19 tensores de Multi-Token Prediction (MTP).

El post-entrenamiento se ejecutó en tres fases en BF16 nativo (`load_in_4bit=False`) sobre una RTX PRO 6000 Blackwell de 96 GB (pico de 68,09 GiB), con un adaptador rsLoRA+ (`r=16`, `alpha=16`, escalado efectivo 4,0, LoRA+ con LR de matriz B a 4,0x) que solo apunta a 250 proyecciones lineales densas de atención, Gated-DeltaNet y `mlp.shared_expert`, totalizando 19.169.280 parámetros entrenables (0,0546%). Los 256 expertos enrutados, routers, compuertas recurrentes DeltaNet, el codificador de visión y los tensores MTP permanecen intactos y bit-exactos.

La fase 1 (SFT con rsLoRA+) y la fase 2 (ORPO monolítico) entrenaron trayectorias de razonamiento bimodales rápido/profundo sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO (1.199 ventanas SFT y 505 pares ORPO contrastivos), alcanzando un 97,5% de precisión de preferencia ORPO y un margen de log-odds de +2,2589. La fase 3 (GRPO-RLVR online) ejecutó rollouts en grupo (G=4) sobre un pool de tareas estrictamente disjunto del set de evaluación, con ejecución en subproceso de pruebas unitarias Python, validación estructurada de tool calls XML, verificadores algorítmicos exactos y regularización KL mediante `disable_adapter()` sin VRAM extra (KL media de 0,00065), elevando la recompensa verificable online de 0,4125 a 0,4636. El merge final se hizo en FP32 con escalado rsLoRA exacto (`alpha / sqrt(r)`) sobre los 250 tensores objetivo, copiando byte a byte los 333 tensores de visión, los 19 de MTP y los 443 restantes de lenguaje y expertos desde el commit upstream `345d467b`.

## Capacidades

- Generación de texto y razonamiento en modo adaptativo (fast/deep thinking), con control del presupuesto de tokens de razonamiento para evitar bucles excesivos.
- Generación y edición de código en Python, con verificación mediante ejecución real de pruebas unitarias.
- Tool calling determinista en XML estructurado, validado en el propio pipeline de entrenamiento.
- Soporte de agentes y razonamiento multi-paso en harnesses de código.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, codificador de visión preservado bit a bit).
- Multilingüe limitado a inglés y chino.
- Modo de razonamiento adaptativo con etiquetas think controladas por presupuesto.
- Compatible con vLLM y SGLang para servicio de alto rendimiento.

## Casos de uso

- Agentes de código en producción: el modelo puede ejecutar bucles de edición-verificación con tool calling XML determinista y cerrar la etiqueta think dentro de un presupuesto acotado, lo que evita las paradas por overthinking en harnesses agénticos.
- Generación de parches Python verificables: su entrenamiento con GRPO-RLVR sobre pruebas unitarias reales lo hace adecuado para pipelines de CI/CD donde cada propuesta debe pasar tests antes de integrarse.
- Asistentes de escritorio locales: la variante GGUF Q4_K_M (20,25 GiB) corre en una RTX 4090 o 5090 de 24-32 GB con 3B activos por token, ofreciendo un agente de código local con latencia manejable.
- Servicio de alto rendimiento en producción: la variante FP8 (35,67 GiB, SQNR 31,55 dB) se despliega en una L40S, RTX 6000 Ada o H100 vía vLLM o SGLang con Tensor Cores FP8 nativos.
- Atención al cliente técnica con contexto de código: el pipeline image-text-to-text permite adjuntar capturas de errores o diagramas junto con el código para diagnóstico asistido.
- Análisis de repositorios y refactorización guiada: el soporte de agentes multi-paso y tool calling permite encadenar búsquedas, lecturas y ediciones sobre un código base en inglés o chino.
- Evaluación de modelos y post-entrenamiento downstream: la variante BF16 de referencia (66,97 GiB) sirve como base para ajustes adicionales o cuantizaciones personalizadas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Pass@1 gain (IteraCoder-36-Deterministic-Eval-v1) | +16,7 pp (52,8%) |
| ORPO preference accuracy | 97,5% |
| ORPO log-odds margin | +2,2589 |
| GRPO-RLVR recompensa online (primera mitad) | 0,4125 |
| GRPO-RLVR recompensa online (segunda mitad) | 0,4636 |
| KL media en RLVR | 0,00065 |
| SQNR FP8 vs BF16 | 31,55 dB |

La evaluación se realizó en BF16 nativo con `do_sample=False` y `max_new_tokens=768` sobre 36 tareas deterministas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~67 GiB en BF16 nativo (26 shards), ~35,7 GiB en FP8, 20,25 GiB en GGUF Q4_K_M y 27,20 GiB en GGUF Q6_K.
- GPU recomendadas: H100, A100 80 GB o RTX PRO 6000 para BF16; L40S, RTX 6000 Ada o H100 para FP8; RTX 4090 o 5090 (24-32 GB) para GGUF Q4_K_M/Q6_K.
- Cabe en GPU de consumo: sí, en RTX 4090 o 5090 con cuantización GGUF Q4_K_M; también en Apple Silicon de 32-48 GB.
- Opciones de despliegue: vLLM, SGLang y Transformers para BF16/FP8; Ollama, LM Studio y llama.cpp para GGUF.
- Latencia y throughput: no disponible; el modelo activa ~3B parámetros por token, lo que reduce el coste de cómputo frente a un denso de 35B, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-35B-A3B-Adaptive | 35,95B | ~3B | no disponible | Apache 2.0 | BF16, FP8, GGUF |
| Qwen/Qwen3.6-35B-A3B (base) | 35B | 3B | no disponible | no disponible en la información | safetensors |
| IteraCoder-0.8B / 2B / 4B / 9B / 27B (familia) | 0,8B-27B | no disponible | no disponible | Apache 2.0 | colección HF |

La comparativa principal es con el modelo base Qwen/Qwen3.6-35B-A3B, del que hereda arquitectura y pesos no ajustados, con la diferencia de que IteraCoder añade el pipeline de post-entrenamiento adaptativo y las variantes cuantizadas. No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente a los modelos de razonamiento; el control de presupuesto de pensamiento mitiga bucles, pero no elimina errores factuales.
- El dataset de entrenamiento es pequeño (1.199 ventanas SFT y 505 pares ORPO), lo que puede limitar la generalización fuera de los dominios de código y agentes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.6-35B-A3B tiene su propia licencia que conviene verificar antes de producción.
- La longitud de contexto no está documentada en la información disponible; no debe asumirse un valor concreto.
- Los benchmarks publicados son propietarios (IteraCoder-36-Deterministic-Eval-v1) y no comparables directamente con suites estándar como MMLU o HumanEval.
- El modelo tiene 1 descarga y 0 likes en el Hub en el momento de la ficha, lo que indica una adopción aún muy temprana y poca validación comunitaria.
- La preservación bit a bit de los expertos y del codificador de visión implica que las capacidades multimodales y de razonamiento general dependen íntegramente del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-35B-A3B-Adaptive
- Variante FP8: https://huggingface.co/IteraCompute/IteraCoder-35B-A3B-Adaptive-FP8
- Variante GGUF: https://huggingface.co/IteraCompute/IteraCoder-35B-A3B-Adaptive-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Colección de la familia: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Sitio del autor: https://iteracompute.com/models/
- Harness de escritorio: https://iteracompute.com/harness/
