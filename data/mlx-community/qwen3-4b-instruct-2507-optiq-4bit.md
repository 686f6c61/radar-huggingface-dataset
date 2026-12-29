# mlx-community/Qwen3-4B-Instruct-2507-OptiQ-4bit

## Resumen

`mlx-community/Qwen3-4B-Instruct-2507-OptiQ-4bit` es una cuantización mixta de precisión del modelo Qwen3-4B-Instruct-2507 de Qwen (Alibaba), publicada por la comunidad mlx-community con el toolkit mlx-optiq. El modelo base es la variante no-thinking de Qwen3-4B, una actualización de julio de 2025 que elimina las etiquetas think del modelo original y amplía el contexto hasta 256 000 tokens. Esta versión cuantizada ocupa 3,0 GB en disco y está pensada para ejecución local en Apple Silicon mediante MLX.

El problema que resuelve es doble: por un lado, permite ejecutar un LLM de 4 000 millones de parámetros con contexto muy largo en hardware de consumo (Mac con chip de la serie M); por otro, lo hace sin salir del ecosistema MLX ni depender de PyTorch o de servicios en la nube. El esquema de cuantización asigna 4 bits a 129 capas y 8 bits a 124 capas, una mezcla que preserva más precisión en las capas sensibles sin disparar el tamaño en disco.

Es relevante ahora porque combina tres tendencias activas a finales de 2026: la cuantización mixta por capa como estándar de facto (al estilo de los quants mixtos de llama.cpp), la ejecución local de modelos con ventanas de contexto de cientos de miles de tokens, y el auge de MLX como stack nativo para Apple Silicon. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizacion mixta MLX |
| Parametros totales | 4B (el recuento de parametros del repo esta sin verificar; no se infiere tamano de pesos ni VRAM a partir de el) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256k tokens |
| Tipos de cuantizacion | OptiQ mixed-precision: 129 capas a 4 bits, 124 capas a 8 bits; KV cache mixta (`kv_config.json`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), tamano del repo 3,0 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4 000 millones de parámetros. Esta variante "Instruct-2507" es una actualización de la rama Qwen3 que suprime el modo thinking: no genera las etiquetas think del Qwen3 original y responde directamente, lo que reduce la latencia en aplicaciones conversacionales. La ventana de contexto se eleva a 256k tokens. Los detalles de composición del dataset, número de tokens de entrenamiento y si hubo RLHF o DPO no están disponibles en la información proporcionada.

La cuantización se realiza con mlx-optiq, un toolkit nativo de MLX para cuantizar, ajustar y servir LLMs en Apple Silicon. La asignación de bits por capa no se midió sobre este modelo, sino que se reutilizó de `mini-coder-4b-OptiQ-4bit`, que comparte arquitectura y tamaños de capa. El resultado son 129 capas a 4 bits y 124 capas a 8 bits. La etiqueta "4bit" nombra la familia de cuantización, no un promedio, del mismo modo que llama.cpp nombra sus quants mixtos. El modelo incluye además un `kv_config.json` de precisión mixta para la caché KV cuando se sirve con `optiq serve`.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones en modo no-thinking (respuesta directa, sin etiquetas think).
- Razonamiento de varios pasos y matemáticas, heredado de la familia Qwen3.
- Generación de código y asistencia de programación.
- Contexto muy largo: hasta 256k tokens, útil para documentos extensos y conversaciones multi-turno largas.
- Tool calling / function calling según la familia Qwen3 (no detallado en la model card de esta cuantización).
- Capacidades multilingües: no disponibles en la información proporcionada (Qwen3 suele ser multilingüe, pero no se confirma aquí).
- Despliegue como endpoint compatible con OpenAI y Anthropic mediante `optiq serve`.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo corre íntegramente en Apple Silicon con mlx-optiq y 3,0 GB en disco, sin nube, adecuado para privacidad y uso offline.
- Análisis de documentos extensos: con 256k tokens de contexto se pueden resumir, consultar o extraer información de repositorios de código, contratos o informes largos en una sola ventana.
- Generación de código en local: Qwen3-4B tiene buena capacidad de código y puede integrarse en editores o scripts de desarrollo en una máquina de desarrollo con chip M.
- Prototipado de agentes y tool calling: el endpoint compatible con OpenAI y Anthropic de `optiq serve` permite enchufar el modelo a frameworks de agentes sin reescribir integraciones.
- Búsqueda y recuperación sobre corpus largos: el contexto de 256k permite técnicas de long-context RAG con menos fragmentación.
- Evaluación e investigación en cuantización: el repo expone una cuantización mixta por capa (4/8 bits) útil para estudiar el impacto de la asignación de bits en la calidad.
- Servicio de chat interno en una red local: `optiq serve` levanta un servidor HTTP local con API compatible, apto para equipos pequeños sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni comparativas numéricas; tampoco hay datos de la evaluación de la cuantización frente al modelo base en precisión completa.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repo ocupa 3,0 GB en disco; con caché KV y overhead de ejecución típico, se recomienda al menos 6-8 GB de memoria unificada en Apple Silicon. No se dispone de cifra oficial de VRAM.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4). El formato MLX no está pensado para GPU NVIDIA.
- GPU recomendadas: no aplica en el sentido habitual; el modelo está diseñado para Mac con chip M. No es directamente ejecutable en A100, H100 ni RTX 4090 con MLX (sería necesario recurrir al modelo base Qwen3-4B-Instruct-2507 en formato estándar).
- Consumer GPU: cabe en Apple Silicon de gama de entrada por el tamaño en disco, aunque el contexto de 256k exige memoria adicional para la KV cache.
- Opciones de despliegue: MLX + mlx_lm (Python), mlx-optiq (`optiq serve` con API compatible OpenAI/Anthropic). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-OptiQ-4bit (este) | 4B | 256k | MLX safetensors, 4/8-bit mixto, 3,0 GB | Apache 2.0 | Solo Apple Silicon (MLX) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | 256k | safetensors BF16 | Apache 2.0 | Precisión completa, mayor huella |
| mini-coder-4b-OptiQ-4bit | ~4B | no disponible | MLX, 4/8-bit mixto | no disponible | Origen de la asignación de bits reutilizada |
| Cuantizaciones 4-bit GGUF de Qwen3-4B | 4B | 256k (según runtime) | GGUF | Apache 2.0 | Multiplataforma (llama.cpp), no MLX |

No se dispone de benchmarks comparativos publicados para esta cuantización, por lo que no se puede afirmar la equivalencia de calidad frente al modelo base.

## Limitaciones y advertencias

- Sesgos: no documentados en la información disponible; los LLM heredan sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: propio de un modelo de 4B parámetros; mayor probabilidad de errores factuales en tareas abiertas.
- Contexto: 256k tokens anunciados, pero el rendimiento efectivo en ventanas muy largas no está medido en la cuantización.
- Idioma: la lista de idiomas soportados es "no disponible" en esta ficha.
- Licencia: Apache 2.0, permisiva para uso comercial, pero se debe respetar la atribución y las condiciones del modelo base.
- La asignación de bits se reutilizó de otro modelo (mini-coder-4b-OptiQ-4bit) y no se midió sobre este, por lo que no hay garantía de que sea óptima para Qwen3-4B-Instruct-2507.
- La etiqueta "4bit" es de familia, no un promedio de precisión: hay capas en 8 bits.
- Restricción de plataforma: el formato MLX no se ejecuta en GPU NVIDIA ni en Linux con CUDA sin conversión.
- El recuento de parámetros del repo está marcado como no verificado en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-OptiQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo de referencia para la asignación de bits: https://huggingface.co/mlx-community/mini-coder-4b-OptiQ-4bit
- Proyecto mlx-optiq: https://mlx-optiq.com
- Todos los quants OptiQ: https://mlx-optiq.com/models
- Documentación de mlx-optiq: https://mlx-optiq.com/docs/
