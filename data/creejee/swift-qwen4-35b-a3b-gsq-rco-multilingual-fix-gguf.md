# CreeJee/Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF es una recopilacion de pesos en formato GGUF derivada de la familia Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros nominales y 3.000 millones activos. El repositorio lo publica el usuario CreeJee a partir de una cadena de fusiones: la base ukisai/Swift-Qwen4-35B-A3B, la metodologia de asignacion por bits GSQ-RCO de ISTA-DASLab y dos LoRA de correccion, Baguvics langleak-fix (v1.0, scale 1.0, 190 modulos de trunk) y LPFchan Multilingual-Fix v3.2 (rank 37, scale 0.80 sobre lm_head). El resultado se cuantiza en una unica pasada en FP32 y se almacena en Q8_0 para evitar la deriva de la doble cuantizacion.

El modelo es multimodal (pipeline image-text-to-text) e incorpora un bloque MTP de decodificacion especulativa (blk.40) y un modulo de proyeccion de vision mmproj en BF16. La matriz de cuantizaciones GSQ-RCO cubre IQ2_S, Q2_K_XL, IQ3_XXS e IQ3_S, con un shard 2 separado para los embeddings por capa (PLE/Engram) a IQ4_NL o Q8_0, lo que permite desplegarlo en equipos de entre 24 y 64 GB de RAM.

Su relevancia practica reside en que da acceso a un MoE de 35B con vision y decodificacion especulativa en hardware de consumo, con etiquetas que indican correcciones de fuga de contexto (langleak-fix) y multilingues, y compatibilidad declarada con llama.cpp, LM Studio, Ollama, Unsloth, Strata (v0.2.29+) y Basalt. La licencia Apache 2.0 permite uso comercial sin restricciones de peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (tag qwen4exp) con proyecciones GDN/attention; shard 2 con embeddings por capa (PLE/Engram); bloque MTP draft (blk.40) |
| Parametros totales | 56.376.690.560 (metadatos del Hub para el conunto de pesos); nombre comercial 35B-A3B |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S (expertos calibrados a 2.75/3.00/3.25/3.50 bpw); Q8_0 para trunk y lm_head; IQ4_NL o Q8_0 para el shard PLE; BF16 para mmproj de vision |
| Idiomas soportados | no disponible (etiqueta multilingual-fix; tag korean) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), sharding en 00001-of-00002 y 00002-of-00002; mmproj-Qwen4-35B-A3B-BF16.gguf; drafters DFlash2 en MTP/ (Q8_0, 431 MB; Q4_K_M, 240 MB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con atencion y proyecciones GDN (tag ssm_beta_alpha en los pesos), mas un bloque de prediccion multi-token (MTP) identificado como blk.40, recuperado del checkpoint del 7 de diciembre de 2026. El repositorio no entrena el modelo de cero: parte del checkpoint BF16 puro de ukisai/Swift-Qwen4-35B-A3B y aplica sobre el dos LoRA, la de Baguvics langleak-fix sobre 190 modulos de trunk (atn y GDN) con escala 1.0, y la de LPFchan Multilingual-Fix v3.2 con rank 37 y escala 0.80 sobre lm_head.

El procedimiento tecnico de cuantizacion usa las asignaciones GSQ-RCO de ISTA-DASLab para decidir que expertos reciben bits adicionales en cada nivel (2.75 a 3.50 bpw). Los 190 modulos modificados (130 tensores GGUF) y output.weight (131 tensores en total) se obtienen en BF16 puro, se fusionan las deltas en FP32 y se mapean bit a bit al layout GGUF qwen4exp (PERM32 y gdn_index) antes de cuantizer una sola vez a Q8_0. Los tensores BF16 de attn_k.weight, attn_v.weight y ssm_beta_alpha.weight tambien se suben a Q8_0, de modo que no queda ningun tensor float en el trunk ni en la cabeza. El shard 2 contiene los embeddings por capa (PLE/Engram) en IQ4_NL (10.73 GiB) o Q8_0 (20.27 GiB). No se documentan datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat.
- Razonamiento y matematicas basicas (capacidad implicita de la familia Qwen4; sin cifras publicadas en esta ficha).
- Vision: entrada de imagen y texto a traves del mmproj BF16 (pipeline image-text-to-text).
- Decodificacion especulativa con el bloque MTP (blk.40) y drafters DFlash2 incluidos en MTP/ (Q8_0 y Q4_K_M).
- Correcciones especificas de fuga de contexto (langleak-fix) y de comportamiento multilingue (Multilingual-Fix v3.2).
- Compatibilidad declarada con tool calling y agentes mediante el formato de chat de llama.cpp; no se detalla en la informacion disponible el esquema exacto de function calling.
- Soporte de al menos coreano segun las etiquetas; el resto de idiomas no se detalla.

## Casos de uso

- Asistencia multimodal en equipo local: el modelo procesa capturas de pantalla o fotografias junto con texto mediante el proyector mmproj BF16, util para revisiones de interfaz o lectura de documentos escaneados sin salida a internet.
- Atencion al cliente en idomas coreano y otros idiomas de la fusion: la LoRA Multilingual-Fix v3.2 reduce las fallas de cambios de idioma que se habrian observado en la base, adecuado para bots de mesa de ayuda.
- Generacion de codigo asistida por agente: al soportar tool calling en llama.cpp se puede conectar a una shell o repositorio en pipelines locales de autocompletado y refactorizacion.
- Despliegue en portatiles y estaciones de trabajo de 24 a 32 GB: la variante IQ2_S (23.91 GiB totales con shard PLE IQ4_NL) permite ejecutar el MoE en RTX 3090/4090 con offload parcial de expertos a RAM, suficiente para prototipos.
- Servidores de inferencia con presupuesto de VRAM de 24 a 48 GB: las variantes IQ3_S (26.75 GiB) o Q2_K_XL (24.85 GiB) equilibran calidad y memoria para endpoints compatibles con OpenAI.
- Traduccion tecnica y resumenes multilingues con contexto largo: la correccion langleak-fix mitiga la perdida de informacion en ventanas largas, escenario tipico de documentos juridicos o tecnicos.
- Aceleracion de inferencia en produccion con decodificacion especulativa: el bloque MTP blk.40 y los drafters DFlash2 permiten reducir la latencia por token con llama.cpp en modo especulativo.
- Evaluacion de cuantizaciones para investigacion: la matriz GSQ-RCO de cuatro niveles sirve para medir el impacto en calidad de cada bpw con el mismo checkpoint base.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. El repositorio referencia una imagen de graficas (assets/plots/Qwen4-35B-A3B-benchmarks_bars.png) y la evaluacion upstream de ISTA-DASLab, pero no se incluyen cifras en el texto facilitado.

## Requisitos de hardware

- VRAM o RAM estimada por variante (suma de los dos shards): IQ2_S 23.91 GiB, Q2_K_XL 24.85 GiB, IQ3_XXS 25.81 GiB, IQ3_S 26.75 GiB, mas 0.84 GiB del mmproj de vision. Alternativa PLE en Q8_0: sumar 9.54 GiB adicionales (shard 2 de 20.27 GiB).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para IQ2_S con offload parcial de capas a RAM; A6000 48 GB, L40S 48 GB o A100 80 GB para IQ3_S con vision y mayor margen de KV cache.
- Equipos con 64 GB o mas de RAM: pueden usar el shard PLE en Q8_0 para mayor precision, combinado con cualquiera de los cuatro niveles de expertos.
- Opciones de despliegue: llama.cpp (principal, con soporte MTP y drafters DFlash2), Unsloth, LM Studio, Ollama, Strata v0.2.29+ y Basalt.
- Latencia y throughput: no disponibles; el uso de decodificacion especulativa con el bloque MTP se recomienda en el propio repositorio para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF | 56.376.690.560 (MoE, 3B activos) | no disponible | Si (mmproj BF16) | Apache 2.0 | GGUF |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | no disponible en esta ficha | no disponible | no disponible | no disponible | GGUF |
| ukisai/Swift-Qwen4-35B-A3B (checkpoint base en BF16) | no disponible en esta ficha | no disponible | no disponible | no disponible | safetensors (presumiblemente) |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF | misma familia Qwen4-35B-A3B | no disponible | no disponible | Apache 2.0 | GGUF (formato UD) |

Los datos de contexto, rendimiento y licencia de los repositorios ISTA-DASLab y ukisai no estan disponibles en la informacion suministrada; la comparacion con modelos externos a la familia (por ejemplo Mistral o DeepSeek) no es posible con los datos de esta ficha.

## Limitaciones y advertencias

- Las cuantizaciones IQ2_S y Q2_K_XL (2.75 y 3.00 bpw en expertos) pueden degradar tareas de razonamiento, codigo y matematicas; la variante IQ3_S es la que mayor precision GSQ reclama.
- El modelo arrastra sesgos de la familia Qwen4 base y de los LoRA aplicados; no se documentan mediciones de sesgo en la informacion disponible.
- Riesgo de alucinacion tipico de modelos MoE cuantizados a baja precision, sensible en tareas factuales extensas.
- La lista de idiomas soportados no esta publicada; aunque hay correcciones multilingues y etiqueta coreano, no se garantiza rendimiento en castellano ni en otros idiomas.
- La longitud de contexto no esta documentada; la etiqueta langleak-fix sugiere que existia una fuga de contexto en la base, pero no se indica el tamaño de ventana corregida.
- Dependencia del bloque MTP blk.40 y drafters DFlash2 con licencias y avisos propios (DFLASH_LICENSE, DFLASH_NOTICE); verificar su compatibilidad en despliegue antes de usarlos en produccion.
- El shard 2 PLE debe renombrarse exactamente a `-00002-of-00002.gguf` para sustituir el fichero por defecto; un error de nombre impide la carga.
- La licencia Apache 2.0 cubre los pesos del repositorio, pero las licencias de los modelos base y de las LoRA fusionadas (Baguvics, LPFchan, ukisai, ISTA-DASLab) deben verificarse antes de redistribuir el modelo en produccion.

## Enlaces

- Repositorio principal: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base cuantizada: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Metodologia GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante Apple Silicon (oMLX): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Variante Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Variante Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variante Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
