# centillex/Qwen4-35B-A3B-TH-NInfer

## Resumen

Qwen4-35B-A3B-TH-NInfer es una variante afinada del modelo Qwen4-35B-A3B distribuida por el usuario centillex, orientada especificamente al idioma tailandes. Parte del artefacto neroued/Qwen4-35B-A3B-NInfer y aplica un parche quirurgico de pesos llamado Wisp v3.5 (Rank-3) que corrige dos problemas concretos en tailandes: la fuga de caracteres de otros alfabetos (script-leak) y la fusion incorrecta de tokens (glued tokens). El resultado se empaqueta en un contenedor propietario `.ninfer` (NInfer v3), no en safetensors ni GGUF.

El modelo conserva la arquitectura del Qwen4-35B-A3B original: un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, con torre de vision, una capa MTP y un modelo borrador DFlash2 de cinco capas para decodificacion especulativa. Los expertos enrutados del MoE estan cuantizados en W4A4 NVFP4 calibrado, lo que reduce el artefacto a unos 34,2 GB.

Su relevancia es doble. Por un lado, demuestra un flujo de trabajo de parcheo de pesos de precision quirurgica sobre un checkpoint ya cuantizado, tocando solo 2 de mas de 1.350 objetos de peso. Por otro, esta optimizado exclusivamente para hardware NVIDIA Blackwell (DGX Spark `sm_121a` y RTX 5090 `sm_120a`), con metricas de rendimiento publicadas sobre una unica DGX Spark GB10. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), torre de vision, capa MTP y borrador DFlash2 de 5 capas |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible (el motor admite `--context-capacity` configurable, p. ej. 4-16 GiB) |
| Tipos de cuantizacion | W4A4 NVFP4 en expertos enrutados; NF4 en tabla PLE; fp8_e4m3fn_row_bf16 en output_head; q4_g64_fp16 en proposal/head; KV cache fp8 |
| Idiomas soportados | th, en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor propietario `.ninfer` (NInfer v3), no safetensors ni GGUF |
| Tamano del artefacto | 34.205.684.228 bytes |
| Hardware objetivo | NVIDIA Blackwell: DGX Spark (GB10, sm_121a) y RTX 5090 (sm_120a) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen4-35B-A3B base: un transformer MoE con 35B parametros totales y 3B activos, complementado con una torre de vision, una capa de prediccion multitoken (MTP) y un modelo borrador DFlash2 de cinco capas para decodificacion especulativa. Los expertos enrutados estan cuantizados en W4A4 NVFP4 con calibracion; la tabla PLE (n-gram) usa NF4. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion principal de esta variante es el parcheo Wisp v3.5 aplicado en sitio sobre el checkpoint cuantizado. Solo se modifican dos objetos de peso: `weight/000429` (el output_head de texto, compartido con dflash2 y mtp, en fp8_e4m3fn_row_bf16, 509.056.000 bytes) y `weight/001353` (el proposal/head, en q4_g64_fp16, 270.172.160 bytes). El resto del artefacto, unos 33,4 GB, se mantiene bit a bit identico al original. El motor de inferencia (Neroued/ninfer) ofrece decodificacion especulativa con DFlash2 y un numero configurable de tokens borrador (por defecto 7) y grafo CUDA.

## Capacidades

- Generacion de texto en tailandes, ingles y chino, con especial enfasis en prosa tailandesa limpia (sin fugas de hanzi ni latin).
- Razonamiento y cadena de pensamiento con etiquetas think, con control de fuga de CoT segun las pruebas del autor.
- Copia fiel de entidades: preserva cadenas como nombres de empresa chinos dentro de texto tailandes (3/3 en las pruebas).
- Generacion de JSONL estructurado valido, util para salidas parseables.
- Capacidad de vision (torre de vision presente), aunque las pruebas publicadas se ejecutan con `--no-vision`.
- Soporte multilingue limitado a th, en y zh.
- Decodificacion especulativa con borrador DFlash2 y capa MTP para acelerar la generacion.
- No se documenta soporte explicito de tool calling ni de flujos de agentes multi-paso.

## Casos de uso

- Generacion de prosa y documentacion en tailandes: el parche Wisp v3.5 elimina las fugas de alfabetos ajenos, lo que lo hace adecuado para redaccion editorial y traduccion hacia tailandes sin contaminacion de caracteres.
- Traduccion chino-tailandes con preservacion de entidades: en solicitudes que mezclan nombres de empresa chinos en correos tailandeses, el modelo mantiene las cadenas originales caracter a caracter, util en entornos corporativos bilingueses.
- Salidas estructuradas para pipelines: la generacion de JSONL valido permite integrarlo en sistemas que consumen datos parseables, con un rendimiento medido de 157,7 tok/s en una DGX Spark.
- Servicio de inferencia OpenAI-compatible: mediante `ninfer-serve` se expone una API compatible con OpenAI en el puerto 8080, lo que facilita sustituir backends en aplicaciones existentes.
- Despliegue en hardware Blackwell de sobremesa: al estar optimizado para RTX 5090, permite ejecutar un MoE de 35B en una GPU de consumo con cuantizacion NVFP4.
- Investigacion sobre parcheo de pesos: el flujo Wisp v3.5 y la verificacion bit a bit de componentes no tocados sirven como referencia para experimentos de edicion de checkpoints cuantizados.
- Procesamiento por lotes con concurrencia: el servidor admite `--max-concurrency 8`, con un rendimiento agregado de 244,7 tok/s en ocho carriles en la suite de fuzz.

## Benchmarks y rendimiento

Medidos por el autor en una unica NVIDIA DGX Spark (GB10, aarch64, sm_121a) con `--no-vision --kv-dtype fp8 --cuda-graph --spec dflash2 --draft-tokens 7 --proposal-head optimized`:

| Carga de trabajo | Resultado | Velocidad |
|---|---|---|
| Suite de fuzz adversarial (120 prompts, 8 carriles) | 117/120 superados; think_glued 0,00 %, entity_copy 100,00 %, cot_leak 0,00 %, glued 1,18 %; 101.649 tokens en 415,4 s | 244,7 tok/s agregados |
| JSONL estructurado (C=1, DFlash2 K=7) | JSONL valido; 3,84 tok/step, 40,7 % de aceptacion, prefill 964,3 tok/s | 157,7 tok/s |
| Solicitud de traduccion al chino (zh_request) | Salida china limpia y natural | 99,4 tok/s |
| Copia de entidad china en correo tailandes | 深圳市华星光电技术有限公司 preservado (3/3) | 90,6 tok/s |
| Prosa tailandesa sobre historia de China | Prosa tailandesa limpia, sin fugas de hanzi ni latin | 69,6 tok/s |

No se han publicado resultados en benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 34,2 GB; con KV cache fp8 y margen de memoria, se recomienda reservar `--context-capacity` de 4-16 GiB y `--memory-headroom` de 8 GiB.
- GPU soportadas: exclusivamente NVIDIA Blackwell, DGX Spark (GB10, sm_121a) y RTX 5090 (sm_120a). No hay soporte documentado para Ampere, Ada ni arquitecturas anteriores.
- GPU de consumo: si, en RTX 5090 (memoria unificada o dedicada segun configuracion); no cabe en RTX 3090-4090 segun el propio autor, que remite a las variantes GGUF.
- Despliegue: motor propietario Neroued/ninfer, compilado con `cmake --preset dgx-spark-release` o `cmake --preset rtx5090-release`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni LM Studio; para esos entornos el autor publica variantes GGUF separadas.
- Latencia y throughput: 244,7 tok/s agregados en 8 carriles y 157,7 tok/s en decodificacion estructurada sobre DGX Spark GB10; prefill de 964,3 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TH-NInfer | 35B (3B activos) | no disponible | `.ninfer` | Apache-2.0 | Blackwell (DGX Spark, RTX 5090) |
| neroued/Qwen4-35B-A3B-NInfer (base) | 35B (3B activos) | no disponible | `.ninfer` | Apache-2.0 | Blackwell |
| centillex/Qwen4-35B-A3B-TH-GGUF | 35B (3B activos) | no disponible | GGUF | no disponible | llama.cpp, LM Studio, Ollama, Apple Silicon, RTX 3090-4090 |
| centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF | 35B (3B activos) | no disponible | GGUF | no disponible | llama.cpp, LM Studio, Ollama |

Las tres variantes derivan del mismo modelo Qwen4-35B-A3B; la diferencia principal es el formato y el hardware objetivo. No se dispone de datos de benchmarks comparativos entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un ajuste sobre Qwen4, hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinacion: no cuantificado; las pruebas publicadas se centran en calidad de script y copia de entidades, no en veracidad factual.
- Limitacion de idioma: solo th, en y zh; el rendimiento en castellano u otros idiomas no esta evaluado.
- Restriccion de hardware: solo funciona en NVIDIA Blackwell (DGX Spark y RTX 5090); no es ejecutable en RTX 3090-4090, Apple Silicon ni GPUs Ampere o Ada.
- Formato propietario: el contenedor `.ninfer` requiere el motor Neroued/ninfer; no es compatible con ecosistemas estandar como vLLM, llama.cpp u Ollama.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del parche Wisp.
- Caveat de produccion: las metricas proceden de una unica DGX Spark GB10 y de pruebas del propio autor; no hay validacion independiente.
- En las pruebas de fuzz se observa un 1,18 % de tokens fusionados (glued) y 3 de 120 prompts fallidos, por lo que persiste una tasa residual de errores de script.
- La torre de vision existe pero las pruebas publicadas se ejecutan con `--no-vision`, por lo que su calidad no esta verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-NInfer
- Modelo base: https://huggingface.co/neroued/Qwen4-35B-A3B-NInfer
- Motor de inferencia Neroued/ninfer: https://github.com/Neroued/ninfer
- Variante GGUF para llama.cpp/Ollama/Apple Silicon: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Variante GGUF GSQ-RCO: https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Parche Wisp: https://centillex-labs.github.io/wisp/
