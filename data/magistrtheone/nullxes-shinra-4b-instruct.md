# MagistrTheOne/NULLXES-SHINRA-4B-INSTRUCT

## Resumen

NULLXES SHINRA-4B-INSTRUCT es un modelo de lenguaje causal decoder-only de 3.930 millones de parámetros (3,93B) desarrollado por MagistrTheOne bajo la marca NULLXES Research. Se presenta como la "capa de inteligencia lingüística" del sistema NULLXES y está diseñado para comprensión multilingüe, generación de código, seguimiento de instrucciones, salidas estructuradas y preparación para agentes. Es un ajuste fino (SFT y DPO opcional) de un checkpoint base propio, NULLXES SHINRA-4B-BASE.

La arquitectura es propietaria y no deriva de wrappers de Llama, Mistral, Qwen o GPT-NeoX: implementa `ShinraForCausalLM` con atención GQA (24 cabezas de consulta, 8 de clave-valor), MLP SwiGLU, RMSNorm con QK-norm y RoPE con theta de 1e6 preparado para YaRN. Declara 8.192 tokens de contexto de entrenamiento y una ventana nativa de 32.768 tokens. El vocabulario es de 131.072 tokens con SentencePiece Unigram y byte fallback.

Su relevancia es limitada en el ecosistema abierto: la licencia es propietaria (NULLXES Research License), los pesos no son redistribuibles sin autorización escrita, requiere `trust_remote_code=True` y el repositorio acumula 29 descargas y 1 like en el momento de la consulta. Es un modelo de nicho orientado a integración interna del sistema NULLXES, no a uso general por la comunidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only propietaria (`ShinraForCausalLM`) |
| Parámetros totales | 3.926.076.416 (3,93B, embeddings atados) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens de entrenamiento; 32.768 nativos (extrapolación YaRN) |
| Tipos de cuantización | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Inglés, ruso, alemán, francés, español, chino, japonés, coreano y árabe (según model card) |
| Licencia | NULLXES Research License (propietaria, `license:other`) |
| Formato de pesos | safetensors (librería transformers, `custom_code`) |
| Hidden size | 3.072 |
| Capas | 32 |
| Atención | GQA, 24 cabezas de consulta / 8 de clave-valor, dimensión de cabeza 128 |
| MLP | SwiGLU, dimensión intermedia 9.216 |
| Normalización | RMSNorm pre-norm con QK-norm |
| Posiciones | RoPE, theta = 1e6, preparado para YaRN |
| Vocabulario | 131.072 tokens, SentencePiece Unigram con byte fallback |
| Precisión | BF16 |
| Kernels de atención | PyTorch SDPA Flash / FlashAttention-2 |
| Tamaño del repo | 31,4 GB |

## Arquitectura y entrenamiento

El bloque de cada capa sigue el esquema `RMSNorm → GQA+RoPE → residual → RMSNorm → SwiGLU → residual`, con RMSNorm final y cabeza LM atada a los embeddings. La atención usa GQA con 24 cabezas de consulta y 8 de clave-valor, lo que reduce el coste de memoria del KV cache frente a atención multi-cabeza completa. La inclusión de QK-norm y RoPE con theta de 1e6 apunta a estabilidad en contextos largos, y la model card indica que la ventana nativa de 32.768 tokens se obtiene por extrapolación YaRN sobre un entrenamiento a 8.192.

El entrenamiento consta de tres etapas. El preentrenamiento (SHINRA_PRETRAIN_V1, presupuesto de 200B tokens según las limitaciones declaradas) mezcla 40% FineWeb-Edu, 20% código (python-edu y Stack con licencia), 15% matemáticas y ciencia (OpenWebMath, ProofPile-2, peS2o, arXiv completo), 10% libros (PG19 y Gutenberg), 10% Wikipedia en ruso, alemán y francés, y 5% documentación de ingeniería NULLXES (robótica, CUDA). Las cuotas de idioma son 75% inglés, 15% ruso y 10% otros. El pipeline de filtrado incluye ftfy, heurísticas de calidad Gopher/FineWeb, identificación de script e idioma, heurísticas de toxicidad, filtros AST para código y MinHash-LSH con Jaccard 0,80. La etapa SFT usa 30% conversación (Tulu, SmolTalk), 25% código, 20% matemáticas, 15% herramientas/JSON (function calling de Hermes) y 10% general (OpenHermes), empaquetado a 8.192 tokens con pérdida solo en tokens del asistente. La etapa DPO emplea 40% UltraFeedback, 30% preferencias de código Python, 20% mezcla de instrucciones y herramientas, y 10% formato (Orca), con beta = 0,10. El tokenizador se entrenó sobre una muestra representativa de al menos 10.000 millones de caracteres de la misma mezcla.

## Capacidades

- Generación de texto y seguimiento de instrucciones en modo conversacional multi-turno mediante plantilla de chat con roles system, user y assistant.
- Generación de código y asistencia de programación, con soporte de tokens especiales de código.
- Razonamiento matemático y científico, reforzado por la mezcla de preentrenamiento (OpenWebMath, ProofPile-2, arXiv).
- Salidas estructuradas en JSON y borradores de llamadas a herramientas mediante los tokens `<|tool_call|>` y `<|tool_response|>`.
- Preparación para agentes y razonamiento multi-paso, con token de razonamiento dedicado.
- Capacidades multilingües declaradas en nueve idiomas: inglés, ruso, alemán, francés, español, chino, japonés, coreano y árabe.
- Procesamiento de documentos largos mediante el token `<|document|>` y ventana nativa de 32.768 tokens.
- Modo de razonamiento explícito a través de etiquetas think (token `<|reasoning|>`).
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistente de atención al cliente multilingüe: el modelo puede mantener conversaciones multi-turno en nueve idiomas y aprovechar la ventana de 32.768 tokens para incluir historial extenso o documentación de producto en el contexto, con salidas controladas por la plantilla de chat.
- Generación de código en pipelines internos: su mezcla de SFT con 25% de código y 30% de preferencias de código Python en DPO lo hace adecuado para autocompletado, revisión y generación de tests en entornos de desarrollo internos, siempre que la licencia propietaria lo permita.
- Extracción de datos estructurados: los tokens `<|tool_call|>` y `<|tool_response|>` y el entrenamiento con 15% de herramientas/JSON permiten generar objetos JSON validables para integración con APIs internas.
- Capa lingüística de un sistema de agentes: la model card lo describe explícitamente como la capa de lenguaje detrás de los agentes RAIDEN y AION, encargada de interpretar instrucciones y preparar llamadas a herramientas.
- Resumen y análisis de documentación técnica: el soporte de documentos largos y la inclusión de arXiv completo y documentación de ingeniería en el preentrenamiento lo orientan a resúmenes técnicos y extracción de información de papers o manuales.
- Asistencia educativa en matemáticas y ciencia: la mezcla de preentrenamiento con OpenWebMath y ProofPile-2 permite resolver problemas paso a paso con razonamiento explícito, adecuado para entornos de tutoría internos.
- Prototipado de investigación sobre arquitecturas propias: al no derivar de Llama ni Mistral, sirve como base para estudiar GQA con QK-norm y extrapolación YaRN en un modelo de 4B, siempre dentro de los términos de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe la suite de evaluación prevista (ARC-Challenge, HellaSwag, WinoGrande, TruthfulQA, MMLU, GSM8K, HumanEval, MBPP y needle-in-haystack de 2k a 32k) y los comandos para ejecutarla, pero no incluye cifras obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos, más KV cache y activaciones; en la práctica se recomienda entre 10 y 12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4-5 GB; en 4 bits, alrededor de 2,5-3,5 GB (estimaciones a partir del número de parámetros; no hay cuantizaciones publicadas).
- GPU recomendadas: A100 80GB o H100 para entrenamiento y despliegue a gran escala; el entrenamiento se realizó con 8 GPU A100 80GB en FSDP FULL_SHARD con BF16 y gradient checkpointing.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) en BF16 con margen amplio; en GPU de 8-12 GB requiere cuantización.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `device_map="auto"`; soporte de SDPA Flash y FlashAttention-2. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, y la arquitectura propietaria y la ausencia de pesos GGUF hacen poco probable el despliegue directo en llama.cpp u Ollama sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NULLXES SHINRA-4B-INSTRUCT | 3,93B denso | 8.192 entrenamiento / 32.768 nativo | NULLXES Research (propietaria) | Pesos en HF con `trust_remote_code` | Arquitectura propia, benchmarks no publicados |
| Llama 3.2 3B Instruct | 3,2B denso | 128.000 | Llama 3.2 Community | Pesos abiertos, amplio ecosistema | Arquitectura estándar, soporte en vLLM, llama.cpp y Ollama |
| Qwen2.5 3B Instruct | 3,1B denso | 32.768 (hasta 131.072 con RoPE) | Apache 2.0 | Pesos abiertos, amplio ecosistema | Multilingüe, benchmarks publicados |
| Phi-3.5-mini Instruct | 3,8B denso | 128.000 | MIT | Pesos abiertos, amplio ecosistema | Fuerte en razonamiento y código, benchmarks publicados |

La comparación de rendimiento con estas alternativas no puede establecerse porque SHINRA no publica resultados de benchmarks. En términos de licencia y disponibilidad, SHINRA es el más restrictivo del grupo: no permite redistribución sin autorización escrita y exige código remoto.

## Limitaciones y advertencias

- Capacidad densa de 3,93B: la propia model card reconoce un rendimiento inferior a modelos de clase 70B en razonamiento multi-paso y en idiomas poco frecuentes.
- Presupuesto de preentrenamiento de 200B tokens: está sobrentrenado respecto a la referencia Chinchilla de ~80B para este tamaño, pero muy por debajo de los recuentos de tokens de modelos frontera.
- Contexto largo: por encima de 8.192 tokens depende de extrapolación RoPE con YaRN; la model card recomienda repetir la prueba needle-in-haystack tras cualquier extensión.
- Seguridad: los filtros de toxicidad son heurísticos más clasificadores opcionales, por lo que puede persistir contenido dañino residual.
- Licencia: los pesos son un activo propietario de NULLXES; la redistribución de checkpoints requiere autorización escrita, lo que limita el uso comercial y la integración en productos de terceros.
- Dependencia de código remoto: la carga exige `trust_remote_code=True`, lo que implica ejecutar código del autor y añade riesgo de seguridad en producción.
- Alucinación: no se publican evaluaciones de TruthfulQA ni de tasas de alucinación, por lo que el riesgo no está cuantificado.
- Idiomas: aunque declara nueve idiomas, las cuotas de preentrenamiento concentran el 75% en inglés y el 15% en ruso, con solo un 10% para el resto, lo que sugiere un rendimiento desigual fuera de esos dos idiomas.
- Advertencia de uso: la model card excluye explícitamente decisiones autónomas de alto riesgo, asesoramiento médico o legal y agentes en internet con herramientas sin restricciones.
- Ecosistema: sin cuantizaciones publicadas ni soporte confirmado en vLLM, llama.cpp, Ollama o TGI, el despliegue eficiente requiere trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MagistrTheOne/NULLXES-SHINRA-4B-INSTRUCT
- Licencia (referenciada en la model card): LICENSE dentro del repositorio del modelo
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
