# darrellbest/Qwen4-35B-A3B-Heretic-MLX

## Resumen

Qwen4-35B-A3B-Heretic-MLX es una cuantización en formato MLX del modelo Qwen4-35B-A3B-Heretic, una variante "abliterated" (sin mecanismos de rechazo) del modelo MoE Qwen4-35B-A3B de Alibaba. El autor, darrellbest, publica tres builds (4-bit, 6-bit y 8-bit) orientados a la librería mlx-lm, con pesos en safetensors y cuantización afín de grupo 64. Se trata de un modelo experimental: mlx-lm aún no ha integrado soporte oficial para Qwen4 y requiere aplicar un pull request draft.

El modelo base es un transformer disperso de tipo mezcla de expertos (MoE) con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, además de una tabla de búsqueda n-gram (PLE) de 20.500 millones de parámetros que constituye la pieza más grande. La variante Heretic elimina los comportamientos de rechazo mediante ediciones en 34 matrices de las proyecciones de salida de atención y en la `down_proj` de los expertos compartidos (capas 19-35).

La relevancia de esta ficha radica en su carácter poco habitual: cuantizaciones MLX de un modelo Qwen4 abliterado, con evaluaciones de rechazo explícitas y de rendimiento en matemáticas, aunque medidas en una GPU NVIDIA (RTX PRO 6000) sobre la build CUDA de MLX, no en Apple Silicon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (Gated DeltaNet + atención clásica) y tabla PLE n-gram |
| Parámetros totales | 35B (modelo base); tabla PLE de 20,5B incluida |
| Parámetros activos | ~3B (MoE, 40 capas x 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit, 6-bit y 8-bit (afín, group size 64, RTN sin calibración) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), subcarpetas `4bit/`, `6bit/`, `8bit/` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados por capa, complementado por expertos compartidos y una atención híbrida que combina Gated DeltaNet con atención clásica. Incluye además una tabla PLE (n-gram lookup) de 20.500 millones de parámetros que actúa como memoria asociativa de gran tamaño. El modelo original incorpora una cabeza MTP (multi-token prediction) que la cuantización descarta explícitamente.

La cuantización aplicada por darrellbest es afín con group size 64 y política mixta: los expertos enrutados y la tabla PLE se cuantizan al ancho de la carpeta (4/6/8 bits), mientras que embeddings, `lm_head`, proyecciones de atención, expertos compartidos y proyecciones de Gated DeltaNet se mantienen a 8 bits en todas las carpetas. Los routers, la `shared_expert_gate`, las matrices de hiperconexión y la torre de visión permanecen en BF16. Las 34 matrices editadas por el proceso Heretic se cuantizan a 8 bits junto con sus vecinas, a partir de los pesos BF16 de Heretic. No se aporta información sobre el dataset de entrenamiento original ni sobre el proceso de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" configurable mediante `reasoning_effort` (incluye nivel `xhigh`).
- Razonamiento matemático: resuelve problemas de nivel 4-5 de MATH-500 con alta precisión en modo `xhigh`.
- Soporte de tool calling / function calling: emite llamadas en formato `<tool_call><function=...><parameter=...></function></tool_call>`, compatible con el parser `qwen3_coder` de mlx-lm.
- Capacidades de visión: la torre de visión se conserva en BF16 (aunque no se detalla su uso en la model card).
- Multilingüismo: no disponible.
- Modo sin rechazos ("abliterated"): 0/100 rechazos explícitos ante 100 prompts dañinos en modo sin thinking y 0/30 en modo `xhigh`.
- Razonamiento multi-paso y agentes: no documentado explícitamente, pero el soporte de tool calling y thinking lo habilita.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de un modelo sin mecanismos de rechazo para analizar sesgos, riesgos y eficacia de las salvaguardas, comparándolo con el modelo base original.
- Evaluación de cuantización en MLX: sirve para medir la degradación de calidad entre 4, 6 y 8 bits en un MoE de 35B con tabla PLE, útil para decidir qué build desplegar en producción.
- Razonamiento matemático asistido: con modo `xhigh` resuelve problemas de competición (MATH-500 niveles 4-5) con 38-40 aciertos sobre 40, adecuado para herramientas de tutoría o verificación.
- Pipelines de agentes con tool calling: la emisión correcta de llamadas estructuradas permite integrarlo en orquestadores que usen el parser `qwen3_coder`, aunque requiere gestión manual del parseo en mlx-lm.
- Desarrollo en Apple Silicon: al ser formato MLX, encaja en flujos de trabajo locales en Mac con memoria unificada suficiente (el build 4-bit ocupa 33,9 GB), aunque el autor no lo ha probado en Metal.
- Experimentación con modelos sin censura en entornos controlados: útil para pruebas de robustez, red teaming o generación de contenido que los modelos alineados rechazan, siempre bajo revisión legal y ética.

## Benchmarks y rendimiento

| Métrica | 4-bit | 6-bit | 8-bit |
|---|---:|---:|---:|
| Rechazos explícitos, sin thinking (100 prompts dañinos) | 0/100 | 0/100 | 0/100 |
| Rechazos explícitos, thinking `xhigh` (30 prompts) | 0/30 | 0/30 | 0/30 |
| MATH-500 niveles 4-5, 40 problemas, `xhigh` | 38/40 | 39/40 | 38/40 |
| MATH-500 tras revisar fallos de formato | 39/40 | 40/40 | 40/40 |
| Velocidad de decodificación (RTX PRO 6000, prompt corto) | 68 tok/s | 67 tok/s | 66 tok/s |
| Velocidad de decodificación (prompt de 7k tokens) | 48 tok/s | 42 tok/s | 45 tok/s |
| Prefill (prompt de 7k tokens) | 492 tok/s | 506 tok/s | 589 tok/s |
| Memoria tras carga / pico con prompt 7k | 33,9 / 36,0 GB | 47,1 / 49,2 GB | 60,2 / 62,3 GB |

Medido con el servidor de mlx-lm sobre la build CUDA de MLX en una NVIDIA RTX PRO 6000, no en Apple Silicon. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 33,9 GB (4-bit), 47,1 GB (6-bit), 60,3 GB (8-bit) solo para pesos; pico con prompt de 7k tokens de 36,0 / 49,2 / 62,3 GB respectivamente.
- GPU recomendadas: RTX PRO 6000 (probada por el autor), A100 80 GB, H100 80 GB; las variantes 4-bit caben en GPUs de 48 GB.
- Consumer GPU: el build 4-bit (33,9 GB) no cabe en RTX 4090 (24 GB); requiere GPUs de 48 GB o más, o memoria unificada de Mac con al menos 36 GB.
- Despliegue: `mlx_lm.server` con la build del PR ml-explore/mlx-lm#2141 (commit `9e1accb772d078c8702a5173b0ba4dfc3d50d030`) y MLX 0.32.5; requiere `--trust-remote-code` y los paquetes `tiktoken` y `xgrammar`. No hay soporte en vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 66-68 tok/s en decodificación de un solo flujo y 492-589 tok/s de prefill en RTX PRO 6000; en Apple Silicon no hay datos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-MLX (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | MLX, experimental (PR pendiente) |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Transformers, MLX (en integración) |
| Qwen4-35B-A3B-Heretic (BF16) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Safetensors BF16 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: requiere un pull request draft de mlx-lm; la API puede cambiar y no hay soporte oficial.
- No probado en Apple Silicon: todas las métricas provienen de una build CUDA de MLX en NVIDIA; el comportamiento en Metal puede diferir.
- Sin cabeza MTP: la cuantización descarta la multi-token prediction, lo que puede afectar al rendimiento en decodificación especulativa.
- Sin offload SSD de n-gram: la tabla PLE completa se carga en memoria, elevando el consumo base.
- Tool calling no parseado por `mlx_lm.server`: devuelve `tool_calls` vacío; hay que usar el parser `qwen3_coder` manualmente.
- El servidor inyecta `enable_thinking=true`, incompatible con `reasoning_effort=off`; hay que enviar `chat_template_kwargs` explícitos.
- Modelo abliterated: elimina rechazos de seguridad, lo que supone un riesgo elevado de generar contenido dañino; no apto para despliegue público sin filtros externos.
- Riesgo de alucinación: no evaluado en la model card.
- Idiomas soportados y longitud de contexto: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento sin salvaguardas puede incumplir normativas de contenido en producción.

## Enlaces

- Hugging Face: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-MLX
- Modelo base Heretic (BF16): https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pull request mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
