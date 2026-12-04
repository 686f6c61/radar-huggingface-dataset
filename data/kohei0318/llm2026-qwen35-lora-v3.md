# Kohei0318/llm2026-qwen35-lora-v3

## Resumen

`Kohei0318/llm2026-qwen35-lora-v3` es un ajuste fino mediante LoRA del modelo base `Qwen/Qwen3.5-0.8B-Base`, publicado por el usuario Kohei0318 en Hugging Face. Se trata de un modelo causal con codificador de visión, orientado a tareas de imagen-texto-a-texto (`image-text-to-text`) y conversación, con 873.438.784 parámetros reales según los pesos en safetensors y un tamaño de repositorio de 1,8 GB. La licencia declarada es Apache 2.0, heredada del modelo base.

El modelo base Qwen3.5-0.8B pertenece a la familia Qwen3.5 de Alibaba, que introduce una arquitectura híbrida con Gated Delta Networks (atención lineal) combinadas con atención con compuertas, además de un entrenamiento multimodal de fusión temprana. El modelo declara una longitud de contexto nativa de 262.144 tokens y soporte para 201 idiomas y dialectos. El ajuste LoRA de Kohei0318 no documenta en la model card el dataset, el procedimiento ni los hiperparámetros empleados.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo pequeño (sub-1000M), con contexto muy largo, multimodal y de licencia permisiva, lo que lo hace adecuado para prototipado y ajuste específico de tareas. No obstante, el autor no ha publicado información sobre el ajuste LoRA, los idiomas efectivamente soportados por este checkpoint ni resultados de benchmarks propios, por lo que su evaluación debe hacerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de visión; híbrido de Gated DeltaNet (atención lineal) y Gated Attention, con FFN |
| Parametros totales | 873.438.784 (0,8B) |
| Parametros activos | no disponible (no se declara como MoE en la información del checkpoint) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible para este checkpoint; el modelo base declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida: 24 capas organizadas en un patrón de 6 bloques de la forma `3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)`. La Gated DeltaNet usa 16 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Gated Attention usa 8 cabezas para Q y 2 para KV, con dimensión de cabeza 256 y dimensión de Rotary Position Embedding de 64. La dimensión oculta es 1024, la dimensión intermedia de la FFN es 3584 y el embedding de tokens es de 248.320 (con padding), atado a la salida LM. El modelo incorpora además MTP (multi-token prediction) entrenado con múltiples pasos.

El modelo base fue preentrenado y postentrenado por el equipo Qwen, con fusión temprana de tokens multimodales y un pipeline de RL escalado en entornos multiagente. Sin embargo, la información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si el postentrenamiento incluyó RLHF o DPO. Sobre el ajuste LoRA de Kohei0318 no se dispone de datos: no se documenta el dataset, el rango del adaptador, la tasa de aprendizaje ni la duración del entrenamiento. El checkpoint se publicó el 24 de noviembre de 2026 y cuenta con 11 descargas y 0 likes en el momento de la consulta.

## Capacidades

- Generación de texto y razonamiento en modo no-thinking (el modelo base reporta resultados en modo no-thinking en sus benchmarks).
- Procesamiento de imagen y texto de entrada (`image-text-to-text`), con codificador de visión integrado.
- Comprensión visual y respuesta multimodal, según las capacidades declaradas del modelo base Qwen3.5.
- Generación de código y matemáticas, heredadas del modelo base (sin benchmarks específicos de este checkpoint).
- Soporte multilingüe amplio según el modelo base (201 idiomas y dialectos); no verificado para este ajuste LoRA.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Compatibilidad con tool calling y function calling: no documentada explícitamente para este checkpoint; el modelo base Qwen3.5 se presenta orientado a agentes.
- Compatibilidad de despliegue con transformers, vLLM, SGLang y KTransformers según la model card del modelo base.

## Casos de uso

- Prototipado de asistentes multimodales: el modelo acepta imagen y texto y puede integrarse en demos de conversación con imágenes gracias a su pipeline `image-text-to-text` y a su tamaño reducido, que permite iterar rápido en local.
- Análisis de documentos largos con imágenes: con 262.144 tokens de contexto, puede procesar informes extensos, contratos o manuales que incluyan figuras y tablas, resumiendo o extrayendo información.
- Ajuste específico de tareas: al ser un checkpoint LoRA sobre un modelo de 0,8B, sirve como punto de partida para fine-tuning adicional en dominios concretos (soporte técnico, clasificación documental) con coste de cómputo bajo.
- Extracción de información de capturas y formularios: el codificador de visión permite transcribir o estructurar datos de imágenes en pipelines de automatización de back-office.
- Generación de descripciones y alt-text: puede generar texto alternativo para imágenes en flujos de accesibilidad o catalogación de contenido.
- Investigación en arquitecturas híbridas: útil para estudiar el comportamiento de Gated DeltaNet frente a atención estándar en modelos pequeños, así como para experimentos de eficiencia de inferencia.
- Despliegue en entornos con recursos limitados: con menos de 1000M de parámetros, cabe en GPUs de consumo para prototipos y pruebas de concepto.

## Benchmarks y rendimiento

Los únicos datos disponibles corresponden al modelo base Qwen3.5-0.8B según la model card, en modo no-thinking. No se han publicado resultados de benchmarks específicos del ajuste LoRA `Kohei0318/llm2026-qwen35-lora-v3`.

| Benchmark | Qwen3.5-0.8B | Qwen3.5-2B | Qwen3-1.7B | Qwen3-4B-2507 |
|---|---|---|---|---|
| MMLU-Pro | 29,7 | 55,3 | 40,2 | 69,6 |
| MMLU-Redux | 48,5 | 69,2 | 64,4 | 84,2 |
| C-Eval | 46,4 | 65,2 | 61,0 | 80,2 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 3 y 5 GB según longitud de contexto y batch.
- En cuantización de 8 bits: en torno a 1 GB de pesos; en 4 bits: en torno a 0,5 GB, aunque no se documentan cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 con contexto moderado; RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 y H100 son válidas. Cabe en GPUs de consumo.
- La longitud de contexto de 262.144 tokens incrementa notablemente el uso de memoria por la caché KV; para contextos muy largos se recomienda GPU con 24 GB o más, o técnicas de atención eficiente.
- Opciones de despliegue: transformers (librería declarada), vLLM, SGLang y KTransformers según compatibilidad del modelo base. No se documenta soporte de llama.cpp u Ollama para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Modalidad | Disponibilidad |
|---|---|---|---|---|---|
| Kohei0318/llm2026-qwen35-lora-v3 | 0,8B | 262.144 | Apache 2.0 | Imagen-texto | Hugging Face |
| Qwen/Qwen3.5-0.8B-Base | 0,8B | 262.144 | Apache 2.0 | Imagen-texto | Hugging Face |
| Qwen3-1.7B | 1,7B | no disponible | Apache 2.0 | Texto | Hugging Face |
| Qwen3-4B-2507 | 4B | no disponible | Apache 2.0 | Texto | Hugging Face |

El checkpoint de Kohei0318 comparte arquitectura y licencia con el modelo base Qwen3.5-0.8B; la diferencia principal es el ajuste LoRA, cuyos detalles no se documentan. Frente a Qwen3-1.7B y Qwen3-4B-2507, el modelo es más pequeño y multimodal, pero obtiene puntuaciones inferiores en los benchmarks de lenguaje del modelo base (MMLU-Pro 29,7 frente a 40,2 y 69,6 respectivamente).

## Limitaciones y advertencias

- No se documenta el dataset ni el procedimiento del ajuste LoRA, por lo que se desconoce qué sesgos o comportamientos específicos puede haber introducido respecto al modelo base.
- Riesgo de alucinación inherente a modelos de 0,8B; los benchmarks del modelo base muestran un rendimiento bajo en MMLU-Pro (29,7) y C-Eval (46,4), lo que sugiere fiabilidad limitada en conocimiento factual y razonamiento complejo.
- Los idiomas efectivamente soportados por este checkpoint no están documentados; el dato de 201 idiomas corresponde al modelo base y puede no mantenerse tras el ajuste.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y de cualquier componente adicional.
- El contexto de 262.144 tokens es nativo del modelo base; no se ha verificado que el ajuste LoRA preserve el rendimiento en contextos largos.
- No hay resultados de benchmarks publicados para este checkpoint concreto, por lo que cualquier afirmación de rendimiento debe contrastarse empíricamente.
- Modelo con muy poca tracción (11 descargas, 0 likes) y publicado recientemente; no hay evidencia de uso en producción ni validación por la comunidad.
- Uso previsto según el autor del modelo base: prototipado, fine-tuning específico e investigación; no está pensado para despliegues de alta exigencia sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kohei0318/llm2026-qwen35-lora-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
