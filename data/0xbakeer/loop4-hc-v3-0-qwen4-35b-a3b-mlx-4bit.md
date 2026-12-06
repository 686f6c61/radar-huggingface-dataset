# 0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-MLX-4bit

## Resumen

Loop4-HC v3.0 es un bundle para Apple Silicon que combina los pesos del modelo Qwen4-35B-A3B (en su cuantización MLX de 4 bits, sin modificar) con un sidecar de 34,82 MB en BF16 denominado Loop4-HC v3.0. Este sidecar implementa un mecanismo de recurrencia en profundidad (looped transformer con recurrent-depth y depth-attnres) que se aplica sobre 76 tensores puente distribuidos en las capas 15, 19, 23 y 27 del transformer base. El autor es 0xBakeer y el paquete incluye además un runner propio (`loop4hc-mlx`) verificado en Metal de Apple Silicon.

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal (image-text-to-text) de aproximadamente 56 000 millones de parámetros totales, del que este bundle conserva la arquitectura `qwen4_moe` y la torre de visión sin cuantizar. La innovación del bundle no está en los pesos base, sino en el sidecar: una recurrencia de profundidad de hasta 3 pasadas (T=3) que reutiliza el cómputo de capas intermedias mediante un esquema de caché aislada por pasada (40 + (T-1)*16 capas virtuales, 72 slots de caché a T=3).

Es relevante porque propone un mecanismo de "más razonamiento con menos tokens" (token compression y thinking budget) manteniendo compatibilidad drop-in con `mlx-lm`: el `config.json` conserva el `model_type` original y añade metadatos no rompientes bajo la clave `loop4hc`, de modo que herramientas estándar cargan el checkpoint como un Qwen4-35B-A3B normal. La licencia es Apache-2.0 tanto para los pesos base como para el sidecar y el runner.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`qwen4_moe`, `Qwen4MoeForConditionalGeneration`) con recurrencia de profundidad opcional (looped transformer, depth-attnres) |
| Parámetros totales | 55 964 571 376 (≈56 000 M, según safetensors) |
| Parámetros activos | no disponible (el nombre "35B-A3B" sugiere ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit affine uniforme (`group_size=64`) para los pesos base; routers MoE (`mlp.gate`) y torre de visión sin cuantizar; sidecar en BF16 (34,82 MB) y FP32 (69,64 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), sidecar `loop4hc/*.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con torre de visión (pipeline `image-text-to-text`) y atención QSA con indexer, además de capas Gated DeltaNet según la descripción del runner. Sobre esta arquitectura, el sidecar Loop4-HC v3.0 introduce un mecanismo de recurrencia de profundidad: los tensores puente (`WorkspaceEntry` y `CrossPassMixer`) se aplican en las capas 15, 19, 23 y 27, y un componente `LoopCD-Hidden` gestiona el estado recurrente. Con `num_passes=3` el modelo expone 40 + (T-1)*16 = 72 capas virtuales, cada una con su propia caché KV+indexer y Gated DeltaNet aislada.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO. Lo que sí se documenta es el proceso de integración: los shards base se preservan bit a bit desde `mlx-community/Qwen4-35B-A3B-4bit`, el sidecar nunca se fusiona ni se cuantiza, y los 76 tensores puente se ejecutan internamente en FP32 sobre Metal y se convierten de vuelta al dtype del residual stream. El autor reporta una diferencia máxima de logits de 0.000000 frente a `mlx-lm` estándar a T=1 y T=3 con puertas inicializadas a cero, y una diferencia máxima FP32 de 1.19e-06 frente a la referencia PyTorch en los 76 tensores puente. El runner soporta modo Uniform T=3 y Prompt-Split T=3 (`T_prompt=1` con fork copy-on-write del estado, seguido de `T_gen=3`).

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de recurrencia de profundidad configurable (1, 2 o 3 pasadas).
- Razonamiento matemático: el ejemplo de la model card resuelve ecuaciones lineales y operaciones aritméticas con salida en formato `\boxed{}`.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), heredado de la torre de visión sin cuantizar.
- Conversación multi-turno con plantilla de chat tipo ChatML (`<|im_start|>user ... <|im_end|>`).
- Compatibilidad drop-in con `mlx_lm.generate` mediante el cargador `loop4hc_mlx.load`.
- Soporte de dos modos de inferencia recurrente: Uniform T=3 y Prompt-Split T=3.
- Tool calling / function calling: no disponible en la información.
- Capacidades de agente autónomo: no disponible en la información.
- Capacidades multilingües: no disponible en la información.

## Casos de uso

- Razonamiento matemático y algebraico en local: el runner está pensado para resolver problemas como ecuaciones lineales o aritmética con salida verificable en `\boxed{}`, aprovechando la recurrencia de profundidad para mejorar la precisión sin alargar la cadena de pensamiento.
- Asistente conversacional privado en Mac: al ejecutarse sobre MLX en Apple Silicon con pesos de 4 bits (29,97 GiB), permite desplegar un modelo de ~56 000 M de parámetros en un equipo de sobremesa sin enviar datos a la nube.
- Análisis de documentos con imagen y texto: la torre de visión sin cuantizar permite procesar capturas, diagramas o formularios junto con instrucciones textuales en un mismo prompt.
- Investigación sobre looped transformers: el bundle expone el sidecar y el runner de forma aislada, lo que facilita experimentar con el número de pasadas (`num_passes`) y con `loop_cd_omega` sin reentrenar.
- Evaluación de eficiencia de razonamiento: los materiales del autor incluyen gráficas de "thinking budget" y compresión de tokens, útiles para estudiar la relación entre pasadas de recurrencia y consumo de tokens.
- Prototipado de pipelines multimodales en MLX: al mantener compatibilidad con `mlx-lm`, se puede integrar en scripts existentes y comparar T=1 (paridad exacta con el modelo base) frente a T=3.
- Despliegue en entornos con requisitos de licencia permisiva: Apache-2.0 permite uso comercial sin restricciones adicionales documentadas.

## Benchmarks y rendimiento

La model card referencia cuatro imágenes de evaluación (`benchmark_grid_t1_t2_t3.png`, `vllm_fp8_8suite_grid.png`, `vllm_fp8_thinking_efficiency.png` y `less_thinking_proof.png`) que comparan Loop4-HC v3.0 frente al Qwen4-35B-A3B original en FP8 con vLLM sobre 8 suites, pero los valores numéricos no están incluidos en la información proporcionada.

| Benchmark | Loop4-HC v3.0 | Qwen4-35B-A3B (referencia) |
|---|---|---|
| MMLU | no disponible | no disponible |
| HumanEval | no disponible | no disponible |
| GSM8K | no disponible | no disponible |
| Suites adicionales (8 en total) | no disponible (solo gráficas) | no disponible |

Sí se documentan métricas de fidelidad numérica del runner: diferencia máxima de logits de 0.000000 frente a `mlx-lm` a T=1 y T=3 con puertas a cero, y 1.19e-06 de diferencia FP32 frente a PyTorch en los 76 tensores puente.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 32,3 GB; los pesos base cuantizados a 4 bits suman 29,97 GiB, más el sidecar (34,82 MB en BF16) y overhead de ejecución. Se recomienda un Mac con al menos 36-48 GB de memoria unificada para T=3 con contexto moderado.
- GPU recomendadas: Apple Silicon exclusivamente (Metal). El runner `loop4hc-mlx` está verificado en Metal; no se documenta soporte para CUDA, A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de gama alta (M-series Pro/Max/Ultra) con memoria unificada suficiente; no aplica a GPUs discretas de consumo por la dependencia de MLX.
- Opciones de despliegue: `loop4hc-mlx` (runner incluido), `mlx-lm` (versión main con soporte `qwen4_exp`/`qwen4_moe`), API Python `Loop4HCMlxRunner` y `mlx_lm.generate`. No se menciona vLLM, llama.cpp, Ollama ni TGI para este bundle.
- Latencia y throughput: no disponibles. El aumento de cómputo por pasada es aproximadamente lineal con T (72 capas virtuales a T=3 frente a 40 a T=1), según la fórmula de capas documentada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| Loop4-HC v3.0 Qwen4-35B-A3B (este) | 55 964 M | no disponible | 4-bit MLX + sidecar BF16 | Apache-2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B (base) | ~35B (A3B) | no disponible | FP8 / BF16 | Apache-2.0 (según base) | vLLM, multi-GPU |
| mlx-community/Qwen4-35B-A3B-4bit | ~35B (A3B) | no disponible | 4-bit affine | Apache-2.0 | Apple Silicon (MLX) |
| Loop4-HC v3.0 (sidecar sin cuantizar) | 55 964 M + 76 tensores puente | no disponible | BF16/FP32 sidecar | Apache-2.0 | Apple Silicon (MLX) |

La comparativa se limita a las variantes del propio Qwen4-35B-A3B porque la información no incluye modelos de otros fabricantes con los que contrastar.

## Limitaciones y advertencias

- El bundle está atado a Apple Silicon y a Metal; no hay soporte documentado para CUDA ni para GPUs discretas.
- La recurrencia de profundidad multiplica el cómputo: a T=3 se ejecutan 72 capas virtuales frente a 40 a T=1, con el consiguiente aumento de latencia y consumo de memoria.
- El sidecar se mantiene deliberadamente sin fusionar y sin cuantizar; fusionarlo o cuantizarlo rompería la paridad numérica documentada.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación multilingüe.
- El modelo base es multimodal y puede heredar los sesgos de su dataset de entrenamiento, no documentado en esta ficha.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B original antes de producción.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente.
- Las gráficas de benchmarks no incluyen valores numéricos en la información disponible; no se deben inferir mejoras de rendimiento sin datos verificables.
- La fecha de creación del repo (2026-12-05) y el nombre "Qwen4" no se corresponden con versiones ampliamente verificadas; conviene tratar la procedencia con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-MLX-4bit
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base del sidecar: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B
- Repositorio MLX-LM: https://github.com/ml-explore/mlx-lm
