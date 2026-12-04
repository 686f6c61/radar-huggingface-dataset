# HYUCarchLab/Llama-3.2-1B-MSG-FP8

## Resumen

Llama-3.2-1B-MSG-FP8 es un checkpoint derivado de Llama 3.2 1B publicado por HYUCarchLab (Universidad de Hanyang, a juzgar por el identificador). Se trata de un ajuste fino del modelo base de Meta, descrito por el autor como "prefetcher", convertido a cuantización FP8 W8A8 (pesos y activaciones en 8 bits) para experimentos internos de recuperación aumentada (RAG) bajo la etiqueta "MSG".

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 1B, con 1.235.814.400 parámetros reales según los safetensors del repositorio, y un tamaño de repo de 1,5 GB, coherente con pesos en FP8. La model card es extremadamente escueta: no documenta el dataset de ajuste fino, el procedimiento de cuantización ni los resultados de los experimentos MSG.

Su relevancia es limitada y muy específica: sirve como artefacto reproducible de un experimento académico concreto, no como un modelo de propósito general recomendado para producción. La licencia Llama 3.2 impone las restricciones habituales de Meta para uso comercial y redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 1B soporta 128K tokens, pero el autor no lo confirma para este checkpoint) |
| Tipos de cuantizacion | FP8 W8A8 (pesos y activaciones en 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (compatible con compressed-tensors) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 1B: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, entrenado originalmente por Meta sobre billones de tokens de texto multilingüe. Sobre esa base, el autor aplica un ajuste fino no documentado (el término "prefetcher" sugiere un rol de modelo auxiliar dentro de un pipeline RAG, probablemente para pre-recuperación o reformulación de consultas) y posteriormente una cuantización FP8 W8A8.

No se especifican en la información disponible el número de tokens de ajuste fino, la composición del dataset, si hubo RLHF/DPO, ni el método exacto de cuantización (por ejemplo, si se usó calibración estática o dinámica, o si se empleó la librería compressed-tensors, que aparece en los tags). Tampoco se detalla qué significa exactamente "MSG" en este contexto; solo se infiere que se refiere a los experimentos de RAG mencionados en la model card.

## Capacidades

- Generación de texto conversacional, heredada del ajuste instructivo del modelo base (el tag "conversational" está presente).
- Razonamiento básico y respuesta a preguntas, limitado por el tamaño de 1B parámetros.
- Generación de código y matemáticas elementales, sin garantías de calidad por falta de documentación.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Experimentos académicos de RAG: el modelo puede integrarse como componente de reformulación de consultas o prefetching dentro de un pipeline de recuperación, que es precisamente el contexto para el que fue creado según el autor.
- Prototipado rápido en entornos con VRAM limitada: al estar en FP8 y tener 1,2B parámetros, ocupa aproximadamente 1,2 GB en memoria, lo que permite ejecutarlo en GPUs de consumo para pruebas de concepto.
- Evaluación de técnicas de cuantización: sirve como caso de estudio para comparar el rendimiento de un mismo modelo en BF16 frente a FP8 W8A8 en tareas de generación.
- Generación de texto de bajo coste en pipelines internos: para tareas simples de resumen o clasificación donde la latencia y el coste importan más que la calidad puntera.
- Reproducibilidad de investigación: útil para replicar los experimentos MSG del autor o comparar con otras variantes del mismo grupo.
- Fine-tuning posterior: al ser un checkpoint Llama 3.2 con licencia permisiva para investigación, puede servir de base para ajustes adicionales, aunque la cuantización FP8 complica el entrenamiento directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB en FP8 (pesos) más overhead de activaciones y KV cache; en la práctica, entre 2 y 4 GB según longitud de contexto y batch.
- GPU recomendadas: cualquier GPU con soporte FP8 nativo (H100, H200, L40S, RTX 4090 en adelante) para aprovechar la cuantización; en GPUs sin FP8 nativo (A100, RTX 3090) se puede ejecutar con de-cuantización a BF16/FP16, perdiendo la ventaja de memoria.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB y similares, con margen amplio.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), vLLM (soporte de FP8 y compressed-tensors), llama.cpp/Ollama solo si se genera una versión GGUF a partir de los pesos (no incluida en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo de 1,2B en FP8 sobre una RTX 4090 se puede esperar un throughput del orden de miles de tokens por segundo en batch, pero es una estimación genérica no verificada para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HYUCarchLab/Llama-3.2-1B-MSG-FP8 | 1,24B | no disponible | llama3.2 | Hugging Face (26 descargas) | Checkpoint experimental FP8 W8A8 |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128K | llama3.2 | Hugging Face (oficial) | Modelo base instructivo, BF16, ampliamente documentado |
| meta-llama/Llama-3.2-1B | 1,24B | 128K | llama3.2 | Hugging Face (oficial) | Modelo base sin ajuste instructivo |
| Qwen2.5-1.5B-Instruct | 1,54B | 32K | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia más permisiva |

La comparación directa con el modelo oficial de Meta es la más relevante: este checkpoint añade cuantización FP8 y un ajuste fino no documentado, pero carece de la documentación, benchmarks y soporte de la versión oficial. Qwen2.5-1.5B-Instruct es una alternativa si se necesita licencia Apache 2.0.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe el dataset de ajuste fino, el método de cuantización ni los resultados, lo que impide evaluar su calidad de forma rigurosa.
- Riesgo de alucinación: como todo modelo de 1B parámetros, la tasa de alucinación es alta en tareas de conocimiento factual; no se han publicado evaluaciones específicas.
- Sesgos conocidos: hereda los sesgos del modelo base Llama 3.2, no mitigados de forma documentada en este ajuste.
- Limitaciones de idioma: no se especifican los idiomas soportados; el ajuste fino podría haber degradado el multilingüismo del modelo base.
- Restricciones de licencia: la Llama 3.2 Community License exige el cumplimiento de la política de uso aceptable de Meta, incluye cláusulas de atribución ("Built with Llama") y restricciones para empresas con más de 700 millones de usuarios mensuales.
- Caveat para producción: al ser un checkpoint experimental con 26 descargas y sin benchmarks, no se recomienda su uso en producción sin una evaluación propia exhaustiva. La cuantización FP8 puede degradar la calidad frente al modelo en BF16, especialmente en tareas de razonamiento.
- Formato: al no incluir GGUF, no es directamente compatible con llama.cpp u Ollama sin conversión previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HYUCarchLab/Llama-3.2-1B-MSG-FP8
- Modelo base oficial: https://huggingface.co/meta-llama/Llama-3.2-1B
- Modelo instructivo oficial: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Librería compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Documentación de transformers: https://huggingface.co/docs/transformers
