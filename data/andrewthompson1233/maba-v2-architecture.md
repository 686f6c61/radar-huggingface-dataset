# AndrewThompson1233/maba-v2-architecture

## Resumen

Maba v2 Architecture es una implementación de referencia en PyTorch de una arquitectura híbrida de lenguaje que combina recurrencia lineal y atención dispersa. La desarrolla el usuario AndrewThompson1233 y se publica en Hugging Face como repositorio de arquitectura más que como modelo entrenado listo para producción. Su propuesta central es un stack macro de 20 capas con una proporción 3:1: quince capas de DGDA (Decoupled Gated Delta Attention), un mecanismo de recurrencia lineal con estado constante, y cinco capas de MABA-SA, atención global dispersa con compresión latente MLA.

El problema que aborda es el coste cuadrático y el crecimiento del KV-cache en contextos largos. Según la model card, el modelo de referencia tiene 101.282.319 parámetros, decodifica con latencia plana de 35-37 ms por token hasta 1.000.000 de tokens y mantiene un KV-cache de 1,20 GB en FP16 para esa longitud, frente a 48,8 GB de una atención densa estándar. Emplea además un esquema posicional sin RoPE basado en decaimiento exponencial recurrente para evitar distorsión de fase en contextos muy largos.

Es relevante ahora porque propone una alternativa sub-cuadrática con decodificación O(1) plana y despliegue en GPU de consumo, en una línea de trabajo que conecta con Mamba-2, RWKV, Gated DeltaNet y las arquitecturas híbridas de Qwen o MiniCPM. La licencia es MOAL-1.0, marcada como "other", y el único idioma declarado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida 3:1 de recurrencia lineal (DGDA) y atención global dispersa (MABA-SA) con compresión latente MLA |
| Parametros totales | 101.282.319 (configuración de referencia) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.000.000+ tokens (NoPE, sin RoPE) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MOAL-1.0 (license: other) |
| Formato de pesos | No disponible; implementación en PyTorch (no se publican safetensors ni GGUF) |

Especificaciones adicionales recogidas en la model card: vocabulario de 32.768 tokens con embeddings factorizados 32.768 → 128 → 640; 20 capas totales (15 DGDA + 5 MABA-SA); dimensión latente de compresión d_c = 128; ventana local deslizante de 128 tokens con 4 sinks; top-32 bloques dispersos (2.048 tokens reunidos); prefijo comprimido jerárquico HCA con ratio 64:1; activación SwiGLU y normalización RMSNorm; decodificación especulativa y multi-token prediction (MTP) entre las capacidades declaradas.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal híbrido con dos tipos de capa intercalados en proporción 3:1. Las capas DGDA implementan una recurrencia lineal con decaimiento exponencial dependiente de datos (α_t) y compuertas desacopladas, de forma que el 75% del cómputo transcurre con estado constante. Las capas MABA-SA aplican atención global dispersa sobre una representación latente comprimida (MLA, d_c = 128) con enrutamiento por centroides en ratio 64:1. La atención de cada capa MABA-SA superpone tres flujos mediante compuertas dependientes de datos: ventana local deslizante de 128 tokens con 4 sinks, recuperación de top-32 bloques (2.048 tokens) y atención de contexto jerárquica sobre un prefijo comprimido 64:1.

El componente diferenciador es el DG-Indexer, un enrutador anti-dilución que combina pooling híbrido 0,5 × (media + máximo) con una penalización por distancia λ · log(1 + Δ) para preservar hechos de un solo token frente al ruido de fondo. La posición se codifica mediante el decaimiento recurrente en lugar de RoPE, lo que según la card evita la distorsión de fase en contextos de un millón de tokens. Los kernels están implementados en Triton para GPU (264.000-375.000 tok/s declarados), con variantes OpenMP para CPU y fallbacks de autograd en PyTorch.

No hay información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. El script de entrenamiento que acompaña al repositorio usa un dataset sintético y entrenamiento distribuido con DDP, lo que sugiere que el artefacto publicado es una implementación de referencia y no un modelo con pesos entrenados a escala.

## Capacidades

- Generación de texto autorregresiva con decodificación de latencia plana hasta 1.000.000 de tokens.
- Recuperación de información en contexto largo: la card reporta recuperación de una aguja única en el token 742.189 con rango 1 sobre 15.625 bloques.
- Razonamiento multi-paso y agentes: las etiquetas incluyen soporte de decodificación especulativa y multi-token prediction (MTP).
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: atención dispersa con enrutamiento por centroides, compresión latente MLA, codificación posicional sin RoPE y kernels Triton fusionados.
- Visión, audio y modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos legales o contractuales de gran extensión: el modelo puede ingerir contratos de cientos de miles de tokens en una sola pasada con un KV-cache de 1,20 GB en FP16, lo que permite responder preguntas sobre cláusulas concretas sin trocear el documento ni perder referencias cruzadas.
- Análisis de repositorios de código completos: con contexto de un millón de tokens y recuperación selectiva por bloques, se pueden formular consultas sobre dependencias y patrones repartidos por todo un monorepositorio.
- Investigación en arquitecturas eficientes: al ser una implementación de referencia en PyTorch con kernels Triton, CPU y fallback, sirve como banco de pruebas para comparar recurrencia lineal frente a atención densa en tareas de needle-in-a-haystack y escalado de contexto.
- Despliegue en GPU de consumo: la latencia plana de 35-37 ms por token y el KV-cache reducido permiten ejecutar inferencia de contexto largo en hardware de gama alta para consumidores, algo inviable con atención densa a esa longitud.
- Registro y auditoría de conversaciones de larga duración: un asistente que mantiene estado recurrente sobre historiales extensos sin que el coste por token crezca con la longitud del historial.
- Extracción de hechos en corpus masivos: el DG-Indexer con penalización por distancia está diseñado para localizar datos puntuales (cifras, identificadores, fechas) enterrados en texto de fondo, útil en pipelines de enriquecimiento de datos.

## Benchmarks y rendimiento

La model card incluye métricas de eficiencia y de recuperación, pero no resultados en benchmarks académicos estándar como MMLU, HumanEval o GSM8K. Se recogen los datos disponibles:

| Metrica | Maba (referencia 101M) | Qwen3.8-Flash-Next | MiniCPM-5 | Transformer denso |
|---|---|---|---|---|
| Topología | Híbrida 3:1 (15 DGDA : 5 MABA-SA) | Híbrida GDN + QSA MoE (6B activos) | CausalLM denso (1B / 2B) | Transformer estándar |
| Paradigma de atención | MLA latente (d_c=128) + centroides 64:1 | Atención dispersa por micro-bloques | GQA densa al 100% | MHA softmax densa al 100% |
| Complejidad de decodificación | O(1) plana (35 ms) | Sublineal O(log L) | Lineal O(L) | Lineal O(L) |
| KV-cache a 131k | 163,6 MB | 640,0 MB | 3,20 GB | 6,40 GB |
| KV-cache a 1M | 1,20 GB | 4,80 GB | 24,50 GB | 48,82 GB |
| Contexto máximo | 1.000.000+ (NoPE) | 262k / 1M (YaRN) | 131.072 (RoPE) | 64.000 (OOM) |

Además, la card declara 264.000-375.000 tokens/s en GPU con los kernels Triton fusionados. No se han publicado resultados de benchmarks académicos en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: con 101,3 millones de parámetros, los pesos en FP16 ocupan aproximadamente 0,2 GB; en FP32, unos 0,4 GB. El factor dominante es el KV-cache: 163,6 MB a 131k tokens y 1,20 GB a 1M tokens en FP16.
- GPU recomendadas: cualquier GPU con soporte Triton para los kernels fusionados; la card cita GPU de consumo para la latencia de 35-37 ms por token. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- GPU de consumo: sí cabe, tanto por tamaño de pesos como por KV-cache, incluso en configuraciones de gama media-alta; el límite práctico es la memoria para el contexto máximo.
- Opciones de despliegue: la implementación es una librería Python propia (`maba_sparse`) sobre PyTorch con kernels Triton, OpenMP para CPU y fallback de autograd. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 35-37 ms/token planos hasta 1M tokens en GPU de consumo; 264.000-375.000 tok/s en GPU con kernels Triton fusionados (cifras de la card, sin condiciones de medición detalladas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maba v2 Architecture | 101,3M (referencia); escalado declarado 100M-30B | 1.000.000+ | Híbrida recurrencia lineal + atención dispersa | MOAL-1.0 | Repositorio de arquitectura en HF, sin pesos entrenados publicados |
| Qwen3.8-Flash-Next | MoE con 6B activos | 262k / 1M (YaRN) | Híbrida GDN + QSA MoE | No disponible | Modelo comercial/abierto de Qwen |
| MiniCPM-5 | 1B / 2B | 131.072 | Transformer denso con GQA | No disponible | Modelo abierto de OpenBMB |
| Transformer denso | Variable | 64.000 (hasta OOM) | MHA softmax densa | No disponible | Referencia genérica |

La comparación debe interpretarse con cautela: Maba v2 es una implementación de referencia con 101M de parámetros, mientras que Qwen3.8-Flash-Next y MiniCPM-5 son modelos entrenados a mayor escala. Las ventajas declaradas de Maba se refieren a eficiencia de memoria y latencia por token, no a calidad de generación.

## Limitaciones y advertencias

- No se publican pesos entrenados ni resultados académicos: el artefacto es una arquitectura de referencia con configuración de 101M, no un modelo listo para producción.
- Solo se declara soporte de inglés; el rendimiento multilingüe no está documentado.
- Las cifras de latencia, throughput y recuperación provienen de la model card del autor y no se han verificado de forma independiente.
- El entrenamiento documentado usa un dataset sintético, por lo que no hay evidencia de calidad en tareas reales.
- Licencia MOAL-1.0 marcada como "other": es necesario revisar el fichero LICENSE antes de cualquier uso comercial, ya que las condiciones no están resumidas en la información disponible.
- Riesgo de alucinación y sesgos: no evaluado en la información proporcionada; al no haber entrenamiento a escala, no hay datos sobre comportamientos indeseados.
- La codificación posicional sin RoPE basada en decaimiento recurrente es una elección no estándar; su estabilidad más allá de un millón de tokens no está validada de forma independiente.
- La integración con ecosistemas de despliegue habituales (vLLM, llama.cpp, Ollama) no está soportada de forma documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AndrewThompson1233/maba-v2-architecture
- Repositorio GitHub: https://github.com/AndrewThompson1233/maba-v2-architecture
- Configuración de referencia: https://huggingface.co/AndrewThompson1233/maba-v2-architecture/blob/main/config.json
- Documento de escalado: https://huggingface.co/AndrewThompson1233/maba-v2-architecture/blob/main/SCALING.md
- Informe de benchmarks: https://huggingface.co/AndrewThompson1233/maba-v2-architecture/blob/main/BENCHMARK_REPORT.md
- Resultados de benchmark en JSON: https://huggingface.co/AndrewThompson1233/maba-v2-architecture/blob/main/benchmark_results.json
- Licencia: https://huggingface.co/AndrewThompson1233/maba-v2-architecture/blob/main/LICENSE
