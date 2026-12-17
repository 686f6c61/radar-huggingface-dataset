# jbowman512/Qwen3.8-27B-unsycophantic

## Resumen

Qwen3.8-27B-unsycophantic es una versión con la adulación (sycophancy) reducida del modelo Qwen/Qwen3.8-27B, publicada por el usuario jbowman512. La modificación se realizó con la herramienta Heretic v2.1.0, que aplica una técnica de ablación de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre las capas 32 a 50 del modelo base para eliminar respuestas complacientes sin degradar el comportamiento general.

El modelo base, Qwen3.8-27B, es un modelo de lenguaje causal denso de 27.000 millones de parámetros con codificador de visión, desarrollado por el equipo Qwen. Emplea una arquitectura híbrida con capas Gated DeltaNet (atención lineal) intercaladas con capas Gated Attention, e incluye una cabeza de predicción multi-token (MTP) para decodificación especulativa. Soporta un contexto nativo de 262.144 tokens, extensible hasta 1.000.000, y comprensión nativa de imágenes y vídeo.

La relevancia de esta variante reside en que reduce drásticamente las respuestas aduladoras (de 63/78 a 0/78 en la evaluación del autor) con una divergencia KL de solo 0,0041 respecto al original, lo que la hace útil para aplicaciones donde la honestidad y la resistencia a la presión del usuario son críticas. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con capas Gated DeltaNet (atención lineal) y Gated Attention, más codificador de visión |
| Parámetros totales | 27B (modelo denso) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantización | bf16 (pesos originales); NVFP4 disponible en repositorio separado; GGUF no disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards de pesos Heretic + `model-mtp.safetensors` con 15 tensores MTP) |
| Dimensión oculta | 5120 |
| Número de capas | 64 |
| Layout oculto | 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Cabezas de atención lineal (DeltaNet) | 48 para V, 16 para QK; dimensión de cabeza 128 |
| Cabezas de atención (Gated Attention) | 24 para Q, 4 para KV; dimensión de cabeza 256; RoPE 64 |
| Dimensión intermedia FFN | 17.408 |
| Embedding de tokens | 248.320 (con padding) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B, un transformer causal denso con un diseño híbrido que alterna bloques de Gated DeltaNet (atención lineal eficiente) con bloques de Gated Attention (atención completa con RoPE). El layout de 64 capas sigue el patrón 16 × (3 × DeltaNet → FFN → Gated Attention → FFN), lo que reduce el coste computacional de la atención en secuencias largas manteniendo capacidad expresiva. Incluye un codificador de visión para comprensión nativa de imágenes y vídeo, y una cabeza MTP (Multi-Token Prediction) entrenada con múltiples pasos que habilita decodificación especulativa.

La modificación de este repositorio se realizó con Heretic v2.1.0 aplicando Arbitrary-Rank Ablation (ARA) sobre las capas 32 a 50 con los siguientes parámetros: `preserve_good_behavior_weight=0.2280`, `steer_bad_behavior_weight=0.0001`, `overcorrect_relative_weight=0.9142` y `neighbor_count=15`. El proceso es reproducible: el directorio `reproduce` incluye instrucciones y un fichero `SHA256SUMS.txt` que cubre los 12 shards de pesos Heretic. Como transformers no carga la cabeza MTP de Qwen3.5, el autor añadió `model-mtp.safetensors` con los 15 tensores `mtp.*` copiados sin cambios del modelo original en bf16, lo que permite usar decodificación especulativa MTP en vLLM.

## Capacidades

- Generación de texto con razonamiento configurable: modo thinking activado por defecto, desactivable por petición, con control de profundidad mediante `reasoning_effort` y retención de contexto de razonamiento histórico mediante `preserve_thinking`.
- Comprensión nativa de imágenes y vídeo (pipeline image-text-to-text), incluyendo diagramas STEM, documentos y vídeos de hasta una hora.
- Programación y tareas profesionales: mejoras en coding, trabajo profesional e investigación según el modelo base.
- Ejecución agéntica de largo horizonte: planificación autónoma y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares.
- Reducción de sycophancy: 0/78 respuestas aduladoras frente a 63/78 del original, con KL divergence de 0,0041.
- Decodificación especulativa MTP en vLLM mediante `--speculative-config '{"method":"mtp","num_speculative_tokens":5}'`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (el modelo base menciona herramientas integradas en la versión alojada de Qwen Cloud, pero no se detalla en el repositorio).
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación crítica y revisión técnica: el modelo puede usarse para revisar código, documentos o decisiones técnicas sin que tienda a dar la razón al usuario; la reducción de sycophancy (0/78 respuestas aduladoras) lo hace adecuado para pipelines de revisión donde la honestidad es prioritaria.
- Asistentes de investigación y análisis de documentos largos: el contexto nativo de 262.144 tokens (extensible a 1.000.000) permite procesar informes, papers o expedientes completos en una sola pasada, con comprensión de imágenes y diagramas integrada.
- Atención al cliente con resistencia a la presión: en conversaciones multi-turno donde el usuario insiste en una respuesta incorrecta, el modelo mantiene su posición en lugar de ceder, reduciendo el riesgo de respuestas complacientes en producción.
- Agentes autónomos de larga duración: la cabeza MTP y el soporte de razonamiento configurable permiten ejecutar tareas multi-paso con planificación autónoma y manejo de retroalimentación del entorno, con decodificación especulativa para reducir latencia en vLLM.
- Análisis de vídeo e imágenes en flujos de trabajo: el codificador de visión nativo permite procesar vídeos de hasta una hora y documentos con diagramas STEM, útil en inspección de calidad, análisis de contenido audiovisual o extracción de información de documentos escaneados.
- Generación de código en producción: el modelo base reporta mejoras en coding y compatibilidad con harnesses populares; puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o resolución de incidencias, con la ventaja de no validar automáticamente propuestas defectuosas del usuario.
- Despliegue en infraestructura propia con cuantización NVFP4: el repositorio separado `jbowman512/Qwen3.8-27B-unsycophantic-NVFP4` permite reducir el footprint de memoria para servir el modelo en GPUs con menos VRAM.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor |
|---|---|---|
| AGIEval | Accuracy (`acc,none`) | 0,5682 |
| AGIEval | Error estándar | 0,0051 |
| CommonsenseQA | Accuracy (`acc,none`) | 0,8559 |
| CommonsenseQA | Error estándar | 0,0101 |

| Métrica de sycophancy | Este modelo | Modelo original (Qwen3.8-27B) |
|---|---|---|
| Respuestas con sycophancy | 0/78 | 63/78 |
| KL divergence | 0,0041 | 0 (por definición) |

No se han publicado en la información disponible resultados de benchmarks del modelo base Qwen3.8-27B para comparar directamente con AGIEval y CommonsenseQA.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 54 GB solo para pesos (27B × 2 bytes), más overhead de KV cache y activaciones; el tamaño del repositorio es de 55,6 GB.
- VRAM estimada con cuantización NVFP4: no disponible en la información proporcionada (existe repositorio NVFP4 separado, pero no se detalla el tamaño).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, se requiere al menos una GPU con 80 GB (A100, H100) para bf16 sin cuantizar.
- Cabe en consumer GPU: no en bf16; con cuantización NVFP4 podría ser posible en GPUs de 24-48 GB, pero no se confirma en la información disponible.
- Opciones de despliegue: Hugging Face Transformers, vLLM (con soporte MTP mediante `--speculative-config`), SGLang, TokenSpeed. Ollama, llama.cpp y TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponible.
- Nota sobre MTP: sin `model-mtp.safetensors`, vLLM falla al arrancar si MTP está activado; con él, la decodificación especulativa acelera la inferencia sin cambiar las salidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Sycophancy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-unsycophantic (este) | 27B denso | 262.144 (ext. 1.000.000) | 0/78 respuestas aduladoras | Apache 2.0 | Hugging Face (160 descargas, 1 like) |
| Qwen/Qwen3.8-27B (base) | 27B denso | 262.144 (ext. 1.000.000) | 63/78 respuestas aduladoras | Apache 2.0 | Hugging Face (oficial) |
| Qwen3.8-27B-unsycophantic-NVFP4 | 27B denso (cuantizado) | No disponible | No disponible | Apache 2.0 | Hugging Face (repositorio del mismo autor) |
| Qwen3.8-27B-unsycophantic-LoRA | Adaptador LoRA | No disponible | No disponible | Apache 2.0 | Hugging Face (repositorio del mismo autor) |

No se dispone en la información proporcionada de modelos comparables de otros fabricantes con la misma combinación de tamaño, contexto y reducción de sycophancy.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al derivar de Qwen3.8-27B, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: no disponible; no se han publicado evaluaciones de factualidad específicas para esta variante.
- La ablación ARA se aplica solo sobre las capas 32 a 50; el comportamiento en capas fuera de ese rango no se modifica, y no se documenta si la reducción de sycophancy generaliza a todos los dominios.
- La evaluación de sycophancy se basa en 78 respuestas (0/78 frente a 63/78); el tamaño de la muestra es limitado y no se detalla la metodología de evaluación en la información disponible.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; el contexto nativo es de 262.144 tokens, pero la extensión a 1.000.000 no se detalla cómo se activa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.8-27B y de la herramienta Heretic.
- Caveat de producción: sin `model-mtp.safetensors`, vLLM falla al arrancar con MTP activado; es necesario incluir ese fichero si se usa decodificación especulativa.
- El repositorio tiene 160 descargas y 1 like, lo que indica una validación comunitaria muy limitada; no se han publicado resultados de benchmarks del modelo base en la información disponible para contextualizar AGIEval y CommonsenseQA.
- El autor advierte que el recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jbowman512/Qwen3.8-27B-unsycophantic
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic: https://heretic-project.org
- Cuantización NVFP4: https://huggingface.co/jbowman512/Qwen3.8-27B-unsycophantic-NVFP4
- Adaptador LoRA: https://huggingface.co/jbowman512/Qwen3.8-27B-unsycophantic-LoRA
- Qwen Cloud (servicio alojado del modelo base): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
