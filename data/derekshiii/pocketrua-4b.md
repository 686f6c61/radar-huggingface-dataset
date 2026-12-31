# Derekshiii/PocketRUA-4B

## Resumen

PocketRUA-4B es un checkpoint de tipo Robot-Use Agent (RUA) obtenido mediante fine-tuning de Qwen/Qwen3.5-4B (clase `Qwen3_5ForConditionalGeneration`) por el autor Derekshiii. El modelo combina percepción visual 3D y "código como acción" dentro del framework `rua_harness`, derivado de Fast-RUA (arXiv:2612.06021), para resolver tareas robóticas de manipulación mediante generación de código ejecutable en lugar de acciones de bajo nivel.

El entrenamiento se realizó en dos fases sobre 2 × RTX 4090 (48 GiB): una fase de SFT de razonamiento-acción sobre un subconjunto de hasta 32.768 tokens de Fast-RUA-SFT-Action-Reasoning, y una fase posterior de RL con GRPO (50 pasos, 46,29 GPU-h) orientada a evitar el olvido de capacidades previas. Con 4.539.265.536 parámetros en pesos (dp/bfloat16), el modelo ocupa 9,75 GB en `model.safetensors` (repo de 9,8 GB).

Es relevante porque demuestra que un VLM de 4B puede alcanzar el 81,03 % en el benchmark LIBERO-PRO (780 episodios) y el 82,50 % en LIBERO estándar held-out (400 episodios) entrenando únicamente con hardware de consumo (2 × RTX 4090). El modelo se publica bajo licencia Apache-2.0 y está orientado a despliegue en pipelines de robótica simulada (MuJoCo/LIBERO) con tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) `Qwen3_5ForConditionalGeneration`, bf16 con módulos `visual` y `A_log` en fp32 |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens de prompt (`MAX_PROMPT=16384`); hasta 65.536 tokens de respuesta/respuesta acumulada (`MAX_RESPONSE=65536`, límite de entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en safetensors bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 9,75 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` (`Qwen3_5ForConditionalGeneration`), un VLM multimodal con torre de visión y decodificador de texto. Los módulos `visual` y `A_log` se mantienen en fp32 mientras el resto de pesos se almacena en bf16. La inferencia se realiza en modo "no-thinking" (`enable_thinking=false`) con un bucle nativo de tool-calling (`N=1`), contexto estrictamente `append_only` y sin kernels personalizados (`kernels=null`).

El entrenamiento en dos fases se documenta así:
- **Fase 1 (Action-Reasoning SFT):** subconjunto de hasta 32.768 tokens de `Fast-RUA-SFT-Action-Reasoning`, con codificador visual congelado, `enable_thinking=False`, pérdida CE solo sobre tokens de asistente y un schedule de dos épocas con optimizador nuevo. Resultados intermedios: LIBERO-400 76,75 % y PRO-780 75,38 %.
- **Fase 2 (Anti-Forgetting Suite-Balanced Clean-RL, WT-9), 50 pasos GRPO**: 46,29 GPU-h de RTX 4090 (23,14 h × 2 GPU), `suite_min_share=0,15`, `low_var_kl β=0,001`, LR coseno de 2,5e-6 a 5e-7, cap de 65.536 tokens. El entrenamiento se ajustó en 251 GiB de RAM de host (pico 197,45 GiB), sin OOM, con `parse_failure = 0,0` y `aborted = 0,0`, usando `StreamedAdamW(bf16)` con doble buffer (1 GiB × 2) y pesos de referencia en bf16.

## Capacidades

- Razonamiento y ejecución de tareas robóticas mediante "código como acción" (el modelo emite código que `rua_harness` ejecuta en el entorno de simulación).
- Percepción visual 3D a partir de estados de MuJoCo/LIBERO (entrada image-text-to-text).
- Tool calling nativo en bucle multi-paso (`rua_harness`), con contexto `append_only` y `MAX_PROMPT=16.384`, `MAX_RESPONSE=65.536`.
- Razonamiento multi-turno orientado a agentes (mean chunks por episodio: 8,93 en PRO-780, 8,74 en LIBERO-400).
- Resolución de las cuatro familias de tareas de LIBERO: Spatial, Object, Goal y Long (LIBERO-10).
- Generalización a variantes de distribución (LIBERO-PRO: división Swap, Object, Lan, Task).
- Capacidades multilingües: no disponible en la model card.
- Capacidades de generación de texto libre/chat general: no documentadas en la model card (el checkpoint está orientado a agente robótico).

## Casos de uso

- **Evaluación de manipulación en LIBERO (simulación MuJoCo):** servir como policy RUA con `rua_harness` + SAM3 para reproducir los resultados publicados (81,03 % en PRO-780, 82,50 % en LIBERO-400) y validar métodos de generalización.
- **Benchmarking de agentes robóticos:** usar el modelo como baseline fuerte de 4B en comparaciones McNemar contra PocketRUA-2B, PocketRUA-0.8B o Fast-RUA-4B-SFT para nueva investigación en RL con GRPO.
- **Generación de código-controlador en entornos simulados:** el bucle tool-calling emite código ejecutable a partir de percepciones 3D, útil para prototipar pipelines de "code-as-action" en robótica simulada.
- **Investigación sobre anti-olvido en RL:** el checkpoint ilustra el impacto de una fase Clean-RL con `suite_min_share=0,15` sobre el rendimiento mantenido en LIBERO-400/PRO-780, y es reutilizable como referencia en experimentos de RL multimodal.
- **Despliegue experimental en hardware de consumo:** gracias a 4B parámetros y 9,75 GB en safetensors, permite levantar el stack de agente (con cuantización adicional, no disponible en la card) en 1–2 RTX 4090 para pruebas de laboratorio.
- **Reproducción y desarrollo de `rua_harness`:** el modelo acompaña al repositorio PocketRUA (incluye `REPRODUCE.md`), utilizado para reproducir entrenamiento e inferencia de la familia PocketRUA.
- **Análisis de comportamiento de agentes por suite:** con métricas desagregadas por suite (Spatial 87,37 %, Object 93,00 %, Goal 83,50 %, Long 59,47 %) es útil para investigar fallos específicos en tareas de horizonte largo.

## Benchmarks y rendimiento

Resultados publicados sobre **LIBERO-PRO (780 episodios, trial_id 45–49, cero fuga frente a los estados de entrenamiento)**:

| Overall (780) | Swap (200) | Object (195) | Lan (200) | Task (185) | Mean chunks/ep |
|---:|---:|---:|---:|---:|---:|
| 81,03 % (632/780) | 77,00 % (154/200) | 80,00 % (156/195) | 86,00 % (172/200) | 81,08 % (150/185) | 8,93 |

Por suite base en PRO-780: Spatial 87,37 % (166/190) · Object 93,00 % (186/200) · Goal 83,50 % (167/200) · Long (LIBERO-10) 59,47 % (113/190).

Comparaciones McNemar exactas pareadas en PRO-780:

| Modelo | PRO-780 | Delta vs. PocketRUA-4B | p-valor |
|---|---:|---:|---:|
| PocketRUA-4B (este modelo) | 81,03 % | — | — |
| PocketRUA-2B | 73,08 % | +7,95 pp (+107/−45) | 5,29e-07 |
| 4B Recipe-B SFT (ep2) | 75,38 % | +5,64 pp (+93/−49) | 2,78e-04 |
| Fast-RUA-4B-SFT | 63,33 % | +17,69 pp (+179/−41) | 9,38e-22 |
| PocketRUA-0.8B | 65,77 % | +15,26 pp (+157/−38) | 2,21e-18 |

Resultados sobre **LIBERO estándar held-out (400 episodios, trial_id 40–49)**:

| Average | Spatial | Object | Goal | Long | Mean chunks/ep |
|---:|---:|---:|---:|---:|---:|
| 82,50 % (330/400) | 89,0 % (89/100) | 98,0 % (98/100) | 84,0 % (84/100) | 59,0 % (59/100) | 8,74 |

Se indica que la evaluación completa de 2.000 episodios (RUA Leaderboard, con estados de MuJoCo) está en curso y pendiente de validación.

## Requisitos de hardware

- **Tamaño de pesos:** 4.539.265.536 parámetros · `model.safetensors` de 9,75 GB (repo 9,8 GB).
- **VRAM estimada (no confirmada explícitamente en la card):** ~10–11 GB en bf16 solo para pesos; con activaciones y `MAX_RESPONSE=65.536` el presupuesto de memoria de prompt/decodificación es significativo, pero la card no publica la VRAM exacta de inferencia. Con cuantización 8/4 bits (no distribuida en el repo) podría ajustarse por debajo de ~8 GB y ~5–6 GB, respectivamente.
- **Entrenamiento (datos de la card):** 2 × RTX 4090 (48 GiB combinados) para la RL con GRPO durante 46,29 GPU-h; RAM de host 251 GiB (pico 197,45 GiB) con `StreamedAdamW(bf16)`.
- **GPU recomendadas:** RTX 4090 (y 1 o 2 tarjetas de 24 GiB) para el entorno de entrenamiento/evaluación; A100/H100 para eliminación del overhead de streaming y mayor throughput de contexto.
- **Despliegue:** la card apunta a `rua_harness` (no a vLLM/llama.cpp/Ollama/TGI). No se documenta integración ni formato GGUF.
- **Latencia y throughput:** no disponible (solo se publican pasos y tiempo total de entrenamiento, así como `mean chunks/ep`, sin tokens/s de inferencia).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PRO-780 | LIBERO-400 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| **PocketRUA-4B** | 4.539 M | 16.384 prompt / 65.536 respuesta | 81,03 % | 82,50 % | Apache-2.0 | HF + ModelScope |
| PocketRUA-2B | no disponible en la card | no disponible | 73,08 % | no disponible | no disponible | HF |
| PocketRUA-0.8B | no disponible en la card | no disponible | 65,77 % | no disponible | no disponible | HF |
| Fast-RUA-4B-SFT | no disponible en la card | no disponible | 63,33 % | no disponible | no disponible | repo Fast-RUA |

Base de partida: Qwen/Qwen3.5-4B (VLM generalista). No se publican comparativas frente a otros VLM contemporáneos de 4B fuera de la familia RUA.

## Limitaciones y advertencias

- Evaluación limitada a simulación: los benchmarks (LIBERO-400, PRO-780) se ejecutan sobre MuJoCo replay states; no hay validación física demostrada.
- Ventana de prompt efectiva de 16.384 tokens, lo que restringe trayectorias o historiales extensos pese al cap de 65.536 tokens de respuesta.
- Rendimiento notablemente inferior en tareas Long (LIBERO-10: 59,47 % en PRO-780 y 59,0 % en LIBERO-400) frente a Object (93–98 %) o Spatial (87–89 %), lo que sugiere dificultad en horizontes largos.
- Resultados intermediarios (SFT ep2) sobre PRO-780 son 75,38 %; la ganancia de RL depende de recetas concretas (GRPO, `suite_min_share=0,15`, `low_var_kl`), no replicadas fuera del repo.
- La model card no informa de idiomas soportados ni de capacidades de chat generales; no se recomienda para tareas fuera de RUA sin evaluación adicional.
- Riesgo de alucinación de código o de acciones no ejecutables: la card no informa de tasas de fallo en producción (`parse_failure=0,0` es solo del entrenamiento), y la robustez fuera de LIBERO/Fast-RUA no está medida.
- Sesgos: no documentados en la card; al derivar de Qwen3.5-4B hereda los sesgos del base model (no evaluados aquí).
- Licencia Apache-2.0 permite uso comercial sin restricciones declaradas, pero la dependencia de `rua_harness`, SAM3 y LIBERO-PRO debe revisarse por sus licencias propias.
- Repo con 0 descargas y 0 likes en el momento de la consulta: estado experimental temprano; la evaluación completa de 2.000 episodios aún está en curso según la card.
- Verificación de integridad obligatoria (`sha256sum -c SHA256SUMS`); SHA-256 del `model.safetensors` publicado.

## Enlaces

- Hugging Face: https://huggingface.co/Derekshiii/PocketRUA-4B
- ModelScope: https://www.modelscope.cn/models/derekShi/PocketRUA-4B
- Repositorio de código: https://github.com/derekshiii/PocketRUA
- Modelo base: Qwen/Qwen3.5-4B (no disponible URL exacta en la información proporcionada)
- Paper Fast-RUA: https://arxiv.org/abs/2612.06021
- Repositorio Fast-RUA: https://github.com/roboterax/Fast-RUA (referenciado en la card)
- PocketRUA-0.8B: https://huggingface.co/Derekshiii/PocketRUA-0.8B
- PocketRUA-2B: https://huggingface.co/Derekshiii/PocketRUA-2B
