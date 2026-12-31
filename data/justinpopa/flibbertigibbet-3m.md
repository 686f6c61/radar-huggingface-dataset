# justinpopa/flibbertigibbet-3m

## Resumen

Flibbertigibbet-3M es un modelo de lenguaje causal base de 2.999.999 parámetros (con embeddings atados) desarrollado por el usuario justinpopa y publicado en Hugging Face. Se trata de un experimento de arquitectura personalizada orientado a modelos de lenguaje muy pequeños (SLM) entrenados desde cero sobre 23.000 millones de tokens con secuencias de 1.024 tokens, empleando un tokenizador BPE a nivel de bytes con separación de dígitos y un vocabulario de 4.096 entradas.

Su interés radica en la combinación inusual de componentes: Gated GQA en las 12 capas, Attention Residuals con agregaciones softmax aprendidas en profundidad, Value Residual y Cross-Sublayer Attention, RoPE parcial sobre 16 de los 32 canales de cabeza, un MLP compartido ReLU² y un MoE esférico S⁷ top-2 sin pérdida auxiliar de balanceo, todo modulado mediante FiLM. El resultado es un modelo que comprime arquitecturas propias de modelos mucho mayores en menos de 3 millones de parámetros.

Es relevante como referencia reproducible de entrenamiento de SLM con arquitectura custom y como objeto de estudio de dinámicas de entrenamiento a escala extrema. No está destinado a producción: es un modelo base sin ajuste por instrucciones, sin plantilla de chat y con una ventana de contexto de 1.024 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con Gated GQA, Attention Residuals, RoPE parcial, MLP compartido ReLU² y MoE esférico S⁷ top-2 |
| Parámetros totales | 2.999.999 (embeddings atados) |
| Parámetros activos | No disponible como cifra oficial; el MoE top-2 activa 2 de 8 expertos de 16 neuronas cada uno, sobre un MLP compartido de 472 (`ff_dim`) |
| Longitud de contexto | 1.024 tokens (`block_size`) |
| Tipos de cuantización | No disponible en la documentación; entrenamiento en bf16, evaluación en float32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

Configuración detallada:

| Componente | Valor |
|---|---|
| `vocab_size` | 4.096 |
| `hidden_size` | 128 |
| `num_layers` | 12 |
| Cabezas de atención | 4 query / 2 KV, `head_dim` = 32 |
| `rotary_dim` | 16 (`rope_theta` = 10.000) |
| `intermediate` | 472 compartido + 8 x 16 en el MoE S⁷ top-2 |
| Normalización | RMSNorm con upcast a float32, `eps` = 1e-6 |
| Tokenizador | BPE byte-level con separación de dígitos, 4.096 entradas |

Desglose de parámetros:

| Componente | Parámetros | Porcentaje |
|---|---:|---:|
| MLP compartido ReLU² (`w1`, `w2`) | 1.449.984 | 48,33 % |
| Atención (GQA + QK-Norm + head gate + V-Res) | 596.748 | 19,89 % |
| Embeddings (atados) | 524.288 | 17,48 % |
| MoE esférico S⁷ (router + 8 expertos de 16) | 406.380 | 13,55 % |
| Hiper-modulación S⁷ (FiLM + AttnRes + V-Res/XSA + LM FiLM) | 16.071 | 0,54 % |
| Attention Residuals completos (`ar_queries` + `ar_norm`) | 3.328 | 0,11 % |
| RMSNorm por capa (`n1`, `n2`, norm final) | 3.200 | 0,11 % |
| Total | 2.999.999 | 100,00 % |

## Arquitectura y entrenamiento

El modelo apila 12 bloques idénticos sobre un embedding atado de 4.096 x 128. Cada bloque aplica primero Attention Residuals, RMSNorm y una atención Gated GQA con 4 cabezas de consulta y 2 de clave/valor (`head_dim` = 32), QK-Norm, puerta sigmoidea a la salida de cabeza, Value Residual y Cross-Sublayer Attention (XSA); después repite Attention Residuals y RMSNorm antes de un MLP compartido ReLU² de dimensión 472 (3,69x la dimensión del modelo) seguido de un MoE esférico S⁷ top-2 con 8 expertos de 16 neuronas y sin pérdida auxiliar de balanceo. El flujo residual emplea 25 agregaciones softmax aprendidas en profundidad (Full Attention Residuals). La posición se codifica con RoPE parcial sobre 16 de los 32 canales de cabeza con theta = 10.000. La modulación se realiza con FiLM condicionado por S⁷, sesgo de AttnRes, puertas V-Res/XSA y un FiLM en la cabeza LM atada, que en conjunto suman 16.071 parámetros.

El entrenamiento optimiza el objetivo clásico de modelado causal de lenguaje sobre secuencias empaquetadas de 1.024 tokens, sin plantilla de chat ni máscara de pérdida de SFT, y a partir de un único checkpoint genuino, sin fusiones ni souping. El calendario es WSD: 22.500 millones de tokens de preentrenamiento y 500 millones de anneal con decaimiento de tasa de aprendizaje, usando `lr_muon` = 0,025 y `lr_adam` = 0,002 con FastNorMuon + AdamW en bf16. Los datos provienen de web abierta, Cosmopedia, GooAQ y problemas matemáticos reales resueltos (`gsm8k` train, `orca-math-word-problems-200k`, `MetaMathQA` GSM), sin plantillas aritméticas sintéticas. El filtrado de dominio se hizo con centroides TF-IDF del split de entrenamiento y la descontaminación con 10-gramas frente a HellaSwag val, ARC-Easy test, ARC-Challenge test, PIQA val, ArithMark-3.0 y GSM8K test.

## Capacidades

- Generación de texto y modelado causal de lenguaje en inglés como modelo base.
- Evaluación de conceptos básicos en tareas de conocimiento común y razonamiento de sentido común (HellaSwag, ARC, PIQA).
- Aritmética elemental evaluada con ArithMark-3.0 en régimen de zero-shot.
- Tokenizador propio con separación de dígitos, orientado a facilitar el procesamiento numérico.
- Sin soporte de tool calling o function calling: no se documenta plantilla de chat ni ajuste para herramientas.
- Sin capacidades de agente o razonamiento multi-paso documentadas.
- No multimodal: no hay visión, audio ni modo thinking.
- Contexto funcional limitado a 1.024 tokens.

## Casos de uso

- Investigación de arquitecturas: reproducción y ablación de Attention Residuals, GQA con puerta y MoE esférico top-2 sin pérdida de balanceo en un entorno de menos de 3 millones de parámetros, ideal para experimentos académicos de bajo coste.
- Laboratorio docente de entrenamiento de SLM: el modelo y su receta WSD (22,5B + 0,5B tokens) sirven como guía para enseñar preentrenamiento desde cero, descontaminación con 10-gramas y filtrado por centroides TF-IDF.
- Estudios de tokenización numérica: su tokenizador BPE con separación de dígitos permite analizar cómo afecta la tokenización al desempeño aritmético en modelos pequeños.
- Benchmark de pipelines de evaluación: permite validar integraciones con `lm-evaluation-harness` (`num_fewshot=0`, `trust_remote_code=True`, `dtype=float32`) y ArithMark-3.0 con un modelo de huella mínima y 58.032 peticiones.
- Generación de texto local en entornos extremadamente restringidos: con 3 millones de parámetros cabe en CPU o en cualquier GPU, útil para probar infraestructura de inferencia transformers con código remoto.
- Base para experimentos de destilación o ajuste mínimo: el modelo base sin SFT ni plantilla de chat puede servir como punto de partida para probar protocolos de ajuste con fines demostrativos, aunque su calidad resultante no está documentada.

## Benchmarks y rendimiento

Evaluación zero-shot con `lm-evaluation-harness` (`num_fewshot=0`, `trust_remote_code=True`, `dtype=float32`, 58.032 peticiones) y ArithMark-3.0:

| Benchmark | Métrica | Puntuación |
|---|---|---:|
| HellaSwag | `acc_norm` | 28,65 (`27,58` raw) |
| ARC-Easy | `acc_norm` | 41,41 (`42,68` raw) |
| ARC-Challenge | `acc_norm` | 23,89 (`17,66` raw) |
| ARC combinado | media(ARC-Easy, ARC-Challenge) | 32,65 |
| PIQA | `acc_norm` | 60,01 (`60,99` raw) |
| ArithMark-3.0 | `acc` | 35,40 |
| Índice de inteligencia de 3 tareas | (HellaSwag + ARC combinado + PIQA) / 3 | 11,70 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 2.999.999 parámetros, un checkpoint en bf16 ocupa aproximadamente 6 MB de pesos, por lo que la inferencia cabe sobradamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU moderna, dadas las dimensiones reducidas (`hidden_size` = 128, 12 capas); no hay requisito documentado específico.
- Cabe en GPU consumer: sí, en todas las existentes, incluido hardware de gama baja; también es viable en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (flujo documentado); vLLM, llama.cpp, Ollama o TGI no están verificados ni documentados en la información disponible.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---:|---:|---|---|
| Flibbertigibbet-3M | 2.999.999 | 1.024 tokens | Apache 2.0 | Base causal custom: Gated GQA, AttnRes, MoE S⁷ |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables de la misma categoría en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones ni plantilla de chat: no sigue instrucciones y no debe usarse como asistente conversacional.
- Contexto limitado a 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo inglés; no hay soporte multilingüe documentado, y el vocabulario de 4.096 entradas restringe la cobertura de idiomas.
- Riesgo alto de alucinación y de texto incoherente dado el tamaño y las puntuaciones de evaluación (índice de inteligencia de 3 tareas de 11,70).
- Sesgos: no se documentan evaluaciones de sesgos; los datos provienen de web abierta con filtrado por dominio, sin garantías de neutralidad.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar el código antes de cargarlo en entornos sensibles.
- Licencia Apache 2.0 permite uso comercial con atribución, pero la idoneidad funcional del modelo para producción no está respaldada por benchmarks.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe validación de la comunidad ni evidencia independiente de reproducibilidad.
- Arquitectura y tokenizador propios, no estándar, por lo que la compatibilidad con herramientas externas (servidores de inferencia, cuantización) no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/justinpopa/flibbertigibbet-3m
- Repositorio del modelo (code): https://huggingface.co/justinpopa/flibbertigibbet-3m/tree/main
- Benchmark de aritmética citado, ArithMark-3.0: https://huggingface.co/AxiomicLabs/Arithmark-3.0
- `lm-evaluation-harness` (utilizado en la evaluación): https://github.com/EleutherAI/lm-evaluation-harness
