# meltingfeet/Backup2026-12-25-Lffyfx-Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors

## Resumen

Este repositorio es una copia de seguridad en BF16 de un ajuste fino no censurado denominado "Genesis", derivado del checkpoint `HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16`. Se trata de un modelo multimodal de tipo image-text-to-text construido sobre la arquitectura Qwen4 MoE, con pesos en safetensors de precisión completa (BF16) y un tamaño de repositorio de 113,7 GB. El autor del alojamiento es el usuario `meltingfeet`, que lo publica como respaldo con acceso restringido (gated).

El modelo combina una pila de mezcla de expertos (MoE) con capacidad de visión y se orienta a tareas de generación conversacional, coding, razonamiento agéntico y roleplay, con especial énfasis en la eliminación de filtros de contenido (uncensored). Su relevancia radica en dos factores: disponer de los pesos completos sin cuantizar para investigación y despliegue con vLLM, y conservar el ajuste agresivo de su modelo base.

La información proporcionada no incluye la model card detallada ni resultados de entrenamiento, por lo que los apartados técnicos se basan exclusivamente en los metadatos del Hub y en las etiquetas declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (Qwen4 MoE) multimodal, segun etiqueta `qwen4_moe` |
| Parametros totales | 56.823.261.843 segun metadatos del Hub (denominacion comercial: 35B-A3B) |
| Parametros activos | no disponible (la denominacion "A3B" sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos nativos en BF16; no se listan variantes GGUF/AWQ/GPTQ en el repositorio |
| Idiomas soportados | Ingles, chino y multilingue (etiquetas `en`, `zh`, `multilingual`) |
| Licencia | Apache-2.0 con atribución HauhauCS (`apache-2.0-with-hauhaucs-attribution`) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) con torre de visión, tal como indican las etiquetas `moe`, `vision`, `multimodal` y `mtp`. La etiqueta `mtp` sugiere soporte de predicción multi-token, técnica habitual para decodificación especulativa y aceleración de inferencia. El tamaño real según los metadatos del Hub es de 56,82 mil millones de parámetros, coherente con un MoE de gran número de parámetros totales y pocos activos, aunque la información disponible no detalla el número exacto de expertos ni los parámetros activos.

El entrenamiento declarado no incluye número de tokens, composición del dataset ni confirmación de fases de RLHF o DPO. Se trata de un ajuste fino (`finetune`) sobre `HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16`, orientado a eliminar restricciones de contenido y reforzar estilos conversacionales y de roleplay. No consta información sobre la metodología de entrenamiento ni sobre el procesado de datos del ajuste "Genesis".

## Capacidades

- Generación de texto y conversación multi-turno orientada a roleplay y estilos conversacionales.
- Capacidad de visión: pipeline `image-text-to-text`, aceptación de imagen y texto como entrada.
- Generación de código y razonamiento técnico (etiquetas `coding` y `agentic`).
- Soporte de agentes y razonamiento multi-paso según la etiqueta `agentic`.
- Multilingüismo declarado en inglés, chino y otros idiomas.
- Comportamiento uncensored: el ajuste elimina filtros de rechazo de contenido.
- Compatibilidad con endpoints y con la librería `transformers` y `vllm` (etiqueta `endpoints_compatible` y `vllm`).
- No se documentan explícitamente tool calling, function calling, thinking mode ni procesamiento de audio en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un MoE grande tras eliminar filtros de rechazo, usando los pesos completos en BF16 para análisis de activaciones y representaciones internas.
- Roleplay y narrativa interactiva: el ajuste agresivo y la etiqueta `rp` lo hacen adecuado para simulaciones de personaje y diálogo sin restricciones, en inglés o chino.
- Generación de código en entornos de investigación: utilizable en pipelines de exploración de código con vLLM, aprovechando la etiqueta `coding` y la compatibilidad declarada con vLLM para servidor HTTP de inferencia.
- Flujos agénticos experimentales: la etiqueta `agentic` y el posible soporte multi-token (MTP) permiten probar decodificación especulativa en bucles de agente, reduciendo latencia por token generado.
- Procesamiento multilingüe de texto e imagen: el pipeline image-text-to-text admite tareas de descripción y conversación sobre imágenes en inglés y chino, útil para prototipos de VQA.
- Referencia de comparación en estudios de cuantización: al ser una copia en BF16 sin cuantizar, sirve como referencia de precisión para evaluar degradaciones de variantes GGUF/INT4/INT8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos completos en BF16 suman 56,82 mil millones de parámetros, lo que implica aproximadamente 113,6 GB solo de pesos y alrededor de 120-130 GB de VRAM contando caché KV y activaciones.
- No cabe en GPU de consumo: una RTX 4090 (24 GB) o una RTX 5090 no son suficientes para BF16; como mucho admitirían variantes cuantizadas muy agresivas, no presentes en el repositorio.
- Despliegue en BF16 recomendado sobre nodos con múltiples GPUs de datacenter: 2×A100 80GB, 2×H100 80GB o 4×A6000 de 48 GB como mínimo, con tensor parallelism.
- Opciones de despliegue: `transformers` (librería declarada) y `vllm` (etiqueta `vllm` y `endpoints_compatible`). No se confirma soporte de llama.cpp u Ollama, al no existir variante GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles. El posible soporte MTP (`mtp`) podría reducir la latencia de decodificación con decodificación especulativa, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| meltingfeet/Backup2026-12-25-Lffyfx-Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors | 56,82 B (MoE) | no disponible | Apache-2.0 con atribución HauhauCS | Gated, requiere aceptar condiciones | Copia de respaldo BF16; 113,7 GB |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 | no disponible | no disponible | no disponible | no disponible | Modelo base directo de este repositorio |
| Qwen4-35B-A3B (modelo base de familia) | no disponible | no disponible | Apache-2.0 (según familia Qwen, no confirmado) | no disponible | Familia MoE multimodal de Qwen |

Los datos de los modelos alternativos no aparecen en la información proporcionada; la comparación se limita a los campos declarados para el modelo objeto de la ficha.

## Limitaciones y advertencias

- Acceso restringido (gated): el repositorio exige aceptar condiciones en Hugging Face; no es de descarga directa.
- Modelo uncensored: el ajuste elimina filtros de rechazo, por lo que tiene alto riesgo de generar contenido ofensivo, ilegal o inapropiado y no debería desplegarse en productos públicos sin moderación adicional.
- Riesgo de alucinación: no disponible como dato medido, pero es inherente a los modelos de lenguaje de este tamaño; sin benchmarks no puede acotarse.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: la licencia Apache-2.0 con atribución HauhauCS impone la obligación de atribución al modelo base; debe revisarse el texto completo antes de uso comercial.
- Longitud de contexto no disponible: no puede garantizarse capacidad de ventana larga en producción sin medirla.
- Capacidad de visión declarada por etiqueta y pipeline, pero sin documentación de resolución de imagen admitida ni de evaluaciones multimodales.
- Repositorio de respaldo con 0 descargas y nombre de tipo backup: no es una publicación estable ni mantenida; el autor puede modificarlo o eliminarlo.
- Información técnica incompleta: no consta la model card, los datos de entrenamiento ni las condiciones de cuantización; el despliegue en BF16 requiere hardware muy superior a una GPU de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/meltingfeet/Backup2026-12-25-Lffyfx-Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors
- Modelo base: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Referencia arXiv declarada en las etiquetas: arxiv:2605.29843 (sin URL directa en la información disponible)
