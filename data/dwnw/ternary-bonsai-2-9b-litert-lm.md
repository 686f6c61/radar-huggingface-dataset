# dwnw/Ternary-Bonsai-2-9B-litert-lm

## Resumen

Ternary Bonsai 2 9B en formato LiteRT-LM es una conversión del modelo prism-ml/Ternary-Bonsai-2-9B-mlx-2bit, un transformer de 8,95 mil millones de parámetros derivado de la arquitectura Qwen3.5-9B y cuantizado en pesos ternarios {-1, 0, +1}. El autor de la conversión, dwnw, empaqueta los pesos en bundles `.litertlm` y `.tflite` para su ejecución en el runtime LiteRT-LM de Google, orientado a inferencia on-device y en CPU.

El modelo está pensado para despliegue local con un footprint de entre 2,23 y 4,9 GB según la variante, lo que permite ejecutar un modelo de casi 9B en dispositivos con memoria limitada. La arquitectura conserva las 32 capas del Qwen3.5-9B original (24 de atención lineal y 8 de atención completa), con embeddings y LM head no atados y un vocabulario de 248.320 tokens. No incluye la torre de visión del modelo base: es estrictamente texto.

La relevancia de esta conversión radica en que ofrece cuantización INT2 por canal, decodificación especulativa MTP opcional y soporte de function calling dentro de LiteRT-LM, todo bajo licencia Apache 2.0. Es una alternativa práctica para escenarios de edge computing donde no se dispone de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5-9B (32 capas: 24 de atención lineal + 8 de atención completa), hidden 4096, vocabulario 248.320, embeddings y LM head no atados |
| Parametros totales | ~8,95B (modelo de lenguaje); torre de visión de ~0,46B no incluida |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096, 8.192 o 32.768 según el archivo (máximo del modelo fuente: 262.144) |
| Tipos de cuantizacion | Pesos INT2 por canal (una escala por fila de salida), embeddings INT8 por canal (INT2 en variantes `int2all`), fallback INT4 blockwise-128 exacto |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) y TFLite (`.tflite`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B sin modificaciones estructurales: 32 capas, de las cuales 24 emplean atención lineal y 8 atención completa, con dimensión oculta de 4096 y un vocabulario de 248.320 tokens. Los pesos originales provienen de prism-ml/Ternary-Bonsai-2-9B-mlx-2bit, que utiliza un esquema ternario {-1, 0, +1} con escalas FP16 en grupos de 128 y una base rotada de Hadamard por bloques de 4096 con signos ±1 explícitos.

La conversión a LiteRT-LM transforma esos pesos en INT2 por canal (una escala por fila de salida) y ofrece un fallback INT4 blockwise-128 que reproduce exactamente los valores ternarios originales. Las activaciones se mantienen en fp32 para los bundles de 4K y 8K, y en fp16 para las variantes experimentales de 32K. Las variantes MTP añaden un cabezal de predicción multi-token de una capa cuantizado en INT8 como drafter top-K (K = 32.768 más bloque de tokens especiales), con una firma `verify` que garantiza que los tokens propuestos se validan contra el modelo base, de modo que la salida greedy coincide con la decodificación normal.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens procesados ni si hubo etapas de RLHF o DPO en el modelo fuente.

## Capacidades

- Generación de texto en modo decoder-only con soporte de modo thinking (controlable mediante `--thinking false`).
- Razonamiento multi-paso y cadena de pensamiento cuando el modo thinking está activo.
- Generación de código y edición de código, con mejora notable del rendimiento mediante decodificación especulativa MTP en prompts de copia y edición.
- Function calling y tool calling: los bundles habilitan `supports_function_calling` y configuran el parser XML de Qwen3.5 (`<tool_call><function=...><parameter=...>...</parameter></function></tool_call>`), con renderizado de `tools`, `tool_calls` y `<tool_response>` en la plantilla de chat.
- Agentes y razonamiento multi-paso mediante la API de conversación de LiteRT-LM con llamada automática a herramientas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo texto únicamente; sin visión, audio ni multimodalidad.
- Decodificación especulativa MTP opcional (variantes `MTP`), con `--speculative-decoding on` y runtime mínimo 0.20.0.

## Casos de uso

- Asistente local en dispositivos móviles y edge: el bundle de 4K con pesos INT2 por canal ocupa 3,08 GB y puede ejecutarse en CPU con LiteRT-LM, lo que permite un asistente de texto sin conexión en teléfonos y equipos embebidos con memoria limitada.
- Automatización de edición de código en local: las variantes MTP con decodificación especulativa aceleran tareas de copia y edición de código, útiles en entornos de desarrollo sin GPU donde se quiere un asistente de refactorización o generación de parches.
- Agentes con tool calling en pipelines internos: el soporte de function calling con parser XML de Qwen3.5 permite integrar el modelo en flujos de automatización que invocan APIs o herramientas locales mediante la API de conversación de LiteRT-LM.
- Procesamiento de documentos con contexto medio: los bundles de 8K (3,08 GB) permiten resumir o extraer información de documentos de hasta 8.192 tokens en entornos con recursos restringidos.
- Prototipado de aplicaciones on-device en Android o Linux embebido: al usar el runtime LiteRT-LM (versión mínima 0.19.0 para los bundles base y 0.20.0 para MTP), el modelo se integra en aplicaciones nativas sin necesidad de infraestructura de servidor.
- Evaluación de cuantización ternaria en producción: el fallback INT4 blockwise-128 (4,9 GB) reproduce exactamente los valores ternarios originales, lo que permite comparar la fidelidad de la cuantización INT2 frente a la representación exacta en entornos de investigación.
- Razonamiento con contexto largo en modo experimental: la variante `int2all` de 32K con SDPA y activaciones fp16 (2,23 GB) permite tareas de razonamiento sobre contextos de hasta 32.768 tokens en dispositivos con memoria muy ajustada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 2,23 GB (variante experimental `int2all` 32K con embeddings INT2) y 4,9 GB (fallback INT4 blockwise-128); los bundles recomendados de 4K y 8K ocupan 3,08 GB.
- GPU recomendadas: no disponible. El runtime LiteRT-LM soporta backend CPU (`--backend cpu`) y grafos SDPA/GPU-composite en las variantes experimentales de 32K.
- Cabe en GPU de consumo: no disponible; el diseño está orientado a ejecución en CPU y dispositivos móviles, no a GPU de escritorio.
- Opciones de despliegue: LiteRT-LM (runtime oficial, `pip install -U litert-lm`), con backend CPU y grafos SDPA/GPU-composite en variantes experimentales. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La decodificación especulativa MTP mejora el rendimiento en prompts de copia y edición de código, pero puede ser más lenta en chat general.
- Nota de compatibilidad: el bundle legacy de 3,20 GB (TFLite inline único) puede fallar al cargar en teléfonos; se recomienda usar los bundles de 4K u 8K con embedder separado y pesos externalizados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato |
|---|---|---|---|---|---|
| Ternary Bonsai 2 9B (LiteRT-LM) | ~8,95B | 4K / 8K / 32K | INT2 por canal, INT4 blockwise-128 | Apache 2.0 | `.litertlm`, `.tflite` |
| prism-ml/Ternary-Bonsai-2-9B-mlx-2bit (fuente) | ~8,95B | hasta 262.144 | Ternario {-1, 0, +1} con escalas FP16 grupo-128 | No disponible | MLX 2-bit |
| Qwen3.5-9B (modelo base de arquitectura) | ~9B | no disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo solo texto: la torre de visión de ~0,46B del modelo base no está incluida en los bundles.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe más allá de lo que herede el Qwen3.5-9B original.
- La cuantización INT2 por canal introduce pérdida de fidelidad respecto a los pesos ternarios originales; el fallback INT4 blockwise-128 es la única opción exacta y ocupa 4,9 GB.
- Las variantes experimentales de 32K usan activaciones fp16 y grafos SDPA/GPU-composite con buckets de prefill estáticos (256/512/1024/2048), lo que limita la flexibilidad de longitudes de entrada.
- El bundle legacy de 3,20 GB puede fallar al cargar en teléfonos; no debe usarse en producción móvil.
- La decodificación especulativa MTP puede degradar el rendimiento en chat general; solo aporta en prompts de copia y edición de código.
- El archivo `.tflite` experimental `int2b64` no es ejecutable en CPU con el LiteRT actual.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse empíricamente antes de uso en producción.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene verificar las obligaciones de la licencia del modelo fuente prism-ml, no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/dwnw/Ternary-Bonsai-2-9B-litert-lm
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- Repositorio del modelo base (commit referenciado): `prism-ml/Ternary-Bonsai-2-9B-mlx-2bit` @ `f4e28a59531731c41b6dfac88cf271bd58f0a287`
- Runtime LiteRT-LM: `pip install -U litert-lm` (versión mínima 0.19.0 para bundles base, 0.20.0 para MTP, 0.21.0 verificada para tool calling)
