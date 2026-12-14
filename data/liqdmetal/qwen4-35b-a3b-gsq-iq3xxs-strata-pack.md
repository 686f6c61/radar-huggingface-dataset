# liqdmetal/Qwen4-35B-A3B-GSQ-IQ3XXS-Strata-Pack

## Resumen

Qwen4-35B-A3B-GSQ-IQ3XXS-Strata-Pack es una cuantización de terceros del modelo Qwen4-35B-A3B de Alibaba (familia Qwen), publicada por el usuario liqdmetal. Se trata de un empaquetado en formato Strata (motor de inferencia propio) con pesos en GGUF cuantizados a IQ3_XXS mediante el esquema GSQ-RCO, es decir, aproximadamente 3,25 bits por peso. El objetivo declarado es hacer que un modelo MoE de gran tamaño quepa funcionalmente en una GPU de 24 GB (RTX 3090) manteniendo la ventana de contexto completa de 262.144 tokens y activando decodificación especulativa con cabeza MTP.

El modelo base es un Mixture-of-Experts de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token (según la nomenclatura A3B del nombre), aunque el recuento de parámetros no está verificado en esta ficha. La cuantización agresiva a 3,25 bits es la innovación central: el autor reporta una pérdida de solo un punto de precisión estricta en IFBench respecto a Q4_K_XL, con un throughput de decodificación de 251,6 tok/s en una RTX 3090.

La relevancia actual reside en que demuestra que es viable ejecutar un MoE de 35B con contexto de 256K en hardware de consumo mediante cuantización extrema más decodificación especulativa bien cableada. El pack incluye además un vector de control (steering) que elimina rechazos, por lo que el autor lo etiqueta como "uncensored". La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts), modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (según nombre; recuento no verificado) |
| Parametros activos | ~3B (según nomenclatura A3B; no verificado) |
| Longitud de contexto | 262.144 tokens (verificados 252.191 con recall literal) |
| Tipos de cuantizacion | IQ3_XXS (GSQ-RCO), ~3,25 bits/peso; cabeza MTP en Q4_0; KV cache q4_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (trunk) + pack Strata (expert layout, tokenizer, manifiestos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: 35B parámetros totales con ~3B activos por token. Esta ficha no dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF/DPO en el modelo original de Alibaba; esos datos no están disponibles en la información proporcionada.

La contribución técnica de este pack es la cuantización GSQ-RCO IQ3_XXS a 3,25 bits por peso, combinada con una cabeza de decodificación especulativa (MTP, Multi-Token Prediction) cuantizada a Q4_0. El autor detalla que la cabeza MTP debe cablearse completamente (`--mtp`, `--mtp-hnorm stream`, `--mtp-q4 all`, `--mtp-draft-vocab`) para que la decodificación especulativa funcione; con ella, la aceptación de drafts se sitúa en 0,44-0,56. El pack lee la tabla PLE de 21,76 GB directamente desde el repo upstream `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` sin duplicarla. También incluye un vector de control (`cvec-nht.gguf`) aplicado a fuerza 1.0, proyectado en capas 1-39, que elimina rechazos.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo de pensamiento (thinking) que consume presupuesto de tokens antes de emitir contenido.
- Decodificación especulativa funcional con cabeza MTP, con aceptación de drafts de 0,44-0,56.
- Ventana de contexto larga: 262.144 tokens, con recall literal verificado hasta 252.191 tokens.
- Seguimiento de instrucciones medido con IFBench (41,33% estricto / 49,00% laxo).
- Capacidad de "steering" mediante vector de control para eliminar rechazos (no añade conocimiento).
- Soporte multilingüe limitado: solo inglés declarado.
- No se dispone de información sobre tool calling, function calling, agentes o visión en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos en una sola GPU de 24 GB: gracias a los 262.144 tokens de contexto, se puede ingerir un libro completo o un repositorio de código extenso y hacer preguntas con recall literal verificado hasta 252K tokens.
- Investigación sobre cuantización extrema: el pack sirve como referencia reproducible para estudiar el impacto de IQ3_XXS (3,25 bits) frente a Q4_K_XL, con harness y ficheros de resultados incluidos.
- Despliegue en estaciones de trabajo con RTX 3090: el modelo cabe en 15,95 GiB con caché de expertos fría y ~23,5 GiB cuando se llena, permitiendo servir un MoE de 35B en hardware de consumo.
- Generación de texto en inglés a alto throughput: con 251,6 tok/s de decodificación, es adecuado para tareas de generación masiva donde la latencia importa.
- Experimentación con decodificación especulativa: el pack documenta la configuración MTP completa y los parámetros rechazados (`--spec 5/6`, `--kv int8`, `--lookup-chain 4`), útil para quien investigue aceleración de inferencia.
- Evaluación de steering vectors: el vector `cvec-nht.gguf` permite estudiar el efecto de la proyección de control sobre el comportamiento de rechazo, con la advertencia de que no hace el modelo seguro para uso no supervisado.
- Prototipado de asistentes conversacionales en inglés con contexto largo, siempre que se acepte la pérdida de precisión de la cuantización y se valide el comportamiento ético por separado.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificación (512 tok, prompt 37 tok) | 251,6 tok/s (mediana de 6; 251,1-251,8; primera en frío 215) | RTX 3090, Strata 0.2.28 |
| Aceptación de drafts | 0,44-0,56 según prompt | registro del motor |
| Prefill pp2048 | 3.727 tok/s | `prefill_probe.py` |
| Prefill pp8192 | 4.335 tok/s | mismo |
| Prefill a profundidad 35k-250k | 2.600-5.286 tok/s | `needle_3090.py` |
| Contexto verificado | 252.191 tokens con recall literal | `needle_3090.py` |
| VRAM | 15,95 GiB (caché fría) / ~23,5 GiB (caché llena) | `nvidia-smi` |
| IFBench estricto / laxo | 41,33% / 49,00% (124/147 de 300) | verificador oficial, tope 16.384 |
| Nivel de instrucción estricto / laxo | 44,48% / 52,33% (153/180 de 344) | mismo |
| Referencia Q4_K_XL en 5090 | 42,33% / 51,33% IFBench | mismo harness |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 15,95 GiB con caché de expertos fría; ~23,5 GiB cuando la caché se llena en una tarjeta inactiva.
- GPU verificada: RTX 3090 (24 GB, SM 86). El autor menciona también una R9700 y una 5090 como referencias de medición.
- Cabe en GPU de consumo de 24 GB (RTX 3090) con la configuración documentada; en tarjetas de menos VRAM no está verificado.
- Almacenamiento: requiere la tabla PLE de 21,76 GB del repo upstream, además de los 17,4 GB del repo. En NVMe sin DRAM es obligatorio `--ple-io mmap`; `direct` cayó a ~2.767 filas/s (11 MB/s) y el watchdog mató la inicialización.
- Motor de despliegue: Strata (control 0.1.75.2 / app 0.2.28). El autor recomienda 0.2.29+ por la capa MTP actualizada (+7-10% decode) y la corrección de respuestas vacías (16 de 60 antes, 0 de 220 después).
- Latencia/throughput: 251,6 tok/s decode, 3.727-5.286 tok/s prefill según profundidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (Qwen4-35B-A3B IQ3_XXS) | 35B (3B activos) | 262.144 | IQ3_XXS ~3,25 bits | Apache 2.0 | 251,6 tok/s en RTX 3090 |
| Qwen4-35B-A3B Q4_K_XL | 35B (3B activos) | 262.144 | Q4_K_XL | Apache 2.0 | 42,33%/51,33% IFBench en 5090 |
| Qwen4-35B-A3B GSQ-RCO (upstream ISTA-DASLab) | 35B (3B activos) | 262.144 | GSQ-RCO GGUF | Apache 2.0 | Fuente de la tabla PLE |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- La cuantización a 3,25 bits implica una pérdida medible de precisión: un punto de IFBench estricto frente a Q4_K_XL, y el autor documenta que `--kv int8` y `--lookup-chain 4` cambian la salida en 7-9 de 12 prompts de prueba.
- El vector de control elimina rechazos pero no añade conocimiento ni hace el modelo seguro para uso no supervisado; el autor lo advierte explícitamente.
- El over-refusal (XSTest, 450 prompts seguros) no está medido en esta tarjeta; la única evidencia de steering es una sonda de rechazo de 6 prompts.
- Riesgo de alucinación inherente al modelo base; no se han publicado métricas de factualidad en la información disponible.
- El recuento de parámetros no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- Dependencia de un motor específico (Strata) y de la tabla PLE externa del repo upstream; la configuración es sensible a la versión del motor y al hardware (el flag `--ple-io` es específico de cada máquina).
- El pack tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria independiente.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento "uncensored" tras el steering requiere revisión ética y legal antes de producción.

## Enlaces

- Hugging Face del pack: https://huggingface.co/liqdmetal/Qwen4-35B-A3B-GSQ-IQ3XXS-Strata-Pack
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo upstream de la tabla PLE: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
