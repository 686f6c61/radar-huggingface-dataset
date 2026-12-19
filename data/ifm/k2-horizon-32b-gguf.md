# IFM/K2-Horizon-32B-GGUF

## Resumen

K2-Horizon-32B es un modelo de lenguaje denso de 32B parámetros (34,8B incluyendo embeddings de entrada y cabeza LM) desarrollado por IFM, con una ventana de contexto nativa de 512K tokens (524.288). Esta ficha corresponde a la versión GGUF del checkpoint Stage1 del modelo base `IFM/K2-Horizon-32B`, cuantizada para su uso con `llama.cpp`. El modelo pertenece a la familia K2-Horizon, de la que es el miembro denso de mayor tamaño.

La relevancia de esta release radica en tres factores: el contexto extremadamente largo (512K tokens nativos), la publicación completa del proceso de entrenamiento (datos, receta y código de recolección de datos bajo el proyecto DATA_NAVIGATOR) y la disponibilidad de checkpoints intermedios para estudiar la evolución de capacidades durante el entrenamiento. El checkpoint publicado es Stage1; el checkpoint final está anunciado pero aún no disponible.

La versión GGUF ofrece múltiples precisiones (BF16, Q8_0, Q6_K, Q5_K_M, Q5_0 y Q4_K_M) con metadatos de tokenizer y plantilla de chat compatible con `llama.cpp`, lo que facilita el despliegue en entornos locales y servidores de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso |
| Parametros totales | 34,8B (32,2B excluyendo embeddings de entrada y cabeza LM) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_0, Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

K2-Horizon-32B es un transformer decoder-only denso. El tamaño nominal de 32B excluye las capas de embedding de entrada y la cabeza LM; con ellas el recuento asciende a 34,8B parámetros. La ventana de contexto se extiende hasta 512K tokens durante la fase de midtraining, y todos los checkpoints posteriores a esa fase soportan la longitud completa.

El entrenamiento emplea cuatro conjuntos de datos publicados por IFM: `IFM/TxT360-v2`, `IFM/Code-Reasoning`, `IFM/Math-Reasoning` y `IFM/Pretrain-Behaviors`. La receta de entrenamiento y el código de recolección de datos son públicos (colección de datos de entrenamiento en Hugging Face y repositorio DATA_NAVIGATOR en GitHub). El checkpoint disponible corresponde a Stage1; Stage2 está anunciado sin fecha. No se dispone en la información proporcionada de detalles sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con ventana de contexto de 512K tokens.
- Razonamiento, código y matemáticas, evaluado en los mismos benchmarks agénticos, de código y razonamiento que el resto de la familia K2-Horizon.
- Capacidad de conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Plantilla de chat incluida en los archivos GGUF.
- No se dispone de información sobre soporte de tool calling, function calling, modo thinking, visión o audio en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con 512K tokens de contexto nativo, el modelo puede procesar libros completos, bases de código de gran tamaño o expedientes legales en una sola pasada sin técnicas de chunking, lo que reduce la pérdida de información entre fragmentos.
- Generación y revisión de código en repositorios grandes: el contexto largo permite incluir múltiples archivos y dependencias en el prompt, útil para tareas de refactorización, revisión de PRs o generación de tests sobre código existente.
- Razonamiento matemático y resolución de problemas complejos: los datasets específicos de matemáticas y razonamiento del entrenamiento apuntan a un uso en pipelines de resolución de problemas paso a paso.
- Despliegue local con `llama.cpp`: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en hardware de consumo con VRAM limitada, útil para prototipado y desarrollo offline.
- Investigación sobre dinámica de entrenamiento: la publicación de checkpoints intermedios y de la receta completa permite estudiar cómo evolucionan las capacidades a lo largo del entrenamiento.
- Servidores de inferencia con endpoints compatibles: el tag `endpoints_compatible` y las variantes GGUF facilitan la integración en infraestructuras de inferencia existentes basadas en `llama.cpp`.
- Evaluación comparativa de modelos densos de ~30B: el modelo está evaluado en los mismos benchmarks que Qwen3.8-27B, Muse Glimmer-30B e IBM Granite 4.2 30B, lo que facilita su inclusión en estudios comparativos.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con modelos densos de pesos abiertos (Qwen3.8-27B, Muse Glimmer-30B, IBM Granite 4.2 30B) que compara número de parámetros y parámetros activados. Sin embargo, los valores numéricos de los benchmarks (MMLU, HumanEval, GSM8K, etc.) no están disponibles en el texto proporcionado: la tabla aparece truncada en la información recibida.

| Modelo | Parametros | Parametros activos |
|---|---|---|
| K2-Horizon-32B-Stage1 | 32B | 32B |
| Qwen3.8-27B | 27B | 27B |
| Muse Glimmer-30B | 30B | 30B |
| IBM Granite 4.2 30B | 30B | 30B |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según cuantización):
  - BF16: ~70 GB.
  - Q8_0: ~35 GB.
  - Q6_K: ~27 GB.
  - Q5_K_M: ~23 GB.
  - Q5_0: ~22 GB.
  - Q4_K_M: ~20 GB.
- GPU recomendadas: A100 80GB o H100 para BF16; A100 40GB, L40S o RTX 6000 Ada para Q8_0; GPUs de 24 GB (RTX 4090, RTX 3090) para Q4_K_M y Q5_K_M con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4_K_M o Q5_K_M, aunque el contexto de 512K completo requerirá KV cache adicional considerable.
- Opciones de despliegue: `llama.cpp` (requiere versión con soporte de arquitectura K2 Horizon, integrado en mainline desde la release b11454), Ollama y otros frontends basados en GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| K2-Horizon-32B-Stage1 | 32B (34,8B con embeddings) | 512K | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.8-27B | 27B | No disponible | No disponible | No disponible |
| Muse Glimmer-30B | 30B | No disponible | No disponible | No disponible |
| IBM Granite 4.2 30B | 30B | No disponible | No disponible | No disponible |

Los tres modelos comparables aparecen en la tabla de benchmarks de la model card como modelos densos de pesos abiertos de tamaño similar. No se dispone de datos de contexto, licencia ni rendimiento de esos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- El checkpoint publicado es Stage1, no el modelo final; las capacidades pueden cambiar en Stage2.
- El tamaño de 32B en el nombre es aproximado y excluye embeddings y cabeza LM; el recuento real es 34,8B.
- El número de parámetros que muestra la barra lateral de Hugging Face no coincide con el recuento real del modelo porque los tensores cuantizados están empaquetados y llevan tensores de escala adicionales.
- Requiere una versión de `llama.cpp` con soporte de arquitectura K2 Horizon (mainline desde b11454); versiones anteriores fallarán al cargar el modelo.
- El contexto de 512K implica un KV cache muy grande; en GPUs de consumo habrá que reducir la longitud efectiva de contexto.
- Riesgo de alucinación: no se han publicado tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar los términos completos.
- El repo GGUF ocupa 205 GB, lo que implica un coste de almacenamiento y descarga considerable si se quieren todas las variantes.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/IFM/K2-Horizon-32B-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-32B
- Colección de datos de entrenamiento: https://huggingface.co/collections/IFM/k2-horizon-training-data
- Repositorio DATA_NAVIGATOR: https://github.com/ifm-ai/DATA_NAVIGATOR
- Release de `llama.cpp` con soporte K2 Horizon (b11454): https://github.com/ggml-org/llama.cpp/releases?page=5#release-b11454
- Paper (arXiv): 2611.21003
