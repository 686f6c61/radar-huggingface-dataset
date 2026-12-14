# dengfuping/nanochat-1.4b-d24

## Resumen

nanochat-1.4b-d24 es un modelo de lenguaje de tipo GPT, con 1.384.122.122 parámetros (1,38B; 679M no pertenecientes a embeddings), entrenado desde cero sobre 8.757.706.752 tokens del dataset ClimbMix-400B. Lo publica el usuario dengfuping en Hugging Face como tercer checkpoint de un estudio denominado nanochat, y se distribuye como modelo base (sin ajuste de instrucciones ni de seguridad), por lo que su función es la continuación de texto, no el diálogo.

Su relevancia es fundamentalmente metodológica: es un checkpoint de investigación pequeño, reproducible y totalmente abierto (licencia MIT), pensado para experimentar con arquitecturas y recetas de entrenamiento sin el coste de un modelo de gran escala. Alcanza una puntuación CORE de 0,2586, ligeramente por encima de GPT-2 (0,2565), con un recuento de parámetros comparable (1,38B frente a 1,56B) pero viendo unas 360 veces menos datos de entrenamiento (8,8B frente a ~3T tokens).

La arquitectura es un transformer decoder-only de 24 capas, 12 cabezas de atención (12 KV heads), dimensión de embedding 1536 y ventana de contexto de 2048 tokens, con vocabulario BPE propio de 32768 entradas. Incorpora varias modificaciones respecto a un GPT-2 estándar (embeddings no atados, escalares residuales por capa, mecanismos de smear y backout, value embeddings al estilo ResFormer y softcap de logits), todas implementadas en un único `model.py` que solo depende de `torch`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (24 capas, atención con patrón deslizante `SSSL`) |
| Parámetros totales | 1.384.122.122 (1,38B; 679M no-embedding) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantización | No disponible (pesos publicados en bf16; escalares por capa en fp32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16, 2,77 GB); tokenizer en JSON + `tiktoken` y `tokenizer.pkl` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 24 capas con 12 cabezas de atención y 12 KV heads (sin GQA), dimensión de embedding 1536 (head dim 128), MLP con activación relu² y sin sesgos, y codificación posicional RoPE con base 100000. La atención usa un patrón deslizante `SSSL` (768/768/768/2048, repetido por bloques, con la última capa siempre a contexto completo), de modo que solo la capa final atiende a los 2048 tokens completos. El vocabulario es un BPE propio de 32768 entradas.

Sobre el diseño GPT-2 clásico introduce varias innovaciones: embeddings de entrada y de salida no atados; escalares residuales por capa (`resid_lambdas`, `x0_lambdas`) que escalan el flujo residual y reinyectan el embedding inicial; un mecanismo de smear que introduce de forma controlada el embedding del token anterior (información de bigrama barata); un backout que resta el residual de la capa intermedia (capa 12) antes de la proyección final; value embeddings al estilo ResFormer en capas alternas; QK norm con escala q/k de 1,2x; y un softcap de logits de 15.

El entrenamiento se realizó desde cero sobre 8.757.706.752 tokens de ClimbMix-400B (texto web en inglés), con un coste de 4,18e19 FLOPs y 48,6 horas de reloj en 2x NVIDIA L20 (46 GB, bf16), hasta el checkpoint final en el paso 8352. No se documenta RLHF ni DPO en esta etapa; el modelo base es el primero de una familia de tres etapas (base, SFT y RL con GRPO sobre GSM8K), cada una en su propio repositorio. Los pesos publicados reproducen logits idénticos a bit respecto al checkpoint maestro fp32 original en las comprobaciones de release.

## Capacidades

- Generación y continuación de texto en inglés, como modelo base sin ajuste de instrucciones.
- Razonamiento y conocimiento general de nivel básico: puntuación CORE de 0,2586 (centrada, GPT-2 = 0,2565).
- Modelado de lenguaje medido en bits-per-byte: 0,6974 en el conjunto de validación retenido de ClimbMix.
- No soporta tool calling ni function calling (no es un modelo instruido).
- No soporta agentes ni razonamiento multi-paso de forma fiable (requiere las etapas SFT/RL de la familia).
- Capacidades multilingües muy limitadas: solo inglés; otros idiomas son débiles por la composición del corpus.
- No dispone de visión, audio, modo thinking ni capacidades multimodales.
- Requiere prefijar cada prompt con el token `<|bos|>`; omitirlo degrada mediblemente la salida.

## Casos de uso

- Investigación en recetas de entrenamiento: sirve como checkpoint reproducible para estudiar el efecto de modificaciones arquitectónicas (smear, backout, value embeddings, escalares residuales) con un coste de cómputo de 48,6 horas en dos GPU L20.
- Evaluación comparativa de eficiencia de datos: permite reproducir el resultado CORE frente a GPT-2 con ~360 veces menos tokens y analizar curvas de escalado en el régimen de datos limitados.
- Generación de texto controlada en dominios ingleses: continuación de documentos técnicos o literarios donde se busca un modelo pequeño, de licencia MIT y ejecutable en hardware modesto.
- Base para fine-tuning supervisado: punto de partida para tareas de clasificación o generación específicas tras un SFT propio, dado que los pesos y el tokenizer son completamente abiertos.
- Docencia y formación: modelo de 1,38B con implementación autocontenida en `model.py` (solo `torch`) que permite explicar atención, RoPE, softcap y patrones deslizantes sobre código legible.
- Pruebas de infraestructura de inferencia: útil para validar pipelines de carga de safetensors, tokenizers `tiktoken` y scripts de generación antes de escalar a modelos mayores.
- Evaluación de bits-per-byte: el archivo `token_bytes.pt` facilita calcular métricas de compresión lingüística en corpus ingleses.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Parámetros | 1.384.122.122 (1,38B; 679M no-embedding) |
| Bits-per-byte de validación (ClimbMix retenido) | 0,6974 |
| CORE score (centrada, GPT-2 = 0,2565) | 0,2586 |
| Tokens de entrenamiento | 8.757.706.752 |
| Cómputo de entrenamiento | 4,18e19 FLOPs |
| Tiempo de entrenamiento | 48,6 h en 2x NVIDIA L20 (46 GB, bf16) |
| Checkpoint final | paso 8352 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar para este checkpoint base. Las etapas posteriores de la familia reportan ChatCORE 0,2225 (SFT) y GSM8K 16,83 % con ChatCORE 0,2375 (RL con GRPO), pero corresponden a otros repositorios.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica cabe holgadamente en 6-8 GB.
- Cuantización a 8 bits: ~1,4 GB de pesos; a 4 bits: ~0,7 GB, aunque el autor no publica versiones GGUF ni cuantizadas oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) es suficiente; en profesional, A100, H100 o L40 funcionan sin problema, aunque están sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con 8 GB o más.
- Opciones de despliegue: el repositorio proporciona `generate.py` (CLI) y `model.py` (implementación solo con `torch`); no se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura modificada requeriría portar `model.py` a esos motores.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento usó 2x NVIDIA L20, lo que da una referencia del orden de hardware empleado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanochat-1.4b-d24 | 1,38B (679M no-embedding) | 2048 | CORE 0,2586; bpb 0,6974 | MIT | Hugging Face |
| GPT-2 (referencia del autor) | 1,56B | 1024 | CORE 0,2565 | MIT | Hugging Face |
| nanochat-1.4b-d24-sft | 1,38B | 2048 | ChatCORE 0,2225 | MIT | Hugging Face |
| nanochat-1.4b-d24-rl | 1,38B | 2048 | GSM8K 16,83 %; ChatCORE 0,2375 | MIT | Hugging Face |

La comparación con GPT-2 es la que aporta el propio autor y la única con datos publicados en la información disponible. Frente a las etapas SFT y RL de la misma familia, este checkpoint base es el adecuado para continuación de texto y experimentación, mientras que las otras dos están orientadas a formato de chat y razonamiento matemático respectivamente. No se dispone de datos para comparar con otras familias de modelos de ~1,4B (por ejemplo, variantes tipo Qwen o Llama pequeños) en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones ni de seguridad: no debe desplegarse como asistente; toda salida es continuación de texto en bruto.
- Entrenado únicamente con texto web en inglés (ClimbMix); el rendimiento en otros idiomas es débil y no está cuantificado.
- Infraentrenado respecto al óptimo de Chinchilla: 8,76B tokens frente a los ~28B recomendados para 1,38B parámetros, por lo que el autor espera mejoras con entrenamiento adicional.
- Contexto limitado a 2048 tokens, y solo la capa final atiende al contexto completo (patrón deslizante `SSSL`), lo que restringe tareas de contexto largo.
- Riesgo de alucinación y de generar contenido sesgado o tóxico presente en el corpus web, sin filtrado posterior documentado.
- Requiere prefijar los prompts con `<|bos|>`; su omisión degrada la calidad de forma medible.
- Licencia MIT: permite uso comercial y modificación, pero al no haber evaluación de seguridad, cualquier despliegue en producción exige auditoría y filtros propios.
- Soporte de ecosistema limitado: arquitectura modificada que no carga directamente en motores estándar como vLLM o llama.cpp sin adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dengfuping/nanochat-1.4b-d24
- Etapa SFT: https://huggingface.co/dengfuping/nanochat-1.4b-d24-sft
- Etapa RL: https://huggingface.co/dengfuping/nanochat-1.4b-d24-rl
- Colección nanochat 1.4B d24: https://huggingface.co/collections/dengfuping/nanochat-14b-d24-6b1f8fcd1be747ba0b37cbfe
- Dataset de entrenamiento: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
