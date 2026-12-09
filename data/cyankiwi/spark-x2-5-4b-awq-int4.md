# cyankiwi/Spark-X2.5-4B-AWQ-INT4

## Resumen

Spark-X2.5-4B-AWQ-INT4 es una cuantización de 4 bits (AWQ, Activation-aware Weight Quantization) del modelo Spark-X2.5-4B, desarrollado originalmente por XHToken (equipo SparkLLM) y cuantizado por cyankiwi. Se trata de un modelo de lenguaje compacto de propósito general, con 4.112.079.360 parámetros totales, orientado a conversación, escritura, traducción, razonamiento, código, uso de herramientas y flujos agénticos. Su principal atractivo es que combina un tamaño reducido con una ventana de contexto nativa de hasta 1M de tokens, algo poco habitual en modelos de esta escala.

La arquitectura emplea atención híbrida: una capa de atención completa seguida de tres capas de atención de ventana deslizante, lo que reduce de forma significativa el coste computacional asociado al contexto largo. El modelo base fue entrenado en clústeres Huawei Ascend y emplea técnicas de aprendizaje por refuerzo a gran escala y post-entrenamiento (MOPD) para mejorar razonamiento, código y seguimiento de instrucciones. Esta versión cuantizada ocupa 2,86 GB y está calibrada con un conjunto de datos de dominios STEM y agénticos.

Esta ficha se centra en la variante AWQ-INT4 publicada por cyankiwi, pensada para despliegue eficiente en hardware con recursos limitados. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque esta ficha no puede confirmar todos los detalles del modelo original al no estar disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (1 capa de atención completa + 3 capas de atención de ventana deslizante) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Hasta 1M tokens (ventana nativa según la model card del modelo base) |
| Tipos de cuantizacion | AWQ INT4 (esta variante); el modelo base admite otros formatos no especificados |
| Idiomas soportados | Más de 200 idiomas (según la model card del modelo base); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers |

## Arquitectura y entrenamiento

El modelo base Spark-X2.5-4B emplea una arquitectura transformer con atención híbrida que intercala una capa de atención completa con tres capas de atención de ventana deslizante. Este diseño reduce el coste computacional del contexto largo y permite soportar de forma nativa hasta 1M de tokens. El entrenamiento se realizó en clústeres Huawei Ascend, e incluyó técnicas de aprendizaje por refuerzo a gran escala y post-entrenamiento como MOPD, orientadas a reforzar razonamiento, código, capacidades agénticas y seguimiento de instrucciones.

Esta variante concreta es una cuantización AWQ de 4 bits realizada por cyankiwi (versión 26.05.01), calibrada con un dataset de dominios STEM y agénticos. El proceso AWQ preserva los pesos más relevantes para la activación, lo que permite reducir el tamaño a 2,86 GB con una pérdida de precisión contenida, aunque no se han publicado en la información disponible métricas concretas de degradación respecto al modelo original. El número exacto de tokens de entrenamiento y la composición del dataset no están disponibles.

## Capacidades

- Generación de texto conversacional y de propósito general: conversación, redacción, traducción.
- Razonamiento y resolución de problemas, incluyendo matemáticas.
- Generación y asistencia de código.
- Uso de herramientas (tool calling / function calling) e integración con entornos agénticos como Codex, Claude Code, OpenClaw y Hermes.
- Flujos agénticos multi-paso.
- Capacidad multilingüe amplia: más de 200 idiomas según la model card del modelo base.
- Soporte de contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Compatibilidad con frameworks de inferencia como vLLM, SGLang, llama.cpp, MLX, Ollama y LM Studio (según la model card del modelo base).

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto largo gracias a su ventana de hasta 1M tokens, lo que permite conservar el historial completo de un cliente sin truncar información relevante.
- Generación de código en producción: su soporte de tool calling y su integración con entornos agénticos permiten incorporarlo en pipelines de CI/CD para sugerencias, revisión o generación de parches.
- Agentes autónomos multi-paso: la combinación de razonamiento, uso de herramientas y contexto largo lo hace adecuado para orquestar tareas que requieren varias llamadas encadenadas a APIs.
- Análisis de documentos extensos: informes, contratos o bases de código que superan la ventana típica de otros modelos de 4B pueden procesarse en una sola pasada.
- Traducción multilingüe: con soporte de más de 200 idiomas, puede emplearse en sistemas de traducción o localización de contenido.
- Asistencia en investigación y educación: resúmenes, explicaciones y resolución de problemas STEM, aprovechando la calibración específica de esta cuantización en dominios científicos y agénticos.
- Despliegue en hardware modesto: al ocupar 2,86 GB en INT4, es viable en GPUs de consumo para prototipos, demos o entornos de desarrollo local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del modelo base referencia una imagen comparativa de benchmarks (`model-benchmark-comparison.svg`), pero los valores numéricos no se incluyen en la información proporcionada, por lo que no se presentan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB solo para los pesos en INT4; con overhead de KV cache y runtime, se recomienda al menos 6-8 GB para contextos moderados.
- Contexto largo: la ventana de hasta 1M tokens incrementa de forma notable el consumo de KV cache; para contextos muy extensos se requiere hardware con memoria amplia (A100/H100 de 80 GB o similar).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para uso local; A100 o H100 para despliegues con contexto largo y alta concurrencia.
- Cabe en GPU de consumo: sí, gracias a los 2,86 GB de pesos en INT4.
- Opciones de despliegue: vLLM, SGLang, llama.cpp, MLX, Ollama, LM Studio, y frameworks de fine-tuning como LLaMA-Factory (según la model card del modelo base).
- Latencia y throughput: no disponibles en la información proporcionada; la model card menciona ventajas en TTFT y TOPT frente a modelos de tamaño similar, sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La model card del modelo base menciona que Spark-X2.5-4B alcanza resultados líderes entre modelos de tamaño comparable, pero no se incluyen cifras ni nombres de alternativas concretas, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spark-X2.5-4B-AWQ-INT4 | 4,1B | Hasta 1M tokens | Apache 2.0 | Hugging Face |
| Alternativas de tamaño similar | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Al ser una cuantización INT4, puede presentar una degradación de precisión respecto al modelo base, especialmente en tareas de razonamiento numérico o código; no se han publicado métricas de dicha degradación.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- La ventana de 1M tokens exige un consumo elevado de memoria en KV cache; en la práctica, muchos despliegues no podrán aprovecharla completa.
- La lista concreta de idiomas soportados no está disponible, aunque la model card del modelo base indica más de 200.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base y de los datasets de calibración antes de un despliegue en producción.
- El repositorio tiene un número muy bajo de descargas (32) y likes (1) en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad.
- La model card del modelo base está orientada a la versión original; los detalles específicos de esta cuantización (por ejemplo, posibles cambios en la tokenización o en la configuración de atención) no se detallan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyankiwi/Spark-X2.5-4B-AWQ-INT4
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Web de cyankiwi: https://cyan.kiwi/
- Modelos de cyankiwi en Hugging Face: https://huggingface.co/cyankiwi
- Modelos de cyankiwi en ModelScope: https://www.modelscope.ai/organization/cyankiwi
- Dataset de calibración: https://huggingface.co/datasets/cyankiwi/calibration
- X de cyankiwi: https://x.com/cyankiwi_ai
- Reddit de cyankiwi: https://www.reddit.com/r/cyankiwi/
- Slack de SparkLLM: https://join.slack.com/t/tokenspark/shared_invite/zt-432qf8l2f-5~dLyXv8uETr0P0UuC07nw
- Discord de SparkLLM: https://discord.gg/kTDE2Hg8aw
- YouTube de SparkLLM: https://www.youtube.com/@SparkLLM
- dev.to de SparkLLM: https://dev.to/sparkllm
- Bluesky de SparkLLM: https://bsky.app/profile/sparkllm.bsky.social
- X de SparkLLM: https://x.com/sparkllm
- Zhihu de SparkLLM: https://www.zhihu.com/people/zhiikz7qh7m
