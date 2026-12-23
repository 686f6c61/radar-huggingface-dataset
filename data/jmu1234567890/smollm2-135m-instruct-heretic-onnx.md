# jmu1234567890/SmolLM2-135M-Instruct-heretic-ONNX

## Resumen

SmolLM2-135M-Instruct-heretic-ONNX es una conversión a ONNX del modelo SmolLM2-135M-Instruct de Hugging Face, en su variante "abliterated" (eliminación direccional de la dirección de rechazo) publicada por el usuario `saidutta69` y empaquetada para inferencia en navegador con Transformers.js por `jmu1234567890`. Se trata de un modelo de lenguaje causal de 135 millones de parámetros, arquitectura transformer tipo Llama, con una ventana de contexto de 2.048 tokens, distribuido en tres variantes cuantizadas (`q4f16`, `q4` y `q8`) orientadas a WebGPU y WASM/CPU.

El modelo resuelve un caso de uso muy concreto: ejecutar generación de texto conversacional directamente en el navegador (Chrome WebGPU o fallback WASM) sin servidor, con un presupuesto de memoria reducido (el repo completo ocupa 0,4 GB y el grafo `q4f16` pesa 112,21 MiB). La variante "heretic" aplica ablación direccional mediante la herramienta Heretic v1.4.0 sobre el checkpoint original, reduciendo los rechazos de 10/100 a 2/100 según la model card, con una divergencia KL de 0,0705 frente al modelo base.

Es relevante ahora porque demuestra el flujo completo de conversión de un LLM pequeño a grafos ONNX fusionados (GroupQueryAttention con RoPE fusionado, MatMulNBits de 4 bits) compatibles con Transformers.js v3 y v4, y documenta un fallo conocido de los grafos `optimum` sin fusionar que devuelven logits a cero en Chrome WebGPU con `onnxruntime-web@1.31`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (fused GroupQueryAttention con RoPE fusionado, SkipSimplifiedLayerNormalization, embeddings y LM head atados) |
| Parametros totales | 135 millones (heredados de SmolLM2-135M-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (según SmolLM2-135M-Instruct; la model card cita 1.024 tokens para el cálculo de KV cache) |
| Tipos de cuantizacion | 4-bit simétrico con block_size=32 (`q4f16` con activaciones FP16 y `q4` con activaciones FP32); QInt8 dinámico (`q8`, per_channel=False, reduce_range=False) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (IR 7 / opset 14, dominio `com.microsoft` opset 1); tokenizer en JSON compatible con Transformers.js |

## Arquitectura y entrenamiento

El modelo es una conversión ONNX de `saidutta69/SmolLM2-135M-Instruct-heretic`, que a su vez deriva de `HuggingFaceTB/SmolLM2-135M-Instruct`. La cadena de linaje es: modelo base SmolLM2-135M-Instruct (Apache-2.0) → checkpoint abliterated con Heretic v1.4.0 (ablación direccional, 2/100 rechazos frente a 10/100 del stock, KL 0,0705) → conversión ONNX de este repositorio.

La conversión se realizó con `onnxruntime-genai==0.20.0` (`onnxruntime_genai.models.builder`) generando un grafo Llama fusionado con GroupQueryAttention y RoPE fusionado, MatMulNBits de 4 bits simétrico con block_size 32, y embeddings/LM head atados. La variante `q8` se obtuvo con `onnxruntime.quantization.quantize_dynamic` (QInt8, per_channel=False, reduce_range=False). El grafo se normalizó a IR 7 / opset 14 con dimensión de cabeza de KV cache concreta de 64 para compatibilidad con Transformers.js v3 y v4. La variante `q4f16` usa tensores de KV cache nativos en `float16` con logits en `float32` (~22,5 MiB de KV cache para 1.024 tokens), lo que mantiene pesos y caché por debajo del presupuesto de ~300 MB del proceso GPU de WebKit móvil. Se preservó explícitamente `rope_theta: 100000` y se incluyó una plantilla de chat ChatML en línea.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO, más allá de lo heredado del modelo base SmolLM2-135M-Instruct, cuyos detalles no aparecen en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat ChatML (roles user/assistant).
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño de 135 millones de parámetros.
- Generación de código y matemáticas elementales (capacidad no verificada con benchmarks en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: únicamente inglés.
- Capacidad especial: variante "abliterated" con rechazos reducidos (2/100 frente a 10/100 del modelo stock según la model card).
- Ejecución en navegador mediante Transformers.js con backend WebGPU (`q4f16`, `q4`) y WASM/CPU (`q8`).

## Casos de uso

- Asistente conversacional embebido en una aplicación web: el modelo se carga con Transformers.js en el navegador del usuario y responde en inglés sin enviar datos a un servidor, aprovechando el grafo `q4f16` de 112,21 MiB y la KV cache FP16 de ~22,5 MiB para 1.024 tokens.
- Autocompletado y sugerencias de texto en formularios o editores web: la ventana de 2.048 tokens permite mantener el contexto de la sesión de edición y generar continuaciones cortas con latencia baja en WebGPU.
- Prototipado de chatbots y demos interactivas sin infraestructura: al distribuirse como ONNX con tokenizer compatible con Transformers.js, se integra en una página estática y se ejecuta en Chrome WebGPU o en WASM como fallback.
- Filtrado y clasificación de texto en el cliente: el modelo puede generar etiquetas o resúmenes breves en inglés sobre contenido del usuario antes de enviarlo a un backend, reduciendo datos sensibles en tránsito.
- Generación de texto en dispositivos con recursos limitados: la variante `q8` (130,68 MiB) está pensada para WASM/CPU y permite inferencia en equipos sin GPU compatible con WebGPU, incluidos móviles con presupuesto de memoria ajustado.
- Evaluación de técnicas de ablación y cuantización: el repositorio documenta checksums SHA-256, diferencias entre grafos fusionados y no fusionados, y métricas de rechazo/KL, lo que lo hace útil como caso de estudio reproducible para investigadores que comparan conversiones ONNX.
- Base para fine-tuning o destilación de modelos pequeños en inglés: al ser Apache-2.0 y de 135 millones de parámetros, puede servir como punto de partida para tareas concretas de generación de texto en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de la ablación: 2/100 rechazos frente a 10/100 del modelo stock y divergencia KL de 0,0705, además de una mejora de velocidad de ~5x del grafo fusionado frente a los grafos `optimum` sin fusionar en Chrome WebGPU.

## Requisitos de hardware

- VRAM estimada para inferencia: ~112 MiB de pesos en `q4f16` más ~22,5 MiB de KV cache FP16 para 1.024 tokens; ~173,60 MiB en `q4` (FP32) y ~130,68 MiB en `q8`.
- GPU recomendadas: cualquier GPU con soporte WebGPU en Chrome (incluidas GPUs integradas y móviles); no se especifican modelos concretos como A100, H100 o RTX 4090 en la información disponible.
- Cabe en GPU consumer: sí, el diseño está orientado a presupuestos de memoria muy reducidos (por debajo de los ~300 MB del proceso GPU de WebKit móvil).
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) con backend WebGPU o WASM; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles; la model card solo indica que el grafo fusionado ejecuta ~5x más rápido que los grafos `optimum` sin fusionar en Chrome WebGPU con `onnxruntime-web@1.31` (`@huggingface/transformers@4.3.2`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct-heretic-ONNX (este) | 135M | 2.048 tokens | 2/100 rechazos, KL 0,0705; ~5x más rápido que grafos optimum sin fusionar en WebGPU | Apache-2.0 | ONNX para Transformers.js (WebGPU/WASM) |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135M | 2.048 tokens | 10/100 rechazos (según la model card) | Apache-2.0 | Safetensors y ONNX oficiales |
| saidutta69/SmolLM2-135M-Instruct-heretic | 135M | 2.048 tokens | 2/100 rechazos, KL 0,0705 | Apache-2.0 | Checkpoint abliterated (formato no especificado) |
| onnx-community/SmolLM2-135M-Instruct-ONNX | 135M | 2.048 tokens | Grafos `optimum` sin fusionar con logits a cero en Chrome WebGPU según la model card | Apache-2.0 | ONNX para Transformers.js |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de SmolLM2-135M-Instruct, hereda los sesgos del modelo base, no documentados aquí.
- Riesgo de alucinación: elevado por el tamaño reducido (135M parámetros) y por la ventana de contexto limitada; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: solo inglés; contexto de 2.048 tokens (la model card calcula la KV cache para 1.024 tokens).
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y aviso de licencia; el modelo base y el checkpoint intermedio también son Apache-2.0.
- La variante "abliterated" reduce los rechazos a 2/100, lo que implica que el modelo puede generar contenido que el modelo stock rechazaría; requiere filtrado y moderación en producción.
- Los grafos `optimum` sin fusionar de la familia SmolLM2-135M pueden devolver logits a cero en Chrome WebGPU con `onnxruntime-web@1.31`; este repositorio usa grafos fusionados para evitarlo, pero conviene verificar la compatibilidad con la versión concreta de Transformers.js.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-23, por lo que no hay validación comunitaria ni reportes de producción.
- No hay soporte documentado de tool calling, agentes ni multimodalidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jmu1234567890/SmolLM2-135M-Instruct-heretic-ONNX
- Modelo base abliterated: https://huggingface.co/saidutta69/SmolLM2-135M-Instruct-heretic
- Modelo original: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Heretic (herramienta de ablación direccional): https://github.com/p-e-w/heretic
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
