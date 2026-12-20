# ITLL/Spark-X2.6-1.7B

## Resumen

Spark-X2.6-1.7B es un modelo de lenguaje compacto de tipo decoder-only transformer, desarrollado por ITLL (organización XHToken) y publicado en Hugging Face bajo licencia Apache 2.0. Se trata del segundo miembro de la serie Spark-X2.6, tras Spark-X2.6-4B, y parte del modelo base XHToken/Spark-X2.6-1.7B-Base, sobre el que se ha aplicado un post-entrenamiento mejorado. Su objetivo es ofrecer un modelo generalista de 1.700 millones de parámetros optimizado para despliegue en dispositivo (on-device), con mejoras notables en código, uso de agentes, contexto largo, razonamiento y multilingüismo respecto a su predecesor Spark-X2.5-1.7B.

La propuesta diferencial es la eficiencia: mantiene exactamente la misma arquitectura que Spark-X2.5-1.7B y logra sus mejoras únicamente mediante post-entrenamiento, lo que permite reutilizar infraestructura de inferencia ya existente. Incluye un presupuesto de razonamiento configurable en tres niveles (none, low, high) que permite ajustar latencia y coste computacional en función de la tarea. El modelo soporta inglés y chino, y está pensado para integrarse en entornos locales mediante Transformers, SGLang y una implementación optimizada de llama.cpp mantenida por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (custom_code, tipo `spark2_5`) |
| Parametros totales | 1.707.657.216 (aproximadamente 1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de generación usa `max_new_tokens=131072` |
| Tipos de cuantizacion | No disponible en la model card; compatible con cuantizaciones GGUF a través de llama.cpp |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 3,4 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la misma arquitectura que Spark-X2.5-1.7B, definida mediante código personalizado (`custom_code`, tipo `spark2_5`). No es un modelo MoE ni híbrido SSM: es un transformer denso de 1,7B parámetros. La model card indica que las mejoras de capacidad respecto a la versión anterior provienen exclusivamente de un post-entrenamiento mejorado, no de cambios arquitectónicos.

Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y las técnicas concretas de alineación (RLHF, DPO u otras) no están disponibles en la información proporcionada. Sí se documenta una innovación destacable en el control de la inferencia: un presupuesto de razonamiento configurable con tres niveles (none, low, high). Según los datos del autor, al pasar de high a low, la puntuación media de Spark-X2.6-1.7B cae 4,0 puntos mientras que la longitud media de salida se reduce un 37,3 % (en el modelo de 4B la caída es de 1,7 puntos con una reducción del 22,0 %). También se menciona una implementación optimizada de llama.cpp mantenida por el autor para maximizar el rendimiento en inferencia local.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con esfuerzo configurable (niveles none, low y high), que permite equilibrar calidad, latencia y coste.
- Generación de código y tareas de ingeniería de software.
- Uso de herramientas (tool calling) y flujos agénticos con planificación multi-paso.
- Razonamiento sobre contextos extensos (long-context), con ejemplos de generación de hasta 131.072 tokens nuevos.
- Capacidades matemáticas y de conocimiento general evaluadas en los benchmarks del autor.
- Capacidades multilingües limitadas a inglés y chino.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en editores o pipelines de CI/CD para autocompletado, generación de tests y revisión de parches, aprovechando su rendimiento en código y su despliegue en hardware de consumo.
- Agentes autónomos con uso de herramientas: gracias al soporte de tool calling y planificación multi-paso, puede orquestar llamadas a APIs y ejecutar tareas encadenadas en entornos de automatización.
- Atención al cliente multilingüe (inglés/chino): adecuado para chatbots multi-turno en mercados anglófonos y sinófonos, con la ventaja de poder ejecutarse on-premise sin depender de la nube.
- Procesamiento de documentos largos: su capacidad de contexto extendido permite resumir, extraer información y responder preguntas sobre contratos, informes o bases de código extensas.
- Razonamiento matemático asistido: útil en herramientas educativas o de análisis que requieren pasos intermedios de razonamiento, con el nivel "high" activado para tareas complejas y "low" para consultas rápidas.
- Inferencia en dispositivo (edge): pensado para portátiles, mini-PC y GPUs de consumo, donde su eficiencia de decodificación y su tamaño de 1,7B permiten respuestas interactivas sin conexión.
- Automatización de tareas de oficina en chino e inglés: generación de borradores, clasificación y extracción estructurada en flujos internos de empresa.

## Benchmarks y rendimiento

La model card incluye gráficas de benchmarks (agente, código, matemáticas, conocimiento general y contexto largo) y afirma que Spark-X2.6-1.7B supera a modelos de tamaño comparable en la mayoría de las pruebas, pero los valores numéricos no están disponibles en el texto proporcionado. Tampoco se dispone de cifras concretas de throughput más allá de la afirmación cualitativa de que lidera la decodificación en contextos cortos frente a Qwen3.5-2B, MiniCPM-2B y LFM2.5-2.6B en las evaluaciones del autor.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada: en FP16/BF16, aproximadamente 3,4 GB para los pesos más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 1,8 GB; en 4 bits, aproximadamente 1 GB.
- GPU recomendadas: el autor reporta pruebas en RTX 4090; por tamaño, cabe holgadamente en RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM en cuantización de 4-8 bits, y en 8 GB o más en precisión completa.
- Opciones de despliegue: Transformers (requiere `transformers==4.57.1` y `trust_remote_code=True`), SGLang (imagen Docker `lmsysorg/sglang:nightly-dev-cu13-20260827-20621aa1`), y la implementación optimizada de llama.cpp del autor (https://github.com/XHToken/llama.cpp). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: el autor afirma que lidera el throughput de decodificación en contextos cortos entre modelos on-device comparables; no se proporcionan cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-1.7B | 1,7B | No disponible (ejemplo con 131.072 tokens nuevos) | Apache 2.0 | Hugging Face (ITLL/Spark-X2.6-1.7B) | Tres niveles de razonamiento; inglés y chino |
| Qwen3.5-2B | ~2B | No disponible | No disponible | No disponible | Citado por el autor como referencia de comparación en throughput |
| MiniCPM-2B | ~2B | No disponible | No disponible | No disponible | Citado por el autor como referencia de comparación en throughput |
| LFM2.5-2.6B | ~2,6B | No disponible | No disponible | No disponible | Citado por el autor como referencia de comparación en throughput |

Los datos de parámetros y contexto de los modelos comparables no están detallados en la información proporcionada; solo se citan como referencias en las gráficas de inferencia del autor.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación inherente a modelos de 1,7B parámetros; conviene validar salidas en tareas críticas.
- Los benchmarks publicados por el autor no incluyen cifras numéricas en la información disponible, por lo que las afirmaciones de "state-of-the-art" no son verificables con los datos proporcionados.
- Requiere `trust_remote_code=True` y una versión específica de Transformers (4.57.1), lo que añade fricción de integración y riesgo de dependencias.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni términos de uso aceptable más allá de la licencia.
- El modelo está recién publicado (0 descargas, 0 likes en el momento de la consulta), por lo que la comunidad y el soporte son limitados.
- El presupuesto de razonamiento "low" reduce la calidad media en 4,0 puntos, un compromiso relevante en tareas sensibles a la precisión.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/Spark-X2.6-1.7B
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-1.7B-Base
- FAQ del proyecto: https://github.com/XHToken/Spark-X2.6/wiki/FAQ
- Local runtimes: https://github.com/XHToken/Spark-X2.6/wiki/FAQ#local-runtimes
- Implementación optimizada de llama.cpp: https://github.com/XHToken/llama.cpp
- Slack: https://join.slack.com/t/tokenspark/shared_invite/zt-432qf8l2f-5~dLyXv8uETr0P0UuC07nw
- Discord: https://discord.gg/kTDE2Hg8aw
- YouTube: https://www.youtube.com/@SparkLLM
- dev.to: https://dev.to/sparkllm
- Bluesky: https://bsky.app/profile/sparkllm.bsky.social
- X: https://x.com/sparkllm
- Zhihu: https://www.zhihu.com/people/zhiikz7qh7m
