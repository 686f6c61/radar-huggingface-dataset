# gpustack/DaisyRose-27B-MLX-5bit-dynamic

## Resumen

DaisyRose-27B-MLX-5bit-dynamic es una cuantización de precisión mixta de 5 bits, nativa para MLX, del modelo multimodal RadixArk/DaisyRose-27B. La publica el equipo de gpustack y está pensada específicamente para ejecución en Apple Silicon mediante las librerías mlx-lm (texto) y mlx-vlm (imagen-texto). El modelo base es un transformer multimodal con torre de visión y una cabeza de predicción multi-token (MTP) de una capa, con unos 27.780 millones de parámetros totales según los safetensors del repositorio.

El interés de esta ficha está en la cuantización: no es una conversión uniforme a 5 bits, sino una asignación dinámica de precisión por módulo, calibrada con AWQ offline sobre 256 muestras. Las capas más sensibles (embeddings, lm_head, proyecciones de atención, primeras y últimas MLP) se promocionan a 8 o 6 bits, mientras que las MLP interiores se mantienen a 5 bits. La torre de visión, las RMSNorm y los parámetros de las capas de atención lineal se conservan en BF16.

El resultado ocupa unos 20,13 GiB de pesos repartidos en 5 shards (21,6 GB de repositorio) y conserva la cabeza MTP nativa del modelo original, algo poco habitual en cuantizaciones de terceros. La licencia es Apache-2.0, heredada del modelo base, lo que permite uso comercial. Es relevante para desarrolladores que quieran desplegar un modelo multimodal de 27B en Macs con memoria unificada alta sin renunciar a la torre de visión en BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención lineal (GDN, `linear_attn`) y atención completa (`self_attn`), torre de visión y cabeza MTP de 1 capa; familia Qwen3.5/Qwen3.8 según tags |
| Parámetros totales | 27.781.427.952 (~27,78B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX affine `group_size = 64`, precisión mixta: Q8G64, Q6G64, Q5G64 y BF16 preservado; calibración AWQ offline |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (5 shards, ~20,13 GiB de pesos) |

## Arquitectura y entrenamiento

El modelo base RadixArk/DaisyRose-27B combina capas de atención lineal (denominadas `linear_attn` en los pesos, con parámetros `A_log`, `dt_bias` y `conv1d.weight`, propios de arquitecturas de estado recurrente tipo GDN) con capas de atención completa estándar (`self_attn.{q,k,v,o}_proj`). Incluye además una torre de visión (`model.visual.*`) que lo convierte en un modelo imagen-texto, y una cabeza de predicción multi-token (`mtp.*`) de una sola capa, que el autor de la cuantización conserva explícitamente. Los tags del repositorio lo sitúan en la familia Qwen3.5/Qwen3.8, aunque la model card no detalla la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO.

La innovación de esta versión concreta es la estrategia de cuantización. Se aplica AWQ (activation-aware weight quantization) offline sobre 256 muestras de calibración con longitud de secuencia 1024, provenientes del dataset `bartowski-v3`, calibrando 128 de 128 grupos RMSNorm y plegando las escalas en los pesos para no añadir operaciones en tiempo de ejecución. El empaquetado usa el modo affine estándar de MLX con `group_size = 64` y sobrescrituras de precisión por módulo definidas en `config.json`: 8 bits para embeddings, lm_head y proyecciones de atención; 6 bits para las proyecciones de salida de atención lineal y las MLP de la primera y última capa; 5 bits para las MLP interiores. La torre de visión y las normalizaciones se mantienen en BF16.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y respuesta en texto (pipeline `image-text-to-text`), con torre de visión preservada en BF16.
- Razonamiento y generación de código, incluyendo scripts de shell y tareas de programación según el ejemplo de uso de la model card.
- Predicción multi-token mediante la cabeza MTP nativa conservada, que puede habilitar decodificación especulativa.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente de análisis de imágenes en local: con mlx-vlm se puede pasar una imagen y un prompt para obtener una descripción o extracción de información, sin enviar datos a la nube. Adecuado para Macs con memoria unificada amplia y requisitos de privacidad.
- Generación de código en el portátil o estación de trabajo: el ejemplo de la model card genera scripts bash; encaja en flujos de trabajo de desarrollo donde se quiere un modelo de 27B sin GPU dedicada, aprovechando mlx-lm.
- Prototipado de pipelines multimodales: al conservar la torre de visión en BF16 y la cabeza MTP, sirve para experimentar con decodificación especulativa y con tareas imagen-texto antes de pasar a producción en hardware CUDA.
- Documentación técnica asistida: extracción de texto de capturas o diagramas y generación de explicaciones, útil para equipos que trabajan con documentación visual y necesitan procesamiento local.
- Evaluación comparativa de cuantizaciones: al ser una receta de precisión mixta documentada módulo a módulo, es un buen punto de partida para medir la pérdida de calidad frente al BF16 original en tareas de texto y visión.
- Despliegue en estaciones Apple Silicon para investigación: permite ejecutar un modelo de ~27,8B con contexto conversacional en un solo equipo, sin clúster, para pruebas de prompts y evaluación cualitativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Pesos cuantizados: ~20,13 GiB en 5 shards; el repositorio completo ocupa 21,6 GB.
- Memoria unificada recomendada: al menos 32 GB para cargar el modelo con margen para KV cache; 64 GB o más para contextos largos y uso multimodal.
- Hardware: exclusivamente Apple Silicon (MLX). No es compatible con CUDA ni con llama.cpp de forma nativa.
- GPUs dedicadas (A100, H100, RTX 4090): no aplica; este formato está pensado para mlx-lm y mlx-vlm.
- Cabe en Mac con memoria unificada de 32 GB o superior; en equipos de 16 GB no es viable por el tamaño de los pesos.
- Despliegue: `mlx-lm` para texto y `mlx-vlm` para multimodal, según los comandos de la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| gpustack/DaisyRose-27B-MLX-5bit-dynamic | ~27,78B | no disponible | MLX safetensors, 5-bit mixto | Apache-2.0 | Cuantización MLX con visión en BF16 y MTP conservada |
| RadixArk/DaisyRose-27B (base) | ~27,78B | no disponible | safetensors BF16 | Apache-2.0 | Referencia de calidad; requiere más memoria |
| Otras cuantizaciones MLX de la familia Qwen3.5 | no disponible | no disponible | MLX | según variante | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- La cuantización a 5 bits en las MLP interiores puede degradar tareas sensibles a precisión (matemáticas, código complejo) frente al BF16 original; no hay benchmarks publicados que cuantifiquen la pérdida.
- El modelo solo funciona con MLX en Apple Silicon; no hay pesos GGUF ni compatibilidad con vLLM, TGI o llama.cpp.
- La model card no documenta idiomas soportados, longitud de contexto, sesgos ni tasas de alucinación; conviene validar estos aspectos antes de producción.
- La calibración AWQ se hizo con 256 muestras de `bartowski-v3`, un dataset genérico; dominios muy especializados pueden sufrir mayor degradación.
- Aunque la licencia es Apache-2.0, se hereda del modelo base; verificar los términos del repositorio original RadixArk/DaisyRose-27B antes de uso comercial.
- El repositorio tiene muy pocas descargas (42) y ningún like, por lo que no hay validación comunitaria amplia de su calidad.
- La cabeza MTP conservada requiere soporte específico en el runtime; no todos los flujos de mlx-lm/mlx-vlm la aprovechan automáticamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gpustack/DaisyRose-27B-MLX-5bit-dynamic
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
