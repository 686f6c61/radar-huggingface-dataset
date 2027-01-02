# CreeJee/Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF es un paquete de pesos cuantizados en formato GGUF derivado de la familia Qwen4 de 35.000 millones de parametros con arquitectura MoE (aproximadamente 3.000 millones de parametros activos por token), publicado por el usuario CreeJee sobre el trabajo previo de ukisai/Swift-Qwen4-35B-A3B, ISTA-DASLab y los LoRA de correccion de Baguvics y LPFchan. El modelo resuelve dos problemas concretos de esta familia: las fugas de contexto en ventanas largas ("langleak-fix") y el deterioro en idiomas distintos del ingles ("Multilingual-Fix v3.2"), ademas de ofrecer una matriz completa de cuantizaciones GSQ-RCO de 2 y 3 bits por peso (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S, IQ3_M) pensadas para reducir el peso en disco y en VRAM sin degradar el trunk.

La relevancia inmediata es practica: el repositorio esta empaquetado para llama.cpp, Unsloth, LM Studio, Ollama, Strata (v0.2.29+, con carga directa desde v0.2.47+) y Basalt, e incorpora un bloque MTP de decodificacion especulativa (blk.40, diciembre de 2026) junto con drafters DFlash2 opcionales. Ademas soporta entrada multimodal imagen-texto, como indica el pipeline image-text-to-text. Con 39.623 descargas y actualizacion el 31 de diciembre de 2026, es una de las variantes comunitarias mas activas de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con Per-Layer Embedding (PLE/Engram) y bloque MTP para decodificacion especulativa |
| Parametros totales | 35B nominales (20.480.458.752 segun metadatos del Hub para el checkpoint subyacente) |
| Parametros activos | ~3B (denominacion A3B); reparto exacto por capa no disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL, IQ3_XXS, IQ3_S (3,50 bpw), IQ3_M (3,7 bpw); PLE en IQ4_NL; Shard 2 PLE en Q8_0 opcional; drafters DFlash2 en Q8_0 y Q4_K_M |
| Idiomas soportados | No disponible de forma explicita; el nombre y las etiquetas indican correccion multilingue (incluye coreano), pero no hay lista cerrada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con arquitectura de dos shards (Shard 1 trunk + Shard 2 PLE) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo MoE con enrutado disperso: de los 35B de parametros totales solo se activan aproximadamente 3B por token, lo que permite inferencia con el coste computacional de un modelo pequeno manteniendo la capacidad representacional de uno grande. Se anade un Per-Layer Embedding (PLE, tambien llamado Engram), una tabla de embeddings n-grama por capa que se almacena en un segundo shard independiente (IQ4_NL de 10,73 GiB, o Q8_0 de 20,27 GiB en `ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf` para equipos con 64 GB o mas de RAM), y que conviene ubicar en CPU con `-ot per_layer_token_embd=CPU`. La variante conserva el bloque draft MTP `blk.40` de diciembre de 2026, que habilita decodificacion especulativa con `llama.cpp >= b13077` y `--spec-type draft-mtp`.

El proceso de construccion es un merge en una sola pasada en FP32 desde BF16 puro: se fusionan los LoRA de Baguvics (langleak-fix, `scale=1.0` sobre 190 modulos del trunk) y de LPFchan (Multilingual-Fix v3.2, `rank=37, scale=0.80` sobre `lm_head`), y el resultado se almacena uniformemente en Q8_0 antes de cuantizar a 2 y 3 bits con el metodo GSQ-RCO calibrado. Este orden evita la doble cuantizacion y la deriva de precision tipica de aplicar LoRA sobre pesos ya cuantizados. No se dispone de datos sobre volumen de tokens, composicion del dataset ni si hubo RLHF o DPO en el entrenamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso con activacion MoE de ~3B parametros.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text` y etiqueta `vision`).
- Decodificacion especulativa nativa mediante bloque MTP (`blk.40`) y drafters externos DFlash2 (`dflash-Qwen4-35B-A3B-Q8_0.gguf`, 431 MB; `dflash-Qwen4-35B-A3B-Q4_K_M.gguf`, 240 MB).
- Correccion especifica de fugas de contexto ("langleak-fix") en conversaciones y contextos largos.
- Correccion multilingue orientada a idiomas no ingleses, con mention explicita al coreano en las etiquetas.
- Compatibilidad declarada con llama.cpp, Unsloth, LM Studio, Ollama, Strata y Basalt.
- Per-Layer Embedding n-grama desplazable a CPU para liberar VRAM.
- Soporte de plantillas de chat con `--jinja` en llama.cpp.
- No se documenta de forma explicita el soporte de tool calling ni de function calling en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multilingue: el merge de Multilingual-Fix corrige el deterioro en idiomas distintos del ingles, de modo que un despliegue via Ollama o llama-server puede atender conversaciones multi-turno en varios idiomas sin el sesgo hacia el ingles del modelo base. La ventana de contexto concreta no esta declarada, por lo que el dimensionado debe validarse en produccion.
- Procesamiento de documentos con imagenes: el pipeline `image-text-to-text` permite extraer texto y resumir capturas, tablas o digitalizaciones en un unico modelo, reduciendo la necesidad de orquestar un VLM separado.
- Asistentes sobre repositorios con historial largo: el fix langleak ataca la fuga de contexto que degrada la coherencia cuando el historial de conversacion crece; es adecuado para asistentes de codigo que arrastran muchas iteraciones de dialogo en la misma sesion.
- Despliegue en GPU de consumo: las variantes IQ2_S (13,19 GiB) e IQ3_XXS (15,08 GiB) estan disenadas para caber en tarjetas de 16 a 24 GB cuando se ubica la tabla PLE en CPU con `-ot per_layer_token_embd=CPU`, lo que convierte al modelo en opcion viable en estaciones de trabajo con RTX 4090 o similares.
- Servidor de inferencia con decodificacion especulativa: cargando el bloque MTP con `--spec-type draft-mtp` (requiere llama.cpp >= b13077) o los drafters DFlash2, el sistema emite varios tokens por paso de verificacion, lo que reduce la latencia percibida en cargas interactivas.
- Evaluacion y comparacion de cuantizaciones: al ofrecer cinco niveles GSQ-RCO calibrados (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S, IQ3_M) todos derivados del mismo merge en Q8_0, sirve como referencia para medir el compromiso entre bpw y calidad sin el ruido de merges distintos.
- Documentacion tecnica y soporte en coreano: la correccion multilingue con mention explicita al coreano permite usar el modelo en atencion o generacion de documentacion para mercados de habla coreana, aunque la lista completa de idiomas no esta publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (sin contar el shard PLE en CPU): IQ2_S, 13,19 GiB; IQ3_XXS, 15,08 GiB; IQ3_S, 16,02 GiB; IQ3_M, 17,42 GiB. Sumar 10,73 GiB si el shard PLE en IQ4_NL se carga en GPU, o 20,27 GiB para la variante Q8_0.
- GPU recomendadas: A100 o H100 (40-80 GB) para cargar trunk y PLE completos en GPU; RTX 4090, RTX 6000 Ada o L40S (24-48 GB) para las variantes IQ2_S e IQ3_XXS con PLE en CPU.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas (RTX 4060 Ti de 16 GB, RTX 4080, RTX 4090) siempre que se aplique `-ot per_layer_token_embd=CPU`. En 12 GB solo con cuantizaciones sub-2-bit no documentadas o con offload de expertos adicional.
- RAM del sistema: se recomienda 64 GB o mas para alojar la tabla PLE en Q8_0 (`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf`, 20,27 GiB).
- Opciones de despliegue: llama.cpp (>= b13077 para MTP, v0.2.47+ para carga directa en Strata), llama-server, LM Studio, Ollama, Basalt, Unsloth.
- Parametros recomendados de llama-server: `--spec-type draft-mtp`, `-ot per_layer_token_embd=CPU`, `--jinja`, `--flash-attn on`, `--temp 0.7 --top-p 0.95 --top-k 20 --repeat-penalty 1.05`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF (5 cuantizaciones GSQ-RCO) | Merge con langleak-fix y Multilingual-Fix v3.2; MTP y drafters DFlash2 |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | Apache 2.0 | safetensors y GGUF | Modelo base sobre el que se construye este paquete; sin los LoRA de correccion |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF GSQ-RCO | Cuantizaciones GSQ-RCO del base, sin merge multilingue ni langleak-fix |
| Qwen4-35B-A3B (familia base) | 35B totales / ~3B activos | No disponible | Apache 2.0 | safetensors | Referencia upstream; sin las correcciones de este merge |

Los datos de rendimiento comparado no estan disponibles en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y linaje de merge.

## Limitaciones y advertencias

- Los sesgos conocidos del modelo base Qwen4 no estan documentados en la informacion proporcionada; no hay evaluacion de sesgo para esta variante.
- Riesgo de alucinacion: no se han publicado benchmarks ni evaluaciones de calidad; las cuantizaciones de 2,75 a 3,7 bpw degradan la precision respecto al checkpoint BF16, y la magnitud de esa perdida no esta cuantificada.
- La longitud de contexto no se declara de forma explicita; aunque el fix langleak se orienta a mitigar fugas en contexto largo, no hay garantia documentada de comportamiento estable a determinadas longitudes.
- El bloque MTP se ignora silenciosamente en builds de llama.cpp entre b12971 y b13076: sin `--spec-type draft-mtp` ni la version correcta, la decodificacion especulativa queda desactivada sin aviso.
- La lista de idiomas soportados no esta publicada; la correccion multilingue esta respaldada por el nombre del LoRA y la etiqueta `korean`, no por una evaluacion por idioma.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales indicadas, pero los drafters DFlash2 incluidos tienen sus propios archivos `DFLASH_LICENSE` y `DFLASH_NOTICE` que deben revisarse por separado.
- El repositorio ocupa 136,8 GB en total al alojar todas las cuantizaciones: descargar comparten el almacenamiento y conviene seleccionar solo los shards needed para el nivel elegido.
- No se documenta soporte de tool calling, function calling ni capacidades de agente; deben validarse empiricamente antes de integrarlas en pipelines de produccion.
- La separacion en dos shards (trunk + PLE) exige configuracion manual de offload; una configuracion incorrecta de `-ot` puede agotar la VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF
- Modelo base principal: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF GSQ-RCO del base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA langleak-fix de Baguvics: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante AMD ROCm Radiance: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
- Variante Apple Silicon oMLX: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Hub flagships GGUF/Strata/Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Variante GGUF Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Variante Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Variante Heretic Cyber: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Distribucion Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Distribucion Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
