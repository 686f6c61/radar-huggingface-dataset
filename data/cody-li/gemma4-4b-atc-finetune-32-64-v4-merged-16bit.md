# cody-li/gemma4-4b-atc-finetune-32-64-v4-merged-16bit

## Resumen

`cody-li/gemma4-4b-atc-finetune-32-64-v4-merged-16bit` es un ajuste fino (fine-tuning) del modelo multimodal `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`, una variante cuantizada en 4 bits de la familia Gemma 4 de Google orientada a tareas de imagen-texto-a-texto. El modelo ha sido entrenado por el usuario `cody-li` (identificado en la model card como "xl-24") empleando Unsloth y la librería TRL de Hugging Face, y posteriormente fusionado y exportado en precisión de 16 bits en formato safetensors.

El repositorio ocupa 16,0 GB y los metadatos del Hub reportan 7.996.156.490 parámetros en los pesos completos, lo que sitúa al modelo en la categoría de ~8.000 millones de parámetros. La nomenclatura del identificador ("atc-finetune-32-64-v4") sugiere un ajuste orientado a un dominio concreto (posiblemente control de tráfico aéreo, ATC), aunque la model card no documenta el conjunto de datos ni la tarea exacta.

Su relevancia es limitada pero práctica: se trata de un modelo derivado de Gemma 4 con licencia Apache 2.0, pipeline `image-text-to-text`, compatible con `text-generation-inference` y con cero descargas y cero "likes" en el momento de la consulta, lo que indica que es un artefacto de investigación personal más que un modelo ampliamente validado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4); detalles internos no disponibles |
| Parámetros totales | 7.996.156.490 (~8.000 M) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | El modelo base estaba cuantizado en 4 bits (bnb-4bit); esta versión se publica fusionada en 16 bits |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de la pertenencia a la familia Gemma 4 y del pipeline `image-text-to-text`, lo que implica un modelo multimodal capaz de procesar imágenes y texto como entrada y generar texto. El modelo base (`unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`) es una versión cuantizada en 4 bits mediante bitsandbytes de la variante instruct de Gemma 4 E4B, preparada por Unsloth para reducir requisitos de memoria durante el ajuste.

El proceso de entrenamiento consistió en un fine-tuning con Unsloth y TRL, según declara la model card ("trained 2x faster with Unsloth and Huggingface's TRL library"). No se especifican el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF/DPO ni hiperparámetros. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.). El modelo resultante fue fusionado y exportado en 16 bits, lo que explica el tamaño de 16,0 GB del repositorio.

## Capacidades

- Generación de texto a partir de entradas de imagen y texto (pipeline `image-text-to-text`).
- Conversación multi-turno en formato instruct (`conversational`), heredada del modelo base `-it`.
- Procesamiento de imágenes como entrada, según el pipeline declarado.
- Capacidades de razonamiento, código y matemáticas: no documentadas específicamente en la model card.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo "thinking" o etiquetas think: no documentado.

## Casos de uso

- Clasificación y descripción de imágenes en inglés: el pipeline `image-text-to-text` permite alimentar el modelo con una imagen y un prompt textual para obtener una descripción o etiqueta, útil en pipelines de anotación automática.
- Asistente conversacional de dominio específico: al estar ajustado sobre un dataset propio (sugerido por "atc-finetune"), puede emplearse como asistente especializado en un dominio concreto, siempre que el dataset de ajuste sea representativo.
- Prototipado de sistemas de preguntas y respuestas sobre imágenes: adecuado para experimentos de investigación con presupuestos de cómputo moderados, gracias a sus ~8.000 M de parámetros.
- Evaluación de técnicas de fine-tuning con Unsloth: el repositorio sirve como referencia reproducible de un flujo de entrenamiento con Unsloth + TRL y posterior fusión a 16 bits.
- Generación de texto asistida por contexto visual en herramientas internas: puede integrarse vía `transformers` o `text-generation-inference` en aplicaciones donde la entrada combine imagen y texto en inglés.
- Base para ajustes posteriores: al publicarse en safetensors a 16 bits con licencia Apache 2.0, es un punto de partida razonable para nuevos fine-tunings sin las restricciones de un checkpoint cuantizado en 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~8.000 M de parámetros, se requieren aproximadamente 16 GB en FP16/BF16 para los pesos, más memoria para el contexto y las activaciones (estimación orientativa de 18-24 GB en total). En cuantización de 8 bits bajaría a ~8-10 GB y en 4 bits a ~5-7 GB, aunque esta versión se distribuye en 16 bits.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para inferencia en 16 bits.
- GPU de consumo: cabe en RTX 4090 (24 GB) en 16 bits con contexto moderado; en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) sería necesario cuantizar a 8 o 4 bits.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`), y en principio vLLM, llama.cpp u Ollama si se generan conversiones GGUF (no verificadas en la información disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `cody-li/gemma4-4b-atc-finetune-32-64-v4-merged-16bit` | ~8.000 M | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tuning de Gemma 4 E4B, multimodal, inglés |
| `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit` (modelo base) | ~8.000 M | no disponible | Apache 2.0 (heredada) | Hugging Face | Base cuantizada en 4 bits, instruct, multimodal |
| Gemma 4 E4B-it (versión oficial) | ~8.000 M | no disponible | Apache 2.0 | Hugging Face / Google | Modelo original sin ajuste específico de dominio |

La comparación se limita a variantes de la misma familia, ya que la información disponible no permite contrastar con modelos de otros proveedores de forma rigurosa. El modelo aquí descrito se diferencia del base únicamente por el fine-tuning y la fusión a 16 bits; no hay datos de rendimiento que permitan afirmar mejoras cuantificadas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Gemma 4, hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinación: no evaluado; los modelos de ~8.000 M de parámetros presentan riesgo de alucinación en tareas abiertas, especialmente sin validación específica del fine-tuning.
- Limitaciones de contexto e idioma: el modelo declara únicamente inglés (`en`); no se documenta la longitud de contexto, lo que impide garantizar ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Google (Gemma) por si imponen términos adicionales no reflejados en el campo `license` del Hub.
- Caveats para producción: el modelo tiene 0 descargas y 0 "likes", no incluye benchmarks ni documentación del dataset de ajuste, y la model card es mínima; no es recomendable desplegarlo en producción sin una evaluación propia.
- El identificador sugiere un dominio específico ("atc"), pero no se documenta qué datos se usaron ni si el ajuste degrada capacidades generales del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/cody-li/gemma4-4b-atc-finetune-32-64-v4-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
