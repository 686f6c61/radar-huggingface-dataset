# glossia/Rambley-V3-350M

## Resumen

Rambley-V3-350M es un modelo de lenguaje de ~343 millones de parámetros desarrollado por el usuario glossia, entrenado desde cero sobre una mezcla de aproximadamente 36.000 millones de tokens de datos web filtrados, matemáticas y datos de elicitación de aprendizaje en contexto. Se posiciona como una alternativa eficiente a modelos clásicos del mismo orden de magnitud (GPT-2 Medium, OPT-350M, Pythia 410M) y a modelos modernos pequeños (SmolLM-360M, Qwen3-0.6B-Base), presumiendo de superar a varios de ellos con una fracción del coste de entrenamiento en tokens.

La arquitectura incorpora varias innovaciones poco habituales en este rango de tamaño: atención con cabezas virtuales, gating por cabeza, sumideros de atención aprendidos, ventana deslizante de 128 tokens combinada con atención global, embeddings posicionales HoPE e hiperconexiones de identidad, además de un entrenamiento parcial a nivel de parche. El contexto nativo es de 2048 tokens y los pesos se distribuyen en safetensors bajo licencia CC-BY-SA-4.0.

El modelo resulta relevante para quienes investigan recetas de preentrenamiento de bajo presupuesto y para desarrolladores que necesitan un modelo pequeño, desplegable en hardware muy modesto, con rendimiento competitivo en tareas de razonamiento básico y matemáticas elementales. Su naturaleza base (no instruido) implica que requiere ajuste fino o prompting específico para aplicaciones conversacionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención híbrida SWA:GQA, cabezas virtuales, gating por cabeza, sumideros de atención y HoPE |
| Parámetros totales | 343.077.360 (~343M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens nativos |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | Safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con SwiGLU en las MLP y un esquema de atención híbrido SWA:GQA: capas con ventana deslizante de 128 tokens alternadas con capas de atención global agrupada, forzando la última capa a GQA. Incorpora Virtual Head Attention (16 cabezas de consulta virtuales sobre 8 físicas), gating por cabeza (en lugar de por elemento, para ahorrar parámetros), sumideros de atención aprendidos en cada cabeza, embeddings posicionales HoPE aplicados tanto a capas SWA como GQA, e hiperconexiones de identidad. El entrenamiento se realizó nativamente en BF16 (se descartó FP8 por sobrecarga de rendimiento) y el 60% del presupuesto de tokens se dedicó a preentrenamiento a nivel de parche.

La mezcla de datos comprende dclm-edu, libretexts_filtered, youtube_filtered, UltraData-Math, ClimbMix, TxT360-v2 y picl-text, totalizando unos 36.000 millones de tokens. El autor afirma que, hasta donde sabe, no se introdujeron datos sintéticos generados por LLM en el corpus final, salvo posible contaminación de las fuentes. Se empleó el optimizador Muon con LR 0.02 para matrices (con Hyperball), aunque la model card queda truncada en ese punto y no detalla el esquema completo de optimización ni si hubo fases de RLHF o DPO (no disponible).

## Capacidades

- Generación de texto autoregresiva en modo base (no instruido).
- Razonamiento elemental y respuesta a preguntas de sentido común (ARC, HellaSwag, PIQA).
- Aritmética básica y problemas matemáticos simples (evaluado con Arithmark 3.0).
- Aprendizaje en contexto (in-context learning) potenciado por datos de elicitación (picl-text).
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; el contexto de 2048 tokens limita cadenas largas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en recetas de preentrenamiento de bajo coste: sirve como referencia reproducible para estudiar el efecto de patch-level training, HoPE y atención híbrida SWA:GQA con solo 36B tokens, un presupuesto accesible para laboratorios pequeños.
- Clasificación y etiquetado de texto ligero: al ser un modelo base de 343M, puede ajustarse con LoRA para tareas de clasificación (sentimiento, tópicos) en entornos con GPU de gama baja, con latencia muy reducida.
- Generación de texto asistida en dispositivos edge: su tamaño permite ejecución en CPU o GPUs integradas para autocompletado, resúmenes cortos o generación de plantillas donde no se requiere un modelo grande.
- Evaluación comparativa de modelos pequeños: útil como baseline abierto en benchmarks de razonamiento (ARC, HellaSwag, PIQA) para contrastar con SmolLM, Qwen3-0.6B o LFM2.5.
- Prototipado educativo: permite a estudiantes experimentar con arquitecturas de atención modernas (sumideros, gating, ventanas deslizantes) en hardware asequible y con pesos abiertos.
- Filtrado y puntuación de datos (data curation): puede ajustarse para puntuar la calidad de documentos web o matemáticos, aprovechando su entrenamiento en dclm-edu y UltraData-Math.
- Generación de problemas matemáticos elementales: con ajuste fino, puede emplearse para crear ejercicios aritméticos o de razonamiento numérico simple, dados sus resultados en Arithmark 3.0.

## Benchmarks y rendimiento

Resultados publicados por el autor (0-shot, sin filtro):

| Tarea | Métrica | Valor | Stderr |
|---|---|---|---|
| ARC-Challenge | acc | 0.2765 | ±0.0131 |
| ARC-Challenge | acc_norm | 0.3183 | ±0.0136 |
| ARC-Easy | acc | 0.6473 | ±0.0098 |
| ARC-Easy | acc_norm | 0.5875 | ±0.0101 |
| HellaSwag | acc | 0.3844 | ±0.0049 |
| HellaSwag | acc_norm | 0.4924 | ±0.0050 |
| PIQA | acc | 0.7095 | ±0.0106 |
| PIQA | acc_norm | 0.7155 | ±0.0105 |

Comparativa con modelos clásicos de ~350M:

| Métrica | Rambley-V3-350M | Rambley-V2.1-350M | GPT-2 Medium | OPT-350m | Pythia 410M | GPT-3 Medium (cerrado) |
|---|---|---|---|---|---|---|
| HellaSwag | 49.24 | 37.49 | 39.38 | 36.82 | 40.63 | 43.6 |
| ARC-E | 58.75 | 49.71 | 43.60 | 40.19 | 45.92 | 46.5 |
| ARC-C | 31.83 | 28.50 | 25.00 | 23.72 | 24.49 | 29.5 |
| PIQA | 71.55 | 65.89 | 66.38 | 64.36 | 67.30 | 70.2 |
| Arithmark 3.0 | 39.70% | 36.10% | 33.80% | 38.30% | 36.90% | N/A |
| Tokens de entrenamiento | ~36B | ~16B | Desconocido (~20B) | 180B | ~300B | ~300B |

Comparativa con modelos modernos de ~350M:

| Métrica | Rambley-V3-350M | SmolLM-360M | SmolLM2-360M | Qwen3-0.6B-Base | LFM2.5-230M-Base | LFM2.5-350M-Base |
|---|---|---|---|---|---|---|
| HellaSwag | 49.24 | 53.44 | 56.33 | 53.68 | 39.29 | 45.16 |
| ARC-E | 58.75 | 63.64 | 68.27 | 58.08 | 59.72 | 68.86 |
| ARC-C | 31.83 | 36.26 | 38.23 | 38.74 | 34.98 | 41.13 |
| PIQA | 71.55 | 71.38 | 71.60 | 69.80 | 63.38 | 67.63 |
| Tokens de entrenamiento | ~36B | ~600B | 4T | 36T | 28T | 28T |

Comparativa con modelos de ~150M:

| Métrica | Rambley-V3-350M | Boris-2 | KLM-1.6 | GPT-X3-150M |
|---|---|---|---|---|
| HellaSwag | 49.24 | 50.26 | 45.28 | 46.16 |
| ARC-E | 58.75 | 59.81 | 61.07 | 59.64 |
| ARC-C | 31.83 | 32.00 | 33.53 | 31.31 |
| PIQA | 71.55 | 72.91 | 70.18 | 71.33 |
| Arithmark 3.0 | 39.70% | 45.10% | 55.90% | 50.90% |
| Parámetros | ~350M | 144M | 99M | 149.4M |
| Tokens de entrenamiento | ~36B | ~200B | ~308B | ~187.5B |

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, ~0,7 GB de pesos más KV cache y activaciones; en FP32, ~1,4 GB. Con cuantización a 8 bits o 4 bits (si se generan GGUF, no disponibles oficialmente) cabría en menos de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4060, RTX 4090, así como A100/H100 para lotes grandes. También es viable en CPU.
- Cabe holgadamente en GPU consumer: sí, en cualquier GPU con 2 GB o más de VRAM; incluso en iGPU y CPU con llama.cpp si se convierte a GGUF.
- Opciones de despliegue: vLLM y TGI requerirían soporte de la arquitectura custom (no confirmado); llama.cpp/Ollama necesitarían conversión a GGUF (no disponible en el repo); PyTorch con `trust_remote_code=True` es la vía directa.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por tamaño, se espera throughput muy alto en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HellaSwag | ARC-C | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Rambley-V3-350M | ~343M | 2048 | 49.24 | 31.83 | CC-BY-SA-4.0 | Hugging Face |
| SmolLM2-360M | 360M | 8192 (típico) | 56.33 | 38.23 | Apache-2.0 | Hugging Face |
| Qwen3-0.6B-Base | 600M | 32768 (típico) | 53.68 | 38.74 | Apache-2.0 | Hugging Face |
| LFM2.5-350M-Base | 350M | No disponible | 45.16 | 41.13 | No disponible | Hugging Face |

Rambley-V3-350M destaca por su bajo coste de entrenamiento (~36B tokens) frente a los cientos de miles de millones o billones de SmolLM2 y Qwen3, pero queda por debajo de estos en HellaSwag y ARC-C. Su licencia CC-BY-SA-4.0 es más restrictiva que Apache-2.0 para uso comercial.

## Limitaciones y advertencias

- Es un modelo base no instruido: no sigue instrucciones de forma fiable sin ajuste fino o prompting few-shot.
- Contexto nativo de solo 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo elevado de alucinación y de generar texto incoherente en tareas complejas, dado su tamaño y presupuesto de entrenamiento.
- Idiomas soportados no declarados; probablemente esté sesgado hacia el inglés por la composición del corpus (dclm-edu, libretexts, youtube).
- Sesgos heredados de los datos web filtrados; no se documentan evaluaciones de sesgo ni de seguridad.
- Licencia CC-BY-SA-4.0: permite uso comercial pero obliga a compartir bajo la misma licencia las obras derivadas y a atribuir; puede ser incompatible con productos propietarios.
- Arquitectura con `custom_code`: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor y complica la integración con frameworks estándar (vLLM, TGI) sin adaptaciones.
- No hay pesos GGUF ni cuantizaciones oficiales publicadas, lo que limita el despliegue inmediato en llama.cpp/Ollama.
- La model card está truncada en la sección de optimizadores; faltan detalles de la receta completa de entrenamiento.
- El autor advierte de posible contaminación de las fuentes de datos, aunque afirma no haber usado datos sintéticos generados por LLM.

## Enlaces

- Hugging Face: https://huggingface.co/glossia/Rambley-V3-350M
- Discord del autor: https://discord.gg/6acXmq3yx2
- Virtual Head Attention (Ding et al., 2026): https://arxiv.org/abs/2610.17959v1
- Headwise gated attention (Qiu et al., 2025): https://arxiv.org/abs/2505.06708v1
- Attention sinks (OpenAI, 2026): https://arxiv.org/abs/2508.10925
- Attention sinks (LLM-Core Xiaomi, 2026): https://arxiv.org/abs/2601.02780
- Sliding window attention (Qiao et al., 2026): https://arxiv.org/abs/2606.15378
- HoPE positional embeddings (Chen et al., 2024): http://arxiv.org/abs/2410.21216v2
- Identity Hyperconnections (涮月亮的谪仙人, 2026): https://zhuanlan.zhihu.com/p/2010852389670908320
- Patch-level pretraining (Shao et al., 2025): https://arxiv.org/abs/2407.12665v3
- Patch-level pretraining (Peng et al., 2026): https://arxiv.org/abs/2605.06546
