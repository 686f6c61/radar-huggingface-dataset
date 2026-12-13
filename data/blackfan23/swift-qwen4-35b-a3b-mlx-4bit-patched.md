# blackfan23/Swift-Qwen4-35B-A3B-MLX-4bit-patched

## Resumen

Swift Qwen4-35B-A3B es un derivado del modelo Qwen4-35B-A3B de Qwen, desarrollado por UkisAI, orientado a un razonamiento más eficiente en tokens. El modelo reduce el número de tokens de pensamiento en un 54,2 % (mediana en Terminal-Bench 2.1) y un 48,2 % de media, manteniendo o mejorando los resultados del modelo base en tareas de código, matemáticas, seguimiento de instrucciones y uso de agentes. La ficha describe la versión cuantizada a 4 bits en formato MLX publicada por el usuario blackfan23, un artefacto derivado del modelo original de UkisAI.

La arquitectura subyacente es un transformer MoE con atención híbrida, según se deduce de la mención a los bloques "routed MoE/MLP" y a las "attention layers" en la model card. El identificador del modelo indica 35B de parámetros con 3B activos, aunque el recuento real de safetensors del repositorio cuantizado es de 56.823.261.843 parámetros, cifra que probablemente incluye los pesos del cuantizador y los módulos de visión. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales.

La relevancia de esta publicación radica en su enfoque de eficiencia de razonamiento: en lugar de acortar la longitud del razonamiento de forma directa, el método identifica tokens de alta entropía asociados a sobre-razonamiento patológico y los penaliza. Esta versión MLX 4-bit permite ejecutar el modelo en hardware Apple Silicon, un nicho donde las alternativas de pesos completos resultan inviables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (según model card) |
| Parámetros totales | 56.823.261.843 (safetensors del repo cuantizado); el nombre indica 35B |
| Parámetros activos | 3B (según identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit affine, group size 64 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), GGUF (según tags) |

## Arquitectura y entrenamiento

La model card describe el modelo base como un MoE con atención híbrida. El entrenamiento de Swift Qwen4-35B-A3B combina destilación on-policy contextual (arXiv:2608.07935) con "adaptive entropy-sparing" (arXiv:2611.11901) para razonamiento eficiente. La innovación principal es la destilación on-policy con módulos desacoplados: en los bloques MoE/MLP enrutados se fuerza una reducción agresiva de tokens y mejoras en matemáticas y código, mientras que las capas de atención se anclan con KL respecto al modelo base para preservar la precisión en tareas agénticas de horizonte largo. No se especifican el número de tokens de entrenamiento ni la composición del dataset.

El método no recompensa directamente una longitud de razonamiento más corta, sino que penaliza tokens de alta entropía vinculados a sobre-razonamiento patológico. La versión aquí descrita es una cuantización MLX 4-bit affine con group size 64 del modelo de UkisAI, publicada por blackfan23 con el sufijo "patched", cuyo alcance de parcheo no se detalla.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think).
- Razonamiento matemático y resolución de problemas (evaluado en AIME 2026).
- Generación de código y tareas de ingeniería de software (LiveCodeBench, DeepSWE v1.1).
- Uso de agentes y razonamiento multi-paso (Terminal-Bench 2.1).
- Seguimiento de instrucciones.
- Procesamiento image-text-to-text (pipeline declarado), lo que implica entrada de imágenes.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Agentes de terminal automatizados: el modelo está evaluado en Terminal-Bench 2.1 y su entrenamiento ancla las capas de atención para preservar precisión agéntica de horizonte largo, lo que lo hace adecuado para tareas de shell multi-paso con menos tokens de razonamiento y menor coste por tarea.
- Asistencia de código en local sobre Apple Silicon: la cuantización MLX 4-bit permite ejecutar el modelo en Macs con memoria unificada, integrándolo en editores o pipelines de revisión de código sin GPU dedicada.
- Resolución de problemas matemáticos con presupuesto de tokens ajustado: la reducción del 48,2 % de media en tokens de pensamiento abarata la inferencia en escenarios de competición o verificación formal donde el coste por consulta importa.
- Automatización de ingeniería de software: con mejora de +7,1 pp en LiveCodeBench y +1,2 pp en DeepSWE v1.1 frente al base, encaja en pipelines de generación de parches y corrección de bugs.
- Prototipado multimodal en local: al declarar pipeline image-text-to-text, puede usarse para descripción de imágenes o preguntas sobre capturas en entornos de desarrollo sin conexión.
- Evaluación e investigación de eficiencia de razonamiento: sirve como referencia reproducible para estudiar el efecto de la destilación con entropy-sparing sobre la longitud de cadena de pensamiento.

## Benchmarks y rendimiento

Resultados comparativos del modelo base frente a Swift Qwen4-35B-A3B (BF16, según model card; medias de cinco semillas en evaluaciones de un solo turno):

| Benchmark | Base | Swift | Mejora |
|---|---|---|---|
| Terminal-Bench 2.1 | no disponible | no disponible | +7,0 pp |
| LiveCodeBench | no disponible | no disponible | +7,1 pp |
| AIME 2026 | no disponible | no disponible | +1,3 pp |
| DeepSWE v1.1 | no disponible | no disponible | +1,2 pp |

Reducción de tokens de pensamiento: 54,2 % en mediana (Terminal-Bench 2.1) y 48,2 % de media. Los valores absolutos de cada benchmark no se incluyen en la información disponible. No se han publicado resultados de benchmarks de la versión MLX 4-bit en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 34,8 GB en 4-bit; se necesita al menos esa cantidad de memoria unificada o VRAM, más overhead de contexto y caché KV.
- Hardware objetivo: Apple Silicon con MLX (memoria unificada); no está pensado para CUDA.
- GPU consumer: no aplica en el sentido habitual; encaja en Macs con 48 GB o más de memoria unificada. En GPUs NVIDIA requeriría conversión a otro formato.
- Despliegue: librería MLX (mlx-lm); el tag GGUF sugiere compatibilidad potencial con llama.cpp/Ollama, aunque no se detalla en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift Qwen4-35B-A3B (este, MLX 4-bit) | 35B totales / 3B activos (según nombre) | no disponible | apache-2.0 | MLX safetensors, GGUF | Razonamiento eficiente, +7 pp en Terminal-Bench 2.1 |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | safetensors | Punto de referencia; más tokens de pensamiento |
| Swift Qwen4-35B-A3B (BF16, UkisAI) | 35B totales / 3B activos | no disponible | apache-2.0 | safetensors | Mismo modelo sin cuantizar |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- El repositorio está marcado como `gated: true` en la model card, lo que puede requerir aceptar condiciones de acceso en Hugging Face.
- El sufijo "patched" no se explica en la información disponible; se desconoce qué modificaciones introduce respecto al modelo de UkisAI.
- La cuantización 4-bit puede degradar la precisión frente a BF16, especialmente en tareas de razonamiento largo; no hay benchmarks de la versión cuantizada.
- El recuento de parámetros del repo (56,8B) no coincide con el nombre del modelo (35B); conviene verificar la composición real de pesos antes de planificar el despliegue.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados no especificados; no se garantiza un rendimiento adecuado en castellano.
- Uso comercial permitido por licencia Apache 2.0, pero conviene revisar la licencia del modelo base Qwen4 y las condiciones del modelo de UkisAI.
- Solo disponible para el ecosistema MLX de Apple; no hay pesos para CUDA en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blackfan23/Swift-Qwen4-35B-A3B-MLX-4bit-patched
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de UkisAI: https://ukisai.com
- Producto Swift: https://ukisai.com/products/swift
- Paper de destilación on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper de adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Configuraciones de evaluación: https://github.com/UkisAI/Benchmark_configs
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-4bit/blob/main/LICENSE
