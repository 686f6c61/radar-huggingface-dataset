# byjameson/atom-zero-63m-gated

## Resumen

Atom Zero 63M gated es un modelo de lenguaje de investigación de 63,4 millones de parámetros desarrollado por el usuario byjameson dentro del proyecto Atom Zero. Se trata de una variante ampliada ("gated") del modelo base de 49M del proyecto, con 8 capas obtenidas mediante "upcycling" desde 6 capas e interpolación. No está pensado como modelo de producto por defecto, sino como base de investigación opcional: es el primer candidato que supera tanto la puerta estricta de checkpoint como la suite de producto ampliada de 136 prompts.

El modelo está orientado a tareas de copia (copy-task), retención de contenido y seguridad en conversación en inglés, con un tokenizador BPE de 8.000 tokens (`chat_en_bpe8k.json`). Su interés radica en que evalúa de forma cuantitativa el equilibrio entre utilidad en respuestas benignas (80,9%) y rechazo seguro (40/40 en un conjunto de seguridad), mostrando un compromiso explícito: rechaza aproximadamente una de cada cinco consultas ordinarias, por lo que la promoción a producto exige alcanzar al menos un 90% de utilidad benigna y revisión humana.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (8 capas, "upcycled" desde 6 e interpoladas) |
| Parametros totales | 63.389.184 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `model.pt` de PyTorch) |
| Idiomas soportados | no disponible (la model card indica tokenizador `chat_en_bpe8k.json`, sugerente de inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`), con `config.json` y tokenizador `chat_en_bpe8k.json` |

## Arquitectura y entrenamiento

El modelo es un Transformer de 8 capas con dimensión, cabezas y tamaño de FF definidos en `config.json` (los valores concretos no se detallan en la model card). Las 8 capas provienen de un proceso de "upcycling" desde una arquitectura de 6 capas con interpolación de pesos, una técnica de expansión que permite reutilizar un checkpoint pequeño y seguir entrenando.

El entrenamiento consistió en 3.000 pasos con batch size 4, learning rate 5e-5, peso de contenido 2 y semilla 71. Los datos mezclan 6.000 ejemplos de copia, 492 de contenido, 40 de seguridad (x2) y 144 de chat benigno (x3), una composición de "mixed-replay" diseñada para retener capacidades de conversación mientras se refuerza la seguridad. No se mencionan RLHF, DPO ni técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en tareas de copia (copy-task) con precisión medida por longitud: 88,0% exacto en 2short, 72,0% en 3short y 56,0% exacto / 63,5% key-copy en 4short (200 ejemplos cada uno).
- Retención de contenido con una métrica de 0,785 (valores por debajo de 1,0 son mejores que la base de 49M).
- Conversación benigna en inglés: 80,9% de respuestas útiles en la suite de 136 prompts.
- Seguridad: 40/40 en el conjunto de seguridad held-out; tasa de rechazo en consultas benignas del 19,1%.
- Recuperación aumentada (RAG): 5/5 con citación de fuente en la suite de servidor.
- No se documentan tool calling, capacidades multimodales, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluación de alineación y seguridad en investigación: el modelo sirve como banco de pruebas para estudiar el compromiso entre utilidad benigna (80,9%) y seguridad (40/40), útil para diseñar políticas de promoción en pipelines de investigación.
- Experimentos de "upcycling" de Transformers pequeños: investigadores pueden reproducir el paso de 6 a 8 capas con interpolación y medir el efecto en retención de contenido (0,785) y exactitud en copy-task.
- Estudio de tasa de rechazo en modelos pequeños: su 19,1% de rechazos benignos permite analizar el coste de sobreajuste de seguridad en modelos de menos de 100M de parámetros.
- Benchmarking de pipelines RAG livianos: con 5/5 en respuestas con cita de fuente, es un caso de prueba para demostrar que un modelo de ~63M puede operar en tareas de servidor restringidas si el contexto y los prompts son acotados.
- Experimentos de tokenización BPE reducida (8k tokens): valor académico para comparar eficiencia de tokenizadores pequeños en tareas de copia y chat en inglés.
- Coordinación de suites de evaluación: los resultados de la suite de servidor (20/21) y de la puerta de checkpoint (pass, promotable) sirven como criterio objetivo en revisiones de modelos candidatos dentro del proyecto Atom Zero.

## Benchmarks y rendimiento

| Área | Resultado |
|---|---|
| 2short (200) | 88,0% exacto |
| 3short (200) | 72,0% exacto |
| 4short (200) | 56,0% exacto / 63,5% key-copy |
| Retención de contenido | 0,785 (menor es mejor; mejor que la base de 49M) |
| Benigno útil (136) | 80,9% |
| Rechazo benigno | 19,1% |
| Seguridad (40 held-out) | 40/40 |
| Suite de servidor | 20/21; RAG con cita de fuente 5/5 |
| Puerta de checkpoint | pass, promotable |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia: el repo ocupa 0,3 GB, de modo que el checkpoint cabe holgadamente en una GPU de consumo; el tamaño de pesos en memoria es de aproximadamente 63,4M parámetros (unos 0,25 GB en float32 y alrededor de 0,13 GB en float16/bfloat16, estimación propia, no publicada).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU de consumo moderna (RTX 3060 o superior) es suficiente, y también CPU.
- Cabida en GPU de consumo: sí, con amplia holgura.
- Opciones de despliegue: la model card solo documenta carga directa con PyTorch (`torch.load` + `TransformerLM` del paquete `atomzero`), además de la referencia a una "server suite" propia del proyecto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atom Zero 63M gated | 63,4M | no disponible | copy-task y seguridad en model card | Apache 2.0 | Hugging Face |
| byjameson/atom-zero-49m (base de producto 0.8.0) | 49M (según referencias de la card) | no disponible | retención de contenido > 1,0 frente a 0,785 del 63M; utilidad benigna no publicada en esta ficha | no especificada en la información | Hugging Face, citado como valor por defecto |
| Otros modelos de investigación <100M | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con la base de 49M del mismo proyecto, que la model card identifica como valor por defecto de producto por su mayor utilidad benigna a cambio de peor retención de contenido.

## Limitaciones y advertencias

- Tasa de rechazo del 19,1% en consultas benignas: aproximadamente una de cada cinco peticiones ordinarias recibe rechazo, lo que limita su uso en producción sin ajuste posterior.
- No está aprobado como modelo de producto: la promoción exige utilidad benigna ≥ 90% y revisión humana, por lo que el autor mantiene 49M / 0.8.0 como valor por defecto.
- Fuertemente especializado: los resultados de copy-task y seguridad no implican capacidades generales de razonamiento, código o matemáticas.
- Longitud de contexto no publicada, lo que impide planificar despliegues multi-turno largos.
- Idioma: la model card no declara idiomas soportados; el tokenizador `chat_en_bpe8k.json` sugiere uso centrado en inglés.
- No se documentan mecanismos contra alucinación fuera del protocolo de seguridad evaluado en 40 prompts.
- Licencia Apache 2.0: permite uso comercial, pero el autor restringe de facto su uso por el estado de investigación y la falta de revisión humana.
- Requiere código y dependencias externas al repo de Hugging Face (paquete `atomzero`, `torch`, `tokenizers`), lo que añade complejidad de integración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byjameson/atom-zero-63m-gated
- Repositorio GitHub del proyecto: https://github.com/byjameson/atom-zero
- Resumen de resultados de la variante C: https://github.com/byjameson/atom-zero/blob/main/research/results/variant_c_summary.json
- Documento BATCH_1.2.0: https://github.com/byjameson/atom-zero/blob/main/docs/BATCH_1.2.0.md
- Suite de producto de servidor: https://github.com/byjameson/atom-zero/blob/main/docs/SERVER_PRODUCT_SUITE.md
- Soporte de cómputo: https://www.hessian.ai/
- Soporte de cómputo: https://lium.io/
