# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF es una distribucion de pesos en formato GGUF derivada de la familia Qwen4, publicada por el usuario CreeJee. El modelo parte de la base ukisai/Swift-Qwen4-35B-A3B, una arquitectura Mixture-of-Experts (MoE) de 35B parametros totales con aproximadamente 3B parametros activos por token, y le aplica una serie de fusiones: la ortogonalizacion de rechazos "Heretic v3" (que reduce o elimina las negativas de seguridad integradas), el parche langleak-fix de Baguvics y el Multilingual-Fix v3.2 de LPFchan.

El resultado es un unico repositorio GGUF que empaqueta dos niveles de cuantizacion pre-fusionados (GSQ-RCO-IQ3_XXS para GPUs de 12-16 GB y UD-Q4_K_XL para 24 GB o mas), junto con un proyector de vision BF16 (mmproj) y una LoRA Heretic independiente de unos 190 MB que puede aplicarse sobre otras cuantizaciones limpias. La fusion se realiza en una sola pasada FP32 con verificacion SHA-256 de los 44 tensores Q8_0 y comprobaciones de coseno superiores a 0,997.

Es relevante para investigadores de alineacion, escritura creativa sin restricciones y despliegue local controlado, ya que ofrece un modelo multimodal (image-text-to-text) con soporte de vision, capacidades multilingues y una licencia Apache 2.0 permisiva. El modelo incorpora ademas tensores MTP (multi-token prediction) y una arquitectura hibrida con atencion y componentes SSM, segun los nombres de tensores presentes en la verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (transformer + componentes SSM, con MTP); derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (denominacion del modelo; recuento sin verificar) |
| Parametros activos | Aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | 65536 tokens (valor usado en el ejemplo de llama-server de la model card) |
| Tipos de cuantizacion | GSQ-RCO-IQ3_XXS (3,25 bpw), UD-Q4_K_XL (Unsloth Dynamic 4-bit); LoRA Heretic en GGUF (~190 MB); PLE compartido en IQ4_NL |
| Idiomas soportados | Multilingue (incluye coreano segun tags); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo); proyector de vision mmproj-BF16.gguf |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parametros totales con unos 3B activos por token, lo que permite un coste de inferencia cercano a un modelo denso de 3B manteniendo la capacidad de un modelo grande. Los nombres de tensores verificados (attn_k, attn_v, ssm_beta_alpha, shared_expert.down_proj) indican una arquitectura hibrida que combina atencion con componentes de espacio de estados (SSM) y expertos compartidos. Incorpora 1207 tensores MTP (multi-token prediction) para decodificacion especulativa interna.

El proceso de construccion es una fusion en una sola pasada FP32: los 190 modulos de tronco de Baguvics (130 tensores), los 22 tensores shared_expert.down_proj de las capas 18 a 39 de Heretic (con solapamiento sumado en FP32) y el tensor output.weight (LPFchan v3.2, r=37, escala 0.80) se redondean directamente de BF16 puro a Q8_0, sin doble cuantizacion. La verificacion incluye comprobaciones de coseno T1 superiores a 0,997054, SHA-256 de los 44 tensores Q8_0 y validacion de cabecera/offsets con Basalt GGUFFile. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj-BF16.gguf.
- Capacidades multilingues, con parche especifico Multilingual-Fix v3.2 y soporte de coreano segun los tags.
- Escritura creativa sin las restricciones de rechazo habituales (variante Heretic, ortogonalizacion de rechazos).
- Soporte de decodificacion multi-token (MTP) para acelerar la generacion.
- Compatibilidad con llama.cpp, LM Studio, Ollama y Strata 0.2.29+.
- Aplicacion opcional de la LoRA Heretic sobre otras cuantizaciones limpias mediante el flag --lora.
- Tool calling y function calling: no confirmado en la informacion disponible.

## Casos de uso

- Investigacion de alineacion y evaluacion de rechazos: la variante Heretic permite comparar el comportamiento del modelo con y sin ortogonalizacion de rechazos, cargando la LoRA sobre tiers limpios para aislar el efecto.
- Escritura creativa sin restricciones: el modelo reducido de negativas es adecuado para narrativa, guiones y contenido de ficcion que los modelos estandar rechazan, con despliegue local controlado.
- Despliegue local en GPU de consumo: la cuantizacion GSQ-RCO-IQ3_XXS (15,08 GiB en el primer shard) encaja en GPUs de 12-16 GB, permitiendo ejecutar un MoE de 35B en hardware asequible.
- Procesamiento multimodal de documentos: con el proyector de vision se pueden analizar imagenes y texto combinados en tareas de extraccion o descripcion, en local.
- Asistencia multilingue: el parche Multilingual-Fix y el soporte de coreano lo hacen util para tareas de traduccion o atencion en varios idiomas.
- Evaluacion comparativa de cuantizaciones: al ofrecer tiers IQ3_XXS y Q4_K_XL con verificacion SHA-256, sirve para medir el impacto de la cuantizacion en calidad y velocidad.
- Prototipado con contexto largo: la ventana de 65536 tokens permite resumir documentos extensos o mantener conversaciones largas en un servidor llama.cpp local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: GSQ-RCO-IQ3_XXS ocupa 15,08 GiB (shard 1) mas 10,73 GiB de PLE compartido en IQ4_NL; UD-Q4_K_XL ocupa 23,14 GiB (shard 1) mas los mismos 10,73 GiB de PLE.
- El primer tier esta pensado para GPUs de 12-16 GB; el segundo para GPUs de 24 GB o mas.
- GPU recomendadas: RTX 4090 (24 GB) para UD-Q4_K_XL; RTX 4080/4070 Ti o similares de 16 GB para IQ3_XXS; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en RTX 4090 y en GPUs de 16 GB con el tier IQ3_XXS.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama y Strata 0.2.29+.
- Parametros de muestreo sugeridos: temp 0.75, top-p 0.90, top-k 20, repeat-penalty 1.05, presence-penalty 0.7; cache KV en q8_0 y flash attention activada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix (este) | 35B totales / ~3B activos | 65536 | Apache 2.0 | GGUF, vision, Heretic, MTP |
| Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF | 35B totales / ~3B activos | 65536 | Apache 2.0 | Version limpia sin Heretic, mismos tiers |
| Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF | 35B totales / ~3B activos | 65536 | Apache 2.0 | Version limpia con cuantizaciones Unsloth Dynamic |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B totales / ~3B activos | no disponible | no disponible | Base Heretic sin los parches de fusion |

## Limitaciones y advertencias

- Modelo descensurado: las negativas de seguridad integradas estan sustancialmente reducidas o eliminadas; puede generar contenido inapropiado y el usuario asume toda la responsabilidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la ausencia de capas de rechazo que en otros modelos filtran respuestas dudosas.
- El recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de la denominacion 35B-A3B.
- La lista completa de idiomas soportados no esta disponible; el soporte multilingue se basa en los parches aplicados y los tags, no en una evaluacion publicada.
- La licencia Apache 2.0 permite uso comercial, pero el caracter descensurado puede incumplir politicas de plataformas o normativas locales; revisar antes de produccion.
- Los tensores PLE se comparten entre tiers (10,73 GiB), lo que obliga a gestionar dos shards en el mismo directorio.
- No hay benchmarks publicados que permitan validar la calidad frente a la version limpia o al modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Version limpia GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF
- Version limpia UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF
- Base Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
