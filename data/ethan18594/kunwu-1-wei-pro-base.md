# eThAn18594/Kunwu-1-Wei-Pro-Base

## Resumen

Kunwu-1-Wei-Pro-Base es un modelo de lenguaje causal de tipo base, entrenado desde cero por Kiln Labs, con tan solo 2.974.546 parámetros (aproximadamente 2,97 millones). Emplea una arquitectura propia denominada WeiNet-v3-Pro, que combina atención FlexAttention con Apple XSA, gating de salida de bajo rango estilo Qwen G1, QK-Norm, Half-RoPE, residuales de atención por bloques al estilo Kimi y bloques feed-forward anchos con activación ReLU². El modelo se distribuye en FP32 mediante safetensors y requiere `trust_remote_code=True`.

El modelo ha sido entrenado sobre 6.300 millones de tokens de texto público en inglés y matemáticas, con un pipeline de limpieza y deduplicación agresivo y descontaminación frente a los conjuntos de evaluación. Su ventana de contexto es de 1.024 tokens y su vocabulario es un BPE a nivel de byte de 2.048 entradas con separación forzada de dígitos. Se trata de un modelo de investigación orientado a explorar arquitecturas eficientes en el régimen de los modelos sub-3M, no un asistente listo para producción.

Su relevancia actual radica en que documenta de forma muy detallada decisiones arquitectónicas poco habituales en modelos de este tamaño (residuales por bloques, XSA, gating de salida, Half-RoPE) y publica una evaluación zero-shot sobre 16.428 preguntas frente a otros modelos de la misma clase. La licencia Apache 2.0 facilita su reutilización y experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WeiNet-v3-Pro (`WeiNetProForCausalLM`), transformer causal no looped |
| Parametros totales | 2.974.546 (FP32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos FP32 en safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32) |

Otros datos técnicos relevantes: `d_model = 192`, `n_heads = 6`, `n_kv_heads = 2` (`d_head = 32`), `d_ff = 392`, 10 capas únicas sin weight sharing, vocabulario de 2.048 tokens, densidad de capas de cómputo del 86,78 % (2.581.330 en backbone y 393.216 en embeddings atados).

## Arquitectura y entrenamiento

WeiNet-v3-Pro es un transformer causal denso de 10 capas con pesos únicos (sin looping de capas, sin destilación de profesor y sin merging de modelos). Incorpora residuales de atención por bloques al estilo Kimi (5 bloques de 2 capas), Apple Exclusive Self-Attention (XSA), un gate de salida de bajo rango estilo Qwen G1 con `r=16`, QK-Norm, Half-RoPE, residuales de valor `V0`, convoluciones causales depthwise con kernel `k=4` y un stem morfológico bilineal seguro en fronteras. La atención se implementa con FlexAttention y máscaras causales en bloque diagonal para aislar documentos, con reinicio de posiciones RoPE por documento y convoluciones con fronteras a cero.

El entrenamiento se realizó sobre 6.300 millones de tokens de datasets públicos de Hugging Face (fineweb-edu, cosmopedia, smollm-corpus, TinyStories, SimpleStories, Wikipedia, WebInstructSub, MegaScience, natural-questions, trivia_qa, sciq, squad, OpenMathInstruct-2, finemath, orca-math y un conjunto matemático específico), con limpieza por fuente, filtrado de repetición de 4-gramas, deduplicación exacta con xxhash y descontaminación frente a 15.876 prompts de los benchmarks. Se usó un optimizador híbrido Muon + AdamW con Z-Loss (`1e-4`), soft-cap de logits (`30.0`) y EMA (`0.992`). Durante el pretraining se empleó una cabeza auxiliar MTP-2 que se anealing a `0.0` y se descarta en la exportación, por lo que no añade parámetros en inferencia.

## Capacidades

- Generación de texto causal en inglés con estructura narrativa y gramatical elemental.
- Modelado de texto educativo y narrativo (cuentos, textos tipo Wikipedia simple, material didáctico).
- Aritmética de nivel escolar: el modelo reporta un 72,50 % en ArithMark-3 (1.000 preguntas), muy por encima de sus competidores de tamaño similar.
- Razonamiento de sentido común básico evaluado en HellaSwag, ARC-Easy, ARC-Challenge y PIQA.
- No soporta tool calling ni function calling de forma nativa (no documentado).
- No soporta agentes ni razonamiento multi-paso (modelo base sin alineación).
- Multilingüe: no, únicamente inglés.
- No dispone de modo thinking, visión ni audio.
- Capacidad de parada limpia mediante el token `<|eos|>` en el checkpoint pulido.

## Casos de uso

- Investigación en arquitecturas eficientes: sirve como banco de pruebas para evaluar residuales por bloques, XSA, gating de salida y Half-RoPE en un régimen de menos de 3M de parámetros, con pesos FP32 y código custom accesible.
- Generación de cuentos cortos y texto narrativo simple: el modelo fue entrenado con TinyStories y SimpleStories, por lo que puede producir relatos breves coherentes en inglés con muestreo moderado (`temperature=0.7`, `top_p=0.9`, `repetition_penalty=1.15`).
- Experimentos educativos y docencia: su tamaño reducido permite ejecutarlo en CPU o GPU de gama baja para demostrar conceptos de tokenización BPE, atención causal y entrenamiento desde cero.
- Generación de preguntas y respuestas de aritmética elemental: útil como componente en pipelines de verificación de operaciones simples o para estudiar cómo emergen capacidades aritméticas en modelos pequeños.
- Benchmarking de arquitecturas: su suite de evaluación zero-shot sobre 16.428 preguntas y su comparativa con TinyBrainBot-3M-v2-Base, GPT-S3-3M y Tokle-3M lo hacen útil como referencia para medir nuevas propuestas arquitectónicas.
- Prototipado de pipelines de inferencia: al ser un modelo de 0,2 GB en FP32, permite validar integraciones con `transformers`, servidores de inferencia y scripts de generación sin coste de hardware significativo.
- Estudio de técnicas de limpieza y descontaminación de datos: la model card documenta con detalle el pipeline de filtrado, útil como caso práctico en cursos de curación de datasets.

## Benchmarks y rendimiento

Resultados publicados por el autor en FP32 zero-shot con normalización `acc_norm` por longitud de bytes, sobre 16.428 preguntas:

| Modelo | Parametros | HellaSwag (10.042) | ARC-Easy (2.376) | ARC-Chall (1.172) | PIQA (1.838) | ArithMark-3 (1.000) | Indice compuesto |
|---|---:|---:|---:|---:|---:|---:|---:|
| Kunwu-1-Wei-Pro-Base (6,30B pulido) | 2,97M | 28,09 % | 34,30 % | 22,44 % | 54,84 % (56,42 % raw) | 72,50 % | 16,29 |
| Kunwu-1-Wei-Pro-Base (6,00B Phase 4 EMA) | 2,97M | 28,09 % | 35,02 % | 21,84 % | 54,95 % (56,58 % raw) | 74,00 % | 16,73 |
| TinyBrainBot-3M-v2-Base | 2,94M | 27,29 % | 33,38 % | 22,53 % | 56,75 % | 45,10 % | 10,39 |
| GPT-S3-3M | 2,97M | 27,68 % | 34,76 % | 23,12 % | 57,02 % | 39,10 % | 9,61 |
| Tokle-3M | 2,91M | 27,20 % | 34,85 % | 23,98 % | 55,01 % | 40,80 % | 8,91 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (el repo completo pesa 0,2 GB); en la práctica cabe en cualquier GPU consumer moderna e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, A100, H100). El modelo no aprovecha GPUs de gama alta por su reducido tamaño.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales y en muchas integradas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada. No se han publicado instrucciones para vLLM, llama.cpp, Ollama o TGI, y al requerir código custom (`WeiNetProForCausalLM`) la compatibilidad con esos motores no está garantizada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Indice compuesto | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Kunwu-1-Wei-Pro-Base | 2,97M | 1.024 | 16,29 (pulido) / 16,73 (Phase 4 EMA) | Apache 2.0 | Hugging Face |
| TinyBrainBot-3M-v2-Base | 2,94M | no disponible | 10,39 | no disponible | Hugging Face |
| GPT-S3-3M | 2,97M | no disponible | 9,61 | no disponible | Hugging Face |
| Tokle-3M | 2,91M | no disponible | 8,91 | no disponible | Hugging Face |

La comparativa se limita a los modelos incluidos por el autor en su suite de evaluación. No se dispone de datos de contexto, licencia ni disponibilidad de los competidores en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin alineación: no ha pasado por RLHF ni DPO, por lo que no sigue instrucciones ni mantiene formato conversacional.
- Conocimiento factual muy limitado: con menos de 3M de parámetros, el conocimiento del mundo es estrecho y las respuestas abiertas pueden alucinar.
- Riesgo de repetición en decodificación greedy; el autor recomienda muestreo con `temperature`, `top_p` y `repetition_penalty`.
- Contexto muy corto (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo inglés; no hay soporte multilingüe.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene revisar el código antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado para aplicaciones de producción con requisitos de calidad.
- No se han publicado datos sobre sesgos; al entrenarse con datasets web y educativos en inglés, es probable que herede sesgos de esas fuentes.
- El checkpoint raíz es una EMA pulida con índice compuesto ligeramente inferior (16,29) al de la Phase 4 EMA (16,73); conviene elegir según el objetivo (coherencia frente a métrica).

## Enlaces

- Hugging Face: https://huggingface.co/eThAn18594/Kunwu-1-Wei-Pro-Base
