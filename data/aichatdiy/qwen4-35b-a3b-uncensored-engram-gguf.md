# aichatdiy/Qwen4-35B-A3B-uncensored-engram-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-engram-GGUF es una familia de cuantizaciones GGUF publicada por el usuario aichatdiy sobre el modelo base Qwen4-35B-A3B-uncensored, una variante sin censura de la familia Qwen4. La particularidad de esta publicacion es que mantiene la tabla de embeddings ngram (denominada PLE en la model card) en precision q8_0 en lugar del fallback q5_1 que aplican las cuantizaciones K-quant estandar, con el objetivo de preservar la fidelidad de representacion de entrada sin penalizar el rendimiento en tiempo de ejecucion.

El modelo base es una arquitectura Mixture of Experts con 35B parametros nominales y aproximadamente 3B activos por token (de ahi el sufijo A3B), aunque el recuento real de parametros en safetensors asciende a 56.376.690.560, coherente con una tabla de embeddings ngram de unos 20.5B parametros que todo token de entrada atraviesa. Esta tabla funciona como la "resolucion de entrada" del modelo y es la razon por la que estas cuantizaciones ocupan entre 41.4 GB y 47.4 GB segun el nivel de cuantizacion del camino caliente.

La relevancia de esta publicacion es practica: permite desplegar un modelo MoE de gran tamano con la tabla de embeddings fuera de la VRAM (offload a RAM del sistema) manteniendo el camino MoE caliente en GPU, de modo que la precision de la tabla no consume memoria de video ni afecta a la latencia. Esta pensada para desarrolladores que quieran ejecutar el modelo en configuraciones consumer o de una sola GPU con cuantizaciones Q4/Q5 sin degradar la fidelidad de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer con tabla de embeddings ngram (PLE) de gran tamano |
| Parametros totales | 56.376.690.560 (segun safetensors); ~35B nominales en el nombre del modelo |
| Parametros activos | ~3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M (familia engram_Q8 con tabla PLE en q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo GGUF); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura Mixture of Experts con aproximadamente 35B parametros nominales y unos 3B activos por token. La innovacion estructural mas destacable es la inclusion de una tabla de embeddings ngram de tipo PLE (probablemente "positional-like embedding" o "pattern lookup embedding" segun la nomenclatura del autor) de unos 20.5B parametros y 128 columnas, por la que pasa cada token de entrada. Esta tabla actua como capa de resolucion de entrada y explica la diferencia entre los 35B nominales y los 56.4B reales en safetensors.

El autor no detalla en la model card el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La variante "uncensored" indica que se ha eliminado o reducido el alineamiento de seguridad respecto al modelo original. En cuanto a innovaciones de inferencia, la model card menciona el uso de decodificacion especulativa con un cabezal draft MTP (`--spec-type draft-mtp --spec-draft-n-max 2`) que aporta un incremento de velocidad de aproximadamente 1.3x, y la posibilidad de descargar la tabla PLE a CPU mediante `-ot "ple*=CPU"` sin perdida de calidad.

## Capacidades

- Generacion de texto conversacional y multi-turno (tag conversational en Hugging Face).
- Razonamiento y respuesta sin las restricciones de alineamiento del modelo original (variante uncensored).
- Generacion de codigo y matematicas, asumiendo las capacidades heredadas del modelo base Qwen4 (no detalladas en la model card).
- Soporte de decodificacion especulativa mediante cabezal draft MTP para acelerar la generacion.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere integracion con APIs de inferencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada (la model card incluye texto en chino, pero no se especifica el conjunto de idiomas soportados).
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en una sola GPU consumer de gama alta: con la cuantizacion Q4_K_M (43.8 GB) y la tabla PLE descargada a RAM mediante `-ot "ple*=CPU"`, el camino MoE caliente (~19.7 GB) cabe en una RTX 4090 de 24 GB, permitiendo ejecutar un modelo de 56B reales en hardware de escritorio.
- Servicio de chat sin restricciones de contenido: la variante uncensored es adecuada para aplicaciones de escritura creativa, roleplay o investigacion sobre alineamiento donde se requiere menor filtrado de respuestas.
- Inferencia de baja latencia con decodificacion especulativa: combinando el cabezal draft MTP con `--spec-draft-n-max 2` se obtiene un ~1.3x de aceleracion, util para asistentes interactivos que necesitan tiempo de respuesta bajo.
- Evaluacion comparativa de cuantizaciones: la familia engram_Q8 permite medir el impacto de la precision de la tabla de entrada (q5_1 frente a q8_0) sobre la calidad de salida, un caso de uso relevante para investigadores que estudian el efecto de la cuantizacion en capas de embedding.
- Backend de API compatible con endpoints: el tag endpoints_compatible facilita integrar el modelo en servicios tipo OpenAI-compatible mediante llama-server, util para prototipado rapido de productos.
- Procesamiento batch en CPU+GPU hibrido: al poder mantener la tabla PLE en memoria del sistema, se puede servir el modelo en servidores sin GPU de gran VRAM, aceptando mayor latencia a cambio de menor coste de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el camino caliente (MoE) en Q4_K_M: ~19.7 GB, segun la model card.
- VRAM estimada para el camino caliente en IQ4_XS: ligeramente inferior a Q4_K_M (archivo total de 41.4 GB frente a 43.8 GB).
- VRAM estimada para el camino caliente en Q5_K_M: superior a Q4_K_M (archivo total de 47.4 GB).
- La tabla PLE en q8_0 ocupa ~21.7 GB y puede residir en RAM del sistema con `-ot "ple*=CPU"`, sin consumir VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M con offload de la tabla; A100 40/80 GB o H100 para ejecutar sin offload o con cuantizaciones mayores.
- Cabe en GPU consumer: si, en RTX 4090 o RTX 3090 (24 GB) con Q4_K_M e IQ4_XS y offload de la tabla PLE a RAM.
- Opciones de despliegue: llama.cpp / llama-server (metodo documentado por el autor), y por extension cualquier frontend compatible como Ollama o LM Studio que soporte GGUF y offload selectivo de tensores.
- Latencia y throughput: no disponibles; el autor solo indica un incremento de ~1.3x con decodificacion especulativa MTP.
- Flags recomendadas: `-ot "ple*=CPU" --n-gpu-layers 999 -ctk q8_0 -ctv q8_0`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-engram-GGUF (este) | 56.4B reales (~35B nominales) | ~3B | no disponible | Apache 2.0 | GGUF | Tabla PLE en q8_0, offload a RAM |
| Qwen4-35B-A3B-uncensored-GGUF (repo principal) | 56.4B reales | ~3B | no disponible | Apache 2.0 | GGUF | Tabla PLE en q5_1 por defecto |
| Qwen4-35B-A3B-uncensored (base) | 56.4B reales | ~3B | no disponible | Apache 2.0 | safetensors | Pesos sin cuantizar |
| Otros MoE de ~30-40B (p. ej. Mixtral 8x7B) | ~47B | ~13B | 32k (tipico) | Apache 2.0 | safetensors, GGUF | Referencia de categoria; datos no verificados en esta ficha |

## Limitaciones y advertencias

- Variante uncensored: se ha reducido el alineamiento de seguridad, por lo que el modelo puede generar contenido inapropiado, ofensivo o peligroso sin las salvaguardas del modelo original. No es adecuado para aplicaciones orientadas al publico general sin filtros adicionales.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad ni benchmarks que permitan cuantificar la tasa de alucinacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base, no documentados aqui.
- Contexto e idiomas: la longitud de contexto y el conjunto de idiomas soportados no se especifican en la model card, lo que impide garantizar su comportamiento en casos de contexto largo o multilingues.
- El offload de la tabla PLE a CPU requiere RAM del sistema suficiente (~21.7 GB adicionales) y ancho de banda de memoria adecuado; en equipos con poca RAM el rendimiento puede degradarse.
- Licencia Apache 2.0 permite uso comercial, pero el caracter uncensored puede implicar obligaciones adicionales de moderacion segun la jurisdiccion y el caso de uso.
- Repo con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad; conviene verificar la integridad de los archivos antes de usarlos en produccion.
- El modelo base y las cuantizaciones proceden de un autor no oficial (aichatdiy), no de Alibaba/Qwen; la calidad del fine-tuning uncensored y de las cuantizaciones no esta auditada.

## Enlaces

- Repo Hugging Face: https://huggingface.co/aichatdiy/Qwen4-35B-A3B-uncensored-engram-GGUF
- Modelo base (uncensored): https://huggingface.co/aichatdiy/Qwen4-35B-A3B-uncensored
- Repo principal de cuantizaciones: https://huggingface.co/aichatdiy/Qwen4-35B-A3B-uncensored-GGUF
