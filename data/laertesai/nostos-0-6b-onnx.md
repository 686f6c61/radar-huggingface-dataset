# LaertesAI/Nostos-0.6B-ONNX

## Resumen
Nostos-0.6B-ONNX es la exportación a formato ONNX en precisión fp32 (sin cuantizar) del modelo base LaertesAI/Nostos-0.6B, publicado por el mismo autor. El modelo base es un modelo de lenguaje pequeño de aproximadamente 600 millones de parámetros, de arquitectura tipo Qwen3, orientado a la ejecución local y en el borde, con capacidades destacadas de tool calling, function calling, generación de JSON estructurado y comportamiento de abstención (el modelo puede declinar responder cuando no tiene información suficiente). Está pensado para pipelines con `onnxruntime` y `optimum`, lo que facilita su despliegue en entornos donde no se usa PyTorch directamente.

La relevancia de esta ficha radica en que Nostos-0.6B está orientado a agentes ligeros y aplicaciones de IA local: incluye soporte explícito para MCP, automatización de tareas con herramientas y salida JSON, y está entrenado o ajustado para inglés y alemán. Este repositorio en concreto es un export ONNX sin cuantizar; los benchmarks publicados por el autor corresponden al modelo principal y no se han vuelto a medir sobre esta exportación.

El modelo base pertenece a la familia Qwen3, lo que condiciona el uso de su plantilla de chat y de la gestión de caché KV en `optimum-onnx`, como se detalla en la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según tags y configuración del modelo base) |
| Parametros totales | ~0,6 mil millones (600M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | fp32 sin cuantizar en este repo; existe una build GGUF con cuantizzaciones (no detalladas) |
| Idiomas soportados | inglés (en), alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura de la familia Qwen3, tal y como indican los tags del repositorio y la advertencia de la model card sobre el tamaño de caché derivado por `optimum-onnx` (que debe asignarse a partir de `config.head_dim`). La model card no documenta detalles del corpus de entrenamiento, número de tokens, procesos de RLHF/DPO ni innovaciones técnicas específicas del modelo base; únicamente se ofrece información sobre el proceso de exportación a ONNX para `onnxruntime` y `optimum`.

Esta exportación es un volcado directo en fp32 del modelo principal, e incluye el comportamiento de tool calling y abstención del modelo base. No se ha aplicado ninguna técnica de compresión o aceleración en este repositorio; la build GGUF enlazada por el autor es la vía recomendada para despliegues con cuantización.

## Capacidades
- Generación de texto conversacional en inglés y alemán.
- Tool calling y function calling, con llamadas a funciones definidas en formato JSON (esquema de herramientas compatible con la plantilla de chat de Qwen3).
- Generación de salida JSON estructurada.
- Comportamiento de abstención: el modelo puede declinar responder cuando se le pide información que no conoce o para la que no tiene contexto.
- Soporte de MCP (Model Context Protocol) como caso de uso destacado por los tags.
- Modo "thinking": la plantilla de chat admite el parámetro `enable_thinking` (etiquetas think internas del modelo).
- Integración con agentes multi-paso mediante llamadas a herramientas secuenciales.

## Casos de uso
- Asistente local de búsqueda en repositorios de código: el modelo puede recibir una herramienta tipo `grep_search` y decidir cuándo invocarla para responder preguntas sobre una base de código, según muestra el ejemplo oficial en la model card.
- Automatización de agentes ligeros en el borde: por su tamaño (0,6B) y su formato ONNX, puede ejecutarse en dispositivos con recursos limitados o en navegador vía WASM (existe una demo en Hugging Face Spaces).
- Enrutado de peticiones con salida JSON: gracias a su soporte de JSON estructurado, puede usarse como clasificador o router de intenciones antes de delegar en un modelo mayor.
- Atención al cliente multilingüe en inglés y alemán: conversaciones multi-turno con salida controlada y capacidad de no inventar respuestas (abstención) cuando el contexto es insuficiente.
- Integración en pipelines MCP: el modelo puede actuar como cliente de un servidor MCP en herramientas de escritorio locales, aprovechando el soporte de function calling.
- Prototipado rápido con `optimum-onnx`: ideal para equipos que ya trabajan con ONNX Runtime y quieren incorporar generación de texto sin dependencias de PyTorch en producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las cifras publicadas para el modelo base no se han medido de nuevo sobre esta exportación ONNX.

## Requisitos de hardware
- VRAM estimada para inferencia fp32: en torno a 2,4 GB del repositorio (ajustado a los 0,6B parámetros en fp32 más overhed), por lo que requiere al menos 3-4 GB de memoria efectiva para el modelo y la caché.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para ejecución fp32; RTX 3060/4070/4090 sirven con holgura. En entornos de servidor, A10, L4, A100 o H100 no son necesarias, pero el modelo correría con latencias muy bajas.
- Cabe en GPU de consumo: sí, incluso en GPUs con 4 GB o en iGPU modernas si se usa CPU con ONNX Runtime.
- Opciones de despliegue: `onnxruntime` vía `optimum-onnx` (`ORTModelForCausalLM`), y uso de la plantilla de chat de Qwen3. Para cuantización, la build GGUF del autor es la opción sugerida.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Advertencia técnica de la model card: `optimum-onnx 0.1.0` calcula mal el tamaño de la caché para Qwen3 y hay que fijar `model.embed_size_per_head = model.config.head_dim`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nostos-0.6B-ONNX | ~0,6B | no disponible | en, de | Apache 2.0 | HF (ONNX fp32), también GGUF y demo WASM |
| Qwen3-0.6B | ~0,6B | ~32K (típico de Qwen3) | multilingüe | Apache 2.0 | HF, ampliamente disponible |
| Llama 3.2 1B | ~1B | ~128K | multilingüe | Llama 3.2 Community | HF |
| SmolLM2 1.7B | ~1,7B | ~8K | en (principalmente) | Apache 2.0 | HF |

No se dispone de información comparativa detallada propia del autor; la fila de Nostos-0.6B-ONNX refleja solo lo declarado en la información proporcionada. Las cifras de contexto y parámetros de los modelos comparables son orientativas de cada familia.

## Limitaciones y advertencias
- El modelo está entrenado o ajustado solo para inglés y alemán; el castellano no está soportado oficialmente.
- No se han publicado benchmarks sobre esta exportación, por lo que el rendimiento efectivo en tool calling o abstención no está verificado en fp32 ONNX.
- Al ser un modelo de 0,6B parámetros, el riesgo de alucinación en tareas complejas es alto; la abstención mitiga pero no elimina este problema.
- No se documenta la longitud de contexto real empleada; conviene validarla empíricamente antes de usarla en aplicaciones con ventanas largas.
- Advertencia técnica de compatibilidad: con `optimum-onnx 0.1.0` hay que corregir manualmente el tamaño de caché (`model.embed_size_per_head`) para Qwen3; de lo contrario las generaciones pueden fallar o ser incorrectas.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el autor no ha publicado detalles sobre el dataset de entrenamiento ni sobre el proceso de RLHF/DPO, lo que limita la trazabilidad para despliegues regulados.
- El repositorio tiene un tamaño de 2,4 GB porque guarda pesos fp32 sin cuantizar; para producción en recursos limitados conviene usar la build GGUF.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/LaertesAI/Nostos-0.6B-ONNX
- Modelo base: https://huggingface.co/LaertesAI/Nostos-0.6B
- Build GGUF: https://huggingface.co/LaertesAI/Nostos-0.6B-GGUF
- Demo WASM: https://huggingface.co/spaces/LaertesAI/Nostos-0.6B-Tool-Calling-Demo
- Colección del autor: https://huggingface.co/collections/LaertesAI/ready-to-run-locally-gguf-apple-silicon-mlx-live-wasm-6b2a98160ef3b914a517b4ad
