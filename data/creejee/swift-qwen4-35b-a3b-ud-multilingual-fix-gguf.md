# CreeJee/Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF es una compilacion de pesos en formato GGUF del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con arquitectura hibrida que combina atencion clasica y mecanismos de estado recurrente (GDN/SSM). El modelo parte de la variante Swift de UkisAI, que incorpora expertos enrutados destilados con alta eficiencia de tokens, y sobre ella se han fusionado dos LoRA correctivas: una orientada a mitigar fugas de caracteres CJK (langleak-fix) y otra para mejorar el comportamiento multilingue (Multilingual-Fix v3.2). El resultado es un GGUF listo para `llama.cpp`, LM Studio, Ollama y otros motores compatibles.

La relevancia de esta ficha reside en que el autor ha realizado la fusion de las LoRA directamente desde los pesos BF16 originales, en una sola pasada y en FP32, para despues cuantizar el tronco y la cabeza de salida a `Q8_0`. Esto preserva la fidelidad numerica de la fusion (coseno de pesos medio de 0.999977 sobre 130 tensores del tronco) y evita la degradacion tipica de recuantizar GGUFs ya cuantizados. Los expertos se cuantizan con el esquema Unsloth Dynamic (`UD-IQ4_XS` o `UD-Q4_K_XL`), y las capas de embedding por capa (PLE) se almacenan en `IQ4_NL` como segundo shard.

El modelo esta pensado para despliegue local en GPU de consumo y estaciones de trabajo, con un tamano total de aproximadamente 30-34 GiB excluyendo el proyector visual. Incluye soporte multimodal de imagen a texto mediante un proyector BF16 opcional y un bloque MTP (multi-token prediction) para decodificacion especulativa. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion clasica y mecanismos de estado recurrente (GDN/SSM); bloque MTP para decodificacion especulativa |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base) |
| Parametros activos | aproximadamente 3B (denominacion A3B); no se detalla el reparto exacto en la informacion disponible |
| Longitud de contexto | 65.536 tokens (valor de ejemplo en la configuracion de `llama-server`; no se confirma el maximo nativo) |
| Tipos de cuantizacion | `UD-IQ4_XS` (expertos), `UD-Q4_K_XL` (expertos), `Q8_0` (tronco y `lm_head`), `IQ4_NL` (PLE), `BF16` (proyector visual) |
| Idiomas soportados | No disponible; se menciona correccion multilingue y ausencia de fugas CJK Han, pero no se enumera el conjunto de idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards: `00001-of-00002` y `00002-of-00002`), mas `mmproj-BF16.gguf` opcional |

## Arquitectura y entrenamiento

El modelo base es un MoE con 56.376 millones de parametros totales y aproximadamente 3B activos por token, lo que permite un throughput alto con un coste de computo por token relativamente bajo. La arquitectura es hibrida: combina capas de atencion clasica con capas de estado recurrente (denominadas GDN en la model card), lo que reduce el coste de memoria de la cache KV en contextos largos. Incorpora ademas un bloque MTP (`blk.40`, version `1207`) que actua como cabecera de prediccion multi-token para decodificacion especulativa.

El proceso de construccion de este GGUF es notable: se parte de los pesos BF16 puros de `ukisai/Swift-Qwen4-35B-A3B`, se fusionan en FP32 las deltas de dos LoRA (`Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` con escala 1.0 sobre 190 modulos del tronco, y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2 con rango 37 y escala 0.80 sobre `lm_head`), se transforman al layout `qwen4exp` GGUF (`PERM32` / `gdn_index`) y se cuantizan una sola vez a `Q8_0`. Los expertos se cuantizan con el esquema Unsloth Dynamic usando una matriz de importancia (imatrix) para la calibracion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 65.536 tokens en la configuracion de ejemplo).
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4.
- Capacidades multimodales de imagen a texto mediante el proyector `mmproj-BF16.gguf` (pipeline `image-text-to-text`).
- Soporte multilingue mejorado por la LoRA Multilingual-Fix v3.2, con correccion de fugas de caracteres CJK Han.
- Decodificacion especulativa mediante el bloque MTP (`blk.40`), que acelera la generacion al predecir varios tokens por paso.
- Compatibilidad con tool calling y function calling: no se confirma explicitamente en la model card, pero es una capacidad habitual del modelo base Qwen4; tratarlo como no verificado.
- Compatibilidad con agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Ejecucion en multiples motores: `llama.cpp`, LM Studio, Ollama, Unsloth Desktop, Strata v0.2.29+ y Basalt.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: el modelo cabe en 30-34 GiB con cuantizacion 4-bit, por lo que puede ejecutarse en una GPU de 48 GB o en dos de 24 GB, gestionando conversaciones multi-turno con contexto de hasta 65.536 tokens.
- Analisis de documentos largos con imagenes: gracias al proyector visual BF16 y al contexto extendido, se pueden procesar informes con graficos, capturas o diagramas y generar resumenes o respuestas sobre su contenido.
- Generacion de codigo en pipelines de desarrollo: integrable en `llama.cpp` o LM Studio para autocompletado, revision de parches y generacion de tests, con la ventaja de que los pesos corregidos reducen artefactos en idiomas no latinos dentro del codigo y los comentarios.
- Traduccion y localizacion multilingue: la fusion de la LoRA Multilingual-Fix y del langleak-fix esta disenada para evitar que caracteres CJK se filtren en salidas de otros idiomas, lo que resulta util en pipelines de traduccion automatica y localizacion de software.
- Procesamiento de texto en coreano y otros idiomas asiaticos: la etiqueta `korean` y la correccion de fugas CJK sugieren un uso adecuado para tareas de generacion y resumen en coreano, aunque no se detalla la cobertura completa de idiomas.
- Despliegue en Apple Silicon: la familia incluye variantes MLX (oQ4e, oQ6e, oQ8e) para ejecucion nativa en chips M-series, lo que permite usar el modelo en portatiles Mac con memoria unificada de 32 GB o superior.
- Servicio de inferencia con decodificacion especulativa: el bloque MTP permite activar decodificacion multi-token en `llama.cpp`, reduciendo la latencia en cargas de generacion larga como resumenes o redaccion asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente incluye metricas de fidelidad de la fusion de pesos, no de rendimiento en tareas:

| Ambito | Metrica | Valor |
|---|---|---|
| 130 tensores del tronco GGUF | Coseno de pesos (vs objetivo FP32) | media 0.999977 / minimo 0.999943 |
| 130 tensores del tronco GGUF | Ratio de proyeccion direccional | media 1.000207 / minimo 0.985433 |
| Capas muestreadas (`blk.0, 3, 20, 39`) | Coseno del subespacio de entrada LoRA | minimo 0.970685 |
| `output.weight` (248.320 x 2.048) | Coseno de pesos / ratio de proyeccion | 0.999984 / 0.999999 |
| `output.weight` filas activas (223.789) | Coseno de delta por fila | media 0.999490 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 30,21 GiB con `UD-IQ4_XS` y 33,86 GiB con `UD-Q4_K_XL`, excluyendo el proyector visual (0,84 GiB adicional). Hay que sumar la cache KV, que con 65.536 tokens y cache `q8_0` puede anadir varios GiB.
- GPU recomendadas: A100 80 GB, H100, RTX A6000 48 GB o dos RTX 4090 24 GB en configuracion multi-GPU.
- GPU de consumo: una RTX 4090 24 GB no es suficiente para el modelo completo en 4-bit; seria necesario reducir contexto, usar offloading a RAM o recurrir a las variantes `IQ3_XXS`/`IQ3_S` de la familia GSQ-RCO. En Apple Silicon, las variantes MLX pueden ejecutarse en Mac con 32 GB o 64 GB de memoria unificada segun el nivel de cuantizacion.
- Opciones de despliegue: `llama.cpp` (`llama-server`), LM Studio, Ollama, Unsloth Desktop, Strata v0.2.29+, Basalt (CUDA) y oMLX/Splash en Apple Silicon.
- Parametros de muestreo recomendados por el autor: `--temp 0.7 --top-p 0.8 --top-k 20 --min-p 0.0 --presence-penalty 1.5`, con `-fa on` y cache KV en `q8_0`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-UD-Multilingual-Fix (este) | 56,4B totales / ~3B activos | 65.536 (config. de ejemplo) | Apache 2.0 | GGUF, MLX, Strata, Basalt | Fusion de LoRA langleak-fix y Multilingual-Fix, MTP, vision |
| Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix | 56,4B totales / ~3B activos | No disponible | Apache 2.0 | GGUF (`IQ3_XXS`, `IQ3_S`) | Variante mas agresiva en cuantizacion, mismo tronco y correcciones |
| Qwen4-35B-A3B (modelo base) | 56,4B totales / ~3B activos | No disponible | Apache 2.0 | safetensors, GGUF | Sin las correcciones de fuga CJK ni multilingue |
| Ukisai/Swift-Qwen4-35B-A3B | 56,4B totales / ~3B activos | No disponible | Apache 2.0 | safetensors, GGUF | Base del que deriva esta ficha, con expertos destilados Swift |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en diciembre de 2026; se trata de una publicacion muy reciente y sin validacion comunitaria.
- Es una compilacion de terceros (CreeJee) sobre un modelo base a su vez derivado (UkisAI Swift sobre Qwen4), con dos LoRA fusionadas; la trazabilidad de los datos de entrenamiento originales no esta detallada.
- No se enumeran los idiomas soportados; la etiqueta `korean` y la mencion a fugas CJK no garantizan cobertura completa ni calidad uniforme en todos los idiomas.
- Riesgo de alucinacion propio de los modelos generativos; no se han publicado evaluaciones de fiabilidad.
- La ventana de contexto de 65.536 tokens aparece solo como valor de ejemplo en la configuracion de `llama-server`; no se confirma el maximo nativo ni el comportamiento en contextos mas largos.
- El uso comercial esta permitido por la licencia Apache 2.0, pero conviene verificar las licencias de los modelos base y de las LoRA fusionadas antes de un despliegue en produccion.
- El modelo requiere aproximadamente 30-34 GiB de VRAM solo para los pesos, por lo que no cabe en GPUs de consumo de 24 GB sin offloading o cuantizaciones mas agresivas.
- La decodificacion especulativa via MTP depende del soporte del motor; no todos los backends la implementan.
- No se han publicado benchmarks de tareas, por lo que no es posible comparar su calidad real frente al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base Swift GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF
- Variante Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Variante Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variante MLX Splash 4-bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante MLX Splash oQ6e: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante MLX Splash oQ8e: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
