# BuboAI/minicpm5-2b-lora-cs-v3

## Resumen

minicpm5-2b-lora-cs-v3 es un adaptador LoRA de precisión FP16 desarrollado por BuboAI sobre el modelo base `openbmb/MiniCPM5-2B`. No se trata de un modelo completo, sino de un ajuste fino de rango 32 (`r=32`, `scale=1.0000`, sin rsLoRA) pensado para ser intercambiable en tiempo de ejecución en dos runtimes concretos: `mlx-swift-lm` (Apple MLX para Apple Silicon) y `BuboCoreMLRunner` mediante un empaquetado `lora_pack` sobre la Neural Engine (IOSurface), además de la carpeta `lora_adapter/` compatible con la librería `peft` de Hugging Face.

El adaptador se entrenó sobre el conjunto o modelo `BuboAI/bubo-vlm-sft-v3` y busca añadir al modelo base capacidades concretas: tool calling con esquemas JSON de estilo OpenAI, integración con Home Assistant (`hyb5`), citación de RAG bajo la convención `# KNOWLEDGE`, brevedad orientada a modo voz y fluidez nativa en checo (CS) e inglés (EN). El repositorio pesa 0,3 GB y el adaptador unificado en FP16 ocupa 100,5 MB repartidos en 588 tensores y 42 capas.

Su relevancia actual es acotada pero específica: es una pieza de despliegue en local sobre hardware Apple, con licencia Apache 2.0, que permite adaptar un modelo de 2B sin recargar los pesos completos y con evaluación declarada de pérdida (`1.2596` en el paso 360) y un smoke test posterior de 6 de 7 sondas superadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer MiniCPM5-2B; r=32, scale=1.0000, use_rslora=False |
| Parametros totales | No disponibles para el adaptador; modelo base de 2B (MiniCPM5-2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (adaptador unificado); cuantizaciones del modelo base no disponibles |
| Idiomas soportados | Checo (cs) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), lora_pack para CoreML ANE, carpeta `lora_adapter/` para peft |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Tiene rango 32, escala 1.0000 y no emplea rsLoRA (`use_rslora=False`), lo que indica un ajuste clásico de bajo rango sobre las matrices del modelo base `openbmb/MiniCPM5-2B`. El adaptador unificado en FP16 contiene 588 tensores distribuidos en 42 capas y ocupa 100,5 MB, con un tamaño total de repositorio de 0,3 GB. Está diseñado para cargarse como contenedor LoRA (`adapters.safetensors` + `adapter_config.json`) en `mlx-swift-lm`, como `lora_pack` en `BuboCoreMLRunner` sobre la Neural Engine, o como subcarpeta `lora_adapter/` en `peft`.

El entrenamiento se realizó sobre `BuboAI/bubo-vlm-sft-v3`, un conjunto orientado a SFT que cubre tool calling con JSON Schema al estilo OpenAI, integración con Home Assistant (`hyb5`), citación de RAG mediante la convención `# KNOWLEDGE`, concisión para modo voz y fluidez en checo e inglés. La mejor pérdida de evaluación reportada es `1.2596` en el paso 360, y la evaluación posterior de humo (post-train smoke eval) superó 6 de 7 sondas. El número total de tokens de entrenamiento, la composición exacta del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y conversación en checo e inglés con fluidez nativa declarada.
- Tool calling con validación mediante esquemas JSON de estilo OpenAI.
- Integración con Home Assistant mediante el protocolo o convención `hyb5`.
- Citación de fuentes en pipelines de RAG mediante la marca `# KNOWLEDGE`.
- Modo voz con respuestas breves y concisas.
- Ejecución local en Apple Silicon mediante MLX y CoreML (Neural Engine), con intercambio de adaptador en tiempo de ejecución.
- Compatibilidad con `peft` para cargar el adaptador sobre el modelo base en entornos Hugging Face.
- Razonamiento multi-paso y comportamiento de agente: no disponibles de forma explícita en la información proporcionada.

## Casos de uso

- Asistente doméstico sobre Home Assistant: el adaptador incorpora la convención `hyb5` y tool calling con JSON Schema, lo que permite invocar servicios y entidades del hogar desde un modelo de 2B ejecutado en local en un Mac o dispositivo Apple Silicon.
- Atención al cliente en checo e inglés: la fluidez nativa en ambos idiomas y el modo voz conciso lo hacen apto para respuestas breves en canales de chat o telefonía automatizada.
- Pipelines de RAG con trazabilidad: la convención `# KNOWLEDGE` obliga o favorece la citación de fragmentos recuperados, útil en asistentes documentales internos donde se debe mostrar la fuente.
- Aplicaciones de escritorio y móviles en Apple Silicon: al ser un adaptador de 100,5 MB cargable con `mlx-swift-lm` o `BuboCoreMLRunner`, se puede integrar en apps nativas sin distribuir un modelo completo de varios gigabytes.
- Intercambio de adaptadores en producción: el mismo modelo base puede atender distintas tareas cargando adaptadores LoRA diferentes en tiempo de ejecución, lo que reduce huella de disco y memoria.
- Prototipado de agentes con function calling: útil para validar esquemas JSON y flujos de herramientas antes de escalar a modelos mayores, con un coste de cómputo reducido.
- Automatización de tareas locales con privacidad: ejecución íntegra en dispositivo sin envío de datos a la nube, adecuada para entornos domésticos o empresariales con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento reportados son la mejor pérdida de evaluación (`1.2596` en el paso 360) y la evaluación de humo posterior al entrenamiento (6 de 7 sondas superadas).

## Requisitos de hardware

- VRAM/unified memory: adaptador FP16 de 100,5 MB; el modelo base MiniCPM5-2B requiere memoria adicional no especificada en la información disponible.
- GPU recomendadas: hardware Apple Silicon con soporte MLX y Neural Engine (CoreML), dado que los runtimes declarados son `mlx-swift-lm` y `BuboCoreMLRunner`.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para el modelo base de 2B; no hay datos específicos de modelos concretos.
- Opciones de despliegue: `mlx-swift-lm` (contenedor LoRA con `adapters.safetensors` y `adapter_config.json`), `BuboCoreMLRunner` (`lora_pack` sobre IOSurface de la ANE) y `peft` en Hugging Face (`lora_adapter/`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuboAI/minicpm5-2b-lora-cs-v3 | Adaptador LoRA r=32 sobre MiniCPM5-2B (100,5 MB en FP16) | No disponible | Eval loss 1.2596; smoke eval 6/7 | Apache 2.0 | Hugging Face, MLX, CoreML |
| openbmb/MiniCPM5-2B | 2B | No disponible en la información | No disponible | No disponible en la información | Hugging Face |
| Otros adaptadores LoRA sobre MiniCPM5-2B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un adaptador LoRA: no funciona de forma autónoma y requiere cargar el modelo base `openbmb/MiniCPM5-2B` con los runtimes compatibles indicados.
- La longitud de contexto y las capacidades de razonamiento no están documentadas; el comportamiento fuera de los dominios de entrenamiento (tool calling, Home Assistant, RAG, voz) puede degradarse.
- El ajuste cubre únicamente checo e inglés; otros idiomas no están garantizados.
- Riesgo de alucinación inherente a modelos de 2B, especialmente en tool calling con esquemas complejos o en citas RAG; conviene validar las salidas JSON y las referencias `# KNOWLEDGE`.
- El smoke eval de 6 de 7 sondas implica que al menos una prueba falló; no se detalla cuál ni su impacto.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base `openbmb/MiniCPM5-2B` antes de desplegar en producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la madurez y el soporte comunitario son muy limitados.
- No se dispone de benchmarks estandarizados (MMLU, HumanEval, GSM8K) que permitan comparar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/minicpm5-2b-lora-cs-v3
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
