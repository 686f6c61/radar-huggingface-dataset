# carbonteq/xiaomi-lens-0-qwen3.5-boxes

## Resumen

carbonteq/xiaomi-lens-0-qwen3.5-boxes es una copia derivada del modelo xiaomi-research/xiaomi-lens-0, un modelo multimodal de Xiaomi Research construido a partir de Qwen3.5-4B. Esta variante concreta elimina la cabeza de decodificación de máscaras (pixel-mask head) para poder servirse con versiones estándar de vLLM declarando la arquitectura `Qwen3_5ForConditionalGeneration`, que es exactamente lo que hace el servicio de texto del script `run_vllm.sh` del modelo original.

El modelo conserva 4.538.646.016 parámetros y emite detecciones de objetos como texto con el formato `<bbox>[x1, y1, x2, y2]</bbox>` en escala 0-1000. La diferencia clave respecto al original es que los 26 tensores `mask_decoder.*` han sido eliminados y el bloque `mask_decoder` de la configuración ha sido suprimido: los tokens `<|mask|>` siguen generándose, pero no se decodifica ninguna máscara de píxeles. El resto de pesos y ficheros permanecen inalterados.

Es relevante para equipos que quieran desplegar el modelo de detección de Xiaomi en infraestructura vLLM sin parches personalizados, aceptando que solo obtendrán cajas delimitadoras y no segmentación a nivel de píxel. La licencia es Apache 2.0 tanto por la obra original de Xiaomi como por la base Qwen3.5-4B de Alibaba Cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal derivado de Qwen3.5-4B) |
| Parametros totales | 4.538.646.016 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una variante del xiaomi-lens-0 de Xiaomi Research, que a su vez deriva de Qwen3.5-4B de Alibaba Cloud. La arquitectura declarada en esta copia es `Qwen3_5ForConditionalGeneration`, un transformer multimodal que combina un backbone de lenguaje con capacidad de percepción visual. La modificación introducida por carbonteq consiste en eliminar los 26 tensores del `mask_decoder` (la cabeza que produce máscaras de segmentación a nivel de píxel) y retirar el bloque `mask_decoder` de la configuración, dejando el resto de pesos intactos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en la información proporcionada. La emisión de detecciones se realiza como texto estructurado con el formato `<bbox>[x1, y1, x2, y2]</bbox>` en coordenadas normalizadas de 0 a 1000, lo que permite parsear las cajas directamente de la salida generada. Los tokens `<|mask|>` siguen apareciendo en la secuencia, pero al no existir decodificador de máscaras no producen ninguna salida de segmentación.

## Capacidades

- Detección de objetos expresada como texto: genera cajas delimitadoras en formato `<bbox>[x1, y1, x2, y2]</bbox>` con coordenadas en escala 0-1000.
- Percepción visual: al derivar de un modelo multimodal, procesa imágenes junto con instrucciones en lenguaje natural.
- Generación de texto y razonamiento heredados del backbone Qwen3.5-4B.
- Emisión de tokens `<|mask|>` (sin decodificación de máscaras en esta variante).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Detección de objetos en pipelines de visión por computador: el modelo devuelve cajas delimitadoras como texto parseable, lo que permite integrarlo en sistemas de anotación automática o preetiquetado de datasets sin necesidad de una cabeza de segmentación.
- Servido en vLLM estándar: al declarar `Qwen3_5ForConditionalGeneration` y eliminar el `mask_decoder`, se puede desplegar con versiones stock de vLLM sin parches, simplificando el mantenimiento de la infraestructura.
- Moderación de contenido visual: las cajas permiten localizar regiones de interés (objetos, personas, elementos) en imágenes subidas por usuarios y derivar esas coordenadas a un sistema de revisión.
- Automatización de inventario o retail: detección de productos en estanterías o imágenes de catálogo devolviendo coordenadas que se cruzan con un sistema de gestión.
- Análisis de documentos e imágenes técnicas: localización de regiones relevantes (tablas, figuras, sellos) para su posterior OCR o extracción estructurada.
- Prototipado rápido de asistentes visuales: al ser un modelo de ~4.5B parámetros con licencia Apache 2.0, sirve para validar flujos de pregunta-respuesta sobre imágenes antes de invertir en modelos mayores.
- Investigación en grounding visual: útil para experimentos que solo necesitan bounding boxes y quieren evitar la complejidad del decodificador de máscaras del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (fp16/bf16): en torno a 9-10 GB solo para pesos, más overhead de KV cache y activaciones; se recomienda un mínimo de 16 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5-6 GB de pesos, con margen adicional para el runtime.
- VRAM estimada en cuantización de 4 bits: aproximadamente 3 GB de pesos, viable en GPUs de consumo con 8 GB o más.
- GPUs recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y superiores; en 4 bits también en GPUs de 8 GB.
- Opciones de despliegue: vLLM (objetivo principal de esta variante), TGI; llama.cpp/Ollama solo si se generan pesos GGUF, que no se incluyen en el repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida de deteccion | Licencia | Notas |
|---|---|---|---|---|---|
| carbonteq/xiaomi-lens-0-qwen3.5-boxes | 4.538.646.016 | no disponible | Solo cajas (`<bbox>`) | Apache 2.0 | Servible en vLLM stock |
| xiaomi-research/xiaomi-lens-0 | no disponible (misma base) | no disponible | Cajas + mascaras | Apache 2.0 | Modelo original con `mask_decoder` |
| Qwen3.5-4B (Alibaba Cloud) | ~4B | no disponible | No aplica (solo texto) | Apache 2.0 | Backbone base sin capacidades de deteccion |

## Limitaciones y advertencias

- Esta variante no produce máscaras de segmentación: los tokens `<|mask|>` se emiten pero no se decodifican, por lo que cualquier caso de uso que requiera segmentación a nivel de píxel debe usar el modelo original.
- Las cajas se emiten como texto en escala 0-1000; es necesario parsear y reescalar correctamente a las dimensiones de la imagen original.
- Riesgo de alucinación inherente a los modelos generativos: puede producir cajas para objetos inexistentes o con coordenadas inconsistentes; conviene validar y filtrar en producción.
- Sesgos conocidos: no disponible en la información proporcionada; se recomienda evaluar sobre el dominio objetivo antes de desplegar.
- Cobertura de idiomas no documentada en esta ficha; el comportamiento multilingüe no está garantizado.
- Longitud de contexto no especificada, lo que impide planificar el uso con imágenes de alta resolución o conversaciones largas sin pruebas empíricas.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribución a Xiaomi Corporation y Alibaba Cloud.
- El repo no incluye pesos cuantizados (GGUF, AWQ, GPTQ); habrá que generarlos para despliegues con recursos limitados.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria, conviene verificar la integridad de los pesos antes de usarlo en producción.

## Enlaces

- [Hugging Face: carbonteq/xiaomi-lens-0-qwen3.5-boxes](https://huggingface.co/carbonteq/xiaomi-lens-0-qwen3.5-boxes)
- [Modelo base: xiaomi-research/xiaomi-lens-0](https://huggingface.co/xiaomi-research/xiaomi-lens-0)
- [Revisión referenciada del modelo original: affd2122ed1f1f1160980e9858e9137e2869ae96](https://huggingface.co/xiaomi-research/xiaomi-lens-0/tree/affd2122ed1f1f1160980e9858e9137e2869ae96)
- [Qwen3.5-4B (Alibaba Cloud)](https://huggingface.co/Qwen)
