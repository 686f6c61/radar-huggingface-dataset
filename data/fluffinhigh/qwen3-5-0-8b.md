# Fluffinhigh/Qwen3.5-0.8B

## Resumen

Qwen3.5-0.8B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de la variante más pequena de la familia Qwen3.5, con 873 millones de parámetros reales según los pesos en safetensors. El modelo integra un codificador visual y ha sido entrenado con fusión temprana de tokens multimodales, lo que le permite procesar entradas de imagen y texto de forma conjunta. Su propósito declarado es el prototipado, el ajuste fino específico de tareas y la investigación, dado su reducido tamano.

La arquitectura combina capas de atención lineal Gated DeltaNet con capas de atención con compuertas (Gated Attention) en un esquema híbrido de 24 capas, complementado con una red feed-forward de dimensión intermedia 3584. El modelo soporta una longitud de contexto nativa de 262.144 tokens, una cifra notable para su escala. Emplea un vocabulario de 248.320 tokens con embeddings atados a la salida del LM.

La relevancia de este modelo radica en su relación entre contexto extendido, capacidades multimodales y bajo coste computacional. Según la model card, la familia Qwen3.5 alcanza paridad con Qwen3 en razonamiento, código, agentes y comprensión visual, y soporta 201 idiomas y dialectos. Esta variante de 0,8B está pensada para entornos con recursos limitados donde se requiera procesamiento multimodal y ventanas de contexto amplias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet + Gated Attention |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con vLLM, SGLang, KTransformers) |
| Idiomas soportados | 201 idiomas y dialectos (según model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de 24 capas organizadas en 6 bloques de la forma 3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN). Las capas Gated DeltaNet utilizan 16 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Las capas Gated Attention emplean 8 cabezas para Q y 2 para KV, con dimensión de cabeza 256 y dimensión de Rotary Position Embedding de 64. La dimensión oculta es 1024 y la FFN tiene dimensión intermedia 3584. El modelo incorpora Multi-Token Prediction (MTP) entrenado con múltiples pasos.

Según la model card, el entrenamiento incluye fases de pre-entrenamiento y post-entrenamiento, con fusión temprana sobre tokens multimodales. La familia Qwen3.5 se entrenó con RL escalado a entornos de millones de agentes y distribuciones de tareas progresivamente complejas. No se especifican en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset. La infraestructura de entrenamiento reporta una eficiencia multimodal cercana al 100% respecto al entrenamiento solo de texto.

## Capacidades

- Generación de texto y razonamiento en modo thinking y non-thinking.
- Comprensión visual: pipeline image-text-to-text con codificador de visión integrado.
- Generación de código y resolución de problemas matemáticos.
- Soporte de tool calling y function calling (heredado de la familia Qwen3.5).
- Capacidades de agente y razonamiento multi-paso.
- Cobertura multilingüe de 201 idiomas y dialectos.
- Procesamiento de contexto largo de hasta 262.144 tokens.
- Compatibilidad con transformers, vLLM, SGLang y KTransformers.

## Casos de uso

- Prototipado rápido de asistentes multimodales: el modelo puede procesar imágenes y texto en una sola pasada, lo que permite construir demos de descripción de imágenes o respuesta a preguntas visuales sin infraestructura de GPU de gama alta.
- Extracción de información de documentos escaneados: con 262.144 tokens de contexto y codificador visual, puede ingerir documentos completos con tablas e imágenes y responder preguntas sobre su contenido.
- Ajuste fino para dominios específicos: al ser un modelo base de 0,8B con licencia Apache 2.0, es adecuado para fine-tuning en tareas verticales (legal, médico, atención al cliente) con costes de entrenamiento reducidos.
- Clasificación y enrutamiento de consultas en pipelines: su bajo coste de inferencia permite usarlo como primer filtro en sistemas multi-modelo, clasificando o resumiendo entradas antes de derivarlas a modelos mayores.
- Generación de código asistida en entornos con recursos limitados: soporta tool calling y puede integrarse en editores o pipelines de CI/CD para autocompletado y generación de tests.
- Agentes autónomos ligeros: con soporte de razonamiento multi-paso y contexto largo, puede gestionar cadenas de herramientas en entornos de agentes donde el coste por token es crítico.
- Traducción y procesamiento multilingüe: la cobertura de 201 idiomas permite tareas de traducción, resumen y análisis de sentimiento en mercados internacionales.

## Benchmarks y rendimiento

Resultados publicados en la model card (modo non-thinking):

| Benchmark | Qwen3.5-0.8B | Qwen3.5-2B | Qwen3-1.7B | Qwen3-4B-2507 |
|---|---|---|---|---|
| MMLU-Pro | 29.7 | 55.3 | 40.2 | 69.6 |
| MMLU-Redux | 48.5 | 69.2 | 64.4 | 84.2 |
| C-Eval | 46.4 | 65.2 | 61.0 | 80.2 |

No se han publicado en la información disponible resultados de benchmarks de código, matemáticas ni visión para esta variante específica.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 3-4 GB para contexto moderado.
- En cuantización de 8 bits: alrededor de 1 GB para pesos; en 4 bits: aproximadamente 0,5 GB.
- Cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 y superiores, así como en iGPUs con suficiente memoria compartida.
- El contexto de 262.144 tokens requiere KV cache significativa; para ventanas completas se recomienda GPU con 24 GB o más, o bien técnicas de atención eficiente.
- Opciones de despliegue: transformers, vLLM, SGLang, KTransformers (según model card). Compatible con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B | 0,87B | 262.144 | 29.7 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B | ~2B | no disponible | 55.3 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B | 1,7B | no disponible | 40.2 | Apache 2.0 | Hugging Face |
| Qwen3-4B-2507 | 4B | no disponible | 69.6 | Apache 2.0 | Hugging Face |

El modelo de 0,8B obtiene resultados inferiores a sus hermanos mayores en los benchmarks de conocimiento general, lo cual es esperable por su escala. Su ventaja diferencial frente a alternativas de tamano similar es la combinación de contexto de 262.144 tokens y capacidades multimodales en un paquete de menos de 1B de parámetros.

## Limitaciones y advertencias

- Rendimiento limitado en conocimiento factual y razonamiento complejo: MMLU-Pro de 29.7 y C-Eval de 46.4 indican que no es adecuado para tareas que requieran conocimiento enciclopédico profundo.
- Riesgo de alucinación elevado en modelos de esta escala, especialmente en preguntas abiertas o dominios especializados.
- No se especifican sesgos conocidos en la información disponible; se recomienda evaluación propia antes de despliegue en producción.
- La model card no detalla la composición del dataset de entrenamiento, lo que dificulta auditar sesgos de idioma o cultura.
- Aunque soporta 201 idiomas, el rendimiento por idioma no está documentado; es probable que los idiomas con menos representación en el corpus de entrenamiento rindan peor.
- Licencia Apache 2.0 permite uso comercial sin restricciones significativas, pero se recomienda revisar el LICENSE del modelo base Qwen3.5-0.8B-Base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en la misma fecha; no hay evidencia de validación comunitaria.
- El contexto de 262.144 tokens puede degradar la calidad en el extremo superior de la ventana; se recomienda evaluar el rendimiento real con contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fluffinhigh/Qwen3.5-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
