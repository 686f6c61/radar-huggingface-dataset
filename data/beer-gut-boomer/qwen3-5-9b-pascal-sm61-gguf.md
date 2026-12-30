# Beer-Gut-Boomer/Qwen3.5-9B-Pascal-sm61-GGUF

## Resumen

Qwen3.5-9B-Pascal-sm61-GGUF es una reedición cuantizada en GGUF del modelo base Qwen/Qwen3.5-9B, producida por el usuario Beer-Gut-Boomer dentro de su iniciativa "Pascal Factory". Su propósito es ofrecer una build de 9.000 millones de parámetros optimizada específicamente para GPUs NVIDIA de arquitectura Pascal (compute capability `sm_61`, gama GP104 como GTX 1070/1080, Quadro P4 y P5000), evitando formatos de tensor incompatibles con esas tarjetas, como BF16, F16, IQ*, Q3_K, Q5_K o MXFP4.

El repositorio incluye seis ficheros GGUF organizados en dos niveles de optimización: tres builds "Tier-1" con recuantización directa a formatos lineales compatibles con Pascal (Q4_K_M, Q6_K y Q8_0), y tres builds "Tier-3" que añaden una matriz de importancia (imatrix) acumulada en FP64, ajuste de adaptadores QDoRA y fusión exacta en FP64 antes de la recuantización. Según la model card, el modelo soporta hasta 32.768 tokens de presupuesto de razonamiento (etiquetas think) y una ventana de contexto de 81.920 tokens.

Su relevancia radica en que buena parte del ecosistema GGUF asume Tensor Cores Ampere/Hopper y CPUs con AVX2/AVX-512, dejando a los usuarios de Pascal con problemas de rendimiento o incompatibilidad. Esta build ataca directamente esa brecha mediante auditoría de tensores, suma SHA256 y una calibración orientada a código y tool calling. El modelo base es propiedad de Qwen y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas recurrentes DeltaNet (según la model card se recomienda Q6_K/Q8_0 para dichas capas); detalles completos no disponibles |
| Parametros totales | 9B (derivados del modelo base Qwen/Qwen3.5-9B); recuento sin verificar según la ficha de HF |
| Parametros activos | no disponible |
| Longitud de contexto | 81.920 tokens (contexto); presupuesto de razonamiento (etiquetas think) de 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (formato lineal compatible con sm_61) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (safetensors no incluido en el repo) |

Tamaños de fichero documentados en la model card:

| Fichero | Tamaño | Tier |
|---|---|---|
| qwen3.5-9b-PF-FP64Master-QDORA-Q4_K_M.gguf | 11,70 GiB | Tier-3 |
| qwen3.5-9b-PF-FP64Master-QDORA-Q6_K.gguf | 13,06 GiB | Tier-3 |
| qwen3.5-9b-PF-FP64Master-QDORA-Q8_0.gguf | 14,68 GiB | Tier-3 |
| qwen35_9b-pascal-Q4_K_M.gguf | 5,19 GiB | Tier-1 |
| qwen35_9b-pascal-Q6_K.gguf | 7,08 GiB | Tier-1 |
| qwen35_9b-pascal_q8_0.gguf | 8,87 GiB | Tier-1 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-9B de Qwen, que según la model card incluye capas recurrentes DeltaNet y recomienda cuantizaciones Q6_K o Q8_0 para preservar su comportamiento. El proceso de producción por parte de Beer-Gut-Boomer consta de tres fases documentadas: primero, un ajuste fino LoRA orientado a código y tool calling (120 pasos sobre proyecciones de atención `q_proj`, `k_proj`, `v_proj`, `o_proj`, con `r=16`, `lora_alpha=32` y tasa de aprendizaje 2e-5 con schedule coseno) sobre 3.783 ejemplos de código y tool calling verificados en ejecución (sin solapamiento con el conjunto de evaluación `coding_eval_v1`); segundo, calibración con `llama-imatrix` sobre el corpus `imatrix_pascal_coding.txt` de aproximadamente 630.000 tokens (40 % Python/C++17/CUDA para sm_61, 25 % tool calls y JSON, 20 % matemáticas y razonamiento, 15 % prosa); y tercero, cuantización lineal estricta a Q4_K/Q6_K/Q8_0 con normas y routers en F32, verificando cero tensores prohibidos mediante `pascal_gguf_audit.py` y sumas SHA256.

Las builds Tier-3 añaden, además de la fase anterior, una matriz de importancia calculada en FP64 con acumuladores de alta precisión, ajuste de adaptadores QDoRA con normas y SSM en F32 sin congelar, y fusión exacta en FP64 antes de la recuantización a Pascal. El autor describe cuatro niveles de optimización (Tier-1 a Tier-4), de los cuales solo se han publicado ficheros Tier-1 y Tier-3 en este repositorio. Los detalles sobre el dataset de preentrenamiento original del modelo base y sobre si hubo RLHF o DPO no están disponibles en la documentación proporcionada.

## Capacidades

- Generación de texto en inglés y otros idiomas (el listado de idiomas no está disponible en la ficha).
- Razonamiento con etiquetas think y presupuesto de hasta 32.768 tokens.
- Generación de código (Python, C++17, CUDA sm_61 entre los dominios destacados en la calibración).
- Tool calling / function calling con formato `<tool_call>` y JSON, reforzado mediante el ajuste LoRA específico.
- Contexto largo de hasta 81.920 tokens, adecuado para tareas de agentes multi-paso.
- Matemáticas y razonamiento (parcialmente subrayados en el corpus de calibración, 20 % del total).
- Conversación multi-turno (tag `conversational`).
- Capacidades multimodales, de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de código en equipos con GPUs Pascal: un desarrollador con una GTX 1080 o una P5000 puede ejecutar la variante Q4_K_M (5,19 GiB) con llama.cpp y obtener un asistente de generación de código compatible con su hardware, que de otro modo sufriría por la falta de Tensor Cores y de soporte BF16.
- Integración en pipelines de tool calling: el modelo ha sido ajustado específicamente sobre 3.783 ejemplos de `<tool_call>`, por lo que puede gestionar llamadas a funciones y respuestas JSON en flujos de automatización, como consultas a APIs REST o ejecución de comandos.
- Agentes multi-paso con contexto largo: los 81.920 tokens de ventana permiten mantener el historial completo de una sesión de agente con múltiples iteraciones de planificación y ejecución, útil en tareas de automatización de pruebas o refactorización.
- Análisis de documentación técnica extensa: con la ventana ampliada, el modelo puede recibir un repositorio de documentación o un informe completo y responder preguntas concretas, útil en equipos con hardware heredado que no pueden tirar de modelos más grandes.
- Calibración de entornos heredados: la build Tier-1 Q8_0 (8,87 GiB) sirve cuando se prioriza fidelidad numérica y el cliente dispone de 16 GB de VRAM, como en la Quadro P5000; la Tier-3 Q8_0 (14,68 GiB) añade mayor precisión por la fusión en FP64.
- Investigación sobre cuantización para arquitecturas híbridas: el repositorio documenta detalladamente el impacto de cada nivel de optimización (Tier-1 frente a Tier-3), resultando útil como referencia metodológica para otros equipos que produzcan GGUFs para sm_61.
- Evaluación de DeltaNet recurrente en contexto largo: la recomendación explícita de usar Q6_K/Q8_0 para las capas DeltaNet permite experimentar con modelos SSM/híbridos en GPUs sin Tensor Cores y medir el efecto de la cuantización en el estado recurrente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según el tamaño de los ficheros GGUF (deja margen para el KV cache y buffers de contexto):
  - Q4_K_M Tier-1 (5,19 GiB): ~6 GB de VRAM con contexto moderado.
  - Q6_K Tier-1 (7,08 GiB): ~8-9 GB de VRAM.
  - Q8_0 Tier-1 (8,87 GiB): ~10-11 GB de VRAM.
  - Q4_K_M Tier-3 (11,70 GiB): ~13-14 GB de VRAM.
  - Q6_K Tier-3 (13,06 GiB): ~15 GB de VRAM.
  - Q8_0 Tier-3 (14,68 GiB): ~16-17 GB de VRAM.
- GPUs objetivo según la model card: gama GP104 de 8-16 GB, es decir, GTX 1070, GTX 1080, Quadro P4 y Quadro P5000. También funciona en GP108-GP102 de menor capacidad con las variantes Q4_K_M Tier-1.
- Caben en GPU de consumo: sí, las variantes Tier-1 están pensadas para GTX 1050 Ti / GTX 1070 / GTX 1080, así como GT 1030 y Quadro P2000 en configuraciones pequeñas (según el texto introductorio, tamaños no detallados).
- Controladores y stack CUDA según la model card: driver 580 LTS (o nvdriver con P2P), CUDA 12.6-12.9 (menor que 13.0), GGUF v3 estándar.
- Opciones de despliegue: llama.cpp (referenciado por las herramientas `llama-imatrix` y `llama-cpp`), y probablemente otros clientes GGUF (Ollama, LM Studio); vLLM y TGI no se mencionan en la documentación proporcionada, y la compatibilidad específica con sm_61 en ellos no está confirmada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Pascal-sm61-GGUF (este) | 9B (recuento sin verificar) | 81.920 tokens (32.768 de razonamiento) | GGUF linear Q4_K/Q6_K/Q8_0, auditoría sm_61 | Apache 2.0 | HF, 8.546 descargas |
| Qwen/Qwen3.5-9B (base) | 9B | 81.920 tokens (presupuesto de razonamiento de 32.768) | Pesos originales del modelo base (no GGUF) | Apache 2.0 | HF (oficial) |
| Otras builds GGUF comunitarias de Qwen3.5-9B | 9B | 81.920 tokens | Formatos variados (pueden usar BF16/F16/IQ*/Q3_K/Q5_K) | Apache 2.0 (según autor) | no disponible |
| Qwen3.5-9B-Pascal-sm61-GGUF Tier-3 frente a Tier-1 | 9B | 81.920 tokens | Tier-3 incluye FP64 I-Matrix + QDoRA frente a Tier-1 solo requantización directa | Apache 2.0 | Mismo repo |

No se han encontrado otros modelos directamente comparables en la información proporcionada (no se dispone de datos de rendimiento de las alternativas ni de repositorios específicos de sm_61).

## Limitaciones y advertencias

- Sesgos: no se han documentado sesgos específicos del modelo base ni del ajuste LoRA en la información proporcionada, pero el sesgo del modelo Qwen3.5-9B original debería asumirse.
- Riesgo de alucinación: al tratarse de un modelo de 9B con ajuste LoRA de 120 pasos, el riesgo de alucinación en código y tool calls existe y conviene validar la salida en producción.
- Limitaciones de idioma: el listado de idiomas no está disponible en la ficha de HF, por lo que no se puede garantizar el rendimiento fuera del inglés sin evaluación previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribución al autor original (Qwen) y al autor del ajuste (Beer-Gut-Boomer).
- Caveats de producción: la build está optimizada para `sm_61`; en GPUs más modernas puede que su rendimiento no sea óptimo comparado con cuantizaciones estándar para Ampere/Hopper. Se requiere driver 580 LTS y CUDA 12.6-12.9 (no 13.0 o superior) según la model card.
- Verificación de pesos: la model card afirma una auditoría con `pascal_gguf_audit.py` y `SHA256SUMS`; se recomienda verificar esos checksums tras la descarga, dado el tamaño del repositorio (65,1 GB) y la multiplicidad de ficheros.
- Los ficheros Tier-3 ocupan entre 11,70 y 14,68 GiB, por lo que las GPUs objetivo (8-16 GB) pueden quedarse cortas en la Q8_0 Tier-3; la recomendación del autor es usar Q6_K/Q8_0 para las capas DeltaNet, lo que implica un compromiso entre tamaño y calidad.
- El modelo base está etiquetado con "recuento de parámetros sin verificar" en la ficha de HF; no se debe inferir el número exacto de parámetros ni el consumo de VRAM a partir del tamaño del repo (65,1 GiB), que incluye las seis variantes GGUF más otros artefactos.
- Las etiquetas que la model card menciona como "think" y las llamadas `<tool_call>` son formatos internos; si se integran en pipelines propios, hay que respetar el formato exacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.5-9B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Espacio y guía de arquitectura Pascal sm_61: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Hub visual sm_61 y GPU Finder: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Colección Tier GP104: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp104-mid-range-tier-816-gb-6b28a1b99c724b64abd44f47
- Suite completa sm_61: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Documentación del pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Apoyo económico al autor (no técnico): https://buy.stripe.com/6oU28r4U30UCfmmd4G2Nq00
- Apoyo económico al autor (no técnico): https://buy.stripe.com/fZueVd3PZavceii9Su2Nq01
- Repositorio llama.cpp (referenciado en los tags): no disponible como enlace directo en la información proporcionada.
