# mopdEvaluation/Qwen3.5-9B-GRPO-WebShop

## Resumen

Qwen3.5-9B-GRPO-WebShop es un ajuste fino del modelo base Qwen3.5-9B-Base, publicado por el usuario mopdEvaluation en Hugging Face. El nombre sugiere que se ha aplicado aprendizaje por refuerzo con el algoritmo GRPO (Group Relative Policy Optimization) sobre el entorno WebShop, un benchmark de navegacion web y compra de productos. El modelo conserva la arquitectura multimodal del Qwen3.5-9B original, con un encoder de vision y un lenguaje causal de 9.653 millones de parametros.

El modelo base Qwen3.5-9B, desarrollado por el equipo Qwen de Alibaba, introduce una arquitectura hibrida que combina Gated Delta Networks (atencion lineal) con atencion con compuertas, organizada en un layout de 8 bloques que alternan capas lineales y de atencion completa. Dispone de una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000, y esta entrenado con fusion temprana de tokens multimodales, lo que le permite procesar imagenes y texto de forma conjunta.

La relevancia de esta variante concreta radica en su especializacion mediante RL sobre WebShop, lo que la orienta a tareas de agente interactivo en entornos web. Sin embargo, la model card publicada corresponde integramente al modelo base Qwen3.5-9B, sin que se documenten los detalles del proceso de ajuste GRPO ni los resultados especificos obtenidos en WebShop. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con encoder de vision; hibrida Gated DeltaNet + Gated Attention |
| Parametros totales | 9.653.104.368 (9B) |
| Parametros activos | no disponible (la model card menciona MoE disperso, pero no se especifican parametros activos para esta variante) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible (formato original safetensors; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | 201 idiomas y dialectos segun la model card del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura hibrida con 32 capas organizadas en 8 bloques de la forma 3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN). Las capas Gated DeltaNet usan atencion lineal con 32 cabezas para V y 16 para QK, con dimension de cabeza 128. Las capas de atencion con compuertas usan 16 cabezas para Q y 4 para KV, con dimension de cabeza 256 y dimension de RoPE de 64. La dimension oculta es 4096, la dimension intermedia del FFN es 12288 y el vocabulario tiene 248.320 tokens (con padding). El modelo incorpora Multi-Token Prediction (MTP) entrenado con multiples pasos.

El entrenamiento del modelo base combina preentrenamiento y postentrenamiento con fusion temprana de tokens multimodales, alcanzando paridad con Qwen3 en tareas de texto y superando a Qwen3-VL en razonamiento, codigo, agentes y comprension visual. Se aplico RL a escala en entornos multi-agente con distribuciones de tareas progresivamente complejas. La variante aqui descrita anade un ajuste con GRPO sobre el entorno WebShop, aunque la model card no detalla el numero de pasos, la composicion del dataset de RL ni los hiperparametros empleados.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text): procesa imagenes y texto conjuntamente.
- Razonamiento, codigo y matematicas, con rendimiento declarado en benchmarks como MMLU-Pro (82,5) y MMLU-Redux (91,4).
- Comprension visual y respuesta a preguntas sobre imagenes.
- Soporte de agentes y razonamiento multi-paso, reforzado en esta variante mediante RL sobre WebShop.
- Capacidades multilingues ampliadas a 201 idiomas y dialectos.
- Compatibilidad con tool calling y function calling segun el ecosistema Qwen3.5 (no detallado especificamente en la model card de esta variante).
- Modo de razonamiento extendido (etiquetas think) heredado de la familia Qwen3.5.
- Compatibilidad con vLLM, SGLang, KTransformers y Hugging Face Transformers.

## Casos de uso

- Agente de navegacion web y compra automatizada: el ajuste GRPO sobre WebShop entrena al modelo para interpretar instrucciones de compra, navegar por catalogs de productos y seleccionar articulos, lo que lo hace adecuado para prototipos de agentes de comercio electronico.
- Automatizacion de atencion al cliente con contexto largo: la ventana de 262.144 tokens permite gestionar conversaciones multi-turno extensas con historial completo e imagenes adjuntas (capturas, productos).
- Analisis de documentos e imagenes: al ser un modelo image-text-to-text, puede extraer informacion de capturas de pantalla, formularios o catalogos y responder preguntas sobre ellos.
- Generacion de codigo en pipelines: su rendimiento en tareas de codigo y su compatibilidad con vLLM y SGLang permiten integrarlo en flujos de CI/CD para generacion y revision de codigo.
- Razonamiento multi-paso sobre entornos simulados: el entrenamiento con RL en entornos multi-agente del modelo base lo habilita para tareas de planificacion y resolucion de problemas con recompensas.
- Despliegue multilingue: con 201 idiomas soportados, puede usarse en sistemas de atencion o traduccion para mercados regionales diversos.
- Investigacion en RL para agentes: sirve como punto de partida para experimentos de GRPO y evaluacion en WebShop u otros entornos de agente.

## Benchmarks y rendimiento

Los datos de benchmarks publicados corresponden al modelo base Qwen3.5-9B, no a la variante ajustada con GRPO-WebShop. No se han publicado resultados especificos de WebShop para esta variante.

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | 91,4 | no disponible |

No se han publicado resultados de benchmarks especificos de la variante GRPO-WebShop en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16): aproximadamente 19,3 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB.
- En cuantizacion de 8 bits: aproximadamente 10-11 GB de VRAM.
- En cuantizacion de 4 bits: aproximadamente 5-6 GB de VRAM, lo que permite ejecucion en GPUs de consumo.
- GPUs recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) para bf16 ajustado; RTX 3090/4080 para cuantizacion 8 bits; RTX 3060 12 GB o superiores para 4 bits.
- Cabe en GPU de consumo: si, en cuantizacion 4 u 8 bits; en bf16 requiere 24 GB o mas.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers, llama.cpp y Ollama (mediante conversion a GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-GRPO-WebShop | 9B | 262.144 (ext. 1.010.000) | 82,5 (base) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | 4B | no disponible | 79,1 | Apache 2.0 | Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE) | no disponible | 80,9 | Apache 2.0 | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | 74,8 | no disponible | no disponible |

## Limitaciones y advertencias

- La model card publicada corresponde al modelo base Qwen3.5-9B y no documenta el ajuste GRPO ni el entorno WebShop; no hay informacion sobre el proceso de entrenamiento especifico de esta variante.
- El repositorio presenta 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada; el modelo base declara cobertura de 201 idiomas, pero no se detalla el rendimiento por idioma.
- La especializacion en WebShop puede degradar el rendimiento general fuera del dominio de navegacion web y compra.
- Aunque la licencia es Apache 2.0, conviene verificar los terminos del modelo base Qwen3.5-9B en su repositorio original antes de uso comercial.
- No se especifican parametros activos ni detalles del MoE para esta variante, lo que dificulta estimar costes de inferencia con precision.
- El contexto extensible a 1.010.000 tokens puede requerir hardware significativamente mayor y no se garantiza su calidad en toda la longitud.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-9B-GRPO-WebShop
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
