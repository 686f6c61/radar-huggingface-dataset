# fraQtl/Qwen4-35B-A3B-Q4_0-GGUF

## Resumen

Qwen4-35B-A3B-Q4_0-GGUF es una cuantizacion en formato GGUF (tipo Q4_0) del modelo Qwen4-35B-A3B desarrollado por el equipo Qwen, publicada por el usuario fraQtl. El modelo base es un modelo de mezcla de expertos (MoE) de 35B parametros nominales con aproximadamente 3B parametros activos, disenado para generacion de texto e imagen-texto (pipeline image-text-to-text) y compatible con llama.cpp. La cuantizacion permite ejecutar el modelo en entornos con presupuesto de memoria reducido, a costa de una mayor divergencia respecto al modelo original en BF16.

La ficha corresponde a la variante Q4_0, que ocupa 31,96 GB en disco, frente a los 36,24 GB de la variante Hi-Fi (Q4_K_XL) del mismo autor. Segun las mediciones publicadas, la KL de divergencia next-token respecto al BF16 es de 0,0747 en dominios generales y 0,0754 en tareas de instruccion y tool calling, aproximadamente el doble que la variante Hi-Fi. Se distribuye bajo licencia Apache-2.0 e incluye un proyector de vision F16 de terceros sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer, con soporte multimodal imagen-texto |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nomenclatura del modelo: 35B-A3B |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (este archivo); el autor publica tambien Q4_K_XL en la variante Hi-Fi |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj-F16.gguf para vision |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura de mezcla de expertos con 35B parametros nominales y 3B parametros activos por token. El archivo publicado es una conversion a GGUF realizada con llama.cpp (commit 7258196b) a partir de la revision 849378c8 de Qwen/Qwen4-35B-A3B, con calibracion y redondeo propios de fraQtl. El bloque MTP (blk.40) proviene de la revision 849378c8, anterior a la actualizacion de Qwen del 7 de diciembre. La plantilla de chat es la oficial de Qwen, con solo los finales de linea normalizados.

El autor ha medido la divergencia KL next-token respecto a su propia conversion BF16 en llama.cpp (build b13023, soporte Qwen4 experimental), sobre 144 ventanas de texto fijas en cuatro dominios: conocimiento, razonamiento, seguimiento de instrucciones y tool calling. La KL general (conocimiento y razonamiento) es de 0,0747 con intervalo de confianza al 95 % de [0,0681, 0,0820], y la KL de tareas (instruccion y tool calling) es de 0,0754. Frente a una segunda conversion BF16 independiente del mismo checkpoint, las medias se mueven como maximo 0,0012. No se han publicado datos de entrenamiento del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en formato chat con plantilla oficial de Qwen.
- Razonamiento y conocimiento general, evaluados por el autor mediante KL en dominios de conocimiento y razonamiento.
- Seguimiento de instrucciones y tool calling, evaluados mediante KL en tareas especificas.
- Capacidad multimodal imagen-texto mediante el proyector mmproj-F16.gguf incluido (de terceros, Apache-2.0, sin modificar); el autor no ha medido la calidad de imagen.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible, aunque el modelo base y el pipeline image-text-to-text lo sugieren.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en equipos con VRAM limitada: el archivo Q4_0 de 31,96 GB permite cargar el modelo en GPUs de 32-48 GB o en configuraciones con offload parcial a CPU, a cambio de una KL aproximadamente doble respecto a la variante Hi-Fi.
- Asistente conversacional con llama.cpp: mediante llama-cli o llama-mtmd-cli se puede integrar en aplicaciones de chat multi-turno usando la plantilla oficial de Qwen.
- Procesamiento de imagenes con descripcion textual: el proyector mmproj-F16.gguf permite pasar imagenes a llama-mtmd-cli para tareas de descripcion o analisis visual, aunque la calidad no ha sido medida por el autor.
- Tool calling en pipelines de automatizacion: el modelo base esta orientado a tool calling y el autor mide KL especificamente en ese dominio, lo que lo hace adecuado para integrarse en flujos de agentes donde la fidelidad al modelo original importa.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL reproducibles, lo que permite usar este archivo como referencia para comparar otras cuantizaciones del mismo modelo base.
- Despliegue en entornos con restricciones de licencia permisiva: la licencia Apache-2.0 del modelo y del proyector facilita el uso comercial, siempre que se respeten las atribuciones del NOTICE.
- Prototipado de investigacion en MoE multimodal: el modelo permite experimentar con arquitecturas MoE de 35B/3B activos en hardware de consumo o semi-profesional sin necesidad de infraestructura de datacenter.

## Benchmarks y rendimiento

El autor no ha publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K, etc.). Las unicas metricas disponibles son de divergencia KL next-token respecto al BF16:

| Archivo | Tamano | KL general (conocimiento + razonamiento) | KL de tareas (instruccion + tool calling) |
|---|---|---|---|
| Este archivo (Q4_0) | 31,96 GB | 0,0747 [0,0681, 0,0820] | 0,0754 |
| Hi-Fi GGUF (Q4_K_XL) de fraQtl | 36,24 GB | 0,0353 [0,0309, 0,0409] | 0,0397 |

El autor indica que las pruebas de respuesta ("answer tests") estan pendientes y que la KL mide cercania a la distribucion next-token del original, no precision de respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 32 GB para cargar el archivo Q4_0 completo en GPU; el proyector de vision F16 anade unos 0,9 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, RTX A6000 48 GB; en GPUs de 24 GB (RTX 4090) seria necesario offload parcial a CPU o dividir el modelo entre varias GPUs.
- Cabe en consumer GPU: no de forma completa en RTX 4090 (24 GB) ni en GPUs de 16 GB; si en configuraciones con offload parcial o en GPUs de 32 GB o superiores.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli), con soporte Qwen4 experimental en builds recientes (el autor usa b13023); no se confirma compatibilidad con vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Q4_0 (este archivo) | 35B nominales, 3B activos | no disponible | KL 0,0747 general / 0,0754 tareas | Apache-2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B Hi-Fi GGUF (Q4_K_XL) de fraQtl | 35B nominales, 3B activos | no disponible | KL 0,0353 general / 0,0397 tareas | Apache-2.0 | GGUF en Hugging Face, 36,24 GB |
| Qwen/Qwen4-35B-A3B (BF16 original) | 35B nominales, 3B activos | no disponible | Referencia BF16 | Apache-2.0 | Checkpoint oficial en Hugging Face |

No se dispone de datos de benchmarks de precision ni de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La KL de este archivo Q4_0 es aproximadamente el doble que la de la variante Hi-Fi del mismo autor; si el presupuesto de memoria lo permite, la Hi-Fi es mas fiel al modelo original.
- El soporte de Qwen4 en llama.cpp es experimental y las mediciones del autor usan el BF16 de llama.cpp como referencia, no el checkpoint oficial.
- El bloque MTP (blk.40) proviene de una revision anterior a la actualizacion de Qwen del 7 de diciembre, lo que puede introducir diferencias respecto al modelo base actual.
- El proyector de vision mmproj-F16.gguf es de terceros y el autor no ha medido su calidad; su uso en produccion con imagenes no esta validado.
- Las pruebas de respuesta (answer tests) estan pendientes, por lo que no hay evidencia publicada de precision en tareas reales.
- La KL mide cercania a la distribucion next-token, no precision de respuestas; no debe interpretarse como una garantia de calidad.
- No se dispone de informacion sobre sesgos, idiomas soportados, longitud de contexto ni restricciones adicionales de licencia mas alla de Apache-2.0.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fraQtl/Qwen4-35B-A3B-Q4_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Hi-Fi del mismo autor: https://huggingface.co/fraQtl/Qwen4-35B-A3B-Hi-Fi-GGUF
