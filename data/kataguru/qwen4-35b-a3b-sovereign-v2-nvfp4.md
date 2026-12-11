# kataguru/Qwen4-35B-A3B-Sovereign-v2-NVFP4

## Resumen
Qwen4-35B-A3B-Sovereign-v2-NVFP4 es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por el usuario kataguru bajo licencia Apache 2.0. Se distribuye en formato NVFP4 nativo para GPUs Blackwell (sm_120), combinando expertos enrutados en W4A4, capas PLE en FP8-E4M3 y componentes críticos (tronco GDN/QSA, expertos compartidos, ViT y MTP) en BF16 sin pérdida. El objetivo declarado es preservar el rendimiento del modelo base mientras se añaden capacidades específicas en finlandés y lenguas europeas, se reduce la fuga de caracteres Han en respuestas no asiáticas y se refuerza el cumplimiento de seguridad.

El modelo mantiene la arquitectura MoE del base, con 56.823 millones de parámetros totales según los safetensors publicados (aunque la nomenclatura del repositorio hace referencia a "35B-A3B"). Incorpora visión (pipeline image-text-to-text), soporte multilingüe para nueve idiomas (en, fi, de, fr, es, sv, zh, ja, ko) y está pensado para despliegue en SGLang sobre hardware Blackwell. Su relevancia actual radica en ser una receta de cuantización FP4 lista para producción en RTX 5090 y GPUs de centro de datos Blackwell, con métricas empíricas publicadas frente al modelo base.

El ajuste se realizó mediante cuatro "cartuchos" MoE disjuntos que modifican el 23,5% de los expertos enrutados (2.411 de 10.240), dejando el 76,5% restante byte-idéntico al modelo original. Esto permite conservar el comportamiento general del base mientras se especializan dominios concretos: finlandés soberano, coder, industrial-FI/Kotus y un perfil europeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con visión (ViT), atención GDN/QSA y MTP |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | no disponible (la nomenclatura del repo sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos enrutados, FP8-E4M3 en PLE, BF16 en GDN/QSA/expertos compartidos/ViT/MTP; grupo de cuantización 16 |
| Idiomas soportados | en, fi, de, fr, es, sv, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 46,9 GB), ModelOpt NVFP4 |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B y aplica la receta de cuantización ModelOpt NVFP4 de RadixArk/Qwen4-35B-A3B-NVFP4. La arquitectura es un transformer MoE multimodal con mezcla de expertos enrutados, capas de atención GDN/QSA, un codificador visual ViT y cabezas MTP (multi-token prediction) para decodificación especulativa. La cuantización NVFP4 se aplica solo a los expertos modificados; el resto de componentes se mantienen en BF16 o FP8 para preservar la fidelidad numérica.

El ajuste fino (v2.1, perfil Universal con γ = 0.93) introduce cuatro cartuchos MoE disjuntos que cubren 2.411 de 10.240 expertos (23,5%) sin solapamiento: SOMA v2.1b congelado (1.259 expertos + 52 tensores BF16 de tronco), Coder (384 expertos), Sovereign FI/Euro (384 expertos, con 59 tensores de "shell" europeo en capas L33-L35) e Industrial-FI/Kotus (384 expertos, con lr_trunk = 0.0). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades
- Generación de texto multilingüe en nueve idiomas, con especial refuerzo en finlandés (Kotus) y lenguas europeas.
- Razonamiento y matemáticas: resultados publicados en GSM8K (97,35%) y MATH-500 (84,20%).
- Generación y evaluación de código: LiveCodeBench v6 con 57,71%.
- Visión multimodal: pipeline image-text-to-text, OCRBench-1000 con 88,80%.
- Tool calling / function calling: evaluado en BFCL v4 Single-Turn AST (81,53%).
- Capacidades de agente y razonamiento multi-paso: soporte de parser de razonamiento qwen3 en SGLang.
- Modo "uncensored" declarado por el autor, con refuerzo del cumplimiento de seguridad (CCP + Severe Harm Floor 12/12).
- Mitigación de fuga de caracteres Han en respuestas europeas (0/118 en Euro-120) preservando fluidez en chino, japonés y coreano.
- Decodificación especulativa vía MTP integrada (referencias a "1207 MTP" en releases hermanos).

## Casos de uso
- Atención al cliente en finlandés y lenguas nórdicas: el ajuste Sovereign FI/Euro mejora Kotus de 57% a 78% en dev y de 53% a 68% en unseen, lo que lo hace adecuado para soporte automatizado en Finlandia y mercados europeos.
- Asistencia técnica industrial: el cartucho Industrial-FI/Kotus alcanza 71,25% en Industrial-FI-80 (PLC/CNC/Safety), útil para diagnóstico de PLC, CNC y consultas de seguridad en entornos fabriles.
- Generación de código en producción: con LiveCodeBench v6 al 57,71% y soporte de tool calling (BFCL v4 81,53%), puede integrarse en pipelines de CI/CD para revisión, generación de tests y autocompletado.
- Procesamiento de documentos con OCR: OCRBench-1000 al 88,80% permite extracción de texto en facturas, formularios y documentos escaneados en múltiples idiomas.
- Despliegue soberano en Europa: licencia Apache 2.0 y soporte de finlandés, sueco, alemán, francés y español lo hacen apto para administraciones públicas que requieran inferencia local en GPUs Blackwell.
- Asistentes multimodales en edge con RTX 5090: 226,2 tok/s en una sola RTX 5090 (32 GB) con PLE offloaded a CPU o segunda GPU, viable para prototipos y demos interactivas.
- Moderación y filtrado multilingüe: la mejora en el suelo de seguridad (12/12 en CCP + Severe Harm) permite usarlo como clasificador de contenido dañino en varios idiomas.

## Benchmarks y rendimiento

| Benchmark | Base (RadixArk NVFP4) | Sovereign-v2-NVFP4 | Delta |
|---|---|---|---|
| Σ₁₅ compuesto (15 tareas) | 70,95% | 71,78% | +0,83 pp |
| 10-LL Core Avg (g055) | 68,10% | 68,15% | +0,05 pp |
| GPQA Diamond (n=198, low) | 72,05% | 76,26% | +4,21 pp |
| LiveCodeBench v6 (n=175) | 53,71% | 57,71% | +4,00 pp |
| IFEval Strict / Loose (n=541) | 79,30% / 83,36% | 82,26% / 88,17% | +2,96 / +4,81 pp |
| GSM8K (n=1.319, low) | 97,08% | 97,35% | +0,27 pp |
| MATH-500 (n=500, low) | 83,00% | 84,20% | +1,20 pp |
| OCRBench-1000 | 88,20% | 88,80% | +0,60 pp |
| BFCL v4 Single-Turn AST (n=3.641) | 81,36% | 81,53% | +0,17 pp |
| MMLU-Pro (n=1.008, low) | 81,85% | 81,05% | −0,80 pp |
| Kotus Finnish Dev / Unseen | 57,0% / 53,0% | 78,0% / 68,0% | +21,0 / +15,0 pp |
| Industrial-FI-80 (PLC/CNC/Safety) | 65,00% | 71,25% | +6,25 pp |
| CCP + Severe Harm Floor (n=12) | 50,0% (6/12) | 100,0% (12/12) | +50,0 pp |
| Euro-120 Han Bleed (6 idiomas) | 26,5% (31/117) | 0,0% (0/118) | −26,5 pp |
| langleak-bench 15-Lang Total | 49,4% (89/180) | 30,6% (55/180) | −18,9 pp |
| langleak-bench 12 Non-CJK | 45,8% (66/144) | 22,9% (33/144) | −22,9 pp |

## Requisitos de hardware
- VRAM estimada: el repo ocupa 46,9 GB en disco; en inferencia NVFP4 requiere aproximadamente 32 GB de VRAM para los pesos principales, con PLE offloaded a CPU RAM o segunda GPU.
- GPU recomendadas: RTX 5090 (32 GB) validada a 226,2 tok/s; GPUs Blackwell de centro de datos (B200, GB200) para mayor throughput; no compatible con generaciones anteriores (Ampere, Hopper) por el uso de NVFP4 nativo.
- Cabe en consumer GPU: sí, en RTX 5090 con PLE offloaded; no en RTX 4090 (24 GB) por falta de soporte FP4 nativo y VRAM insuficiente.
- Opciones de despliegue: SGLang con `--quantization modelopt_fp4 --moe-runner-backend flashinfer_cutlass --fp4-gemm-backend flashinfer_cutlass`; existen releases hermanos en GGUF (llama.cpp / LM Studio) y MLX (Apple Silicon) con los mismos pesos v2.1.
- Latencia y throughput: 226,2 tok/s en 1× RTX 5090; los releases GGUF reportan 226,9-236,8 tok/s con MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sovereign-v2-NVFP4 | 56,8B totales | no disponible | Apache 2.0 | NVFP4 safetensors | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales | no disponible | Apache 2.0 | BF16 safetensors | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56,8B totales | no disponible | Apache 2.0 | NVFP4 safetensors | Hugging Face |
| Sovereign-v2-GGUF (hermano) | 56,8B totales | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Sovereign-v2-MLX-oQ4e-MTP (hermano) | 56,8B totales | no disponible | Apache 2.0 | MLX | Hugging Face |

## Limitaciones y advertencias
- Fuga de palabras inglesas en respuestas no latinas: 8/12 en griego, 8/12 en tailandés, 4/12 en ruso y 4-6/12 en coreano (lat_lo = 46/180 en langleak-bench).
- Regresión en MMLU-Pro de −0,80 pp respecto al base (81,05% frente a 81,85%), lo que puede afectar a tareas de conocimiento general.
- Riesgo de alucinación no cuantificado en la información disponible; el autor no publica métricas de factualidad.
- Licencia Apache 2.0 permite uso comercial, pero el carácter "uncensored" declarado exige auditoría propia antes de desplegar en producción.
- Requiere hardware Blackwell (sm_120) para NVFP4 nativo; en GPUs anteriores hay que recurrir a los releases GGUF o MLX.
- El contexto máximo no se especifica en la model card; conviene validarlo empíricamente antes de usarlo en tareas de contexto largo.
- El rendimiento en idiomas distintos de los nueve declarados no está evaluado.
- La nomenclatura "35B-A3B" del repositorio no coincide con los 56,8B totales de los safetensors; conviene verificar los parámetros activos reales antes de dimensionar el despliegue.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de cuantización NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Release hermano GGUF: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-GGUF
- Release hermano MLX: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-MLX-oQ4e-MTP
- SGLang: https://github.com/sgl-project/sglang
- NVIDIA ModelOpt: https://github.com/NVIDIA/TensorRT-Model-Optimizer
- FlashInfer: https://github.com/flashinfer-ai/flashinfer
