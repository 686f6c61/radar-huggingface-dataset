# AmanoShizukikun/NSLM-2-90M-1206-ONNX

## Resumen

NSLM-2-90M-1206-ONNX es la exportación a formato ONNX del modelo de lenguaje NSLM-2-90M-1206, desarrollado por el autor independiente AmanoShizukikun. Se trata de un modelo de generación de texto de tan solo 90 millones de parámetros, orientado a chino tradicional, inglés y japonés, con un enfoque de conversación y capacidades de uso de herramientas. Su propósito principal es ofrecer inferencia local en dispositivos de recursos limitados: teléfonos móviles, CPUs de escritorio, placas ARM como la RK3399 y navegadores web.

El modelo base es un transformer de 90M de parámetros, y esta versión ONNX incluye cuatro variantes de precisión (int8, fp32 y fp16 para web) diseñadas para distintos entornos de ejecución. La innovación más destacable de esta ficha es su empaquetado para el navegador mediante onnxruntime-web, con grafos separados para prefill y decode, soporte de WebGPU con GroupQueryAttention y un KV cache dinámico de 4.096 a 65.536 tokens.

Es relevante ahora porque demuestra que es viable ejecutar un modelo conversacional con tool calling directamente en el navegador sin instalación y con una licencia Apache-2.0 permisiva, lo que lo convierte en un caso de estudio práctico para despliegues edge de IA generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only), exportado a ONNX |
| Parametros totales | 90M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 por defecto, hasta 65.536 en KV cache dinámico |
| Tipos de cuantizacion | int8 (per-channel, 7-bit), fp32, fp16 |
| Idiomas soportados | chino tradicional (zh), inglés (en), japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos prefill y decode, con datos compartidos) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer decoder-only de 90 millones de parámetros, del que no se detallan en la información disponible el número de capas, dimensiones ocultas ni el número de cabezas de atención. Esta versión ONNX exporta el modelo en dos grafos: `model.onnx` para la fase de prefill y `decode.onnx` para la generación token a token (opcional, aproximadamente un 30% más rápida pero con mayor uso de disco y memoria). El KV cache es compartido y de longitud dinámica, configurable entre 4.096 y 65.536 tokens.

En cuanto al entrenamiento, la model card remite al modelo original para los detalles de datos y evaluación, por lo que no se especifican en esta información el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La exportación ONNX no implica reentrenamiento: la actualización del 7 de diciembre de 2026 solo modificó el esquema de cuantización int8 (cuantización per-channel, suavizado de la capa de salida y pesos de 7 bits), elevando la concordancia con fp32 del 79% al 93% sin tocar los pesos originales. La variante `web-fp16/` emplea GroupQueryAttention en cada capa para WebGPU y limita las capas locales a los últimos 128 tokens de KV en la ruta CPU.

## Capacidades

- Generación de texto conversacional multi-turno en chino tradicional, inglés y japonés.
- Razonamiento básico y respuesta a instrucciones dentro de las limitaciones de un modelo de 90M de parámetros.
- Soporte de tool calling / function calling: el repositorio incluye `capabilities.json` con la tabla de herramientas que el modelo ha aprendido.
- Capacidades de agente y razonamiento multi-paso, aunque limitadas por el tamaño del modelo.
- Ejecución en navegador mediante onnxruntime-web con WebGPU o WebAssembly.
- Inferencia en CPU y en placas ARM de bajos recursos.
- Modo de conversación orientado a personaje (la demo online simula una conversación con "Nagato Sakura").
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Chat conversacional embebido en navegador: la demo online carga `web-fp16/` y ejecuta el modelo en el dispositivo del usuario sin instalación, lo que permite ofrecer un asistente conversacional con privacidad total y sin coste de servidor.
- Aplicaciones móviles y de escritorio: la app NS-LM (Android y Windows) descarga los archivos int8 del repositorio y verifica sus hashes, lo que permite integrar un asistente local en dispositivos sin conexión.
- Despliegue en placas ARM de bajo consumo: el servidor de inferencia `nslm_server.py` funciona en placas como la RK3399, adecuado para prototipos IoT o kioscos con recursos muy limitados.
- Asistente de atención al cliente en chino tradicional: con 4.096 tokens de contexto por defecto y capacidad multi-turno, puede gestionar conversaciones guiadas en entornos donde no se requiere un modelo grande.
- Automatización con tool calling: el modelo puede invocar funciones registradas en `capabilities.json` para tareas como consultas estructuradas o acciones simples dentro de un pipeline.
- Educación y experimentación: su tamaño de 90M y su licencia Apache-2.0 lo hacen idóneo para enseñar despliegue de LLM en edge, cuantización y exportación ONNX en cursos y talleres.
- Prototipado rápido de interfaces conversacionales: al ejecutarse en el navegador con WebGPU, permite validar ideas de producto sin infraestructura de backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de concordancia de la cuantización con respecto a fp32:

| Variante | Precisión | Tamaño | Concordancia con fp32 |
|---|---|---|---|
| int8 (nivel superior) | int8 per-channel, 7-bit | 161 MB + 175 MB grafo decode | 93% (384 posiciones, 8 conversaciones) |
| `fp32/` | float32 | 425 MB + 17 MB grafo decode | 100% (idéntico a PyTorch) |
| `web-fp16/` | float16 | 187 MB (pesos compartidos por cuatro grafos) | 99,6% CPU, 96,4% WebGPU (248 posiciones, 6 conversaciones) |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 425 MB en fp32, 161 MB en int8 (más 175 MB del grafo decode opcional), 187 MB en fp16 para navegador.
- GPU recomendadas: no se especifican modelos concretos; la ruta WebGPU usa GroupQueryAttention y funciona en GPUs integradas o dedicadas compatibles con WebGPU.
- Cabe en cualquier GPU de consumo e incluso en CPUs y placas ARM; no requiere GPU dedicada.
- Opciones de despliegue: onnxruntime (Python), onnxruntime-web (navegador, WebAssembly y WebGPU), app NS-LM (Android/Windows) y servidor de inferencia `nslm_server.py` para ARM.
- Latencia y throughput: no se proporcionan cifras absolutas; solo se indica que el grafo decode es aproximadamente un 30% más rápido en generación que usar únicamente el grafo prefill.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas en la información proporcionada. Como referencia estructural, se puede comparar con otros modelos pequeños de la misma categoría, aunque sin cifras de rendimiento verificadas:

| Modelo | Parámetros | Contexto | Licencia | Formato edge |
|---|---|---|---|---|
| NSLM-2-90M-1206-ONNX | 90M | 4.096–65.536 | Apache-2.0 | ONNX (int8/fp32/fp16) |
| Modelos tipo Qwen2.5-0.5B | ~500M | 32.768 | Apache-2.0 | safetensors, GGUF |
| Modelos tipo SmolLM2-135M | 135M | 8.192 | Apache-2.0 | safetensors, GGUF |
| Modelos tipo TinyLlama-1.1B | 1.1B | 2.048 | Apache-2.0 | safetensors, GGUF |

La comparación de rendimiento con estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo tiene solo 90M de parámetros, por lo que su capacidad de razonamiento, conocimiento factual y coherencia en conversaciones largas es limitada en comparación con modelos de mayor tamaño.
- Riesgo elevado de alucinación y de respuestas incoherentes en dominios especializados o preguntas que requieran conocimiento actualizado.
- La etiqueta `not-for-all-audiences` indica que el modelo puede generar contenido no apto para todos los públicos; se recomienda filtrar salidas en producción.
- El soporte multilingüe se limita a chino tradicional, inglés y japonés; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- La ventana de contexto por defecto es de 4.096 tokens; ampliarla hasta 65.536 incrementa el uso de memoria y puede degradar la calidad.
- La cuantización int8 presenta una concordancia del 93% con fp32, lo que implica divergencias en aproximadamente 7 de cada 100 tokens; para máxima fidelidad debe usarse la variante `fp32/`.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad sobre el contenido generado recae en el integrador.
- La app NS-LM requiere actualización a versiones posteriores al 7 de diciembre de 2026 para descargar los nuevos archivos int8, ya que verifica hashes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmanoShizukikun/NSLM-2-90M-1206-ONNX
- Modelo base: https://huggingface.co/AmanoShizukikun/NSLM-2-90M-1206
- Repositorio GitHub: https://github.com/AmanoShizukikun/NSLM-2
- Demo online (chat con Nagato Sakura): https://amanoshizukikun.github.io/apps/sakura-chat/
