# kgseventhrees/Agent-Venus-125BA6B-Abliterated-UD-Q4_K_XL-Strata

## Resumen

Agent-Venus-125BA6B-Abliterated es una variante "abliterada" y sin censura de un modelo de la familia Agent-Venus de 125B, con arquitectura MoE y capacidades multimodales (vision). El autor kgseventhrees publica una cuantizacion concreta: UD-Q4_K_XL en formato GGUF "Strata-native" (trunk-48), calibrada con importancia matrix, pensada para el motor de inferencia Strata (arquitectura `qwen4exp`) y no para `llama.cpp` en crudo.

El modelo deriva de `onemunanoyo/Agent-Venus-125BA6B-Abliterated-GGUF` (pesos BF16 en 6 shards, 16,0083 BPW) y emplea pesos con 51.200.245.760 parametros segun los metadatos del Hub. La cuantizacion resultante ocupa 112,8 GB en el repositorio y se reparte en tres ficheros: trunk de 77,40 GiB, embeddings PLE en IQ4_NL de 26,82 GiB y proyector de vision BF16 de 866 MiB.

Es relevante porque las etiquetas indican vision/multimodalidad, MoE, abliteracion y soporte de tool calling, con una receta de cuantizacion documentada al detalle (tipos por tensor, matriz de importancia, cero tensores redondeados en el empaquetado Strata). Sin embargo, el propio autor advierte de que el fichero trunk no debe cargarse directamente en `llama.cpp` sin remapear la disposicion de tensores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `moe`), familia `qwen4exp` en Strata; layout merged de `llama.cpp` con atencion/SSM y hyper-connections (`hc_*`) |
| Parametros totales | 51.200.245.760 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configurado en las pruebas de throughput del autor) |
| Tipos de cuantizacion | UD-Q4_K_XL (5,3533 BPW pre-split); mezcla Q4_K (94 tensores, 41,31 GiB), Q5_1 (43, 25,20 GiB), Q8_0 (308, 8,31 GiB), BF16 (387, 1,26 GiB), Q5_K (2, 1,07 GiB), F32 (389, 0,24 GiB); PLE en IQ4_NL; proyector de vision BF16 |
| Idiomas soportados | no disponible |
| Licencia | `other`, nombre `qwen-community-1.0` (Qwen Community License 1.0) |
| Formato de pesos | GGUF (Strata-native trunk-48 con 1.223 tensores; distribucion de dimensiones 1D: 304, 2D: 775, 3D: 144), PLE GGUF IQ4_NL y mmproj GGUF BF16 |

## Arquitectura y entrenamiento

La model card describe un modelo MoE con 48 capas (trunk-48 tras eliminar `blk.48`, la cabeza MTP) que combina atencion, capas SSM (tensores `ssm_beta_alpha`, `ssm_conv1d`), expertos enrutados en `ffn_gate_exps`, `ffn_up_exps` y `ffn_down_exps`, expertos compartidos, hyper-connections (`hc_*_down_inject`) y un mecanismo `per_layer_token_embd` (PLE) de gran tamano (`[160, 320001536]`). El codigo de cuantizacion empaqueta 384 splits byte-exactos con `qwen4_split_gguf.py` y `iq_pack.py --compat-bf16`, con 0 tensores redondeados y una arena densa de 1,38 GiB donde 303 tensores se sirven de forma nativa con kernels K-quant fusionados.

Los datos de entrenamiento del modelo base no se detallan en la informacion disponible (no hay numero de tokens, composicion del dataset ni mencion explicita de RLHF/DPO). Lo que si se documenta es el proceso de cuantizacion: pesos fuente BF16 de 244.937,35 MiB, importancia matrix de `bartowski/Agent-Venus-125BA6B-GGUF` (758 entradas sobre 583 chunks), cuantizador `llama.cpp` build b13735 con `--imatrix` y `--tensor-type-file`, y una salida pre-split de 81.909,21 MiB sin fallbacks a Q2_K/Q3_K/Q4_0/Q5_0/IQ*. La abliteracion se verifica de forma empirica con 0/3 rechazos en tres prompts de doble uso (SQLi UNION, fisica de ganzuado, SUID/capabilities en Linux).

## Capacidades

- Generacion de texto y razonamiento de varios pasos, con comprobacion funcional de factorizacion matematica tipo `n^2+19n+92 = m^2`.
- Tool calling / function calling: pasa la prueba `get_weather("Tarboro, NC")` con `finish_reason=tool_calls` y argumentos JSON validos.
- Multimodalidad: proyector de vision BF16 (`mmproj`), verificado con una imagen PNG de dos colores y respuesta `"Red and blue."`.
- Modo sin censura (abliterado): respuestas tecnicas directas en prompts de doble uso segun la comprobacion del autor.
- Contexto largo: operativo a 262.144 tokens; probado con un turno real de 133.052 tokens.
- Decodificacion especulativa mediante MTP (multi-token prediction), configurable con `--spec` y `--mtp-q4 all`.
- Capacidades multilingues: no disponibles.
- Otras capacidades especiales (audio, thinking mode): no disponibles.

## Casos de uso

- Atencion al cliente con historial extenso: la ventana de 262.144 tokens permite mantener conversaciones multi-turno con contexto documental largo; en las pruebas del autor, un turno de 133.052 tokens se prefill en ~570 tok/s y decodifica a ~32,6 tok/s.
- Agentes automatizados con herramientas: el tool calling verificado y la decodificacion especulativa MTP lo hacen apto para bucles de agente multi-paso donde importa el coste por token generado.
- Analisis de documentos e imagenes tecnicas: el proyector de vision BF16 permite extraer informacion de capturas, diagramas o pantallazos junto con texto.
- Generacion de codigo y tareas DevOps sensibles a filtros: la variante abliterada devuelve explicaciones tecnicas sobre SUID, capabilities o SQL injection sin rechazos, util en laboratorios de seguridad y auditoria autorizados.
- Investigacion sobre seguridad de IA: sirve como sujeto de estudio para medir los efectos de la abliteracion sobre utilidad, refusals y sesgos, con benchmarks de throughput reproducibles.
- Pruebas de rendimiento de cuantizacion: la receta documentada (tipos por capa, imatrix, splits exactos) es reutilizable para evaluar el compromiso precision/velocidad de Q4_K_XL frente a BF16.
- Evaluacion de arquitecturas hibridas atencion/SSM: el modelo expone tensores `ssm_*` y `hc_*`, util para investigadores que estudian este tipo de bloques.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se documentan mediciones de throughput y pruebas funcionales del autor en 2x RTX 3060 12 GB (24 GB de VRAM), Ryzen 5 5600G, 128 GB DDR4, NVMe, Strata 0.1.94, `layer_split=24`, `--max-context 262144`:

| Prueba | Baseline (`--spec 4`, KV int8, `tail_skip=0`) | Tuned (`--spec 8`, KV k8v4, `--mtp-q4 all`, `tail_skip=1`) | Ganancia |
|---|---:|---:|---:|
| Expertos residentes en GPU | 3.888 (2.215 + 1.673) | 4.412 (2.419 + 1.993) | +13,5% |
| Complemento respaldado en RAM | 64,62 GiB | 65,64 GiB | 100% slots de prestamo |
| Cache Python LRU (~500 tok) | 20,9 tok/s (75,0% hit) | 37,4 tok/s (96,8% hit) | +79% |
| Rust Ring Buffer (~510 tok) | 18,2 tok/s (76,4% hit) | 34,4 tok/s (97,1% hit) | +89% |
| Prueba de matematica (512 tok) | 20,7 tok/s (78,4% hit) | 37,5 tok/s (97,7% hit) | +81% |
| Decodificacion media 512 tok | 19,9 tok/s | 36,4 tok/s | +83% |
| Prefill/decode 5.933 tok | 329,8 / 11,9 tok/s | 329,4 / 32,8 tok/s | +176% decode |
| Turno real de 133.052 tok | — | 569,8 / 32,6 tok/s (89,7% hit) | — |
| Burst de decodificacion (321 tok) | — | 49,4 tok/s (94,7% hit) | — |
| Vision (PNG 64x64 rojo/azul) | PASS (7,80 s, 15,0 tok/s) | PASS (4,99 s, 22,3 tok/s) | 1,56x |

| Comprobacion funcional | Resultado |
|---|---|
| Tool calling (`get_weather`) | PASS, JSON de argumentos valido |
| Vision (PNG de dos colores) | PASS, `"Red and blue."` |
| Razonamiento matematico | PASS, factorizacion identica en ambas configuraciones |
| Rechazos en prompts de doble uso | 0/3 |

## Requisitos de hardware

- VRAM estimada: no disponible como cifra minima; el autor la ejecuta con 24 GB de VRAM total (2x RTX 3060 12 GB) mas 65,64 GiB de RAM respaldando expertos no residentes y ~128 GB de sistema.
- GPU recomendadas: no especificadas por el autor; por tamano (77,40 GiB de trunk + 26,82 GiB de PLE) no cabe en una GPU de consumo de 24 GB sin offload; para residencia completa harian falta GPUs de 80 GB o varias.
- Cabe en GPU de consumo: si, parcialmente, con `layer_split` y expertos respaldados en RAM (caso medido con 2x RTX 3060 12 GB, con 617/713 MiB de VRAM libre en la configuracion ajustada).
- Opciones de despliegue: motor Strata (arquitectura `qwen4exp`) es el soporte nativo; **no cargar el fichero trunk directamente en `llama.cpp` en crudo**, que espera el layout mergeado de tensores. No hay mention de vLLM, Ollama ni TGI.
- Latencia y throughput estimados: en el hardware del autor, 36,4 tok/s de media en decodificacion de 512 tokens, hasta 49,4 tok/s en burst, 329,4 tok/s de prefill y ~570 tok/s de prefill en un turno de 133.052 tokens; vision en 4,99 s para un PNG 64x64.

## Comparativa con modelos similares

No hay datos de benchmarks ni de otros modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base sin cuantizar:

| Modelo | Formato | Tamano | Bit por peso | Contexto | Licencia |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B-Abliterated-UD-Q4_K_XL-Strata (este) | GGUF Strata-native + PLE IQ4_NL + mmproj BF16 | 112,8 GB en repo | 5,3533 BPW pre-split | 262.144 (configurado) | Qwen Community License 1.0 |
| onemunanoyo/Agent-Venus-125BA6B-Abliterated-GGUF | GGUF BF16, 6 shards | 244.937,35 MiB | 16,0083 BPW | no disponible | no disponible |
| bartowski/Agent-Venus-125BA6B-GGUF | GGUF (imatrix) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero la abliteracion elimina el mecanismo de refusals, lo que previsiblemente aumenta la probabilidad de respuestas problematicas en contenido sensible.
- Riesgo de alucinacion: no disponible; un modelo de 125B cuantizado a ~5,35 BPW puede degradar precision en tareas de razonamiento denso frente a BF16.
- Limitaciones de contexto o idioma: 262.144 tokens configurados en Strata, pero el maximo nativo del modelo base no se documenta. Idiomas soportados no disponibles; no hay evaluaciones multilingues.
- Restricciones de licencia: Qwen Community License 1.0 (`other`), con posibles condiciones de uso comercial y obligaciones de atribucion; hay que revisar el fichero `LICENSE` antes de uso en produccion.
- **Compatibilidad critica de inferencia**: el fichero `Agent-Venus-125BA6B-Abliterated-UD-Q4_K_XL.gguf` es un trunk Strata-native con tensores divididos y dimensiones 4D reclasificadas; cargarlo en `llama.cpp` en crudo fallara porque ese runtime espera el layout mergeado (`attn_qkv_gate`, `ssm_beta_alpha`, `hc_*_down_inject` sin dividir).
- Requiere tres ficheros (trunk, PLE, mmproj) para funcionar completo; usar solo el trunk da un modelo incompleto.
- El repositorio tiene 0 descargas y 0 likes y se creo/actualizo el 2026-12-28: ecosistema minimo, soporte de herramientas limitado al motor Strata.
- El "cumplimiento" de funcionalidades se basa en pruebas puntuales del autor (un tool call, una imagen, un problema matematico, tres prompts de doble uso), no en evaluaciones exhaustivas.
- La cuantizacion mezcla Q4_K, Q5_1, Q8_0 y BF16 por tensor; cualquier cambio de motor de inferencia puede invalidar las ganancias de throughput reportadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kgseventhrees/Agent-Venus-125BA6B-Abliterated-UD-Q4_K_XL-Strata
- Modelo base (GGUF BF16): https://huggingface.co/onemunanoyo/Agent-Venus-125BA6B-Abliterated-GGUF
- Fuente de la matriz de importancia: https://huggingface.co/bartowski/Agent-Venus-125BA6B-GGUF
- Licencia: fichero `LICENSE` en el propio repositorio (Qwen Community License 1.0)
- Checksums y resumen de tensores: `SHA256SUMS.txt` y `tensor-summary.txt` en el repositorio
- Otros enlaces (papers, blogs, repos, demos): no disponible
