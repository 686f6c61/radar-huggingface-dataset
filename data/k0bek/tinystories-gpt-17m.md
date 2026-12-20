# k0bek/tinystories-gpt-17m

## Resumen

`tinystories-gpt-17m` es un transformer decoder-only de 17,3 millones de parámetros implementado desde cero en PyTorch por el usuario k0bek. No utiliza `transformers`, `nn.Transformer` ni `nn.MultiheadAttention`: cada componente (RMSNorm, RoPE, atención causal multi-cabeza, SwiGLU y weight tying) está escrito de forma explícita, junto con el bucle de entrenamiento. Se entrenó sobre el dataset TinyStories (roneneldan/TinyStories), un corpus de cuentos infantiles en inglés sencillo.

El modelo resuelve un único problema: completar texto narrativo en inglés simple con vocabulario de niño de 3-4 años. No es un modelo de propósito general ni responde instrucciones; el propio autor lo describe como un proyecto de aprendizaje. Su relevancia es educativa y técnica: sirve como referencia mínima y reproducible de una arquitectura GPT moderna (RoPE + SwiGLU + RMSNorm + weight tying) entrenada en 17 minutos sobre una MIG slice de A100 de 5 GB.

Con 8 capas, 6 cabezas, dimensión 384 y una ventana de contexto de solo 256 tokens, el modelo es un caso de estudio sobre cómo entrenar un transformer completo con presupuesto de cómputo mínimo (98,2 millones de tokens vistos, el 21 % de una época del corpus de 458 millones).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE, SwiGLU, RMSNorm pre-norm y weight tying |
| Parámetros totales | 17.308.032 (14.162.304 excluyendo embeddings) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | No disponible (pesos en safetensors, presumiblemente bf16/fp32; no se documentan cuantizaciones GGUF ni similares) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,1 GB) |
| Capas / cabezas / d_model | 8 / 6 / 384 (head_dim 64) |
| FFN oculto | 1024 (SwiGLU, ≈ 8/3 × d_model) |
| Vocabulario | 8192, BPE a nivel de byte entrenado sobre el propio corpus |
| Posiciones | RoPE, θ = 10000 |
| Normalización | RMSNorm, pre-norm |

## Arquitectura y entrenamiento

El modelo sigue el esquema de un GPT clásico modernizado: embedding de tokens de 8192 × 384, 8 bloques con atención causal multi-cabeza (6 cabezas de dimensión 64, RoPE aplicado a Q y K) y bloque feed-forward SwiGLU con dimensión oculta 1024, todo con RMSNorm pre-norm. La `lm_head` comparte pesos con la tabla de embeddings (weight tying), de ahí que al cargar el `state_dict` con `strict=False` falte `lm_head.weight` y se vuelva a enlazar en el constructor.

El entrenamiento se realizó en una única NVIDIA A100 40 GB con una MIG slice `1g.5gb` (5 GB, 14 de 108 SMs), en 17 minutos de reloj, con bf16 + TF32 y `torch.compile`, a ~104.500 tokens/s. Optimizador AdamW (β = (0,9, 0,95)), weight decay 0,1 solo en parámetros de dimensión ≥ 2, warmup lineal de 200 pasos seguido de cosine de 1e-3 a 1e-4, batch de 32 × 256 = 8.192 tokens por paso, 12.000 pasos y clipping de gradiente 1,0. Resultado: loss de validación 1,6643 y perplejidad 5,28 en el paso 11.750 de 12.000, con 98,2 millones de tokens vistos (21 % de una época sobre el corpus de 458 millones). La curva de validación seguía descendiendo al agotarse el presupuesto de cómputo. El tokenizador BPE se entrenó sobre este mismo corpus, por lo que solo es válido con este checkpoint: la tabla de embeddings está indexada por id de token y otro entrenamiento BPE asignaría ids distintos.

## Capacidades

- Generación de texto narrativo en inglés sencillo: completado de cuentos infantiles con vocabulario de niño de 3-4 años.
- Coherencia gramatical y de puntuación de diálogo dentro de la ventana de 256 tokens.
- Consistencia de personajes a corto plazo (nombres y roles se mantienen en tramas simples).
- Decodificación configurable: `generate` admite `temperature`, `top_k`, `top_p` y `eos_token_id`; `temperature=0` equivale a decodificación greedy. El token de fin de texto es el id 0.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo de pensamiento (thinking mode), visión ni audio.
- No está ajustado a instrucciones: no responde preguntas, continúa el texto en la voz de la pregunta.

## Casos de uso

- Docencia y formación en arquitecturas transformer: el modelo permite leer, línea a línea, una implementación completa de RoPE, SwiGLU, RMSNorm y weight tying sin la abstracción de `transformers`, útil en cursos de deep learning.
- Reproducción de experimentos de escalado: con 98,2 millones de tokens vistos en 17 minutos sobre 5 GB de VRAM, sirve para validar pipelines de entrenamiento desde cero antes de escalar a modelos mayores.
- Pruebas de tokenizadores BPE: al incluir `tokenizer.json` entrenado sobre el corpus, se puede estudiar el efecto de la compresión de vocabulario (8192 tokens) en la perplejidad y en la longitud efectiva de contexto.
- Benchmark de latencia en CPU frente a GPU: el autor midió 79 tok/s en CPU Apple M1 frente a 6 tok/s en la GPU del mismo equipo, por lo que el modelo es un caso práctico para ilustrar cuándo la generación token a token no amortiza el overhead de lanzamiento de kernels.
- Generación de datos sintéticos de texto infantil: puede producir muestras de cuentos simples para aumentar datasets de entrenamiento de modelos pequeños, siempre que se filtre la calidad narrativa.
- Prototipado de interfaces de generación de texto en entornos sin GPU: al caber en 0,1 GB de disco y ejecutarse en CPU, permite montar demos educativas de completado de texto en portátiles o sistemas embebidos.
- Estudio de fallos de razonamiento narrativo: la desconexión entre gramática correcta y causalidad rota lo convierte en un banco de pruebas para analizar alucinación estructural en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). Los únicos datos de rendimiento son métricas de entrenamiento:

| Métrica | Valor |
|---|---|
| Loss de validación | 1,6643 |
| Perplejidad de validación | 5,28 |
| Paso de entrenamiento | 11.750 de 12.000 |
| Tokens vistos | 98,2 millones (21 % de una época sobre 458 millones) |
| Throughput de entrenamiento | ~104.500 tok/s (A100 40 GB, MIG 1g.5gb, bf16 + TF32, `torch.compile`) |
| Throughput de inferencia | 79 tok/s en CPU Apple M1; 6 tok/s en la GPU del mismo equipo |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (17,3 M de parámetros ≈ 69 MB de pesos) y menos de 0,5 GB en bf16; el repo ocupa 0,1 GB en disco.
- GPU recomendadas: cualquier GPU consumer sirve; el modelo se entrenó en una MIG slice `1g.5gb` de A100 40 GB, pero la inferencia no requiere hardware de datacenter.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU. De hecho, el autor reporta mayor velocidad en CPU (79 tok/s en Apple M1) que en GPU (6 tok/s) por el overhead de lanzamiento de kernels en generación token a token.
- Opciones de despliegue: no es cargable con `transformers`; requiere descargar el repo y usar los ficheros `configuration_tinystories_gpt.py` y `modeling_tinystories_gpt.py` con `torch`, `safetensors`, `tokenizers` y `huggingface_hub`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 79 tok/s en CPU Apple M1 y 6 tok/s en GPU del mismo equipo, según mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Carga con `transformers` | Notas |
|---|---|---|---|---|---|---|
| tinystories-gpt-17m (este) | 17,3 M | 256 | en | MIT | No (arquitectura custom) | Entrenado desde cero en TinyStories; perplejidad 5,28 |
| Modelos TinyStories de referencia (p. ej. GPT-Neo de 33 M o 70 M ajustados) | 33-70 M | 512-2048 | en | Variable (MIT/Apache según checkpoint) | Sí | No disponible en la información proporcionada; se citan como categoría comparable |
| GPT-2 small | 124 M | 1024 | en | MIT | Sí | Modelo de propósito general en inglés, no especializado en cuentos infantiles |

No se dispone de datos de benchmarks comparativos en la información proporcionada; la comparación se limita a parámetros, contexto, licencia y compatibilidad de carga.

## Limitaciones y advertencias

- No está ajustado a instrucciones: completa texto, no responde preguntas. Si se le pregunta algo, continúa en la voz de la pregunta.
- La lógica narrativa se rompe: la gramática, la puntuación de diálogo y la consistencia de personajes se mantienen, pero la causalidad no. Aparecen objetos sin introducir y moralejas adjuntas a historias que no las justifican.
- Dominio único: inglés sencillo de cuentos infantiles con vocabulario de 3-4 años. Cualquier otro dominio está fuera de distribución.
- Sin trabajo de seguridad de ningún tipo: no hay filtrado, alineamiento ni evaluación más allá de la loss de validación; hereda lo que contenga TinyStories.
- Contexto de solo 256 tokens: las entradas más largas se recortan por la izquierda.
- El tokenizador solo funciona con este checkpoint: otro entrenamiento BPE asignaría ids distintos a los mismos textos.
- No es cargable con `transformers`; requiere los ficheros Python del repositorio, lo que complica su integración en pipelines estándar.
- Licencia MIT: permite uso comercial, pero el modelo no tiene calidad suficiente para aplicaciones de producción.
- El autor lo declara explícitamente como proyecto de aprendizaje, no como modelo útil.

## Enlaces

- Hugging Face: https://huggingface.co/k0bek/tinystories-gpt-17m
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Repositorio del modelo (incluye `configuration_tinystories_gpt.py`, `modeling_tinystories_gpt.py`, `tokenizer.json`, `model.safetensors`, `config.json` y `training_curves.png`): https://huggingface.co/k0bek/tinystories-gpt-17m/tree/main
