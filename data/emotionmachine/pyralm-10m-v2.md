# EmotionMachine/PyraLM-10M-v2

## Resumen

PyraLM-10M-v2 es un modelo de lenguaje causal en inglés de 9.974.350 parámetros (por debajo de los 10M) desarrollado por EmotionMachine y entrenado desde cero con la arquitectura propietaria PyraLMNext. Se trata de un transformer denso decoder-only de 12 capas con SwiGLU, atención con GQA, Partial RoPE y una serie de mecanismos de mezcla residual y local (Token Smear, Block Attention Residuals, Layer-0 Value Residual y convoluciones depthwise Canon A/C). Su tokenizer es un BPE a nivel de byte con vocabulario de 5.120 tokens.

El modelo está pensado como un SLM (small language model) de referencia para investigación y experimentación en el rango sub-10M, no como un asistente de propósito general. Su relevancia actual radica en que el autor declara el primer puesto en la categoría "under 10M" de Open SLM Leaderboard (índice II 12.03) y BETU (Overall 27.21), con resultados publicados en HellaSwag, ARC-Easy, ARC-Challenge, PIQA y ArithMark. La ventana de contexto es de 1.024 tokens, el doble que la versión anterior PyraLM-10M (512).

La licencia MIT y el formato safetensors con código personalizado (`custom_code`) lo hacen fácilmente inspeccionable y reutilizable, aunque su tamaño tan reducido limita severamente las capacidades prácticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only de 12 capas (PyraLMNextForCausalLM), single-pass |
| Parametros totales | 9.974.350 (embeddings de entrada/salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers, custom_code) |

Datos adicionales de arquitectura: `d_model = 288`; atención GQA con 9 cabezas de consulta, 3 cabezas KV y `head_dim = 32`; Partial RoPE con fracción 0.5 y theta 10000; QK-Norm por cabeza y puerta de salida por cabeza; ventana local de 16 en la capa 0; FFN SwiGLU con dimensiones [560×9, 544×3]; `block_attnres_size = 3`; convoluciones depthwise Canon A/C con kernel 4. Tokenizer BPE byte-level de 5.120 tokens (`bos_token = null`, `pad = 0`, `eos = 1`). SHA-256 de pesos: `cbb54dc9b2db2e3f8ab1468a0642f4eda1421390e1b625cc08c2f6be189dd505`.

## Arquitectura y entrenamiento

PyraLM-10M-v2 es un transformer denso decoder-only de 12 capas con inferencia single-pass (sin decodificación especulativa ni modos de razonamiento). Sobre la base estándar de atención con GQA y FFN SwiGLU, incorpora varias innovaciones técnicas: Partial RoPE aplicado solo al 50% de las dimensiones, QK-Norm por cabeza, una puerta de salida por cabeza, una ventana de atención local de 16 tokens en la capa 0, Block Attention Residuals con tamaño de bloque 3, Layer-0 Value Residual, y mecanismos de mezcla local (Token Smear causal con máscara de documento y convoluciones depthwise Canon A/C con kernel 4). El checkpoint publicado es un único checkpoint de entrenamiento sin promediar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. La model card no documenta estos detalles.

## Capacidades

- Generación de texto autoregresiva en inglés con ventana de 1.024 tokens.
- Razonamiento básico de sentido común y preguntas de opción múltiple a nivel muy elemental (resultados en HellaSwag, ARC, PIQA).
- Aritmética de baja complejidad (evaluado en ArithMark-3.0 con 63,10 de acc_norm).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades especiales como visión, audio, modo thinking ni etiquetas think.

## Casos de uso

- Investigación en arquitecturas SLM: el modelo sirve como banco de pruebas para estudiar el efecto de Partial RoPE, Block Attention Residuals, Layer-0 Value Residual y Token Smear en modelos sub-10M, comparando directamente con PyraLM-10M y otros peers del Open SLM Leaderboard.
- Experimentos de tokenización: su tokenizer BPE byte-level de 5.120 tokens permite analizar el impacto de vocabularios muy reducidos en tareas de modelado del lenguaje y en la eficiencia de la capa de embeddings.
- Benchmarking reproducible en hardware mínimo: al ocupar apenas unas decenas de MB en FP32, se puede evaluar en CPU o en cualquier GPU consumer para validar pipelines de evaluación (lm-evaluation-harness, etc.) antes de escalar a modelos mayores.
- Educación y docencia: ilustra de forma compacta el funcionamiento interno de un transformer causal con GQA, RoPE parcial y mecanismos de mezcla residual, siendo inspeccionable capa por capa.
- Generación de texto de dominio muy restringido: puede emplearse en tareas de continuación de texto o clasificación de secuencias cortas dentro de un corpus específico tras un ajuste fino, siempre que el vocabulario y el contexto (1.024 tokens) sean suficientes.
- Pruebas de despliegue y cuantización: útil para validar flujos de exportación a GGUF, integración con llama.cpp u Ollama y medición de latencia en entornos de borde, dado su reducido tamaño.
- Comparación de checkpoints de la familia PyraLM: permite reproducir la comparativa publicada entre PyraLM-3M, PyraLM-10M, PyraLM-10M-v2 y PyraLM-50M en las mismas condiciones de evaluación.

## Benchmarks y rendimiento

Resultados declarados por el autor (0-shot, evaluación local en FP32, no verificados):

| Benchmark | Metrica | PyraLM-10M-v2 |
|---|---|---|
| HellaSwag (validation) | acc_norm | 29,37 |
| ARC-Easy (test) | acc_norm | 44,82 |
| ARC-Challenge (test) | acc_norm | 23,46 |
| PIQA (validation) | acc_norm | 60,55 |
| ArithMark-3.0 (test) | acc_norm | 63,10 |

Puntuaciones agregadas declaradas en la model card: Open SLM Leaderboard índice II (AM4) 12,03 y ArithMark-4 31,00; BETU Overall 27,21.

Comparativa de peers en Open SLM Leaderboard (5M ≤ parámetros < 10M), según registros del leaderboard citados por el autor:

| Modelo | Parametros | II (AM4) | HS | ARC-E | ARC-C | PIQA | AM4 | AM3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PyraLM-10M-v2 | 9,97M | 12,03 | 29,37 | 44,82 | 23,46 | 60,55 | 31,00 | 63,10 |
| PyraLM-10M | 9,99M | 9,59 | 28,44 | 40,36 | 24,15 | 58,32 | 30,06 | 57,90 |
| TinyBrainBot-10M-v2-Base | 9,90M | 10,06 | 28,61 | 44,49 | 26,54 | 58,71 | 26,48 | 39,00 |
| min-spark-1.7 | 9,98M | 9,92 | 29,65 | 39,90 | 24,15 | 60,39 | 25,86 | 36,60 |
| Nexus-v1-10M | 9,97M | 9,76 | 27,79 | 41,41 | 23,98 | 60,55 | 26,51 | 35,90 |
| Ethoric-10M | 9,97M | 9,51 | 28,75 | 37,58 | 24,66 | 59,85 | 27,81 | 41,60 |
| ForgePlex-M2.2-10M | 9,99M | 9,38 | 29,19 | 39,77 | 22,70 | 59,79 | 26,68 | 37,40 |
| ForgePlex-M2.1-10M | 9,99M | 8,60 | 29,09 | 36,45 | 22,87 | 59,14 | 27,29 | 35,50 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 40 MB en FP32 (9,97M parámetros × 4 bytes), unos 20 MB en FP16/BF16 y del orden de 5-10 MB en cuantizaciones de 4-8 bits (estimación propia, no documentada por el autor).
- GPU recomendadas: cualquier GPU con al menos unos cientos de MB de VRAM libre; no requiere A100, H100 ni RTX 4090. Funciona en GPUs consumer muy modestas (GTX 1050, RTX 3050, integradas) e incluso en CPU.
- Cabe holgadamente en cualquier GPU consumer y en dispositivos de borde.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere el código `custom_code` incluido en el repo); no se documenta soporte oficial en vLLM, llama.cpp, Ollama ni TGI, aunque su reducido tamaño facilita exportaciones a GGUF si el código personalizado lo permite.
- Latencia y throughput: no disponibles (no publicados por el autor). En la práctica, con una ventana de 1.024 tokens y 10M parámetros, la latencia por token será muy baja en cualquier hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Open SLM II | BETU Overall | Disponibilidad |
|---|---:|---:|---|---:|---:|---|
| PyraLM-10M-v2 | 9,97M | 1.024 | MIT | 12,03 | 27,21 | HF + ModelScope |
| PyraLM-10M | 9,99M | 512 | MIT | 9,59 | 22,55 | HF + ModelScope |
| PyraLM-50M | 49,81M | 1.024 | MIT | 22,86 | 35,64 | HF + ModelScope |
| PyraLM-3M | 2,97M | 1.024 | MIT | 7,54 | 14,59 | HF + ModelScope |
| TinyBrainBot-10M-v2-Base | 9,90M | no disponible | no disponible | 10,06 | no disponible | HF |
| min-spark-1.7 | 9,98M | no disponible | no disponible | 9,92 | no disponible | HF |
| Nexus-v1-10M | 9,97M | no disponible | no disponible | 9,76 | no disponible | HF |
| Ethoric-10M | 9,97M | no disponible | no disponible | 9,51 | no disponible | HF |

La comparativa se limita a modelos de la misma categoría (5M-10M parámetros) según los datos del Open SLM Leaderboard citados por el autor. No se dispone de contexto ni licencia de los peers fuera de lo indicado.

## Limitaciones y advertencias

- Tamaño extremadamente reducido (9,97M parámetros): las capacidades de generación, razonamiento y coherencia son muy limitadas; los resultados en HellaSwag (29,37) y ARC-Challenge (23,46) están cerca del azar o muy por debajo de modelos prácticos.
- Riesgo alto de alucinación y de texto incoherente en generaciones largas; no es adecuado para uso en producción como asistente conversacional.
- Ventana de contexto de solo 1.024 tokens, insuficiente para documentos extensos o conversaciones multi-turno largas.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Los benchmarks declarados son 0-shot en FP32 local y marcados como `verified: false`; no han sido verificados de forma independiente.
- El modelo requiere `trust_remote_code=True` por su arquitectura personalizada (`custom_code`); conviene auditar el código antes de ejecutarlo en entornos sensibles.
- No se documentan datos de entrenamiento, composición del dataset, ni técnicas de alineación; no se puede evaluar el riesgo de sesgos heredados del corpus.
- Licencia MIT: permite uso comercial sin restricciones, pero la falta de documentación sobre el origen de los datos implica que el usuario asume el riesgo de posibles sesgos o problemas de procedencia.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso; no debe asumirse ninguna de estas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EmotionMachine/PyraLM-10M-v2
- Modelo en ModelScope: https://modelscope.cn/models/Lazyshu/PyraLM-10M-v2
- Colección de la familia PyraLM: https://huggingface.co/collections/Lazyshu/pyralm-6b1511eb1966063404be1688
- PyraLM-50M: https://huggingface.co/EmotionMachine/PyraLM-50M
- PyraLM-10M: https://huggingface.co/EmotionMachine/PyraLM-10M
- PyraLM-3M: https://huggingface.co/EmotionMachine/PyraLM-3M
- Peers citados: https://huggingface.co/nkthebass/tinybrainbot-10m-v2-base, https://huggingface.co/MinimaLabs/min-spark-1.7, https://huggingface.co/Nexus-Labs/Nexus-v1-10M, https://huggingface.co/techdotus/Ethoric-10M, https://huggingface.co/ForgeWorks/ForgePlex-M2.2-10M, https://huggingface.co/ForgeWorks/ForgePlex-M2.1-10M
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
