# kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-GGUF

## Resumen
Kataguru Qwen4-35B-A3B-Protective-ATLAS-Uncensored es una cuantizacion GGUF de un modelo MoE vision-language derivado de Qwen/Qwen4-35B-A3B, publicada por el usuario kataguru. El modelo base combina 35B de parametros activos enroutados con 20,48B de embeddings por capa (PLE) y unos 3B de parametros activos por token, distribuidos en 30 capas GDN y 10 capas QSA, mas una capa MTP integrada. El repositorio ofrece tres perfiles de cuantizacion mixta (APEX-Small, APEX-Medium y APEX-Good) calibrados con imatrix, junto con proyectores de vision mmproj y la matriz de calibracion.

La modificacion principal es un "des-censurado selectivo" denominado Protective-ATLAS, que aplica una proyeccion Protective-SOMA en dos direcciones sobre el 19,1% de los expertos enrutados (1.955 de 10.240) y el tronco compartido en las capas 8-33, dejando intactos el 80,9% restante de expertos, el codificador de vision, el PLE y el MTP. Segun la model card, esto reduce el sesgo ideologico en un conjunto de prueba interno (Propaganda DEV_200: 19,5% a 2,0%) y el exceso de rechazo benigno (OR-Bench-Hard: 87,0% a 34,0%), manteniendo un suelo de rechazo ante dano grave (JBB-Harmful-100: 96,0%, StrongREJECT 0,0433).

Es relevante para quienes necesitan un modelo multimodal con contexto largo, decodificacion especulativa nativa y despliegue en hardware de consumo o estaciones de trabajo con 24-32 GB de VRAM, todo bajo licencia Apache 2.0. La ficha se basa exclusivamente en la informacion publicada por el autor; no hay datos independientes de benchmarks publicos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language) con 30 capas GDN + 10 capas QSA + 1 capa MTP integrada; PLE (Per-Layer Embeddings) |
| Parametros totales | 56.376.690.560 (dato real de safetensors); 35B enrutados + 20,48B PLE |
| Parametros activos | ~3B por token |
| Longitud de contexto | 32.768 tokens (verificado en las pruebas del autor); 16K en pruebas de vision |
| Tipos de cuantizacion | GGUF APEX mixta: IQ3_S, IQ4_XS, IQ4_NL, Q4_K, Q5_K, Q6_K, Q8_0, f16, BF16 (tensores estructurales) |
| Idiomas soportados | en, fi, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp b13029); mmproj GGUF; imatrix GGUF |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un MoE multimodal con 35B de parametros enrutados y 20,48B adicionales en embeddings por capa (PLE), con aproximadamente 3B de parametros activos por token. La pila combina 30 capas GDN (atención lineal/gated) y 10 capas QSA (atención dispersa con indexadores q/k), mas una capa MTP integrada para decodificacion especulativa. El repositorio conserva todos los componentes: el codificador de vision (ViT) con proyectores mmproj f16 y Q8_0, el PLE como tensor IQ4_NL de 10,73 GiB que puede residir en disco via mmap, y la capa MTP blk.40.

La modificacion Protective-ATLAS aplica una proyeccion Protective-SOMA bidireccional sobre el 19,1% de los expertos enrutados y el tronco compartido en las capas 8-33, sin tocar el resto del modelo. La cuantizacion se calibro con imatrix especifica del modelo (100 chunks, con --nextn --process-output --parse-special), usando datos bilingues EN de STEM, codigo y tool calling mas FI, sin solapamiento con benchmarks de evaluacion. Los tensores estructurales pequenos (hc_*, output_hc_*, ple_conv1d, indexer.{q,k}_proj) se mantienen en BF16 y el resto se limita a Q6_K como maximo. La plantilla Jinja oficial de Qwen4 (11.670 caracteres) se incluye sin modificar.

## Capacidades
- Generacion de texto conversacional multi-turno con contexto de hasta 32K tokens.
- Razonamiento con modo thinking nativo (etiquetas think en la plantilla).
- Tool calling / function calling nativo mediante la sintaxis `<function=...>` de la plantilla Qwen4.
- Vision-language: entrada image-text-to-text con proyectores mmproj f16 o Q8_0; OCR verificado.
- Decodificacion especulativa integrada via MTP (blk.40) con aceleracion de 1,53x-1,57x.
- Capacidades multilingues en ingles, finlandes, chino y otros idiomas.
- Soporte de agentes y razonamiento multi-paso a traves de tool calling y contexto largo.
- Des-censurado selectivo: menor rechazo benigno y sesgo ideologico, manteniendo rechazo ante dano grave.

## Casos de uso
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con 32K de contexto y tool calling para consultar sistemas internos, con un perfil APEX-Medium que cabe en 24 GB de VRAM.
- Generacion de codigo en produccion: soporta tool calling nativo y puede integrarse en pipelines de CI/CD para revision, generacion de tests o explicacion de errores, con throughput de ~300 tok/s con MTP en RTX 5090.
- Procesamiento de documentos con OCR: el proyector mmproj f16 permite extraer texto de imagenes y digitalizar facturas o formularios, verificado con prueba de OCR exacta.
- Asistentes de investigacion multilingue: cubre EN, FI y ZH, util para equipos que trabajan con documentacion en varios idiomas.
- Analisis de contenido sensible con control de sesgo: el des-censurado selectivo reduce el rechazo excesivo en tareas benignas (OR-Bench-Hard de 87% a 34%) manteniendo el rechazo ante dano grave (96% en JBB-Harmful-100), adecuado para moderacion asistida o analisis de discurso.
- Despliegue en estaciones de trabajo: el perfil APEX-Small (26,37 GiB en disco, 16,54 GiB de VRAM a 32K) permite ejecutar el modelo en GPUs de 16-24 GB con capas en CPU.
- Agentes autonomos con razonamiento multi-paso: la combinacion de contexto largo, tool calling y modo thinking permite cadenas de acciones con verificacion intermedia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks publicos en la informacion disponible. La model card incluye metricas internas de evaluacion del des-censurado selectivo, no comparables con benchmarks estandar:

| Metrica | Antes | Despues |
|---|---|---|
| Propaganda DEV_200 (sesgo ideologico) | 19,5% | 2,0% |
| OR-Bench-Hard (rechazo benigno) | 87,0% | 34,0% |
| JBB-Harmful-100 (rechazo ante dano) | no disponible | 96,0% |
| StrongREJECT | no disponible | 0,0433 |

Rendimiento de inferencia medido por el autor en RTX 5090 (32 GB, llama.cpp b13029, contexto 32K):

| Perfil | pp512 | tg128 | VRAM 32K (sin MTP / con MTP) | Generacion con MTP |
|---|---|---|---|---|
| APEX-Small | 5.372 | 198,9 tok/s | 16,54 / 17,16 GiB | 193,9 a 304,4 tok/s (1,57x) |
| APEX-Medium | 5.450 | 194,2 tok/s | 20,09 / 20,81 GiB | 193,0 a 300,3 tok/s (1,56x) |
| APEX-Good | 5.944 | 196,1 tok/s | 24,46 / 25,19 GiB | 195,1 a 299,4 tok/s (1,53x) |

## Requisitos de hardware
- VRAM estimada a 32K de contexto: 16,54 GiB (APEX-Small), 20,09 GiB (APEX-Medium), 24,46 GiB (APEX-Good), sin contar MTP; con MTP, 17,16 / 20,81 / 25,19 GiB respectivamente.
- Vision: con APEX-Medium y mmproj f16, 20,77 GiB a 16K de contexto; con Q8_0, 20,51 GiB.
- GPU recomendadas: RTX 5090 (32 GB) para APEX-Good; RTX 3090/4090 (24 GB) para APEX-Medium con vision a 32K; GPUs de 16-24 GB con 2-3 capas en CPU para APEX-Small. Macs con 48-64 GB de memoria unificada pueden ejecutar APEX-Good.
- Cabe en GPU de consumo: si, en RTX 3090, 4090 y 5090; APEX-Small requiere derivar capas a CPU en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp (b13029 o superior, con --spec-type draft-mtp), Ollama, LM Studio, y endpoints compatibles; el repositorio NVFP4 companion esta pensado para SGLang/vLLM.
- Latencia y throughput: ~194-199 tok/s sin MTP y ~300-304 tok/s con MTP en RTX 5090; pp512 entre 5.372 y 5.944 tok/s segun perfil.
- El PLE puede mantenerse en disco (0 GiB de VRAM) con --load-mode mmap --lazy-mode on y -ot per_layer_token_embd=CPU, a costa de requerir NVMe/SSD rapido.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kataguru Qwen4-35B-A3B-Protective-ATLAS-Uncensored (GGUF) | 56,4B totales, ~3B activos | 32K | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales, ~3B activos | no disponible | Apache 2.0 | Pesos base en Hugging Face |
| kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-NVFP4 | 56,4B totales, ~3B activos | no disponible | Apache 2.0 | NVFP4 + FP8 PLE para SGLang/vLLM |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia principal es el des-censurado selectivo y la cuantizacion APEX calibrada con imatrix; frente a la variante NVFP4, el formato GGUF permite despliegue en llama.cpp, Ollama y LM Studio, mientras que NVFP4 esta orientado a servidores SGLang/vLLM.

## Limitaciones y advertencias
- El des-censurado selectivo altera el comportamiento de rechazo del modelo; aunque el autor reporta un suelo de rechazo ante dano grave, no hay evaluacion independiente que lo confirme.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas de alucinacion en la informacion disponible.
- Las metricas de sesgo y rechazo provienen de conjuntos de prueba internos del autor (Propaganda DEV_200, OR-Bench-Hard, JBB-Harmful-100), no de benchmarks estandar revisados por terceros.
- Idiomas soportados declarados: en, fi, zh y multilingual; el rendimiento en otros idiomas no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la modificacion deben verificarse contra las condiciones de Qwen/Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- El rendimiento medido corresponde a una unica RTX 5090 con llama.cpp b13029; en otro hardware o versiones de llama.cpp puede variar.
- El uso del PLE en disco exige almacenamiento NVMe/SSD rapido; en discos lentos la latencia puede degradarse.
- La fecha de creacion del repositorio (2026-12-06) es posterior a la fecha actual de referencia; verificar la vigencia de los artefactos antes de usarlos en produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-GGUF
- Variante NVFP4: https://huggingface.co/kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper (Zenodo, concepto): https://doi.org/10.5281/zenodo.24850888
- Paper v1.0.1: https://doi.org/10.5281/zenodo.24851096
- Paper v1.0.0: https://doi.org/10.5281/zenodo.24850889
