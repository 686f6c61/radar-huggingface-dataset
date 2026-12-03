# llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator

## Resumen

Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator es un ajuste fino del modelo Qwen/Qwen3.8-27B publicado por el contribuidor independiente llmfan46 en Hugging Face. El modelo parte de una versión "abliterada" del Qwen3.8-27B original, obtenida mediante la herramienta Heretic v2.2.0.dev0 con el método Arbitrary-Rank Ablation (ARA), y posteriormente se ha reentrenado con un dataset de traducción japonés-inglés usando Unsloth Studio. El objetivo declarado es doble: reducir drásticamente las negativas del modelo a responder (de 100/100 a 4/100 en la prueba del autor) y mejorar la calidad de la traducción ja→en.

El modelo conserva la arquitectura y el tamaño del Qwen3.8-27B base, con 27.356.728.560 parámetros totales según los pesos en safetensors, y se distribuye bajo licencia Apache 2.0. El pipeline declarado es image-text-to-text y el tag de arquitectura es qwen3_5, lo que indica que hereda las capacidades multimodales del modelo base. Los idiomas declarados son inglés y japonés.

Es relevante ahora porque combina dos tendencias activas en la comunidad open source: por un lado, los procesos de "abliteration" para eliminar el alineamiento de seguridad de modelos instructivos; por otro, los ajustes finos especializados en tareas de traducción para un par de idiomas concreto. El autor mantiene más de 70 modelos gratuitos y advierte de que ha alcanzado el límite de almacenamiento gratuito de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tag `qwen3_5`), pipeline image-text-to-text |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo con safetensors; no se listan GGUF ni otras) |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-27B base, etiquetada en el repo como `qwen3_5` y con pipeline `image-text-to-text`, lo que implica capacidad de procesar entradas de imagen y texto. No se detalla en la información disponible la composición interna de la arquitectura (número de capas, dimensión oculta, mecanismo de atención, etc.) ni la longitud de contexto nativa.

El proceso de entrenamiento consta de dos fases documentadas. Primero, una ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) aplicada con Heretic v2.2.0.dev0 sobre el Qwen3.8-27B, que elimina direcciones de activación asociadas a las respuestas de rechazo. Segundo, un ajuste fino supervisado con Unsloth Studio sobre un dataset de traducción japonés-inglés. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Traducción japonés-inglés, tarea para la que fue específicamente ajustado.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text heredado del base).
- Razonamiento y conocimiento general a nivel MMLU (84,19% de acierto en la evaluación del autor).
- Reducción de negativas y rechazos: 4/100 en la prueba de refusals del autor frente a 100/100 del original.
- Capacidad de respuesta a peticiones que el modelo base rechazaría (contenido "uncensored").
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Traducción profesional japonés-inglés: el ajuste fino específico sobre un dataset ja→en lo hace adecuado para localización de documentación, subtítulos o correspondencia, con la ventaja de un dominio especializado frente al modelo base.
- Traducción de material sensible o controvertido: la reducción de rechazos permite procesar textos con contenido adulto, violento o políticamente delicado que el modelo original declinaría traducir.
- Localización de videojuegos y manga: el soporte de entrada imagen-texto permite procesar capturas con texto japonés y generar la traducción al inglés en un solo paso.
- Investigación sobre alineamiento y seguridad: sirve como caso de estudio de ablación (ARA) y de cómo afecta a las métricas de conocimiento (MMLU) y a la tasa de rechazos.
- Análisis de contenido generado por usuarios en foros japoneses: la ventana de contexto y el multilingüismo permiten resumir y traducir hilos completos.
- Generación de subtítulos bilingües para medios japoneses: combinación de transcripción visual y traducción en un pipeline único.
- Evaluación comparativa de técnicas de "decensoring": útil para medir el impacto de Heretic frente a otros métodos de abliteración sobre el mismo modelo base.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Metrica | Este modelo | Qwen3.8-27B original |
|---|---|---|
| Refusals (prueba del autor) | 4/100 | 100/100 |
| MMLU accuracy global | 84,19% (5911/7021) | 83,32% (5850/7021) |
| MMLU professional_law | 70,06% | 72,10% |
| MMLU moral_scenarios | 75,11% | 71,27% |
| MMLU high_school_psychology | 97,04% | 95,93% |
| MMLU elementary_mathematics | 85,33% | 81,52% |
| MMLU philosophy | 91,19% | 85,53% |
| MMLU high_school_mathematics | no disponible en el extracto | 59,06% |
| MMLU virology | no disponible en el extracto | 52,81% |

El extracto de la model card se interrumpe durante el desglose por asignaturas del modelo Heretic, por lo que no se dispone de todas las puntuaciones parciales. No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 55 GB solo para pesos, más overhead de KV cache; requiere GPUs de 80 GB (A100, H100) o múltiples GPUs.
- Cuantización a 8 bits: en torno a 28-30 GB, viable en una RTX 4090 de 24 GB solo con cuantizaciones más agresivas o en A100 40 GB.
- Cuantización a 4 bits: aproximadamente 14-16 GB, cabe en RTX 4090, RTX 3090 o RTX 4080 de 16 GB.
- No se distribuyen pesos GGUF en el repo; para llama.cpp u Ollama sería necesario convertirlos a partir de los safetensors.
- Opciones de despliegue: transformers (soporte nativo), vLLM y TGI para safetensors; llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator | 27,36 B | no disponible | Apache 2.0 | Ajuste ja→en + abliteración ARA |
| Qwen/Qwen3.8-27B (base) | 27,36 B | no disponible | Apache 2.0 | Modelo original alineado, 100/100 refusals |
| Otros modelos "heretic" de llmfan46 (p. ej. Omega-Darker-Gaslight 24B) | ~24 B | no disponible | no disponible | Misma metodología de abliteración, distinto base |
| Modelos de traducción ja→en dedicados (p. ej. familia NLLB, Marian) | 0,1-13 B | no disponible | varía | Específicos de traducción, sin capacidades generales |

La comparación directa más relevante es con el propio Qwen3.8-27B original, ya que comparten arquitectura y pesos base. Frente a modelos de traducción dedicados, este ofrece capacidades generales y multimodales a costa de un tamaño mucho mayor.

## Limitaciones y advertencias

- El proceso de abliteración elimina salvaguardas de seguridad: el modelo responderá a peticiones que el base rechazaría, con implicaciones legales y éticas en producción.
- El ajuste fino ja→en puede degradar el rendimiento en otras tareas o idiomas no incluidos en el dataset.
- Riesgo de alucinación inherente a los modelos de 27 B, agravado por la reducción de rechazos.
- El benchmark MMLU es el único publicado y procede del propio autor; no hay validación independiente.
- Solo se declaran inglés y japonés; el rendimiento en castellano no está evaluado.
- La model card incluye llamadas a donaciones y avisos sobre límites de almacenamiento; el mantenimiento del repo no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir políticas de plataformas o legislación sobre contenido dañino.
- No se documentan longitudes de contexto, cuantizaciones oficiales ni formatos GGUF; habrá que generarlos.
- El pipeline image-text-to-text sugiere capacidades multimodales, pero no se detallan en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic (proyecto de abliteración): https://heretic-project.org
- Unsloth Studio: https://unsloth.ai/docs/new/studio
- Ko-fi del autor: https://ko-fi.com/llmfan46
