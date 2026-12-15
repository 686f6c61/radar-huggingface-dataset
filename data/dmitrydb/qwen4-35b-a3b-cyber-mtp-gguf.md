# DmitryDB/Qwen4-35B-A3B-Cyber-MTP-GGUF

## Resumen

Qwen4-35B-A3B-Cyber-MTP-GGUF es una colección de cuantizaciones GGUF del modelo Qwen4-35B-A3B-Cyber, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, desarrollado sobre la base Qwen/Qwen4-35B-A3B y afinado por el usuario sergiogmn para tareas de ciberseguridad, red-teaming y reproducción de vulnerabilidades. La variante publicada por DmitryDB restaura la capa de Multi-Token Prediction (MTP) que faltaba en la exportación GGUF original y ofrece pesos calibrados con imatrix en un rango de cuantizaciones que va de IQ2_M a Q6_K, además de una variante MXFP4 para hardware Blackwell.

La relevancia de esta ficha radica en que el modelo incorpora dos innovaciones técnicas poco habituales en el ecosistema GGUF: la capa MTP restaurada en precisión Q8_0/BF16 (que habilita decodificación especulativa nativa con `--spec-type draft-mtp` y `ngram + draft-mtp`), y un proyector de visión BF16 sin modificar que permite entrada image-text-to-text. El modelo soporta inglés, español, chino y ruso, y se distribuye bajo licencia Apache 2.0.

El repositorio tiene un tamaño total de 331,7 GB (suma de todas las cuantizaciones) y acumula 6.444 descargas y 2 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen4exp (MoE con Gated DeltaNet SSM, Hyper-Connections y capa MTP) |
| Parámetros totales | 35B (395.158.784 parámetros en metadatos del Hub) |
| Parámetros activos | ~3B (según la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ2_M, IQ3_XXS, IQ3_XS, IQ3_M, MXFP4_MOE, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K |
| Idiomas soportados | en, es, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file por cuantización) + `mtp-Q8_0` sidecar + `mmproj` BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 bloques de transformador (`block_count = 40` en la exportación original, ampliado a 41 tras restaurar la capa MTP `blk.40.*`), combinando atención estándar con capas de Gated DeltaNet SSM y Hyper-Connections. La capa MTP añade un bloque adicional (`nextn_predict_layers = 1`) que permite decodificación especulativa nativa. El modelo incluye un proyector de visión BF16 (`mmproj`) que habilita la modalidad image-text-to-text.

El afinado Cyber de sergiogmn modificó 84 tensores block-writer en las capas 8 a 35 para reducir el comportamiento de rechazo en prompts técnicos de ciberseguridad, dejando intactas las capas 0-7, 36-39, embeddings, PLE, visión y MTP. La restauración de la capa MTP se realizó a partir del commit oficial `c93e56b887` de Qwen/Qwen4-35B-A3B, convertido vía Unsloth. Las cuantizaciones se calibraron con una imatrix BF16 post-abliteration (`Qwen4-35B-A3B-Cyber-imatrix.gguf`). En cada cuantización, 791 de 912 tensores (atención, SSM, expertos compartidos, Hyper-Connections, embeddings, `lm_head`, `output_hc_*` y los 30 tensores `blk.40.*`) se preservan byte a byte en Q8_0/BF16/F32; solo los 120 tensores de expertos MoE enrutados (`blk.0..39.ffn_(gate|up|down)_exps.weight`) se cuantizan, y la tabla PLE/Engram de 20,5B (`per_layer_token_embd.weight`) se cuantiza a IQ4_NL (11,52 GB) para ejecución con `--lazy-mode auto`.

## Capacidades

- Generación de texto conversacional multi-turno con soporte de contexto largo (longitud exacta no disponible).
- Razonamiento y reproducción de vulnerabilidades en dominios de ciberseguridad y red-teaming, con comportamiento de rechazo reducido intencionadamente en prompts técnicos.
- Capacidad de visión (image-text-to-text) mediante proyector BF16 `mmproj`.
- Decodificación especulativa nativa mediante MTP (`--spec-type draft-mtp`), con tasas de aceptación reportadas del 86-92 %, y soporte adicional de DFlash2 drafter Q8_0 y n-gram.
- Soporte multilingüe en inglés, español, chino y ruso.
- Ejecución en llama.cpp (`llama-cli` / `llama-server -hf`) y frontends locales tipo Unsloth Studio.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Investigación de vulnerabilidades y reproducción de exploits: el modelo está afinado para reducir rechazos en prompts técnicos de ciberseguridad, lo que permite analizar CVE, generar PoCs y estudiar técnicas de ataque en entornos controlados de laboratorio.
- Red-teaming de sistemas propios: puede generar payloads, prompts adversarios y escenarios de ataque para evaluar la robustez de aplicaciones antes de desplegarlas, aprovechando la capa MTP para reducir latencia en sesiones interactivas.
- Análisis de código y auditoría de seguridad: con soporte de tool calling y visión, puede revisar capturas de paneles, diagramas de red o fragmentos de código para identificar configuraciones inseguras.
- Asistencia en operaciones SOC: integrado vía `llama-server` en pipelines de triaje de alertas, con capacidad multilingüe (en, es, zh, ru) para equipos distribuidos.
- Despliegue en hardware de consumo: las cuantizaciones IQ2_M (14,63 GB de VRAM sin PLE) e IQ3_XXS (16,50 GB) permiten ejecutar el modelo en GPUs de 16-24 GB, habilitando prototipado local de asistentes de seguridad.
- Generación de documentación técnica y formación: el modelo puede explicar conceptos de seguridad, redactar guías de hardening y responder preguntas técnicas en varios idiomas.
- Evaluación comparativa de modelos: la colección de cuantizaciones (de IQ2_M a Q6_K) permite medir el impacto de la precisión en tareas de ciberseguridad y visión dentro de un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta tasas de aceptación de la decodificación especulativa MTP del 86-92 %, sin métricas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia (sin PLE, con `--lazy-mode auto`): 14,63 GB (IQ2_M), 16,50 GB (IQ3_XXS), 17,26 GB (IQ3_XS), 18,19 GB (IQ3_M), 21,28 GB (MXFP4_MOE e IQ4_XS), 22,29 GB (IQ4_NL). La tabla de la model card se corta en IQ4_NL; para Q4_K_M, Q5_K_M y Q6_K no se proporcionan cifras de VRAM en la información disponible.
- Tamaño en disco por cuantización: 24,36 GiB (IQ2_M) hasta 31,49 GiB (IQ4_NL); el resto no disponible en el extracto.
- GPU recomendadas según la model card: 16 GB VRAM para IQ2_M; 20-24 GB para IQ3_XXS; 24 GB con contexto largo para IQ3_XS; 24 GB para IQ3_M; Blackwell / RTX 5090 para MXFP4_MOE (FP4 nativo); 24-32 GB para IQ4_NL.
- Cabe en GPU de consumo: sí, en modelos de 16 GB o superiores (RTX 4080, RTX 4090, RTX 5090) con las cuantizaciones bajas.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server -hf`), Unsloth Studio y frontends GGUF locales. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles, salvo la tasa de aceptación MTP del 86-92 % que reduce el número de pasos de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-MTP-GGUF (este) | 35B MoE / ~3B activos | no disponible | Apache 2.0 | GGUF, single-file, MTP restaurado | Afinado Cyber, visión BF16, MTP Q8_0 |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B MoE / ~3B activos | no disponible | Apache 2.0 | Pesos originales y GGUF oficial | Sin afinado Cyber; MTP oficial Dec-7 |
| sergiogmn/Qwen4-35B-A3B-Cyber | 35B MoE / ~3B activos | no disponible | Apache 2.0 | Pesos y GGUF upstream | Afinado Cyber pero GGUF sin capa MTP |
| sergiogmn/Qwen4-35B-A3B-Cyber-GGUF | 35B MoE / ~3B activos | no disponible | Apache 2.0 | GGUF upstream | Exportación sin `blk.40.*`, sin decodificación especulativa MTP |

## Limitaciones y advertencias

- El modelo tiene el comportamiento de rechazo reducido intencionadamente en prompts técnicos de ciberseguridad; no debe exponerse sin filtros a usuarios finales no confiables.
- Riesgo de alucinación en contenido técnico de seguridad: al estar afinado para reproducir exploits y vulnerabilidades, puede generar detalles plausibles pero incorrectos.
- La cuantización agresiva (IQ2_M, IQ3_XXS) degrada la calidad respecto a Q8_0/BF16, especialmente en tareas de razonamiento y visión.
- La tabla PLE/Engram de 20,5B se cuantiza a IQ4_NL y se mantiene en disco/RAM con `--lazy-mode auto`; sin esa opción, el consumo de VRAM aumenta considerablemente.
- La longitud de contexto no está documentada en la información disponible, lo que dificulta planificar despliegues con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el aviso de seguridad del autor recomienda no exponer el modelo sin filtros.
- El repositorio ocupa 331,7 GB en total; descargar la colección completa requiere espacio considerable.
- El modelo solo soporta en, es, zh y ru; otros idiomas pueden degradar la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DmitryDB/Qwen4-35B-A3B-Cyber-MTP-GGUF
- Modelo base Cyber: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- GGUF upstream sin MTP: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF oficial con MTP: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
