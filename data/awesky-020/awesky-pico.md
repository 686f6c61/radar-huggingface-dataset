# awesky-020/Awesky-Pico

## Resumen

Awesky-Pico es un checkpoint de generación de texto publicado por el usuario awesky-020 en Hugging Face, con 392.232.704 parámetros según los metadatos del Hub. La model card describe el modelo base subyacente como LFM2.5-350M-Base, una familia de modelos híbridos de Liquid AI diseñada para despliegue en dispositivo (edge), que combina bloques de convolución LIV con bloques de atención GQA y fue entrenada con un presupuesto de 28 billones de tokens. El repositorio se etiqueta con los tags lfm2, lfm2.5, liquid y edge, y declara soporte para nueve idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano, español y portugués.

El interés de este checkpoint radica en su tamaño reducido (aproximadamente 350-392 millones de parámetros) y su ventana de contexto de 32.768 tokens, lo que lo sitúa en la categoría de modelos ligeros aptos para ejecución local, fine-tuning con recursos limitados y despliegue en entornos con restricciones de memoria. La model card indica explícitamente que el checkpoint base está pensado para tareas que requieren fine-tuning intensivo, como asistentes específicos de idioma o de dominio, entrenamiento con datos propietarios o experimentación con enfoques novedosos de post-entrenamiento.

No obstante, conviene señalar que el repositorio presenta señales que requieren cautela: 0 descargas, 0 likes, un tamaño de repositorio de 104,1 GB (muy superior a lo esperable para un modelo de 392 millones de parámetros en precisión estándar) y una model card que parece replicar la del LFM2.5-350M-Base original de Liquid AI sin adaptaciones específicas. Esto sugiere que podría tratarse de una réplica o de un repositorio con artefactos adicionales no documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 16 capas (10 bloques de convolución LIV de doble compuerta + 6 bloques de atención GQA), según la model card del modelo base LFM2.5-350M-Base |
| Parametros totales | 392.232.704 (metadatos del Hub); la model card del base declara 350M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada (se menciona soporte en llama.cpp, lo que habilita cuantizaciones GGUF, pero sin detalle de tipos) |
| Idiomas soportados | Inglés, árabe, chino, francés, alemán, japonés, coreano, español, portugués |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura declarada en la model card del modelo base es híbrida: 16 capas compuestas por 10 bloques de convolución LIV de doble compuerta y 6 bloques de atención con GQA (Grouped Query Attention). Este diseño busca combinar la eficiencia de las convoluciones para modelar dependencias locales con la capacidad de atención para dependencias de largo alcance, reduciendo el coste computacional frente a un transformer puro. El vocabulario es de 65.536 tokens y el presupuesto de entrenamiento declarado es de 28 billones de tokens, con fecha de corte de conocimiento a mediados de 2024. La model card menciona que LFM2.5 amplía el pre-entrenamiento y añade aprendizaje por refuerzo respecto a LFM2, aunque no se detallan los datasets ni si se empleó RLHF o DPO en este checkpoint base concreto.

No se dispone de información específica sobre el proceso de entrenamiento de este repositorio Awesky-Pico en particular: la model card no documenta datos propios de entrenamiento, hiperparámetros, composición del dataset ni innovaciones técnicas adicionales más allá de las heredadas del modelo base de Liquid AI. Tampoco se documenta el motivo del tamaño de repositorio de 104,1 GB ni qué artefactos adicionales contiene.

## Capacidades

- Generación de texto en nueve idiomas (inglés, árabe, chino, francés, alemán, japonés, coreano, español y portugués).
- Modelo base pre-entrenado, orientado a fine-tuning más que a uso directo conversacional (la model card recomienda fine-tuning para tareas específicas).
- Ventana de contexto de 32.768 tokens, adecuada para documentos medios y conversaciones multi-turno.
- Capacidad de continuación de texto y generación autoregresiva estándar.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito en la información disponible.
- No se documenta soporte de etiquetas think ni modo de pensamiento extendido.

## Casos de uso

- Fine-tuning para asistentes de dominio específico: la model card recomienda explícitamente este uso; con 350-392M de parámetros, el ajuste fino cabe en una única GPU de consumo y permite especializar el modelo en sectores como medicina o atención al cliente con datos propietarios.
- Asistentes en idiomas minoritarios del conjunto soportado: la model card menciona el japonés como ejemplo de especialización por idioma; el modelo puede ajustarse para mejorar el rendimiento en árabe, coreano o portugués, donde los modelos pequeños suelen degradarse.
- Generación de texto en dispositivo (edge): el diseño híbrido LIV+GQA y el tamaño reducido permiten ejecución local con llama.cpp o MLX en portátiles y dispositivos Apple Silicon, útil para aplicaciones offline o con requisitos de privacidad.
- Experimentación con técnicas de post-entrenamiento: al ser un checkpoint base, sirve como banco de pruebas para probar métodos novedosos de RL, DPO o destilación sin incurrir en costes de modelos grandes.
- Procesamiento de documentos de longitud media: con 32.768 tokens de contexto, puede resumir o extraer información de artículos, informes o contratos de decenas de páginas en una sola pasada.
- Prototipado rápido de pipelines de generación: su compatibilidad con Transformers, vLLM, llama.cpp, MLX y LM Studio facilita integrarlo en pruebas de concepto antes de escalar a modelos mayores.
- Traducción automática ajustada: la model card incluye un notebook de fine-tuning para traducción con Unsloth, lo que indica que el modelo es apto para tareas de traducción tras ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 0,8 GB para los pesos (392M × 2 bytes), más overhead de activaciones y KV cache; en cuantización de 4 bits, del orden de 0,2-0,3 GB para los pesos. Estas cifras son estimaciones basadas en el número de parámetros, no datos publicados.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el modelo está pensado para ejecución en CPU y dispositivos edge, por lo que no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, etc.) e incluso en iGPU y Apple Silicon.
- Opciones de despliegue: Transformers, vLLM, llama.cpp, MLX (Apple Silicon), LM Studio, según la tabla de inferencia de la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Awesky-Pico (este repo) | 392M (metadatos) | 32.768 | lfm1.0 | Hugging Face, 0 descargas | Réplica o checkpoint derivado de LFM2.5-350M-Base |
| LFM2.5-350M-Base (Liquid AI) | 350M | 32.768 | lfm1.0 | Hugging Face oficial | Modelo base original; misma arquitectura híbrida |
| LFM2.5-350M (Liquid AI) | 350M | 32.768 | lfm1.0 | Hugging Face oficial | Versión instruction-tuned del anterior |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

La comparación con Qwen2.5-0.5B es relevante porque ofrece un contexto equivalente con licencia Apache 2.0, más permisiva que lfm1.0. No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que impide verificar su calidad o reproducibilidad.
- Tamaño de repositorio anómalo: 104,1 GB para un modelo de 392M de parámetros es desproporcionado; podría contener artefactos no documentados (checkpoints múltiples, datos de entrenamiento, etc.) que conviene inspeccionar antes de descargar.
- Model card no adaptada: el contenido parece copiado de LFM2.5-350M-Base sin documentar qué cambios introduce Awesky-Pico respecto al original; no hay información sobre el proceso de creación de este checkpoint.
- Licencia lfm1.0: es una licencia "other" con posibles restricciones para uso comercial; debe revisarse el archivo LICENSE antes de desplegar en producción.
- Modelo base, no instruction-tuned: no está optimizado para conversación directa ni para seguir instrucciones; requiere fine-tuning para la mayoría de casos de uso prácticos.
- Riesgo de alucinación: inherente a modelos de este tamaño y a checkpoints base sin post-entrenamiento alineado.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Cobertura multilingüe desigual: aunque declara nueve idiomas, los modelos pequeños suelen tener rendimiento muy inferior en idiomas no ingleses; la model card sugiere fine-tuning específico para idiomas como el japonés.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/awesky-020/Awesky-Pico
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-350M-Base
- Versión instruction-tuned: https://huggingface.co/LiquidAI/LFM2.5-350M
- Blog de Liquid AI sobre LFM2.5-350M: https://www.liquid.ai/blog/lfm2-5-350m-no-size-left-behind
- Documentación de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground de Liquid AI: https://playground.liquid.ai/
- LEAP (plataforma de Liquid AI): https://leap.liquid.ai/
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Documentación de inferencia con Transformers: https://docs.liquid.ai/lfm/inference/transformers
- Documentación de inferencia con vLLM: https://docs.liquid.ai/lfm/inference/vllm
- Documentación de inferencia con llama.cpp: https://docs.liquid.ai/lfm/inference/llama-cpp
- Documentación de inferencia con MLX: https://docs.liquid.ai/lfm/inference/mlx
- Documentación de inferencia con LM Studio: https://docs.liquid.ai/lfm/inference/lm-studio
- Documentación de fine-tuning con Unsloth: https://docs.liquid.ai/lfm/fine-tuning/unsloth
- Repositorio Transformers: https://github.com/huggingface/transformers
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- LM Studio: https://lmstudio.ai/
- Paper referenciado en tags (arXiv:2511.23404): https://arxiv.org/abs/2511.23404
