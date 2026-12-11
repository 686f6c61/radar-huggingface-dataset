# MagmaStudios/VERO-Spark-Instruct-ONNX

## Resumen

VERO-Spark-Instruct-ONNX es la conversión a formato ONNX del modelo MagmaStudios/VERO-Spark-Instruct, publicada por el mismo autor (MagmaStudios) para ejecutarse directamente en el navegador mediante Transformers.js v3. El objetivo es claro: permitir inferencia de un modelo conversacional sin servidor, sin token de acceso y sin cuota de GPU, descargando los pesos una sola vez y dejándolos en la caché del navegador. Se distribuye en dos variantes cuantizadas a 4 bits: una para WebGPU (cómputo fp16) y otra para WASM/CPU (cómputo fp32).

El modelo subyacente es un decoder Qwen2 de 1.120.352.896 parámetros (1,12B), con la arquitectura original intacta: RMSNorm, RoPE, atención con query agrupadas (GQA) y caché KV, activación SwiGLU y `lm_head` atado. La conversión no altera ningún peso más allá de la cuantización a 4 bits. Está afinado para instrucciones y soporta español e inglés, con licencia Apache 2.0.

Su relevancia radica en el nicho: es un modelo pequeño y ligero pensado para despliegue edge en el navegador, no para competir en benchmarks de razonamiento. Resulta útil para demos interactivas, prototipos sin infraestructura y aplicaciones web que necesitan privacidad por diseño (los datos no salen del cliente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2 (RMSNorm, RoPE, GQA con KV cache, SwiGLU, lm_head atado) |
| Parametros totales | 1.120.352.896 (1,12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits por peso (MatMulNBits, block size 32, escalas fp16, zero point simétrico); embeddings en FP16; dos variantes: q4f16 (WebGPU) y q4 (WASM/CPU) |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con datos externos (`model_*.onnx_data`, `model_*.onnx_data_1`, …); grafo `.onnx` por debajo de 1 MB |

## Arquitectura y entrenamiento

La arquitectura es la del checkpoint original Qwen2, reconstruida nodo a nodo sobre los tensores originales sin modificar valores más allá de la cuantización. Incluye RMSNorm, codificación posicional rotatoria (RoPE), atención con query agrupadas y caché KV, activación SwiGLU y `lm_head` atado. La caché KV se almacena en el dtype del modelo. El grafo ONNX acepta `input_ids`, `attention_mask`, `position_ids` y `past_key_values.{i}.key/.value`, y devuelve `logits` más `present.{i}.key/.value`.

La conversión fue validada numéricamente contra una implementación de referencia en float32: error relativo máximo de 1,4e-3 con activaciones fp16 y 1e-6 con fp32. La generación se comprobó de extremo a extremo en CPU con `onnxruntime` y en un navegador real con Transformers.js. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el checkpoint base; la model card no los detalla.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat incluida (`apply_chat_template` produce el mismo prompt que el modelo original).
- Instrucciones en español e inglés.
- Razonamiento básico y respuesta a preguntas; el autor advierte que es débil en aritmética.
- Ejecución en navegador con WebGPU (q4f16) o WASM/CPU (q4), sin servidor ni token.
- Caché KV persistente en el modelo, lo que permite generación incremental token a token.
- Compatibilidad con `onnxruntime-web` y `onnxruntime` en crudo, además de la API `pipeline` de Transformers.js.
- No soporta visión, audio ni generación de imágenes (el autor remite a la Space VERO 3.0 MODELS para esas capacidades).
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Asistente conversacional embebido en una web: el modelo se descarga una vez y queda en la caché del navegador, gestionando diálogos multi-turno con la plantilla de chat incluida, sin backend ni coste de GPU.
- Demo interactiva de un modelo de IA en una landing o documentación: se integra con `pipeline("text-generation", …)` de Transformers.js y funciona en WebGPU o, como fallback, en WASM.
- Prototipado rápido sin infraestructura: permite validar prompts y flujos conversacionales antes de invertir en despliegue en servidor.
- Aplicaciones con requisitos de privacidad: al ejecutarse en el cliente, los datos del usuario no salen del navegador, lo que encaja en entornos con restricciones de tratamiento de datos.
- Educación y divulgación: sirve para mostrar cómo funciona la inferencia de un LLM cuantizado a 4 bits en el propio dispositivo del usuario.
- Herramientas internas de bajo coste: asistentes de texto para tareas sencillas (redacción breve, reformulación, respuestas guiadas) donde no se justifica un servidor dedicado.
- Integración en extensiones o apps web offline-first: al cachear los pesos, el modelo puede operar tras la primera descarga sin conexión al backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 1,9 GB en total; la variante q4f16 ocupa 904 (descarga indicada en la model card) y la q4 974. Al ser ejecución en navegador, el consumo corresponde a memoria del dispositivo cliente, no a VRAM de servidor.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU en el navegador para la variante q4f16; la variante q4 funciona en CPU vía WASM.
- Cabe en equipos de consumo: sí, al ser un modelo de 1,12B cuantizado a 4 bits; no requiere GPU de datacenter.
- Opciones de despliegue: Transformers.js v3 (`@huggingface/transformers`) con `device: "webgpu"` o `device: "wasm"`; también `onnxruntime-web` y `onnxruntime` en crudo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue en navegador |
|---|---|---|---|---|
| VERO-Spark-Instruct-ONNX | 1,12B | no disponible | Apache 2.0 | Sí (Transformers.js, WebGPU/WASM) |
| Qwen2-1.5B-Instruct (ONNX) | 1,5B | no disponible | Apache 2.0 | Sí, con conversión propia a ONNX |
| SmolLM2-1.7B-Instruct (ONNX) | 1,7B | no disponible | Apache 2.0 | Sí, con conversión propia a ONNX |

La comparativa se limita a la categoría de modelos pequeños (en torno a 1-2B) con licencia permisiva y posibilidad de ejecución en navegador. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Modelo pequeño afinado para instrucciones: puede ser verboso, flojo en aritmética y propenso a alucinaciones; el autor recomienda validar respuestas factuales y de código.
- Solo texto: no hay visión, audio ni generación de imágenes en este repositorio.
- La variante q4f16 requiere un navegador con WebGPU; en equipos sin GPU hay que usar q4 (más lenta, mismas respuestas).
- Longitud de contexto no documentada; conviene no asumir ventanas largas sin verificarlo.
- Idiomas limitados a español e inglés.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre exactitud ni idoneidad para producción.
- Al ejecutarse en el cliente, el rendimiento depende del hardware del usuario y del navegador; no hay SLA posible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MagmaStudios/VERO-Spark-Instruct-ONNX
- Modelo base: https://huggingface.co/MagmaStudios/VERO-Spark-Instruct
- Transformers.js: https://github.com/huggingface/transformers.js
- Paquete npm `@huggingface/transformers`: https://www.npmjs.com/package/@huggingface/transformers
