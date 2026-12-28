# HughieHu/SAGE-Qwen3-LoRA

## Resumen

SAGE-Qwen3-LoRA es un adaptador LoRA de PEFT publicado por el usuario HughieHu sobre el modelo de embeddings Qwen3-Embedding-8B de Qwen. Su objetivo es especializar el codificador base para recuperación de información (retrieval) en el dominio de literatura científica, dentro del proyecto SAGE. El repositorio contiene exclusivamente los pesos del adaptador (0,2 GB) y su configuración, no el modelo base, que se distribuye por separado.

El adaptador corresponde al checkpoint final de retrieval de SAGE, denominado `swift_v2`, en el paso 404 de entrenamiento. Se compone de 504 tensores en float32 con 43.646.976 parámetros de adaptador, distribuidos en las 36 capas del modelo base con rango 16, alpha 32 y dropout 0,05. La revisión de referencia del modelo base es `1d8ad4ca9b3dd8059ad90a75d4983776a23d44af`.

Su relevancia es acotada pero concreta: permite reproducir el pipeline de recuperación de SAGE sobre un encoder de 8B parámetros sin necesidad de reentrenar desde cero, siempre que se sigan las instrucciones de carga del autor (envoltorio de causal LM y posterior fusión de pesos). El autor advierte que no se ha establecido una nueva puntuación de benchmark con este release y que los índices archivados presentan problemas de carga de claves del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3-Embedding-8B (36 capas en el modelo base) |
| Parametros totales | 43.646.976 parámetros de adaptador (504 tensores float32); parámetros del modelo base no disponibles en esta ficha |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el ejemplo de la model card usa `max_length=512` |
| Tipos de cuantizacion | No disponible (el adaptador se publica en float32; el ejemplo usa bfloat16 para el base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA), librería `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de PEFT acoplado a Qwen3-Embedding-8B. El adaptador se aplica a las 36 capas del backbone con rango 16, alpha 32 y dropout 0,05, y genera un total de 504 tensores float32 que suman 43.646.976 parámetros. La carga debe realizarse con el envoltorio `AutoModelForCausalLM`, ya que las claves del adaptador contienen `base_model.model.model.layers`; cargarlo directamente en un backbone sin remapeo puede dejar parámetros del adaptador sin cargar. El ejemplo del autor fusiona el adaptador con `merge_and_unload()` y emplea la salida `last_hidden_state[:, -1]` normalizada con L2 como embedding.

El adaptador se entrenó sobre el dataset `HughieHu/SAGE` y representa el checkpoint final de retrieval `swift_v2` en el paso 404. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. La model card indica que las comprobaciones de la release cubren el checksum de los pesos y la carga de todos los tensores del adaptador contra la arquitectura base, pero no establecen una nueva puntuación de benchmark. El checksum SHA-256 de los pesos es `170e1a28541aa29429ab43d6dfb30f4febfd770273b5a39299ae51809652e1e3`.

## Capacidades

- Extracción de embeddings de consultas y documentos para recuperación de pasajes (pipeline `feature-extraction`).
- Recuperación especializada en literatura científica mediante el kit de retrieval SAGE.
- Normalización L2 de vectores de embedding para búsqueda por similitud.
- Uso con prefijo de instrucción de consulta (`Instruct: Given a web search query, retrieve relevant passages that answer the query`).
- Compatible con el ecosistema PEFT y Transformers (versiones de referencia: Transformers 4.57.6 y PEFT 0.18.1).
- Fusión del adaptador en el modelo base mediante `merge_and_unload()` para usar el backbone como encoder.
- No se documentan capacidades de generación de texto, tool calling, razonamiento multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Recuperación de pasajes científicos: el adaptador se usa para codificar consultas y pasajes del dominio de literatura científica, permitiendo búsqueda por similitud sin reentrenar el encoder de 8B parámetros.
- Construcción de un sistema RAG especializado: integrado en un pipeline de recuperación aumentada, se emplea para indexar documentación científica y recuperar fragmentos relevantes para un LLM generador.
- Re-codificación de índices archivados: el autor documenta cómo re-codificar los documentos con el cargador verificado y usar el mismo adaptador para las consultas, corrigiendo los problemas de claves del adaptador observados en la indexación histórica.
- Evaluación comparativa de ajuste fino: sirve como punto de referencia para comparar el efecto del LoRA de SAGE frente al modelo base en la tarea de retrieval científico.
- Reordenación y búsqueda semántica en corpus técnicos: los embeddings L2-normalizados permiten montar un motor de búsqueda aproximada sobre un corpus de artículos o documentación.
- Reproducción de experimentos de SAGE: investigadores que necesiten reproducir el checkpoint `swift_v2` (paso 404) pueden cargar el adaptador con la revisión de base indicada y el checksum verificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las comprobaciones de la release no establecen una nueva puntuación de benchmark.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB; la VRAM total depende del modelo base Qwen3-Embedding-8B, cuyos requisitos exactos no se detallan en la información disponible.
- El ejemplo del autor carga el base en bfloat16, lo que implica un consumo en el orden de decenas de GB de memoria de GPU (sin cifra concreta publicada).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: PEFT + Transformers (con `AutoModelForCausalLM` y `merge_and_unload()`), según el ejemplo oficial. Otras opciones no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni resultados de benchmarks que permitan establecer una comparativa.

## Limitaciones y advertencias

- La carga del adaptador requiere el envoltorio de causal LM; hacerlo en un backbone sin remapeo puede dejar parámetros sin cargar.
- El autor advierte de que la indexación histórica reportó claves de adaptador ausentes; los vectores archivados deben tratarse como archivo y recomienda re-codificar los documentos con el cargador verificado.
- Las comprobaciones de la release solo cubren el checksum y la carga de tensores; no establecen una puntuación de benchmark.
- Licencia no disponible: se debe consultar la del modelo base Qwen3-Embedding-8B y la del repositorio antes de un uso comercial.
- Idiomas soportados no disponibles; la operación se demuestra con consultas en inglés.
- Riesgo de alucinación y sesgos conocidos: no disponible (es un modelo de embeddings, no de generación).
- La lista de modelos compatibles con el kit SAGE y las versiones exactas de librerías (Transformers 4.57.6, PEFT 0.18.1) deben respetarse para reproducir el ejemplo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/HughieHu/SAGE-Qwen3-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Dataset SAGE: https://huggingface.co/datasets/HughieHu/SAGE
- Índices archivados: https://huggingface.co/datasets/HughieHu/SAGE/tree/main/indices/qwen3-lora/augmented
- Repositorio de evaluación: https://github.com/HughieHu/Sage
- Documentación de retrieval: https://github.com/HughieHu/Sage/blob/main/docs/retrieval.md
