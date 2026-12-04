# Jarvis57/Qwen3.5-397B-A17B-FP8

## Resumen

Qwen3.5-397B-A17B-FP8 es una versión cuantizada en FP8 del modelo multimodal Qwen3.5-397B-A17B, desarrollado por el equipo Qwen de Alibaba. Se trata de un modelo causal de lenguaje con codificador de visión que combina una arquitectura híbrida de Gated Delta Networks (atención lineal) y atención con puertas (gated attention) junto con un Mixture-of-Experts disperso. Con 397.000 millones de parámetros totales y 17.000 millones activos por token, está diseñado para ofrecer inferencia de alto rendimiento con latencia y coste reducidos.

El modelo resuelve el problema de desplegar un modelo de escala frontier en infraestructura propia: la cuantización FP8 de grano fino con bloques de 128 reduce el peso del repositorio a 406,2 GB manteniendo, según el autor, métricas de rendimiento casi idénticas a las del modelo original. Es relevante ahora porque integra visión y lenguaje en un entrenamiento de fusión temprana, soporta 201 idiomas y dialectos, y ofrece una ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000.

Esta ficha describe la variante FP8 publicada por el usuario Jarvis57, que conserva la licencia Apache 2.0 del modelo base y es compatible con transformers, vLLM, SGLang y KTransformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de visión; híbrida Gated DeltaNet + gated attention + MoE |
| Parametros totales | 397B (403.397.928.944 según safetensors) |
| Parametros activos | 17B (10 expertos enrutados + 1 compartido) |
| Longitud de contexto | 262.144 tokens nativo; extensible hasta 1.010.000 |
| Tipos de cuantizacion | FP8 de grano fino con block size de 128 |
| Idiomas soportados | 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Otras especificaciones: dimensión oculta 4096, embedding de tokens 248.320 (con padding), 60 capas con layout 15 × (3 × (Gated DeltaNet → MoE) → 1 × (Gated Attention → MoE)), 512 expertos con dimensión intermedia 1024, MTP entrenado con múltiples pasos, tamaño del repositorio 406,2 GB.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que alterna bloques de Gated DeltaNet (atención lineal con 64 cabezas para V y 16 para QK, dimensión de cabeza 128) con bloques de gated attention (32 cabezas para Q, 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones). Cada bloque va seguido de una capa MoE con 512 expertos, de los que se activan 10 enrutados más 1 compartido, con dimensión intermedia de 1024. Esta combinación busca alto throughput con baja latencia, ya que la atención lineal reduce el coste computacional en contextos largos.

El entrenamiento incluye pre-entrenamiento y post-entrenamiento, con fusión temprana sobre tokens multimodales que, según el autor, alcanza paridad con Qwen3 y supera a Qwen3-VL en razonamiento, código, agentes y comprensión visual. Se aplicó RL a escala en entornos de millones de agentes con distribuciones de tareas progresivamente complejas, y se entrenó con MTP (multi-token prediction) en varios pasos. La infraestructura de entrenamiento reporta cerca del 100 % de eficiencia multimodal respecto al entrenamiento solo de texto. La variante FP8 aplica cuantización de grano fino con bloques de 128 sobre los pesos del modelo post-entrenado.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen y texto de entrada).
- Comprensión visual: descripción de imágenes, respuesta a preguntas visuales y tareas image-text-to-text.
- Generación de código y razonamiento matemático.
- Capacidades de agente y razonamiento multi-paso, con RL entrenado en entornos multi-agente.
- Soporte multilingüe amplio: 201 idiomas y dialectos.
- Modo de razonamiento explícito mediante etiquetas think (según la model card del modelo base).
- Tool calling y function calling (la versión alojada Qwen3.5-Plus incluye herramientas integradas y uso adaptativo de herramientas; la variante open weights hereda la base del modelo).
- Predicción multi-token (MTP) entrenada, útil para decodificación especulativa.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla, fotos de productos o documentos escaneados junto con texto en conversaciones multi-turno, aprovechando la ventana de 262.144 tokens para mantener historiales largos sin truncar.
- Análisis de documentos extensos: con contexto extensible hasta 1.010.000 tokens, es adecuado para resumir contratos, informes técnicos o expedientes completos en una sola pasada.
- Generación de código en producción: su soporte de tool calling y su entrenamiento en agentes permiten integrarlo en pipelines de CI/CD para revisión automática, generación de tests y corrección de errores.
- Agentes autónomos multi-paso: el RL entrenado en entornos de millones de agentes lo hace apto para orquestar tareas con planificación, uso de herramientas y verificación de resultados.
- Asistentes de accesibilidad: descripción de imágenes y respuesta a preguntas visuales para usuarios con discapacidad visual, con cobertura de 201 idiomas.
- Investigación académica multilingüe: extracción y síntesis de información de corpus en múltiples idiomas y dialectos, con razonamiento explícito mediante etiquetas think para auditar el proceso.
- Despliegue en infraestructura propia: la cuantización FP8 y la compatibilidad con vLLM, SGLang y KTransformers permiten servir el modelo en clústeres con GPUs de datacenter sin depender de APIs externas.

## Benchmarks y rendimiento

Los datos de benchmarks de la model card se han publicado en formato de imagen y tablas HTML parciales; solo se dispone de forma legible de la sección de conocimiento (MMLU-Pro). El resto de resultados no están disponibles en la información proporcionada.

| Benchmark | GPT5.2 | Claude 4.5 Opus | Gemini-3 Pro | Qwen3-Max-Thinking | K2.5-1T-A32B | Qwen3.5-397B-A17B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 87,4 | 89,5 | 89,8 | no disponible | no disponible | no disponible |

Para el resto de benchmarks (código, matemáticas, agentes, visión) no se han podido extraer resultados legibles en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio FP8 ocupa 406,2 GB; se necesita al menos un nodo con ~512 GB de VRAM agregada para cargar los pesos completos en FP8, más memoria para KV cache y activaciones.
- GPU recomendadas: H100 80 GB (8 unidades para FP8), H200 141 GB (4 unidades), A100 80 GB (8 unidades, aunque FP8 nativo requiere Hopper o superior para máximo rendimiento). En Blackwell (B200) el FP8 se aprovecha de forma nativa.
- No cabe en GPUs de consumo: ni RTX 4090 (24 GB) ni RTX 5090 pueden alojar los pesos FP8 completos; sería necesario cuantizar a 4 bits o menos y usar offloading, con degradación severa.
- Opciones de despliegue: transformers, vLLM, SGLang y KTransformers, según la model card.
- Latencia y throughput: no disponibles en la información proporcionada. La arquitectura híbrida con atención lineal y MoE de 17B activos está diseñada para alto throughput, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-397B-A17B-FP8 | 397B | 17B | 262.144 (ext. 1.010.000) | Apache 2.0 | Hugging Face (esta variante) |
| Qwen3.5-397B-A17B | 397B | 17B | 262.144 (ext. 1.010.000) | Apache 2.0 | Hugging Face (modelo base) |
| K2.5-1T-A32B | 1T | 32B | no disponible | no disponible | no disponible |
| Qwen3-Max-Thinking | no disponible | no disponible | no disponible | propietaria (API) | Alibaba Cloud Model Studio |
| GPT5.2 | no disponible | no disponible | no disponible | propietaria | API |
| Claude 4.5 Opus | no disponible | no disponible | no disponible | propietaria | API |
| Gemini-3 Pro | no disponible | no disponible | no disponible | propietaria | API |

La comparativa se limita a los datos publicados en la model card; los modelos propietarios no exponen parámetros ni licencia de pesos. La ventaja diferencial de esta variante es la disponibilidad de pesos abiertos con licencia Apache 2.0 y cuantización FP8 para despliegue propio.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; un modelo entrenado con 201 idiomas y datos web puede heredar sesgos culturales y lingüísticos, especialmente en idiomas de bajos recursos.
- Riesgo de alucinación: inherente a los modelos de lenguaje de esta escala; el modo de razonamiento con etiquetas think no elimina el riesgo y puede dar falsa sensación de fiabilidad.
- Limitaciones de contexto: aunque el contexto nativo es de 262.144 tokens y se extiende hasta 1.010.000, el rendimiento en la cola del contexto largo puede degradarse; no se han publicado evaluaciones específicas de long-context en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el enlace de licencia del modelo base y las condiciones de los datos de entrenamiento, no detalladas.
- Caveat de producción: esta variante FP8 la publica el usuario Jarvis57, no el equipo oficial de Qwen; no hay garantía de soporte ni de actualizaciones. El rendimiento "casi idéntico" al original es una afirmación del autor de la model card, sin métricas de degradación publicadas por benchmark.
- Requisitos de infraestructura: 406,2 GB de pesos implican un despliegue en clúster; no es viable en hardware de consumo.
- Idiomas: aunque se declaran 201 idiomas, no se especifica el nivel de calidad por idioma; el castellano está presumiblemente cubierto, pero sin datos de evaluación específicos.

## Enlaces

- Hugging Face (esta variante FP8): https://huggingface.co/Jarvis57/Qwen3.5-397B-A17B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Alibaba Cloud Model Studio (Qwen3.5-Plus alojado): https://modelstudio.alibabacloud.com/
- Guía de usuario de Model Studio: https://www.alibabacloud.com/help/en/model-studio/text-generation
