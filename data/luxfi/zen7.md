# luxfi/zen7

## Resumen

Zen 7 (`35B-A3B`) es una familia de modelos de lenguaje open-weight de tipo Mixture-of-Experts (MoE) híbrido, co-desarrollada por Hanzo AI, Inc. y Zoo Labs Foundation bajo la marca Zen LM. El modelo resuelve el problema de ofrecer capacidades de razonamiento y uso de herramientas propias de un modelo frontera con un coste de inferencia reducido, gracias a una arquitectura que activa solo una fracción de sus parámetros por token (`35B` en el nombre comercial, `56.82B` totales reales) y a un contexto nativo de 1 millón de tokens.

La relevancia del modelo radica en su combinación de arquitectura híbrida (atención lineal Gated DeltaNet más atención dispersa por consultas), entrenamiento en BF16 y un ecosistema de cuantizaciones muy amplio: desde NVFP4 para Blackwell hasta ternario verdadero `PTQ1_0` en GGUF, pasando por MLX para Apple Silicon. Todo ello bajo licencia Apache 2.0 y con soporte nativo de MCP (Model Context Protocol) para flujos agénticos.

El modelo se distribuye desde el repositorio `luxfi/zen7` como hub de descubrimiento, mientras que los pesos canónicos residen en la organización `zenlm/*`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (30 de atención lineal Gated DeltaNet + 10 de Query-Sparse Attention), 4-stream Hyper-Connection, 256 expertos enrutados top-8 + 1 experto compartido denso, Layer-2 PLE (`ple_layer_ids=[2]`), sidecar de recurrencia de 3 pasos |
| Parámetros totales | 56,82B (20,50B Layer-2 PLE + 36,32B núcleo MoE + visión) |
| Parámetros activos | 35B (denominación `35B-A3B`) |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantización | BF16 (maestro), NVFP4 (4,25 bpw), MLX 3/4/6/8-bit, GGUF Q4_K_M y Q8_0, ternario verdadero PTQ1_0 (`{-1,0,+1}·d`, 1,75 bpw) + PLE-Q4_0 en RAM de host |
| Idiomas soportados | Inglés (`en`), chino (`zh`), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 34 shards), NVFP4, MLX, GGUF (incluido PTQ1_0 ternario) |

## Arquitectura y entrenamiento

Zen 7 emplea un backbone de 40 capas con una proporción 3:1 entre capas de atención lineal Gated DeltaNet (30 capas, con estado recurrente constante) y capas de Query-Sparse Attention (10 capas), montadas sobre un "highway" de Hyper-Connection de 4 flujos. El bloque MoE consta de 256 expertos enrutados con selección top-8 más un experto compartido denso. Además, incorpora una capa PLE (Per-Layer Embeddings) en la capa 2 (`ple_layer_ids=[2]`) que representa 20,50B parámetros, y un sidecar opcional de pesos de recurrencia de 3 pasos (`extras/zen7_loop_weights.safetensors`).

Todos los entrenamientos principales de capacidad, alineación, neutralidad, identidad, privacidad, pureza multilingüe y uso de herramientas MCP se realizaron en el maestro canónico de 16 bits BF16 (`zenlm/zen7-35b-a3b`), y las cuantizaciones se derivan posteriormente desde ese maestro. El modelo se ejecuta de forma nativa con `hanzo-engine`, un motor escrito en Rust que cubre NVIDIA CUDA/Blackwell, Apple Silicon Metal, AMD ROCm, Vulkan y CPU. No se han detallado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto, razonamiento y código, heredados del maestro BF16 de 35B activos.
- Soporte nativo de MCP (Model Context Protocol) y de tool calling/función, integrado en el entrenamiento.
- Flujos agénticos de múltiples pasos gracias al contexto nativo de 1M tokens y al sidecar de recurrencia de 3 pasos.
- Capacidad multimodal de visión (incluida en el cómputo total de parámetros).
- Capacidades multilingües para inglés, chino y otros idiomas.
- Variantes especializadas: Zen 7 Coder (agéntico y MCP) y Zen 7 Cyber (seguridad defensiva y AppSec autorizada).
- Ejecución nativa multi-plataforma mediante `hanzo-engine`.

## Casos de uso

- Atención al cliente multi-turno con contexto largo: el modelo gestiona conversaciones e historial extenso gracias a su ventana de 1M tokens sin necesidad de truncado agresivo.
- Agentes de código en pipelines de CI/CD: la variante Zen 7 Coder, con soporte de tool calling y MCP, puede invocarse desde flujos automatizados para análisis de repositorios, generación de parches y ejecución de comandos estructurados.
- Análisis de documentos extensos (contratos, informes técnicos) en inglés y chino: el contexto amplio permite cargar documentos completos sin fragmentación.
- Seguridad defensiva autorizada: la variante Zen 7 Cyber está orientada a tareas de AppSec, revisión de código y triaje de vulnerabilidades en entornos permitidos.
- Despliegue en portátiles o Apple Silicon: la variante MLX 4-bit permite ejecutar el modelo en Mac con memoria unificada moderada, sin recurrir a infraestructura en la nube.
- Despliegue en infraestructura Blackwell: la versión NVFP4 explota las capacidades nativas de cuantización de las GPU Blackwell para reducir el ancho de banda de memoria.
- Ejecución en hardware muy restringido: la variante ternaria PTQ1_0 (`10,35 GB` de núcleo) con PLE en RAM de host permite inferencia con VRAM de GPU muy baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor enlaza a `zenlm.io/benchmarks` y `proofs.hanzo.ai` como fuentes de verificación, pero no se han incluido cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para el maestro BF16: aproximadamente 114 GB en pesos (56,82B parámetros), lo que requiere una GPU de gran memoria o sharding en varios dispositivos.
- VRAM para NVFP4: cuantización a 4,25 bpw, apta para GPU NVIDIA Blackwell con soporte nativo NVFP4.
- VRAM para GGUF Q4_K_M: aproximadamente 35-40 GB según el PLE; alternativa razonable en GPUs de 48 GB.
- VRAM para MLX 4-bit: orientado a Apple Silicon con memoria unificada; requiere un Mac con al menos 64 GB para una ejecución cómoda.
- VRAM para ternario PTQ1_0: `10,35 GB` de núcleo más PLE-Q4_0 en RAM de host (`0 GiB` de VRAM de GPU para el PLE), apto para estaciones de trabajo con GPU consumer.
- Opciones de despliegue: `hanzo-engine` (nativo, Rust, multi-backend), GGUF (compatible con llama.cpp / Ollama), MLX (Apple Silicon) y NVFP4 (Blackwell).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la información proporcionada; los enlaces internos de Zen 7 muestran la propia familia Zen (Zen 1 a Zen 8), pero no cifras que permitan un contraste objetivo con terceiros.

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 (`35B-A3B`) | 56,82B | 35B | 1M | Apache 2.0 | HF + `hanzo-engine` |
| Zen 6 | no disponible | no disponible | no disponible | no disponible | HF (`zenlm/zen6`) |
| Zen 6 Nano | no disponible | no disponible | no disponible | no disponible | HF (`zenlm/zen6-nano-*`) |
| Zen 8 | no disponible | no disponible | no disponible | no disponible | HF (`zenlm/zen8`) |

## Limitaciones y advertencias

- No se han publicado cifras de benchmarks ni de evaluación externa en la información disponible; la verificación del rendimiento real debe consultarse en `zenlm.io/benchmarks` y `proofs.hanzo.ai`.
- No se detalla la composición del dataset ni el procedimiento de alineación (RLHF/DPO), lo que dificulta evaluar sesgos y riesgos de alucinación.
- La cobertura de idiomas oficial es inglés, chino y multilingüe; el rendimiento en castellano no está confirmado explícitamente.
- El contexto de 1M tokens es nativo, pero las variantes cuantizadas (ternario, MLX 4-bit) pueden degradar la calidad frente al maestro BF16; no se han publicado métricas por variante.
- Aunque la licencia es Apache 2.0, la variante Zen 7 Cyber está orientada a seguridad defensiva y AppSec autorizada; el uso ofensivo debe evitarse por política de uso.
- El repositorio `luxfi/zen7` actúa como hub de descubrimiento; los pesos oficiales canónicos residen en `zenlm/*`, por lo que conviene verificar la procedencia de los artefactos.
- El sidecar de recurrencia de 3 pasos es opcional; su omisión puede alterar el comportamiento esperado del modelo.

## Enlaces

- Repositorio de descubrimiento: https://huggingface.co/luxfi/zen7
- Maestro BF16: https://huggingface.co/zenlm/zen7-35b-a3b
- NVFP4 (Blackwell): https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- MLX 3-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- MLX 6-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit
- MLX 8-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Ternario PTQ1_0: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Zen 7 Coder (NVFP4): https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Zen 7 Coder (MLX 4-bit): https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit
- Zen 7 Coder (Loop LoRA): https://huggingface.co/zenlm/zen7-coder-35b-a3b-loop-lora
- Zen 7 Cyber (NVFP4): https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Zen 7 Cyber (MLX 4-bit): https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit
- Zen 7 Cyber (Loop LoRA): https://huggingface.co/zenlm/zen7-cyber-35b-a3b-loop-lora
- Dataset agéntico: https://huggingface.co/datasets/zenlm/zen-agentic-dataset
- Dataset de identidad: https://huggingface.co/datasets/zenlm/zen-identity
- Motor: https://github.com/hanzoai/engine
- Hanzo AI: https://hanzo.ai
- Zoo Labs: https://zoo.ngo
- Zen LM: https://zenlm.io
- Benchmarks: https://zenlm.io/benchmarks
- Witness: https://zenlm.io/witness
- Proofs: https://proofs.hanzo.ai
