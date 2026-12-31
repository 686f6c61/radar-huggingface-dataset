# hletrd/Qwen3.5-9B-Uncensored-GGUF

## Resumen

Qwen3.5-9B-Uncensored-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen3.5-9B, publicada por el usuario hletrd. El modelo base es Qwen/Qwen3.5-9B, un transformer textual de aproximadamente 8.950 millones de parametros (8.953.803.264 segun los metadatos del Hub), afinado posteriormente con una tecnica de "abliteracion" orientada a eliminar los mecanismos de rechazo del modelo original. El repo ofrece unicamente pesos cuantizados en GGUF pensados para ejecucion con llama.cpp y compatibles con endpoints.

La relevancia del modelo radica en que permite ejecutar una variante sin filtros de rechazo de un modelo de casi 9.000 millones de parametros en hardware de consumo, gracias a la cuantizacion GGUF con tablas de importancia (imatrix), y con licencia Apache 2.0. El repositorio es de acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los archivos. El repo ocupa 42,9 GB e incluye multiples niveles de cuantizacion; idioma declarado unicamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-9B; detalles finos no disponibles) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix; niveles exactos no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-9B de la familia Qwen, un transformer denso de unos 8.950 millones de parametros. Sobre esa base se aplico un proceso de abliteracion (eliminacion de direcciones de rechazo en los pesos) para producir la variante "uncensored"; la model card en el Hub no detalla la metodologia exacta, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO posteriores a la ablacion.

La publicacion es exclusivamente de cuantizacion: el autor no distribuye pesos en safetensors, sino ficheros GGUF generados con llama.cpp y tablas de importancia (imatrix) para preservar calidad en niveles de compresion agresivos. La etiqueta "endpoints_compatible" indica compatibilidad con los endpoints de inferencia de Hugging Face, y "conversational" que el modelo esta previsto para uso conversacional.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento, codigo y matematicas heredados del modelo base Qwen3.5-9B (no hay evaluacion publicada especifica en la informacion disponible).
- Etiquetas think: el modelo base Qwen3.5 usa modo de razonamiento con etiquetas think; la model card de esta variante no confirma si la ablacion las conserva.
- Eliminacion (parcial o total) de rechazos ante solicitudes que el modelo base rechazaria, segun la denominacion "uncensored" del repo.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Multilingue: declarado solo en ingles; el resto de idiomas del base Qwen no se declara.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como varian las respuestas de un modelo de 9B al eliminar los mecanismos de rechazo, comparando contra el Qwen/Qwen3.5-9B original.
- Ejecucion local en portatiles o estaciones de trabajo sin GPU dedicada: los GGUF cuantizados se ejecutan con llama.cpp en CPU con un consumo de memoria razonablemente bajo para 8,95 B parametros.
- Despliegue en entornos con GPU de consumo: al caber en tarjetas de 8-16 GB con cuantizaciones de 4 a 8 bits, sirve para prototipos conversacionales privados sin salida a servicios externos.
- Generacion de texto creativo sin filtros: escritura de ficcion o guiones donde el modelo base rechazaria contenido y el investigador asume explicitamente esa decision.
- Evaluacion comparativa de cuantizaciones: los multiples GGUF del repo (42,9 GB en total) permiten medir la degradacion de calidad entre niveles de cuantizacion frente al modelo base en bf16.
- Servicio conversacional interno con endpoint compatible: la etiqueta endpoints_compatible y la licencia Apache 2.0 permiten montar un endpoint propio para pruebas internas.
- Integracion en pipelines llama.cpp: uso mediante la libreria gguf y llama-server para tareas de generacion de texto en lote.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5 a 6 GB para cuantizaciones de 4 bits (Q4), 7 a 9 GB para 6-8 bits y unos 18 GB para bf16/fp16 (valores orientativos para 8,95 B parametros con overhead de contexto).
- GPU recomendadas: RTX 3090/4090 (24 GB) para cuantizaciones altas con contexto largo; A100 o H100 para servidores; RTX 4060 Ti (16 GB) para Q5/Q6.
- Consumer GPU: cabe en tarjetas de 8 GB con Q4 y en tarjetas de 12-16 GB con cuantizaciones de mayor precision.
- Despliegue: llama.cpp, Ollama (a partir de GGUF), llama-server; compatible con endpoints de Hugging Face. vLLM y TGI no consumen GGUF de forma directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-9B-Uncensored-GGUF | ~8,95 B | no disponible | Apache 2.0 | GGUF | Variante abliterada, solo ingles declarado, gated |
| Qwen/Qwen3.5-9B | ~8,95 B | no disponible | Apache 2.0 | safetensors | Modelo base sin ablacion, multilingue segun Qwen |
| Otras variantes GGUF de Qwen3.5-9B | ~8,95 B | no disponible | segun autor | GGUF | Depende del autor; no disponible en esta informacion |

## Limitaciones y advertencias

- La ablacion de rechazos puede degradar capacidades de razonamiento, seguid de instrucciones y coherencia; no hay evaluacion publicada que mida ese coste.
- Riesgo alto de alucinacion y de generar contenido no deseado: es un modelo explicitamente sin filtros y no apto para aplicaciones orientadas al publico sin moderacion adicional.
- Sesgos: hereda los del modelo base Qwen3.5-9B; la abliteracion puede amplificar respuestas estereotipadas o extremas.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso responsable recae en el despliegue, que debe anadir filtros propios.
- Acceso restringido: el repo es gated y requiere aceptar condiciones en Hugging Face.
- Longitud de contexto no documentada para esta variante.
- Solo se ofrecen pesos GGUF: no sirve para fine-tuning completo con frameworks que requieran safetensors.

## Enlaces

- Repo Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
