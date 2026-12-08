# japan-opendata/gemma-4-12b-it-iq4_nl-gguf

## Resumen
Gemma 4 12B Instruct IQ4_NL GGUF es una cuantización de tipo IQ4_NL, en formato GGUF, del modelo google/gemma-4-12B, publicada por el usuario japan-opendata. El objetivo declarado es ofrecer una variante de 6,716 GB que quepa con holgura en GPUs de consumo de 8 GB de VRAM, manteniendo intactas capacidades de generación de código y razonamiento matemático en japonés, a costa de sacrificar conocimiento factual enciclopédico.

El modelo base cuenta con 11.907.350.576 parámetros, 48 bloques y un tamaño oculto de 3840, con una ventana de contexto de 262.144 tokens. Esta cuantización reduce el peso en disco un 1,306 GB respecto al bundle oficial Q4_K_M de Ollama (8,022 GB) y deja un margen de aproximadamente 1 GB incluso en tarjetas de 8 GB.

Es relevante porque demuestra que es posible ejecutar un modelo de casi 12B con contexto muy largo en hardware de gama media, siempre que la carga de trabajo sea código, matemáticas o razonamiento lógico y no recuperación de conocimiento factual masivo. La model card documenta de forma explícita el trade-off, con mediciones reales de VRAM y benchmarks comparativos sobre la misma GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-12B; 48 bloques, hidden size 3840) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_NL (general.file_type = 25); tensores: 289 IQ4_NL, 40 Q4_K, 338 F32 |
| Idiomas soportados | en, ja, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF version 3 (compatible con llama.cpp y Ollama) |
| Tamano de fichero | 6.716.355.488 bytes (6,716 GB decimal / 6,255 GiB) |
| SHA-256 | d9b640dbff231ee33d1eb7bf6ed4452c997663290aceafaeb120d8b0f0bd3241 |
| Modalidades | Texto, tool calling, toggle de razonamiento (think=true / think=false) |
| Vision (mmproj) | no incluida en este bundle |

## Arquitectura y entrenamiento
El modelo base es un transformer decoder-only de 11,9B parámetros con 48 bloques y dimensión oculta de 3840, según los metadatos incluidos en la model card. La cuantización IQ4_NL combina 289 tensores en IQ4_NL con 40 tensores en Q4_K y 338 tensores en F32 reservados para normalizaciones y escalas de capa, lo que da un total de 667 tensores. Este esquema mixto busca preservar precisión en las capas críticas mientras comprime el grueso de los pesos.

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones específicas de atención o decodificación. La model card tampoco incluye los pesos de draft para decodificación especulativa, por lo que esa técnica no está disponible en este bundle.

## Capacidades
- Generación de texto conversacional multi-turno en inglés, japonés y otros idiomas.
- Generación de código: la model card reporta HumanEval al 100,00% en todos los ensayos realizados.
- Razonamiento matemático, con especial énfasis en japonés (MGSM-JA al 92,50%).
- Razonamiento científico de opción múltiple (ARC-Challenge al 93,00%).
- Tool calling / function calling, según los metadatos del modelo.
- Modo de razonamiento conmutable mediante etiquetas think (think=true / think=false).
- Capacidad multilingüe declarada, con foco en inglés y japonés.
- No incluye capacidades de visión en este bundle (sin mmproj).

## Casos de uso
- Asistencia de programación en local: el modelo mantiene HumanEval al 100% en la evaluación realizada, por lo que puede integrarse en editores o pipelines de CI/CD para autocompletado, generación de tests y revisión de código en máquinas con GPU de 8 GB.
- Razonamiento matemático en japonés: adecuado para tutores o asistentes educativos en japonés que resuelvan problemas tipo MGSM, gracias a su 92,50% en MGSM-JA.
- Agentes con tool calling en entornos con VRAM limitada: el soporte de function calling permite construir agentes multi-paso en estaciones de trabajo modestas.
- Procesamiento de documentos largos: la ventana de 262.144 tokens del modelo base permite resumir o extraer información de contratos, informes o código extenso, aunque con la merma de conocimiento factual documentada.
- Chatbot de atención al cliente en inglés o japonés: conversaciones multi-turno con contexto largo y modo think desactivable para reducir latencia.
- Prototipado e investigación: útil para experimentar con cuantizaciones IQ4_NL y medir el impacto del trade-off precisión/VRAM antes de pasar a Q4_K_M o Q5_K_M en producción.
- Despliegue en edge o estaciones sin GPU dedicada de gama alta: al caber en 8 GB, puede ejecutarse en portátiles con RTX 3060/4060 o similares mediante Ollama o llama.cpp.

## Benchmarks y rendimiento
Evaluación sobre la misma GPU (NVIDIA GeForce RTX 3060 12GB) vía Ollama, con think=false, temperature=0.7, top_p=0.95, top_k=64 y 10 semillas independientes (204 preguntas × 10 ejecuciones = 2.040 inferencias por modelo).

| Benchmark | Preguntas × ejecuciones | Q4_K_M oficial (8,022 GB) | Este IQ4_NL (6,716 GB) | Delta (pt) |
|---|---|---|---|---|
| HumanEval | 20 × 10 | 100,00% ± 0,00% | 100,00% ± 0,00% | ±0,00 |
| MGSM-JA | 20 × 10 | 90,00% ± 2,36% | 92,50% ± 2,64% | +2,50 |
| ARC-Challenge | 50 × 10 | 96,40% ± 0,84% | 93,00% ± 1,70% | -3,40 |
| MMLU-EN | 57 × 10 | 83,86% ± 0,74% | 78,42% ± 0,85% | -5,44 |
| MMMLU-JA | 57 × 10 | 76,14% ± 2,77% | 61,05% ± 2,31% | -15,09 |
| Media ponderada | 204 × 10 | 86,96% | 80,64% | -6,32 |
| Media macro | 5 benchmarks | 89,28% | 84,99% | -4,29 |

Resultados de VRAM medidos con nvidia-smi en RTX 3060 12GB, contexto 4.096:

| Build | Tamano en disco | Delta VRAM real | Offload |
|---|---|---|---|
| Ollama gemma4:12b (Q4_K_M) | 8,022 GB | +8.416 MiB (8,219 GiB) | 100% GPU |
| Este GGUF (IQ4_NL) | 6,716 GB | +7.000 MiB (6,836 GiB) | 100% GPU, 7,101 GB |

## Requisitos de hardware
- VRAM estimada: aproximadamente 7.000 MiB (6,836 GiB) de delta real medido en RTX 3060 12GB con contexto de 4.096 tokens.
- Cabe en GPUs de consumo de 8 GB (RTX 3060, RTX 4060, RTX 3070, etc.), dejando alrededor de 1 GB de margen.
- GPU recomendadas: RTX 3060 12GB (medida), RTX 4060 Ti 8GB o superior; para contexto largo (más de 32K) se recomienda 12 GB o más.
- Opciones de despliegue: Ollama y llama.cpp (formato GGUF v3); compatible con endpoints según los tags.
- Throughput: la model card advierte que las cifras de tok/s dependen de la GPU, el ancho de banda, el contexto y el motor de servicio, y no deben compararse entre GPUs distintas; no se ofrecen cifras concretas en la información disponible.
- No incluye pesos de draft para decodificación especulativa, lo que puede reducir el throughput frente a configuraciones con draft.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este GGUF (IQ4_NL) | 11,9B | 262.144 | GGUF 6,716 GB | Apache 2.0 | Media macro 84,99%; MMMLU-JA 61,05% |
| Ollama gemma4:12b (Q4_K_M) | 11,9B | 262.144 | GGUF 8,022 GB | Apache 2.0 | Media macro 89,28%; MMMLU-JA 76,14% |
| google/gemma-4-12B (original) | 11,9B | 262.144 | safetensors | Apache 2.0 | Pesos completos; requiere más VRAM |

No se dispone en la información proporcionada de comparaciones con otros modelos de la misma categoría (por ejemplo, Llama o Qwen de tamaño similar).

## Limitaciones y advertencias
- Caída notable de conocimiento factual: MMMLU-JA baja 15,09 puntos (61,05% frente a 76,14%) y MMLU-EN baja 5,44 puntos (78,42% frente a 83,86%) respecto al Q4_K_M oficial.
- No recomendado para QA factual enciclopédico en japonés o inglés; para ese uso la model card sugiere Q4_K_M, Q5_K_M o cuantizaciones de mayor precisión.
- Sin capacidades de visión: el proyector mmproj no está incluido.
- Sin pesos de draft para decodificación especulativa.
- Riesgo de alucinación inherente a los modelos de lenguaje; la merma de conocimiento factual puede incrementarlo en dominios enciclopédicos.
- Idiomas: foco declarado en inglés y japonés; el rendimiento en otros idiomas no está documentado.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-12B.
- Las cifras de throughput no deben extrapolarse a otras GPUs o motores de servicio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/japan-opendata/gemma-4-12b-it-iq4_nl-gguf
- Modelo base: https://huggingface.co/google/gemma-4-12B
