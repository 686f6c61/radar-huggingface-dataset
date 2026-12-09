# EmotionMachine/PyraLM-50M

## Resumen

PyraLM-50M es un modelo de lenguaje decoder-only en inglés de 49.814.726 parámetros (tied input/output embeddings) desarrollado por EmotionMachine y entrenado desde cero con la arquitectura propietaria PyraLMNext. Se trata de un transformer con FFN SwiGLU de tipo piramidal (más ancho en las primeras capas y más estrecho en las últimas), 20 capas, dimensión oculta de 512 y una ventana de contexto de 1.024 tokens. Forma parte de una familia de modelos pequeños (SLM) que va desde 3M hasta 100M de parámetros, todos publicados bajo licencia MIT.

El modelo está pensado como una pieza de investigación y experimentación en el ámbito de los modelos de lenguaje de muy bajo coste computacional: se puede ejecutar en CPU o en GPUs de consumo con requisitos mínimos. Utiliza un tokenizador BPE propio de 16.384 entradas y una arquitectura que incorpora innovaciones como atención con cabezas agrupadas (GQA), normalización QK por cabeza, puerta de salida por cabeza, mezcla de residuos a nivel de bloque y reutilización del value de la primera capa.

Su relevancia actual radica en que compite en la categoría de modelos de 25M a 50M de parámetros del Open SLM Leaderboard, donde sus resultados en ARC-Easy (58,92) y PIQA (65,45) destacan frente a pares como Kyro-2-45M, Boris-2-50M o Mantis-50M. Es un checkpoint de entrenamiento único (no promediado) y de inferencia densa en una sola pasada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PyraLMNext, decoder-only Transformer con FFN SwiGLU piramidal (`PyraLMNextForCausalLM`) |
| Parametros totales | 49.814.726 (embeddings de entrada/salida atados) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en FP32/BF16 según el checkpoint; no se documentan variantes GGUF ni GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension oculta (d_model) | 512 |
| Capas | 20 |
| Atencion | GQA (8 cabezas de query, 2 de KV, head_dim = 64), RoPE (theta = 10000), QK-Norm por cabeza, puerta de salida por cabeza, ventana local de 16 en la capa 0 |
| Tokenizador | BPE byte-level propio, vocabulario 16.384 (bos_token = null, pad = 0, eos = 1) |
| Tamano del repo | 0,2 GB |
| SHA-256 de pesos | 3b74d96cca3d5313739d551bf65f98710425a121e7d823341d6ddfd76bcf52ff |

## Arquitectura y entrenamiento

PyraLMNext es un transformer decoder-only con 20 capas y una FFN SwiGLU de geometría piramidal: los anchos de las capas intermedias son `[1376×5, 992×5, 752×3, 736×2, 544×5]`, es decir, las primeras capas son más anchas y las últimas más estrechas. La atención usa GQA con 8 cabezas de query y 2 de KV (head_dim 64), RoPE con theta 10000, QK-Norm por cabeza y una puerta de salida por cabeza; la capa 0 incorpora además una ventana de atención local de 16 tokens. Se añaden dos mecanismos de mezcla de residuos: Block Attention Residuals (block_attnres_size = 4) y Layer-0 Value Residual, que reutiliza las representaciones de value de la primera capa en profundidad. También incorpora convoluciones depthwise causales con máscara de documento (Canon A/C, kernel = 4) para mezcla local.

El modelo se entrenó desde cero con un tokenizador BPE byte-level propio de 16.384 entradas. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; el checkpoint publicado es un único checkpoint de entrenamiento sin promediar. Todas las evaluaciones reportadas son de 0-shot en FP32 local y no están verificadas de forma independiente.

## Capacidades

- Generación de texto autoregresiva en inglés con contexto de 1.024 tokens.
- Razonamiento básico de sentido común y respuesta a preguntas de opción múltiple (HellaSwag, ARC-Easy, ARC-Challenge, PIQA).
- Aritmética simple, evaluada en el benchmark ArithMark-3.0 (61,80 de acc_norm).
- Modelo base sin ajuste por instrucciones: no se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).
- Sin capacidades de visión, audio ni modo de pensamiento (thinking mode).
- Inferencia densa en una sola pasada, sin decodificación especulativa documentada.

## Casos de uso

- Experimentación académica con arquitecturas piramidales: sirve como banco de pruebas para estudiar el efecto del taper en la FFN y de la mezcla de residuos a nivel de bloque en modelos de menos de 50M de parámetros.
- Evaluación comparativa en el Open SLM Leaderboard: útil para investigadores que necesitan un baseline ligero y reproducible en tareas de sentido común y razonamiento elemental.
- Prototipado de generación de texto en dispositivos de bajos recursos: con 0,2 GB de pesos, se puede cargar en CPU y ejecutar en entornos sin GPU para demos y pruebas de concepto.
- Educación y docencia: permite ilustrar el funcionamiento interno de un transformer (GQA, RoPE, SwiGLU, QK-Norm) con un modelo cuyo tamaño cabe en memoria de cualquier portátil.
- Generación de texto creativo corto y completado de frases en inglés dentro de ventanas de hasta 1.024 tokens, por ejemplo para experimentos de escritura asistida a pequeña escala.
- Investigación sobre tokenizadores: el vocabulario BPE propio de 16.384 entradas permite estudiar el impacto del tokenizador en modelos pequeños frente a tokenizadores estándar de mayor tamaño.
- Fine-tuning ligero para tareas específicas de clasificación o generación en inglés, aprovechando la licencia MIT y el reducido coste de ajuste.

## Benchmarks y rendimiento

Resultados declarados por el autor (0-shot, evaluación local en FP32, no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| HellaSwag (validation) | acc_norm | 36,47 |
| ARC-Easy (test) | acc_norm | 58,92 |
| ARC-Challenge (test) | acc_norm | 32,34 |
| PIQA (validation) | acc_norm | 65,45 |
| ArithMark-3.0 (test) | acc_norm | 61,80 |
| BETU Overall (familia PyraLM) | puntuación agregada | 35,64 |

Comparativa con pares de la misma categoría (25M ≤ parámetros < 50M) según el Open SLM Leaderboard:

| Modelo | Parametros | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | AM3 |
|---|---:|---:|---:|---:|---:|---:|
| PyraLM-50M | 49,81M | 36,47 | 58,92 | 32,34 | 65,45 | 61,80 |
| Kyro-2-45M | 45,35M | 35,38 | 46,84 | 26,02 | 66,59 | 45,20 |
| Boris-2-50M | 48,95M | 34,77 | 48,32 | 26,79 | 67,25 | 38,90 |
| Nessim-48M | 48,13M | 35,39 | 47,69 | 26,28 | 63,49 | 38,20 |
| Mantis-50M | 49,32M | 34,24 | 44,61 | 26,37 | 65,89 | 35,30 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en FP32 (49,8M de parámetros × 4 bytes ≈ 199 MB), más el overhead de activaciones y del runtime; en BF16/FP16 se reduce a unos 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona sobradamente en RTX 4090, A100 o H100, aunque el modelo está muy por debajo de su capacidad.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (librería declarada), con soporte de `custom_code` para cargar `PyraLMNextForCausalLM`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera inferencia en tiempo real en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| PyraLM-50M | 49,81M | 1.024 | MIT | Hugging Face, ModelScope | Arquitectura propia PyraLMNext, FFN piramidal |
| Kyro-2-45M | 45,35M | no disponible | no disponible | Hugging Face | Resultados en Open SLM Leaderboard |
| Boris-2-50M | 48,95M | no disponible | no disponible | Hugging Face | Resultados en Open SLM Leaderboard |
| Nessim-48M | 48,13M | no disponible | no disponible | Hugging Face | Resultados en Open SLM Leaderboard |
| Mantis-50M | 49,32M | no disponible | no disponible | Hugging Face | Resultados en Open SLM Leaderboard |

En la comparativa de rendimiento, PyraLM-50M obtiene el mejor ARC-Easy (58,92) y ARC-Challenge (32,34) del grupo, mientras que Boris-2-50M le supera ligeramente en PIQA (67,25 frente a 65,45). En HellaSwag queda en cabeza con 36,47.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene diálogos multi-turno.
- Contexto muy limitado (1.024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo inglés; no se documenta soporte de otros idiomas.
- Riesgo elevado de alucinación y de generar texto incoherente en tareas complejas, dado su tamaño y su naturaleza de modelo base.
- Los resultados de benchmarks son autodeclarados y no verificados de forma independiente; deben interpretarse con cautela.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado desde cero con datos no especificados, es probable que herede sesgos del corpus de entrenamiento.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- La arquitectura requiere `trust_remote_code` para cargarse en transformers, lo que implica ejecutar código del autor.
- No hay variantes cuantizadas publicadas (GGUF, GPTQ, AWQ), lo que limita su despliegue en runtimes ligeros como llama.cpp u Ollama.
- El checkpoint es un único checkpoint de entrenamiento sin promediar, lo que puede afectar a la estabilidad de la generación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EmotionMachine/PyraLM-50M
- Colección de la familia PyraLM: https://huggingface.co/collections/EmotionMachine/pyralm-6b19157f5cf447a70addb1a0
- PyraLM-100M: https://huggingface.co/EmotionMachine/PyraLM-100M
- PyraLM-10M-v2: https://huggingface.co/EmotionMachine/PyraLM-10M-v2
- PyraLM-10M: https://huggingface.co/EmotionMachine/PyraLM-10M
- PyraLM-3M: https://huggingface.co/EmotionMachine/PyraLM-3M
- Espejo en ModelScope: https://modelscope.cn/models/Lazyshu/PyraLM-50M
- Pares comparados: https://huggingface.co/Astrosully/Kyro-2-45M, https://huggingface.co/opencerebral/Boris-2-50M, https://huggingface.co/Nessim/Nessim-48M-Base, https://huggingface.co/kash8080/Mantis-50M-Base
- Open SLM Leaderboard: no disponible (no se proporciona URL directa en la información disponible)
