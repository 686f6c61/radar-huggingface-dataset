# aikexue170/rewrite3-27b-iq4xs

## Resumen

rewrite3-27B IQ4_XS es una cuantización GGUF en formato IQ4_XS de un modelo de 27.320.697.856 parámetros derivado de Qwen/Qwen3.8-27B, especializado en la reescritura de novelas web en chino. El autor de esta cuantización es el usuario aikexue170, mientras que el modelo original rewrite3-27B procede del proyecto rewrite3 (repositorio bei-leng/rewrite), orientado a reescribir textos degradados por generación automática (AIGC) para convertirlos en prosa fluida, con estilo personal y sin copia literal del original.

El modelo no es un asistente generalista: está afinado para una tarea concreta de reescritura, con un flujo de razonamiento especializado en la tarea y un discriminador externo (jevnovel3, un modelo de 0,8B) que puntúa a nivel de frase la probabilidad de texto "malo" o con sabor a IA. Además incorpora cabezas MTP (multi-token prediction) afinadas para decodificación especulativa, lo que reduce la latencia de generación. La cuantización IQ4_XS reduce el peso a 14,4 GB (13,4 GiB), permitiendo ejecutarlo en GPUs de 16 GB con contexto de 8k.

Su relevancia ahora radica en que ofrece una alternativa local y de bajo coste para pipelines de reescritura masiva de contenido en chino, con licencia Apache 2.0 y compatibilidad con llama.cpp y vLLM. El repo ocupa 29,9 GB en el Hub y acumula 1.312 descargas y 3 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.8-27B) con cabezas MTP (multi-token prediction) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de despliegue usan 8k y 16k |
| Tipos de cuantizacion | IQ4_XS (GGUF, receta v2); el proyecto publica tambien BF16, Q8_0, FP8 W8A8 y NVFP4 W4A4 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con MTP embebido en `blk.64.nextn.*`); el proyecto ofrece BF16/FP8/NVFP4 en safetensors/compressed-tensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer de 27.320.697.856 parámetros. Sobre esa base, el proyecto rewrite3 aplica un ajuste fino orientado a reescritura de novelas web en chino, con dos innovaciones declaradas: una cadena de pensamiento especializada en la tarea de reescritura para mejorar la generalización, y un discriminador externo (jevnovel3, 0,8B) que puntúa a nivel de frase la probabilidad de texto con "sabor a IA" y guía la calidad del resultado. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La cuantización IQ4_XS de este repositorio se actualizó el 21 de noviembre de 2026 a la "receta v2", que según el autor mejora ligeramente la puntuación JEV y reduce el tamaño unos 1,2 GB respecto a la receta v1. Las cabezas MTP están afinadas para decodificación especulativa, lo que permite acelerar la inferencia con llama.cpp (`--spec-type draft-mtp --spec-draft-n-max 3`). El proyecto publica una evaluación comparativa entre formatos con KV cache en bf16: FP8 obtiene JEV 0,0966, IQ4_XS 0,0982 y NVFP4 0,1016, con tiempos medios de 71 s, 41 s y 43 s respectivamente sobre un conjunto de 6 prompts.

## Capacidades

- Reescritura de texto en chino: convierte borradores degradados por AIGC en prosa fluida, con estilo personal y sin copia literal (restricción dura de no superar 15 caracteres consecutivos copiados).
- Razonamiento especializado en la tarea de reescritura (cadena de pensamiento afinada para generalizar mejor).
- Decodificación especulativa mediante cabezas MTP afinadas, que aumentan los tokens por segundo.
- Puntuación de calidad mediante el discriminador externo jevnovel3 (0,8B), que mide la probabilidad de texto "con sabor a IA" a nivel de frase.
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Integración con el backend bei-leng/rewrite, que incluye localización de cuerpo de texto (`locate`), puntuación JEV a nivel de frase, interfaz web, conexión con SillyTavern y API HTTP.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.
- Capacidades multilingües: limitado a chino según el campo `language` de la model card.

## Casos de uso

- Reescritura masiva de capítulos de novela web en chino: el modelo está afinado específicamente para transformar borradores generados por IA en prosa con estilo humano, con una restricción explícita de no copiar más de 15 caracteres consecutivos del original. El backend bei-leng/rewrite automatiza la localización del cuerpo del texto y la puntuación JEV por frase.
- Control de calidad editorial con puntuación automática: el discriminador jevnovel3 permite filtrar automáticamente capítulos con puntuación JEV superior a 0,12 (zona de "sabor a IA") antes de publicarlos, integrando el modelo en un pipeline de revisión editorial.
- Despliegue local en GPU de 16 GB: con IQ4_XS (14,4 GB) y `--parallel 1`, el modelo cabe en una GPU de 16 GB con contexto de 8k y MTP activado, lo que lo hace viable para escritores o estudios con hardware de consumo.
- Generación asistida de contenido en SillyTavern: el backend bei-leng/rewrite permite conectar el modelo a SillyTavern para reescribir respuestas de personajes o narraciones en tiempo real dentro de una interfaz de chat.
- API de reescritura para plataformas de publicación: el backend expone un puerto HTTP que permite integrar la reescritura como servicio en plataformas de contenido, con la ventaja de que el modelo y el backend son de código abierto y licencia Apache 2.0.
- Aceleración de inferencia con decodificación especulativa: las cabezas MTP embebidas permiten usar `--spec-type draft-mtp` en llama.cpp para reducir la latencia de generación, útil en flujos interactivos donde el usuario espera la reescritura en segundos.
- Evaluación comparativa de cuantizaciones: el proyecto publica métricas JEV, grado de desviación del original y longitud de copia para FP8, IQ4_XS y NVFP4, lo que permite a un equipo elegir el formato según su presupuesto de VRAM y requisitos de calidad.

## Benchmarks y rendimiento

La model card incluye una comparativa de cuantizaciones sobre el mismo conjunto de 6 prompts, con KV cache en bf16, midiendo JEV (probabilidad de texto "con sabor a IA", menor es mejor), grado de desviación del original (proporción de ventanas de 5 caracteres no presentes en el original, mayor es mejor), longitud de copia máxima y total, longitud del texto y tiempo medio:

| Formato | JEV medio ↓ | Desviación ↑ | Copia máx. (car.) ↓ | Copia total ↓ | Longitud texto | Muestras demasiado largas | Tiempo medio |
|---|---:|---:|---:|---:|---:|---:|---:|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 3/6 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 0/6 | 41 s |
| NVFP4 (W4A4) | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 0/6 | 43 s |

El autor concluye que el orden de calidad es FP8 > IQ4_XS > NVFP4. BF16 se usa como referencia de calidad pero no se evaluó en este conjunto de 6 prompts. Q3_K_M, Q4_K_M e IQ3_XS no se han probado todavía. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: IQ4_XS pesa 14,4 GB (13,4 GiB). Con contexto de 8k y `--parallel 1`, el uso total es de aproximadamente 14,7 GiB; con 16k de contexto se recomienda una GPU de 24 GB o más.
- GPU recomendadas: para IQ4_XS, una GPU de 16 GB (con `--parallel 1` y contexto 8k) o de 24 GB (contexto 16k). Para FP8 (35,9 GB) se necesita una GPU de 48 GB; para NVFP4 (19,7 GB) se requiere una GPU Blackwell.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB o más (por ejemplo, RTX 4080/4090) con contexto de 8k y `--parallel 1`.
- Opciones de despliegue: llama.cpp (nightly b12374 o superior) para el GGUF con MTP embebido; vLLM para las variantes BF16, FP8 y NVFP4. El backend bei-leng/rewrite actúa como capa de servicio.
- Latencia y throughput estimados: en la evaluación de 6 prompts, IQ4_XS tardó 41 s de media frente a 71 s de FP8 y 43 s de NVFP4, incluyendo razonamiento y texto generado. No se publican tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-27B IQ4_XS (este) | 27,3B | no disponible (ejemplos con 8k/16k) | JEV 0,0982; desviación 0,767; 41 s en 6 prompts | Apache 2.0 | GGUF en Hugging Face y ModelScope |
| rewrite3-27B FP8 | 27,3B | no disponible | JEV 0,0966; desviación 0,844; 71 s en 6 prompts | Apache 2.0 | Hugging Face y ModelScope |
| rewrite3-27B NVFP4 | 27,3B | no disponible | JEV 0,1016; desviación 0,804; 43 s en 6 prompts | Apache 2.0 | Hugging Face y ModelScope (requiere Blackwell) |
| Qwen/Qwen3.8-27B (base) | 27,3B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de comparación con otros modelos de reescritura de novelas web en chino en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card. Al estar entrenado sobre novelas web en chino, puede reflejar los sesgos de ese corpus.
- Riesgo de alucinación: el modelo está diseñado para reescribir y "añadir material" (la métrica de desviación mide la proporción de texto nuevo); el autor advierte de que ocasionalmente puede alargar el texto respecto al original ("añadir material para cambiar la longitud"), por lo que recomienda fijar el requisito de longitud en el prompt.
- Limitaciones de contexto o idioma: solo soporta chino (zh). La longitud de contexto no está especificada en la model card; los ejemplos de despliegue usan 8k y 16k.
- Restricciones de licencia: Apache 2.0, permite uso comercial. No obstante, el modelo base Qwen/Qwen3.8-27B tiene su propia licencia que debe verificarse.
- Caveats para producción: el modelo requiere el backend bei-leng/rewrite y un prompt de sistema específico de esta versión (el autor advierte de que distintas versiones de rewrite3 usan prompts de sistema diferentes). El GGUF requiere llama.cpp nightly b12374 o superior para usar las cabezas MTP. Con 16 GB de VRAM es obligatorio usar `--parallel 1` para evitar un consumo extra de ~1,8 GB por los estados GDN de MTP. La cuantización IQ4_XS tiene JEV ligeramente peor que FP8 (0,0982 frente a 0,0966) y mayor longitud de copia total (86,0 frente a 54,2 caracteres), aunque cumple la restricción de no superar 15 caracteres consecutivos copiados.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/aikexue170/rewrite3-27b-iq4xs
- Repositorio del backend bei-leng/rewrite: https://github.com/bei-leng/rewrite
- rewrite3-27b-bf16 (Hugging Face): https://huggingface.co/beileng/rewrite3-27b-bf16
- rewrite3-27b-bf16 (ModelScope): https://modelscope.cn/models/alkaid55555/rewrite3-27b-bf16
- rewrite3-27b-q8_0 (Hugging Face): https://huggingface.co/beileng/rewrite3-27b-q8_0
- rewrite3-27b-q8_0 (ModelScope): https://modelscope.cn/models/alkaid55555/rewrite3-27b-q8_0
- rewrite3-27b-fp8 (Hugging Face): https://huggingface.co/beileng/rewrite3-27b-fp8
- rewrite3-27b-fp8 (ModelScope): https://modelscope.cn/models/alkaid55555/rewrite3-27b-fp8
- rewrite3-27b-nvfp4 (Hugging Face): https://huggingface.co/beileng/rewrite3-27b-nvfp4
- rewrite3-27b-nvfp4 (ModelScope): https://modelscope.cn/models/alkaid55555/rewrite3-27b-nvfp4
- rewrite3-27b-iq4xs (Hugging Face, repo original): https://huggingface.co/beileng/rewrite3-27b-i
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
