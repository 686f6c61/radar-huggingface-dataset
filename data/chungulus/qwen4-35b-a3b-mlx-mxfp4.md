# Chungulus/Qwen4-35B-A3B-MLX-MXFP4

## Resumen

Qwen4-35B-A3B-MLX-MXFP4 es una conversión cuantizada en formato MLX-MXFP4 del modelo multimodal Qwen4-35B-A3B, publicado por el usuario Chungulus. Se trata de un empaquetado de pesos de 4 bits orientado a la inferencia en Apple Silicon mediante el framework MLX, que conserva tanto el codificador visual como el drafter MTP (multi-token prediction) nativo del modelo original para decodificación especulativa.

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35 mil millones de parámetros nominales y aproximadamente 3 mil millones activos por token, disenado para tareas de imagen-texto-a-texto. La conversión mantiene la licencia Apache 2.0 del original, lo que facilita su uso comercial, aunque el repositorio no incluye documentación propia sobre idiomas soportados ni resultados de evaluación.

Es relevante para desarrolladores que trabajan en entornos macOS con chips de la serie M, ya que permite ejecutar un modelo multimodal de gran tamano en memoria unificada con cuantización de 4 bits, evitando la necesidad de GPUs dedicadas. El repositorio ocupa 32,1 GB e incluye pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal con codificador visual y drafter MTP |
| Parametros totales | 55.964.637.075 (inventario safetensors del repo cuantizado) |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (4 bits, formato MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), con config.json que registra los ajustes de cuantización |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35B de parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por inferencia manteniendo una capacidad de representación elevada. Incluye un codificador visual para entradas de imagen, lo que lo sitúa en la categoría image-text-to-text, y un drafter MTP nativo que permite decodificación especulativa multi-token.

La conversión de Chungulus aplica cuantización MXFP4 (microscaling FP4) sobre los pesos originales, un esquema de 4 bits con escalas compartidas por bloques que MLX explota en Apple Silicon. El paquete conserva el codificador visual y el drafter en el subdirectorio `mtp-drafter/`, y los ajustes de cuantización por tensor quedan registrados en `config.json`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de RLHF o DPO del modelo original en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-turno en formato conversacional.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), gracias al codificador visual conservado.
- Decodificación especulativa mediante el drafter MTP incluido, orientada a reducir latencia en generación.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible en la documentación proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX-MXFP4 permite cargar un modelo multimodal de 35B en memoria unificada de equipos con 64 GB o más, sin GPU dedicada, usando `mlx_vlm.generate`.
- Asistentes multimodales de escritorio: al conservar el codificador visual, puede emplearse para describir imágenes, responder preguntas sobre capturas de pantalla o extraer información de documentos escaneados en flujos locales.
- Prototipado rápido de aplicaciones image-text-to-text: el comando de generación de MLX-VLM facilita iterar sobre prompts y evaluar el comportamiento del modelo antes de desplegarlo en infraestructura mayor.
- Generación de texto conversacional en entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen del equipo, lo que encaja en escenarios con información sensible.
- Investigación sobre cuantización de MoE multimodales: el repositorio sirve como referencia para estudiar el impacto de MXFP4 en un modelo con drafter MTP y codificador visual.
- Evaluación de decodificación especulativa: el drafter incluido permite medir ganancias de throughput en MLX frente a generación autoregresiva estándar.
- Desarrollo de demos y pruebas de concepto en macOS: la licencia Apache 2.0 y el formato ligero facilitan distribución interna de prototipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 32,1 GB en MXFP4; se recomienda al menos 48 GB de memoria unificada para margen de trabajo, y 64 GB o más para contexto largo y el codificador visual.
- GPU recomendadas: Apple Silicon de la serie M (M1 Pro/Max/Ultra en adelante) con memoria unificada suficiente; no aplica a GPUs NVIDIA o AMD en este formato.
- Compatibilidad con GPU de consumo: sí, en equipos Apple con memoria unificada adecuada; no es ejecutable directamente en RTX 4090 u otras GPUs discretas sin reconversión de formato.
- Opciones de despliegue: MLX-VLM (rama con soporte Qwen4), `mlx_vlm.generate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-MXFP4 (este) | 55,96B totales / ~3B activos | No disponible | Apache 2.0 | Safetensors MLX MXFP4 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales / ~3B activos | No disponible | Apache 2.0 | Safetensors originales | Hugging Face |
| Otras conversiones MLX de Qwen4 | No disponible | No disponible | Apache 2.0 | MLX | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de rendimiento ni de conversiones alternativas verificables en la información proporcionada.

## Limitaciones y advertencias

- Repositorio sin descargas ni likes en el momento de la consulta: no hay validación comunitaria del funcionamiento del paquete.
- La cuantización MXFP4 de 4 bits puede degradar la calidad respecto al modelo original, especialmente en tareas de razonamiento fino o matemáticas.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de esta conversión.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado en castellano sin pruebas propias.
- Longitud de contexto no especificada en la información disponible.
- Dependencia de una rama concreta de MLX-VLM con soporte Qwen4 y de `--trust-remote-code`, lo que implica ejecutar código del repositorio.
- El tokenizer original requiere Python del checkpoint fuente fijado, según la model card, lo que añade complejidad de despliegue.
- Aunque la licencia es Apache 2.0, conviene revisar el archivo `LICENSE` incluido para los términos exactos de redistribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-MLX-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- MLX-VLM con soporte Qwen4: https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
