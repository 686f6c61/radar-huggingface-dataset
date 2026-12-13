# henry026/Swift-Qwen4-35B-A3B-NVFP4A16-4o6-Infernix

## Resumen

Swift-Qwen4-35B-A3B-NVFP4A16-4o6-Infernix es un artefacto de inferencia derivado de un modelo de lenguaje Qwen4 de 35 mil millones de parametros totales con arquitectura Mixture-of-Experts (MoE) y 3 mil millones de parametros activos por token. Lo publica el usuario henry026, que no es el autor original del modelo ni del formato: se trata de una reconversion de contenedor del checkpoint de AdrienBrault, a su vez una cuantizacion NVFP4 W4A16 sin datos de calibracion del finetune de ukisai sobre la base Qwen4-35B-A3B. El modelo resuelve el problema de servir un MoE grande con pesos de expertos en 4 bits y activaciones en 16 bits dentro del motor de inferencia Infernix.

La relevancia de esta ficha es doble. Por un lado, documenta un caso real de cadena de derivacion en el ecosistema open source: base Qwen4, finetune de ukisai, cuantizacion de AdrienBrault, reconversion de henry026, todo bajo Apache 2.0. Por otro, ilustra un formato de empaquetado propietario (`.infernix`) que no es compatible con safetensors ni GGUF y que exige un motor concreto, lo que condiciona por completo su despliegue.

Conviene subrayar que el autor declara explicitamente que no ha ejecutado evaluaciones independientes de fidelidad o precision sobre el artefacto convertido, que la model card fue redactada por IA y que se trata de un proyecto personal sin soporte. Toda la informacion de rendimiento disponible pertenece al repositorio de origen, no a esta conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion QSA, capas GDN, tabla PLE/n-gram, cabecera MTP y drafter DFlash2; detalles completos no disponibles |
| Parametros totales | 35B (segun nomenclatura del modelo base, no verificado en esta conversion) |
| Parametros activos | 3B (segun nomenclatura del modelo base, no verificado en esta conversion) |
| Longitud de contexto | Hasta 524.288 tokens configurados en el comando de ejemplo (`--max-context 524288`); limite nativo del modelo base no disponible |
| Tipos de cuantizacion | Expertos enrutados NVFP4 W4A16 (codigos y escalas importados bit-exact); densas/atencion/GDN/vision en Q8 grouped_absmax; tabla PLE en FP8 E4M3; router, gate del experto compartido, GDN a/b, grupos de consulta QSA y embeddings en precision de origen |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de toda la cadena) |
| Formato de pesos | `.infernix` (artefacto) + `.infernix.ngram` (volumen PLE obligatorio en servicio) + `.conversion.json` (informe de procedencia); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen4-35B-A3B: un transformer con mezcla de expertos en el que solo se activan 3B de los 35B parametros por token. El modelo incorpora componentes poco habituales que la model card menciona de pasada: atencion QSA con grupos de consulta, capas GDN, una tabla PLE/n-gram empaquetada como volumen separado en FP8 E4M3, una cabecera MTP (multi-token prediction) y un drafter DFlash2 para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ni para la base Qwen4 ni para el finetune de ukisai.

El proceso aplicado en esta conversion es puramente de reempaquetado, no de entrenamiento. La receta `qwen4_35b_a3b_nvfp4_w4a16_dense8` importa los codigos y escalas NVFP4 de los expertos enrutados de forma bit-exact (sin recuantizar) hacia bancos `nvfp4_mul` con activaciones de 16 bits, comprime a Q8 las capas densas, de atencion, GDN y vision, y mantiene la tabla PLE bit-exact desde los shards `ple-fp8` del origen. El drafter DFlash2 se cuantiza y procede de la cadena original de Qwen4-35B-A3B (RadixArk), por lo que la tasa de aceptacion de borradores sobre este finetune puede ser inferior; segun el autor esto afecta solo a la velocidad, ya que el modelo principal verifica cada borrador.

## Capacidades

- Generacion de texto autoregresiva con contexto configurable de hasta 524.288 tokens.
- Razonamiento multi-paso y decodificacion especulativa mediante drafter DFlash2 y cabecera MTP.
- Procesamiento de vision: el comando de servicio incluye el flag `--vision`, lo que indica soporte multimodal en el checkpoint de origen.
- Capacidades de codigo y matematicas: no documentadas explicitamente en esta model card; no disponible.
- Tool calling y function calling: no documentado en esta model card; no disponible.
- Soporte de agentes: no documentado; la ventana de contexto larga y la decodificacion especulativa lo hacen tecnicamente viable, pero no hay confirmacion del autor.
- Capacidades multilingues: no disponibles; el campo de idiomas del repo esta vacio.
- Modo de razonamiento explicito (thinking): no documentado en esta ficha; no disponible.

## Casos de uso

- Servicio de contexto masivo en un solo motor: con `--max-context 524288` y KV cache en int8, el artefacto permite procesar documentos de cientos de miles de tokens (por ejemplo, bases de codigo completas o expedientes largos) sin fragmentacion, siempre que se disponga de memoria suficiente para el volumen PLE de 20,5 GB mas el artefacto de 24 GB.
- Evaluacion de la cadena de derivacion Qwen4: util para investigadores que quieran reproducir el pipeline completo (base, finetune, cuantizacion NVFP4, reconversion) y comprobar la fidelidad bit-exact de expertos y tabla PLE declarada por el autor.
- Despliegue de un MoE de 35B en una sola GPU de 80 GB: la combinacion de expertos en 4 bits y densas en Q8 reduce el peso total a unos 45 GB en disco, lo que encaja en una A100 80GB o H100 80GB con margen para KV cache.
- Prototipado con vision e instrucciones largas: el flag `--vision` y el contexto extendido permiten experimentar con tareas de document understanding o analisis de capturas sin cambiar de modelo.
- Benchmarking de decodificacion especulativa: el par MTP + DFlash2 permite medir la tasa de aceptacion de borradores sobre un finetune distinto al de origen, un caso de estudio interesante sobre el impacto de la cuantizacion en la especulacion.
- Archivo y preservacion de artefactos: al ser un contenedor con informe de procedencia (`conversion.json`) y verificacion sha256, sirve como ejemplo de trazabilidad en redistribuciones derivadas bajo Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este artefacto. El autor indica explicitamente que no ejecuto evaluaciones de fidelidad ni de precision sobre la conversion y que las cifras citadas en el repositorio de origen (forward-KL frente al finetune BF16, accuracy en held-out) no han sido reproducidas de forma independiente. No se inventan numeros.

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 24.017.874.176 B (unos 22,4 GiB) y el volumen PLE obligatorio 20.480.462.848 B (unos 19,1 GiB), lo que suma aproximadamente 41,5 GiB solo en pesos. Con KV cache en int8 y contexto largo, se recomienda un minimo de 60-70 GiB de VRAM; para los 524.288 tokens de contexto maximo se necesitara bastante mas, aunque la cifra exacta no esta disponible.
- GPU recomendadas: A100 80GB, H100 80GB, H200 o MI300X. No se recomienda por debajo de 48 GiB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) por el tamano conjunto de artefacto y volumen PLE. Tampoco en una unica RTX 5090 de 32 GB.
- Opciones de despliegue: exclusivamente `infernix-serve` del proyecto Infernix con los flags `--ngram-volume`, `--spec dflash2`, `--draft-tokens auto`, `--lm-head-draft`, `--vision`, `--kv-dtype int8` y `--max-context`. No es compatible con vLLM, llama.cpp, Ollama ni TGI al no estar en safetensors ni GGUF.
- Latencia y throughput: no disponibles. La decodificacion especulativa con DFlash2 puede degradarse respecto al modelo original porque el drafter procede de otra cadena.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-NVFP4A16-4o6-Infernix (este) | 35B totales / 3B activos | Hasta 524.288 (config) | `.infernix` | Apache 2.0 | Solo Infernix |
| AdrienBrault/Swift-Qwen4-35B-A3B-NVFP4A16-4o6 (origen) | 35B / 3B | No disponible | Probablemente safetensors NVFP4 | Apache 2.0 | Motores compatibles con NVFP4 |
| ukisai/Swift-Qwen4-35B-A3B (finetune) | 35B / 3B | No disponible | No disponible | Apache 2.0 | Variable |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | No disponible | No disponible | No disponible | Apache 2.0 | Infernix / otros |

La comparativa se limita a la propia cadena de derivacion porque no se dispone de datos de rendimiento de alternativas de la misma categoria en la informacion proporcionada. Cualquier comparacion con otros MoE de 30-40B requeriria benchmarks que no estan publicados para este artefacto.

## Limitaciones y advertencias

- Sin evaluacion independiente: el autor no ejecuto pruebas de fidelidad ni de precision sobre la conversion; las cifras del origen no estan reproducidas.
- Model card redactada por IA: el propio autor advierte que el README fue generado por el modelo servido, no curado manualmente.
- Proyecto personal sin soporte: no es una release oficial de Qwen, ukisai, AdrienBrault ni RadixArk; se ofrece tal cual, sin garantia.
- Formato propietario: `.infernix` no es interoperable con safetensors, GGUF, vLLM, llama.cpp, Ollama ni TGI; obliga a usar el motor Infernix.
- Dependencia de dos ficheros: el artefacto y el volumen PLE deben servirse juntos; sin el `.ngram` el modelo no funciona correctamente.
- Riesgo de alucinacion: no cuantificado para este artefacto; los modelos de la familia Qwen presentan alucinaciones en tareas de conocimiento factual, pero no hay datos especificos.
- Sesgos: no documentados en la informacion disponible.
- Idiomas: el campo de idiomas esta vacio; no se puede confirmar cobertura multilingue.
- Rendimiento especulativo degradado: el drafter DFlash2 procede de la cadena original, no del finetune, por lo que la aceptacion de borradores puede ser menor; afecta a velocidad, no a correccion.
- Licencia: Apache 2.0 permite uso comercial, pero exige mantener la atribucion y el aviso de licencia al redistribuir, y conservar la cadena de procedencia completa.
- Contexto maximo: los 524.288 tokens son un limite de configuracion del motor, no necesariamente una capacidad nativa verificada del modelo; el rendimiento a esa longitud no esta medido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/henry026/Swift-Qwen4-35B-A3B-NVFP4A16-4o6-Infernix
- Modelo base (cuantizacion de origen): https://huggingface.co/AdrienBrault/Swift-Qwen4-35B-A3B-NVFP4A16-4o6
- Finetune de origen: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor de inferencia Infernix: https://github.com/Wallawalla47/Infernix
