# Crabster2000/pplx-decider-flash-v1.3-mlx-4bit

## Resumen

`Crabster2000/pplx-decider-flash-v1.3-mlx-4bit` es una conversión no oficial a 4 bits en formato MLX del modelo `perplexity-ai/pplx-decider-flash-v1.3` de Perplexity, pensada para ejecutarse en Apple Silicon. No es un modelo generativo al uso: es un modelo de decisión y clasificación de texto que responde preguntas estructuradas (`noul`, `choice`, `score`) sobre un estado de entrada mediante una cabeza de lectura BF16 aplicada en marcadores `<|fim_suffix|>`.

La conversión cuantiza a 4 bits los pesos lineales y de embedding del backbone (cuantización afín de MLX, grupo de 64) y elimina la torre de visión, de modo que solo procesa texto. El resto de artefactos (cabeza de decisión, `decision_config.json`, tokenizador, plantillas y el paquete `pplx_decider`) se conserva byte a byte respecto al original. El repositorio ocupa 2,4 GB y requiere ejecutar las capas de atención completa en modo no causal para reproducir el comportamiento del modelo original.

Su relevancia práctica es doble: permite usar el decider de Perplexity en Mac con memoria contenida (2,4 GB en pesos, 4,4 GB de pico) y ofrece una validación numérica explícita frente a la implementación PyTorch en bf16 (correlación de márgenes de logit de 0,98 y 164/172 respuestas sí/no idénticas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone tipo Qwen3.5 con capas de atención lineal (causales) y capas de atención completa (no causales en inferencia) más cabeza de decisión BF16 |
| Parametros totales | No disponible (el modelo base deriva de Qwen/Qwen3.5-4B; el repo pesa 2,4 GB en 4 bits) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (cuantización afín MLX, group size 64); cabeza de decisión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`weights.safetensors` cuantizado y `readout.safetensors` en BF16), con `mlx_quantization.json` |

## Arquitectura y entrenamiento

El modelo es un decider de texto construido sobre un backbone Qwen3.5-4B (licencia Apache-2.0) al que Perplexity añade una cabeza de lectura específica. La inferencia requiere un modo híbrido de causalidad: las capas de atención lineal permanecen causales, mientras que las capas de atención completa se ejecutan de forma no causal; el propio autor advierte de que la inferencia causal por defecto no reproduce el modelo. Se opera en el modo `separate` original, generando una secuencia por pregunta, y la cabeza de lectura se aplica en cada marcador `<|fim_suffix|>`.

La conversión realizada por Crabster2000 cuantiza los pesos lineales y de embedding a 4 bits con cuantización afín de MLX (grupo 64), empaqueta los pesos en un único `weights.safetensors` y elimina la torre de visión. Los archivos de configuración de decisión (códigos de respuesta, temperatura), el tokenizador, las plantillas, la licencia, el aviso legal y el paquete `pplx_decider` en `source/` se mantienen sin cambios respecto a la revisión `3df8d577c17facbdc995536bfb65785f1582a1e6` del modelo original. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación y decisión sobre texto mediante preguntas estructuradas de tipo `noul` (sí/no), `choice` (elección entre opciones) y `score` (puntuación).
- Razonamiento multi-pregunta: una misma petición puede incluir varias preguntas (el ejemplo del autor usa 8 preguntas, unas 4.100 tokens) y se resuelve una secuencia por pregunta.
- Reordenación de recuperación (retrieval reranking): evaluar si un documento candidato es relevante para una descripción de tarea.
- Procesamiento en modo no causal en las capas de atención completa, necesario para reproducir el comportamiento del modelo original.
- Solo texto: la torre de visión ha sido eliminada en esta conversión, por lo que no admite imágenes.
- No soporta la tarea `Locate`.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el estado de la incidencia y preguntas `noul` como "¿está el cliente bloqueado ahora mismo?"; el ejemplo del autor parte de un error 401 tras rotar una clave de API. Es adecuado porque devuelve decisiones acotadas con códigos de respuesta definidos en `decision_config.json`.
- Enrutado de peticiones en un pipeline de atención al cliente: con preguntas `choice` se puede clasificar la intención o el departamento destino antes de invocar un modelo generativo mayor, reduciendo coste y latencia.
- Reordenación de resultados de búsqueda o RAG: el autor valida la tarea de reranking sobre 317 peticiones (AUC 0,754 en 4 bits frente a 0,751 en bf16), por lo que el modelo sirve para puntuar candidatos recuperados y reordenarlos antes de la generación.
- Evaluación de calidad de respuestas: con preguntas `score` se pueden puntuar borradores o salidas de otro modelo frente a criterios definidos, usando la cabeza de lectura para obtener una puntuación comparable.
- Filtrado previo en pipelines de datos: decidir si un documento o fragmento cumple una condición (`noul`) antes de indexarlo o procesarlo, aprovechando el bajo consumo de memoria (2,4 GB en pesos).
- Ejecución local en portátiles Apple Silicon: el modelo cabe en equipos con 16 GB o más de memoria unificada (pico de 4,4 GB en un M5 Pro de 48 GB), lo que permite prototipar decisiones sensibles sin enviar datos a la nube.
- Automatización de verificaciones en CI o herramientas internas: comprobar condiciones sobre descripciones de tareas o incidencias con un modelo pequeño y determinista, siempre que se recalibren los umbrales para la versión 4 bits.

## Benchmarks y rendimiento

El autor publica comprobaciones frente al código PyTorch de Perplexity en bf16 sobre 172 preguntas sí/no extraídas de 8 peticiones:

| Metrica | MLX bf16 | MLX 4 bits (este repo) |
|---|---|---|
| Correlación de márgenes de logit | 0,9999 | 0,98 |
| Mismo top 3 por petición | 24/24 | 23/24 |
| Misma respuesta sí/no | 172/172 | 164/172 |

En una tarea de reranking con 317 peticiones, la versión 4 bits y la bf16 ordenaron documentos relevantes por encima de los irrelevantes con la misma frecuencia (AUC 0,754 frente a 0,751, diferencia dentro del ruido).

Rendimiento y memoria medidos en un Apple M5 Pro con 48 GB:

| Metrica | 4 bits (este repo) | bf16 |
|---|---|---|
| Pesos en memoria | 2,4 GB | 8,5 GB |
| Pico durante la ejecución | 4,4 GB | 10,5 GB |
| Throughput de prefill | ~550 tokens/s | ~510 tokens/s |
| Petición con 8 preguntas (~4,1k tokens) | ~7,4 s | ~8,6 s |

El autor señala que la carga es limitada por cómputo: el tiempo es lineal en tokens, el batching no aumenta el throughput y la cuantización a 4 bits ahorra memoria, no tiempo.

## Requisitos de hardware

- VRAM/memoria: 2,4 GB para los pesos en 4 bits y 4,4 GB de pico durante la ejecución; en bf16 serían 8,5 GB de pesos y 10,5 GB de pico.
- Hardware objetivo: Apple Silicon con MLX (`mlx`, `mlx-lm`); las mediciones publicadas son en un Apple M5 Pro de 48 GB.
- GPU NVIDIA: no disponible; esta conversión está orientada a MLX y no se documenta soporte para CUDA.
- Cabe en GPU de consumo: sí en equipos Apple Silicon con memoria unificada suficiente (el pico de 4,4 GB lo permite en configuraciones de 16 GB o más); no se documentan requisitos para GPU dedicadas.
- Despliegue: librería `mlx` y `mlx-lm`, con el módulo `decider_mlx.py` incluido en el repositorio; requiere además `transformers`, `safetensors`, `numpy` y `torch` en CPU para el codificador original. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de ~550 tokens/s y ~7,4 s para una petición de 8 preguntas (~4,1k tokens) en 4 bits sobre M5 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `Crabster2000/pplx-decider-flash-v1.3-mlx-4bit` | No disponible (base Qwen3.5-4B) | No disponible | MLX 4 bits, safetensors | Apache-2.0 | Conversión no oficial, solo texto, requiere modo no causal |
| `perplexity-ai/pplx-decider-flash-v1.3` | No disponible (base Qwen3.5-4B) | No disponible | Pesos originales (BF16) | Apache-2.0 | Modelo original con torre de visión y tarea Locate |
| `Qwen/Qwen3.5-4B` | 4B (según el autor del repo) | No disponible | Safetensors | Apache-2.0 | Backbone base del que deriva el decider |

No se dispone de datos de benchmarks comparativos frente a otros deciders o clasificadores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha ni respaldada por Perplexity; para el esquema de peticiones y la evaluación hay que remitirse a la model card original.
- La cuantización a 4 bits altera respuestas límite: 164/172 respuestas sí/no idénticas al bf16, por lo que los umbrales calibrados sobre el modelo bf16 deben revisarse.
- La inferencia causal por defecto no reproduce el modelo; es obligatorio ejecutar las capas de atención completa en modo no causal.
- Solo texto: la torre de visión se ha eliminado y la tarea `Locate` no está soportada.
- El tiempo de ejecución es lineal en tokens y el batching no mejora el throughput; no es adecuada para cargas de alta concurrencia sin planificación.
- Idiomas soportados no documentados.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible, aunque al ser un modelo de decisión las salidas están restringidas a códigos de respuesta definidos en `decision_config.json`.
- Licencia Apache-2.0: permite uso comercial, pero se deben conservar `LICENSE` y `NOTICE` de Perplexity, que a su vez derivan de Qwen/Qwen3.5-4B (Apache-2.0).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Crabster2000/pplx-decider-flash-v1.3-mlx-4bit
- Modelo original: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Modelo base del backbone: https://huggingface.co/Qwen/Qwen3.5-4B
- Librería MLX: https://github.com/ml-explore/mlx
