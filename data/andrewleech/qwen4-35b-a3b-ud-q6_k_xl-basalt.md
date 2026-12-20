# andrewleech/Qwen4-35B-A3B-UD-Q6_K_XL-Basalt

## Resumen

Qwen4-35B-A3B-UD-Q6_K_XL-Basalt es una conversion de formato del modelo Qwen4-35B-A3B de Qwen (Alibaba) a un unico pack Basalt v2, realizada por el usuario andrewleech. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, con capacidades de vision (image-text-to-text) y multi-token prediction (MTP). Esta variante concreta no anade entrenamiento: es una cuantizacion Q6_K_XL de los expertos enrutados (gate, up y down) empaquetada en un solo fichero Basalt de 53.724.657.108 bytes.

La relevancia de esta ficha radica en que muestra un flujo de conversion y empaquetado para motores de inferencia alternativos a GGUF (en concreto Lapilli), incluyendo el proyector de vision y un drafter MTP separado con expertos en Q2_0. El autor documento problemas de compatibilidad con tensores concretos (bloque de prediccion del siguiente token tratado como capa 41, pesos `attn_hyper_connection.input_mix_weight_down.weight` en 8 bits, proyector `mm.2.weight` en FP16 frente a BF16) y como los resolvio usando donantes de otros packs Basalt.

Se trata de un artefacto de nicho (98 descargas, 0 likes en el momento de la consulta) orientado a despliegues con VRAM limitada mediante residencia parcial de expertos en host RAM, probado en dos Tesla V100 SXM2 de 16 GB con NVLink.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con vision y multi-token prediction (MTP); modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (el autor menciona haber probado recuperacion en un prompt de 61.656 tokens, pero no el contexto maximo anunciado por el modelo base) |
| Tipos de cuantizacion | Q6_K_XL para expertos enrutados (gate, up, down); Q2_0 para los expertos del drafter MTP; copias HC8 (8 bits) para matrices de hiper-conexion; `--compat-bf16` para proyecciones pequenas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (los scripts de Lapilli incluidos mantienen licencia MIT) |
| Formato de pesos | Basalt v2 (fichero unico `.basalt`); no es GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer MoE con 35B parametros totales y 3B activos por token, equipado con vision (pipeline `image-text-to-text`) y multi-token prediction. Esta variante Basalt no introduce entrenamiento adicional: el autor indica explicitamente que es una conversion de formato de la cuantizacion Q6_K_XL de Unsloth. Los expertos enrutados usan Q6_K en gate, up y down; el drafter MTP separado usa expertos Q2_0.

El proceso de construccion combina dos shards GGUF de Unsloth (`UD-Q6_K_XL`) para el modelo principal con `--compat-bf16` en proyecciones pequenas, sustituye el drafter intermedio por las secciones MTP y el vocabulario de drafter de un pack Qwen4 NVFP4 Basalt, reconstruye las copias HC8 y copia el proyector de vision regenerando el vocabulario de vision desde el tokenizer Q6. Para las copias HC8 de Lapilli, el script descarga seis matrices BF16 del drafter (24 MiB en total) desde el checkpoint oficial de Qwen y verifica el SHA-256 de cada rango de bytes antes de incorporarlas. La revision actual usa la actualizacion MTP de Qwen del 7 de diciembre.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Razonamiento y generacion de codigo: capacidades inherentes al modelo base Qwen4-35B-A3B, aunque no se documentan pruebas especificas en esta variante.
- Multi-token prediction (MTP) mediante drafter separado con expertos Q2_0, pensado para decodificacion especulativa.
- Soporte de vision con proyector incluido en el pack (no requiere fichero `mmproj` separado).
- Reconocimiento de colores y palabras impresas, segun las pruebas del autor.
- Procesamiento de prompts largos: el autor verifico recuperacion en un prompt de 61.656 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware con VRAM limitada: el pack esta disenado para motores con residencia parcial de expertos; el autor mantuvo 9.300 de 10.240 expertos enrutados en GPU y el resto en RAM host sobre dos Tesla V100 de 16 GB. Adecuado para entornos donde no cabe el modelo completo en VRAM.
- Inferencia multimodal en servidores legacy: permite peticiones mixtas de imagen y texto en GPUs sin soporte de cuantizaciones modernas, usando INT8 KV y chunks de prefill de 4.096 tokens.
- Decodificacion especulativa con MTP: el drafter Q2_0 incluido en el pack acelera la generacion al predecir varios tokens por paso, util en servicios de chat con latencia sensible.
- Recuperacion sobre contextos largos: con prompts de mas de 60.000 tokens verificados, sirve para tareas de retrieval aumentado sobre documentos extensos.
- Investigacion de formatos de empaquetado: el repositorio incluye scripts de conversion y merge (con herramientas de Lapilli bajo licencia MIT) utiles para estudiar la conversion GGUF a Basalt v2.
- Pruebas de compatibilidad de motores: el autor documento fallos concretos de carga (bloque de prediccion tratado como capa 41, tensores en FP16 frente a BF16) que sirven como casos de prueba para desarrolladores de motores de inferencia.
- Evaluacion de vision en entornos de laboratorio: reconocimiento de colores y texto impreso en imagenes, con proyector integrado en el pack.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no ha medido la calidad frente a BF16 ni ha probado el contexto completo anunciado por el modelo base.

## Requisitos de hardware

- VRAM estimada: el fichero del pack ocupa 53.724.657.108 bytes (aproximadamente 50 GiB). Con residencia parcial de expertos, el autor lo ejecuto en dos Tesla V100 SXM2 de 16 GB (32 GB combinados) con NVLink, manteniendo 9.300 de 10.240 expertos enrutados en GPU y el resto en RAM host.
- GPU recomendadas: el autor solo probo Tesla V100 SXM2 de 16 GB con NVLink; no hay datos de otras GPU. Para residencia completa de los expertos haria falta VRAM cercana al tamano del pack (no disponible como medicion oficial).
- GPU de consumo: no hay pruebas documentadas en GPU consumer; el pack excede la VRAM de cualquier GPU consumer individual.
- Opciones de despliegue: Lapilli (build con soporte de expertos agrupados Q6_K, PR #23), con split vision (PR #21), elastic KV (PR #22) y residencia parcial de expertos. No es compatible con llama.cpp, Ollama, vLLM ni TGI segun la informacion disponible, al no ser GGUF.
- Latencia y throughput: no disponibles. El autor uso INT8 KV, chunk de prefill de 4.096 tokens y cinco slots, pero no publico cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Pesos originales (safetensors) | Apache 2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q6_K_XL) | 35B totales / 3B activos | No disponible | GGUF (dos shards) | Apache 2.0 | Hugging Face |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | No disponible | Basalt v2 | Apache 2.0 | Hugging Face |
| andrewleech/Qwen4-35B-A3B-UD-Q6_K_XL-Basalt | 35B totales / 3B activos | No disponible | Basalt v2 (unico fichero) | Apache 2.0 | Hugging Face |

La diferencia clave frente a las alternativas es el formato: un unico pack Basalt v2 con vision y MTP integrados, frente a los dos shards GGUF de Unsloth o los packs Basalt de jesdga. No hay datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Artefacto de nicho: 98 descargas y 0 likes; solo probado por el autor en un build local de Lapilli con parches especificos (split vision, elastic KV, residencia parcial de expertos). No se ha probado una release estandar.
- No es GGUF: no funciona con llama.cpp, Ollama ni otras herramientas basadas en GGUF.
- Requiere un build de Lapilli con soporte de expertos agrupados Q6_K (PR #23); versiones anteriores rechazan el fichero.
- El pack supera la VRAM combinada de las dos V100 del autor; el rendimiento depende de la residencia parcial de expertos en RAM host, lo que introduce latencia no medida.
- No se ha medido la calidad frente a BF16 ni se ha probado el contexto completo anunciado por el modelo base.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0 en los pesos; los scripts de Lapilli incluidos mantienen licencia MIT, lo que debe tenerse en cuenta si se redistribuye el repositorio.
- Construccion reproducible solo en Linux con `hf`, `uv`, `curl` y unos 260 GB de espacio libre para entradas, packs intermedios y salida.

## Enlaces

- Hugging Face: https://huggingface.co/andrewleech/Qwen4-35B-A3B-UD-Q6_K_XL-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Pack Basalt donante: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Repositorio Lapilli: https://github.com/chris83-dev/lapilli-v100
- PR de soporte de expertos Q6_K: https://github.com/chris83-dev/lapilli-v100/pull/23
- PR de split vision: https://github.com/chris83-dev/lapilli-v100/pull/21
- PR de elastic KV: https://github.com/chris83-dev/lapilli-v100/pull/22
- Herramientas de conversion de Lapilli: https://github.com/chris83-dev/lapilli-v100/tree/5e0c7193e532e91b8c14bc2c4c9f5c0dad2b345b/tools/convert
- Revision anterior del pack: https://huggingface.co/andrewleech/Qwen4-35B-A3B-UD-Q6_K_XL-Basalt/tree/1b4a6ffaeb8df0621d7f50724d0c79cfd5f7744f
- Checkpoint oficial de Qwen (matrices del drafter): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
