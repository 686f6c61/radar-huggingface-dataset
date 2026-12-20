# Charomi-AI/Charomi-1.5-Nano-27B-FP8

## Resumen

Charomi 1.5 Nano 27B FP8 es una variante cuantizada en FP8 dinámico de un modelo multimodal de tipo mixture-of-experts (MoE) publicado por Charomi-AI, construido a partir de RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic. El modelo combina entrada de imagen y texto (pipeline `image-text-to-text`) con una arquitectura MoE de aproximadamente 26,5 mil millones de parámetros totales y unos 3 mil millones de parámetros activos por token, según la propia model card.

Su propuesta es ofrecer inferencia de baja latencia para tareas ligeras e instantáneas manteniendo capacidad multimodal, algo relevante en despliegues de servidores con vLLM donde el coste por token activo importa más que el tamaño total de pesos. El formato FP8 dinámico reduce el peso en disco a 28,7 GB, lo que facilita su servicio en GPUs de gama alta con memoria moderada.

La ficha se basa únicamente en los metadatos del Hub y en la model card, que es muy breve; por tanto, muchos detalles técnicos (idiomas, datos de entrenamiento, benchmarks) no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (gemma4), segun tags del Hub |
| Parametros totales | 26.544.133.710 (~26,5B) |
| Parametros activos | ~3B (segun la model card: "27B / 3B active") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinamico (compressed-tensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 28,7 GB) |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal derivado de la familia Gemma 4, en concreto de la variante `gemma-4-26B-A4B-it-FP8-dynamic` de RedHatAI. La nomenclatura "A4B" sugiere alrededor de 4B de parámetros activos, mientras que la model card de Charomi declara 3B activos sobre 27B totales; la discrepancia no se aclara en la información disponible. El pipeline declarado es `image-text-to-text`, lo que confirma soporte de entrada visual junto con texto.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la cuantización FP8 dinámica con `compressed-tensors`, pensada para servir el modelo con vLLM reduciendo el ancho de banda de memoria de los pesos.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Procesamiento multimodal de imagen y texto (`image-text-to-text`).
- Razonamiento y tareas ligeras de baja latencia, segun la descripción del autor ("lightweight and instant tasks").
- Compatibilidad con vLLM para despliegue en producción (tag `vllm`).
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir capturas o fotos junto con texto del usuario y responder en conversaciones multi-turno; su condición de MoE con ~3B activos reduce el coste por respuesta en picos de tráfico.
- Clasificación y etiquetado de imágenes en pipelines internos: al ser un modelo image-text-to-text, puede generar descripciones o etiquetas estructuradas para catalogar contenido visual.
- Asistente de soporte técnico con capturas de pantalla: útil para interpretar errores mostrados en imágenes y proponer pasos de resolución en herramientas de helpdesk.
- Generación de descripciones accesibles (alt-text) para plataformas de contenido, aprovechando la entrada de imagen y la salida de texto corto.
- Prototipado rápido de aplicaciones conversacionales con vLLM: el formato FP8 dinámico y el tag `vllm` facilitan levantar un endpoint OpenAI-compatible en una sola GPU.
- Moderación de contenido visual asistida: combinación de imagen y texto para detectar y describir contenido inapropiado en flujos de revisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Peso en disco del repo: 28,7 GB en safetensors FP8; la VRAM necesaria para inferencia será del orden de 30 GB o más, incluyendo overhead de KV cache y buffers.
- GPU recomendadas: A100 40GB/80GB, H100 80GB, L40S 48GB o GPUs con al menos 32-40 GB de VRAM para servir con contexto moderado.
- En GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8 sin descarga parcial a CPU; sería necesario cuantizar a INT4/GGUF, pero no se documentan conversiones oficiales.
- Opciones de despliegue: vLLM (soporte declarado por tag y formato `compressed-tensors`); no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El uso de ~3B parámetros activos sugiere latencias bajas por token, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Charomi 1.5 Nano 27B FP8 | ~26,5B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic (modelo base) | ~26B / ~4B activos | no disponible | Apache 2.0 (segun el modelo base) | Hugging Face |
| Gemma 4 26B A4B (familia base) | ~26B / ~4B activos | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- La model card es extremadamente breve y no documenta sesgos, datos de entrenamiento ni evaluación; no hay garantías de calidad más allá de la herencia del modelo base.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo conversacional multimodal, conviene aplicar filtros en producción.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe más allá de lo que herede del modelo base.
- El modelo tiene 0 descargas y 0 likes en el Hub, y fue creado en diciembre de 2026; es un artefacto muy reciente y sin validación comunitaria.
- Aunque la licencia declarada es Apache 2.0, conviene verificar las condiciones del modelo base (Gemma 4) antes de uso comercial, ya que las licencias de la familia Gemma suelen incluir términos adicionales.
- La discrepancia entre "3B activos" (model card) y "A4B" (nombre del modelo base) no está resuelta y puede afectar a las estimaciones de rendimiento.
- No se documenta compatibilidad con cuantizaciones adicionales (INT4, GGUF) ni con frameworks distintos de vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/Charomi-AI/Charomi-1.5-Nano-27B-FP8
- Modelo base: https://huggingface.co/RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
