# hanzoai/zen7

## Resumen

Zen 7 (denominado `35B-A3B`) es un modelo de lenguaje de arquitectura híbrida Mixture-of-Experts (MoE) desarrollado por Hanzo AI, Inc. en colaboración con Zoo Labs Foundation y la organización Zen LM. El repositorio `hanzoai/zen7` actúa como centro de descubrimiento oficial: los pesos canónicos se publican bajo la organización `zenlm`, mientras que Hanzo AI distribuye sus copias de borde bajo `hanzoai/zen6-*`.

El modelo combina 40 capas con un esquema híbrido 3:1: 30 capas de atención lineal (Gated DeltaNet con estado recurrente constante) y 10 capas de Query-Sparse Attention, todo sobre una autopista de Hyper-Connection de 4 flujos. Emplea 256 expertos enrutados con top-8 más un experto compartido denso, e incorpora PLE en la capa 2. Su ventana de contexto nativa alcanza 1.048.576 tokens, lo que lo sitúa en la categoría de contexto largo.

Es relevante ahora porque apunta a cargas de trabajo de codificación agéntica con soporte nativo de MCP (Model Context Protocol) y tool calling, con alineación de identidad y rechazo calibrada directamente en los pesos, sin adaptadores externos. El repositorio se encuentra en estado de pre-lanzamiento, pendiente de certificación independiente completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas, 3:1 Gated DeltaNet (30 capas de atención lineal con estado recurrente constante) + Query-Sparse Attention (10 capas), Hyper-Connection de 4 flujos, 256 expertos enrutados top-8 + 1 experto compartido denso, PLE en capa 2 |
| Parametros totales | 35B (denominación `35B-A3B`) |
| Parametros activos | ~3B (denominación `A3B`) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | BF16 (maestro, ~113,7 GB), NVFP4, MLX 4-bit, MLX 8-bit, MLX 2-bit AFQ (4 niveles asimétricos OLS-MSE), GGUF ternario `PTQ1_0` (1,75 bpw), `PQ2_0`, PLE-Q4_0, MLX 2-bit ternario empaquetado |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), NVFP4, MLX, GGUF |

## Arquitectura y entrenamiento

El backbone `35B-A3B` consta de 40 capas organizadas en un patrón híbrido 3:1: 30 capas de Gated DeltaNet con atención lineal y estado recurrente constante, seguidas de 10 capas de Query-Sparse Attention, todo montado sobre una autopista Hyper-Connection de 4 flujos. La capa MoE incorpora 256 expertos enrutados con enrutamiento top-8 más un experto compartido denso, y se aplica PLE (Positional Layer Embedding o esquema equivalente denominado `ple_layer_ids=[2]`) en la capa 2. El modelo se acompaña de un sidecar de recurrencia de núcleo de 3 pasadas (`extras/zen7_loop_weights.safetensors`).

La alineación de identidad Zen 7, el conocimiento del ecosistema Hanzo/Lux/Zoo, la neutralidad geopolítica y una alineación de rechazo calibrada están integradas directamente en los pesos, sin adaptadores externos. El autor declara soporte nativo de etiquetas `tool_call` y de ejecución agéntica con arnés mínimo sobre herramientas MCP de Hanzo. Se mencionan formatos QAT-recovered en el esquema de compacidad (formato BF16-teacher), si bien no se detallan cifras concretas de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. El modelo se ejecuta de forma nativa en `hanzo-engine` sobre Apple Silicon Metal, NVIDIA CUDA, AMD ROCm, Vulkan y CPU.

## Capacidades

- Generación de texto en inglés, chino y otros idiomas multilingües.
- Codificación agéntica: variante dedicada Zen 7 Coder (`zen7-coder-35b-a3b-*`) orientada a tareas de programación con arnés mínimo.
- Soporte nativo de tool calling y function calling mediante etiquetas `tool_call`.
- Integración con MCP (HIP-0300) para ejecución de agentes multi-paso.
- Razonamiento agéntico y planificación de varios pasos.
- Contexto largo nativo de 1.048.576 tokens, adecuado para repositorios extensos y documentos largos.
- Variante de ciberseguridad autorizada (Zen 7 Cyber).
- Identidad Zen 7 sin system prompt, con alineación de rechazo calibrada en los pesos.
- Neutralidad geopolítica declarada.
- No se menciona soporte de visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Asistencia de programación en repositorios grandes: con 1.048.576 tokens de contexto nativo, el modelo puede cargar repositorios completos o múltiples ficheros y mantener el estado durante sesiones largas de refactorización y reparación de errores.
- Agentes autónomos con MCP: la integración nativa con herramientas MCP de Hanzo y el soporte de etiquetas `tool_call` permiten construir agujeros orientados a tareas que encadenan búsqueda, edición y ejecución de comandos en un arnés mínimo.
- Automatización de revisión de código en CI/CD: el modelo puede ejecutarse como paso de revisión en pipelines para detectar problemas y proponer parches, aprovechando la variante Coder y su cuantización NVFP4 o MLX para despliegue en clúster o en estaciones locales.
- Atención al usuario técnica multilingüe: el soporte de inglés, chino y multilingüe, junto con el contexto largo, permite gestionar conversaciones multi-turno con historial extenso y documentación técnica adjunta.
- Análisis de documentos extensos y normativa: el contexto de un millón de tokens permite procesar contratos, manuales o documentación regulatoria sin fragmentación en trozos.
- Auditoría de seguridad y AppSec (variante Zen 7 Cyber): revisión de código autorizada, análisis de configuración y generación de informes sobre superficies de ataque en entornos controlados.
- Despliegue en borde y estaciones Apple Silicon: gracias a las variantes MLX 4-bit, 8-bit y 2-bit, y a los GGUF ternarios ultraligeros, puede ejecutarse en portátiles y equipos de marca Apple sin GPU de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica únicamente que el estado es de pre-lanzamiento y que la certificación de 12/12 `hanzo-gate` está pendiente, con `eval_receipts/*.json` y `SHA256SUMS` que se publicarán por repositorio tras la certificación.

## Requisitos de hardware

- VRAM estimada para BF16 maestro: ~113,7 GB (según declaración del autor en la matriz de distribución).
- Variantes cuantizadas: NVFP4, MLX 4-bit, MLX 8-bit, MLX 2-bit AFQ y GGUF ternario de 1,75 bpw permiten reducciones sustanciales; no se ha publicado la VRAM exacta de cada formato en la información disponible.
- GPU recomendadas: no especificadas por el autor; por tamaño del maestro BF16 encaja en configuraciones con A100 80 GB, H100 80 GB o superior. Para cuantizaciones compactas puede operar en GPU de gama alta de consumo como RTX 4090, sin que se haya confirmado explícitamente.
- Apple Silicon: soporte nativo vía MLX (Metal) y variantes específicas `mlx-4bit`, `mlx-8bit`, `mlx-2bit`.
- AMD ROCm, Vulkan y CPU: soportados por `hanzo-engine`.
- Opciones de despliegue: `hanzo-engine` (recomendado por el autor), MLX / `mlx-lm`, GGUF (compatible con `llama.cpp` y formatos tipo Ollama por extensión, aunque este no se menciona explícitamente), y despliegue en clúster con NVFP4.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen 7 (`35B-A3B`) | 35B / ~3B (MoE) | 1.048.576 | Apache-2.0 | Hugging Face (`zenlm` y `hanzoai/zen7`) |
| Zen 6 Nano (2B/4B/9B) | 2B–9B (densos o MoE, no detallado) | no disponible | Apache-2.0 (según licencia del repo) | Hugging Face (`hanzoai/zen6-nano-*`) |
| Zen 7 Coder | 35B / ~3B | 1.048.576 | Apache-2.0 | Hugging Face (`zenlm/zen7-coder-35b-a3b-*`) |
| Zen 7 Cyber | 35B / ~3B | 1.048.576 | Apache-2.0 | Hugging Face (`zenlm/zen7-cyber-35b-a3b-*`) |

No se proporcionan datos de comparación con modelos externos de otros proveedores en la información disponible.

## Limitaciones y advertencias

- Estado de pre-lanzamiento: la certificación completa `hanzo-gate` 12/12 está pendiente; los registros de evaluación y sumas de verificación se publicarán tras la certificación, por lo que las métricas aún no están disponibles.
- Los pesos canónicos no residen en `hanzoai/zen7` sino en la organización `zenlm`; el hub `hanzoai/zen7` es solo un punto de descubrimiento, lo que puede generar confusión sobre qué repositorio descargar.
- Riesgo de alucinación no cuantificado al no haber datos de benchmarks independientes publicados.
- La alineación de identidad, neutralidad geopolítica y rechazo está integrada en los pesos; esto implica un comportamiento de personalidad fijo que puede no ajustarse a todos los casos de uso empresarial sin un system prompt.
- Soporte multilingüe declarado en inglés, chino y multilingüe, sin detalle de la cobertura idiomática real (el castellano no figura explícitamente como idioma soportado, por lo que su calidad no está garantizada).
- Licencia Apache-2.0 permite uso comercial, pero las atribuciones de terceros figuran en `NOTICE` y deben conservarse.
- No se detallan datos de sesgos conocidos ni de tokens de entrenamiento, por lo que no puede evaluarse la exposición a sesgos específicos con la información disponible.

## Enlaces

- Repositorio de descubrimiento: https://huggingface.co/hanzoai/zen7
- Pesos BF16 canónicos: https://huggingface.co/zenlm/zen7-35b-a3b
- NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Coder NVFP4: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Coder MLX 4-bit: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit
- Cyber NVFP4: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Cyber MLX 4-bit: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit
- 2-bit MLX: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-2bit
- Mini GGUF ternario: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Mini ternario->2-bit MLX: https://huggingface.co/zenlm/zen7-mini-35b-a3b-mlx-2bit
- Zen 6 y Zen 6 Nano (Hanzo AI): https://huggingface.co/hanzoai/zen6 · https://huggingface.co/hanzoai/zen6-nano · https://huggingface.co/hanzoai/zen6-nano-2b · https://huggingface.co/hanzoai/zen6-nano-4b · https://huggingface.co/hanzoai/zen6-nano-9b
- Motor de ejecución: https://github.com/hanzoai/engine
- Sitios oficiales: https://hanzo.ai · https://zenlm.io · https://zoo.ngo
- Acceso a Zen 8 (roadmap): https://hanzo.ai/zen8
