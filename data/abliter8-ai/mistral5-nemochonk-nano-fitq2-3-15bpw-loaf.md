# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-loaf

## Resumen
Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-loaf es un checkpoint cuantizado en formato EXL3 (FITQ 2.0, 3,15 bits por peso) del modelo MoE NemoChonk-Nano-95B-A7B-Preview de Mistral, con el fine-tune BreadChonk (`chleba/breadchonk-nano-95b-lora`, rsLoRA, r=32, alpha=64) fusionado en los pesos BF16 antes de la cuantizacion. El checkpoin t base es un modelo hibrido de 40 bloques que combina Mamba-2, atencion dispersa DSA y MoE latente de 512 expertos, con 95.200 millones de parametros totales y unos 6.700 millones activos por token.

Lo distribuye abliter8-ai como un repositorio autonómo con 13 ficheros de pesos (40,69 GiB), safetensors y codigo custom de exllamav3, sin necesidad de cargar el adaptador LoRA en tiempo de ejecucion (`adapter_required: false`). Su relevancia radica en que comprime un modelo multimodal (texto e imagen) con ventana de 1.048.576 tokens en alrededor de 43,55 GB, compatible con GPU de 48 GB y con configuraciones repartidas entre dos GPU de 16 GB.

La ficha se apoya unicamente en la informacion publicada por el autor; los resultados disponibles son mediciones internas (QBench, KLD, tasas de tokens por segundo), no benchmarks estandarizados de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 40 bloques Mamba-2 + DSA (Deep Sparse Attention) + Latent MoE con 512 expertos enrutados y 1 experto compartido (cabeza MTP propia) |
| Parametros totales | 95,2 B (modelo base); checkpoint cuantizado a 3,15 bpw, 43,55 GB |
| Parametros activos | Aproximadamente 6,7 B por token; se seleccionan 10 expertos por token mas 1 compartido |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FITQ 2.0 en 3,15 bpw (fewest-instruction trellis quantisation), formato EXL3 de exllamav3; 30.133 lineales cuantizados |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (enlace a LICENSE.md del modelo base de Mistral) |
| Formato de pesos | safetensors con formato EXL3 (exllamav3) y codigo custom; repo de 43,7 GB con 34 ficheros y 13 ficheros grandes en Git LFS |

## Arquitectura y entrenamiento
El modelo base, `mistralai/NemoChonk-Nano-95B-A7B-Preview`, es un hibrido de 40 bloques que alterna o combina capas Mamba-2 (modelado de estado con atencion lineal) con atencion dispersa DSA, y sustituye el perceptron denso por un Latent MoE de 512 expertos enrutados, seleccionando 10 por token mas un experto compartido. La cabeza de prediccion multi-token (MTP) del checkpoint original permite el borrador especulativo de 3 tokens sin modelo auxiliar; el autor entrena una cabeza MTP adicional propia, denominada `s125`, que puede borrador hasta 5 tokens, y ofrece aparte un borrador DFlash2 opcional y una copia EXL3 de 8 bits.

Sobre el modelo base, el autor fusiona en BF16 el adaptador `chleba/breadchonk-nano-95b-lora` (rsLoRA, r=32, alpha=64, `use_rslora=true`) en 88 proyecciones BF16 y despues cuantiza a 3,15 bpw con FITQ 2.0. El resultado es un checkpoint EXL3 autonómo con 30.133 lineales cuantizados, KLD medio de 0,02451 y KLD mediana de 0,00364 frente a la referencia; la perplejidad reportada es 1,6059 frente a 1,5688 de referencia. No se detallan en la model card datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) ni las caracteristicas del propio adaptador BreadChonk.

## Capacidades
- Generacion de texto y procesamiento de imagen en entrada (`image-text-to-text`, pipeline multimodal).
- Razonamiento matematico y de conocimiento general medido en QBench (MATH 10/10, MMLU 10/10 sobre 10 tareas).
- Generacion de codigo con resultados parciales (LiveCodeBench 7/10).
- Conversacion multi-turno declarada como tarea principal (`conversational`), sin disparadores de rechazo en las pruebas del autor (0/8).
- Ventana de contexto muy larga (1.048.576 tokens), idonea para documentos extensos y contextos repetitivos.
- Decodificacion especulativa nativa gracias a cabeza MTP propia (hasta 5 tokens) y a la cabeza MTP de Mistral (3 tokens); la decodificacion especulativa es opcional en los motores que la soportan.
- No se documenta soporte de tool calling, uso en agentes ni capacidades de audio en la informacion disponible.

## Casos de uso
- Analisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede ingerir manuales tecnicos, expedientes o expedientes legales completos y responder consultas sin truncado, aunque el coste de memoria crece con la longitud.
- Procesamiento multimodal de documentos tecnicos: admite imagenes junto con texto, lo que permite extraer informacion de diagramas, capturas o escaneos en flujos de revision.
- Generacion asistida de codigo en entornos locales: LCB 7/10 indica un rendimiento moderado; el modelo exige un motor exllamav3 especializado y es mas adecuado como asistente local que como generador en CI/CD.
- Despliegue en laboratorio con GPU de 48 GB: por su tamano (43,55 GB), cabe en una NVIDIA RTX PRO 6000 Blackwell Max-Q (48 GB GDDR7) con el motor exllamav3 y el backend `fitq2-cuda-opt2`, lo que permite inferencia local sin servidor en la nube.
- Configuraciones de dos GPU de 16 GB: el autor reporta una prueba de la variante 1,9bpw-repartida a 9,44/11,45 tok/s entre dos GPU de 16 GB por PCIe; esta arquitectura es util para equipos de trabajo con GPU consumer.
- Investigacion sobre cuantizacion extrema: el checkpoint documenta KLD (0,00364 mediana) y perplejidad frente a la referencia, por lo que sirve como caso de estudio reproducible de FITQ 2.0 a 3,15 bpw sin adaptador en tiempo de ejecucion.
- Ensayos de decodificacion especulativa: la cabeza MTP propia (`s125`) admite pruebas de borrador multi-token sin modelo auxiliar, relevante para optimizar latencia en motores exllamav3.

## Benchmarks y rendimiento

Datos reportados por el autor (QBench, checkpoint 3,15 bpw):

| Metrica | Resultado | Contexto |
|---|---|---|
| MATH | 10/10 | QBench auto-evaluado |
| MMLU | 10/10 | QBench auto-evaluado |
| LiveCodeBench | 7/10 | QBench auto-evaluado |
| IFEval | 2/10 | antes de la correccion del parser; no valido como medida |
| Disparadores de rechazo | 0/8 | uniform 4K, 72,5% (29/40) en la tarea |
| Cierres inesperados | 0 | generacion de 4/4 con sanity check |
| Perplejidad (PPL) | 1,6059 | frente a 1,5688 de referencia |
| KLD medio | 0,02451 | frente a la referencia |
| KLD mediana | 0,00364 | frente a la referencia |
| Rendimiento de kernel | 1.283,0 GB/s en 1x5070 Ti | backend `opt2`; Spark GB10: 495,9 GB/s, sin spills |
| Throughput | 9,44 / 11,45 tok/s | variante 1,9bpw-loaf dividida en dos GPU de 16 GB |

No se han publicado resultados de benchmarks estandarizados de terceros (por ejemplo, evaluaciones externas de MMLU, HumanEval o GSM8K a 5-shots) en la informacion disponible; los valores anteriores son mediciones internas del autor y no comparables directamente con cifras publicas convencionales.

## Requisitos de hardware
- VRAM estimada: 43,55 GB para los pesos a 3,15 bpw en BF16 de calculo (mas memoria de activacion y cache KV); el checkpoint del repositorio ocupa 40,69 GiB en disco, 43,7 GB totales con metadatos.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (48 GB GDDR7), unica configuracion con ejecucion registrada por el autor (`exllamav3-b12x-fitq2-cuda-opt2`, Linux x86_64).
- Compatibilidad con GPU consumer: una RTX 4090 (24 GB) no tiene VRAM suficiente para el checkpoint a 3,15 bpw; el autor demuestra una configuracion repartida entre dos GPU de 16 GB (por ejemplo, dos RTX 5070 Ti) para una variante mas agresiva de 1,9 bpw, con 9,44/11,45 tok/s.
- Motores de despliegue: exllamav3 (obligatorio, con codigo custom y backend `fitq2-cuda-opt2`), exllamav3 para EXL3; no se documenta soporte en vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 1.283,0 GB/s de ancho de banda efectivo del kernel en una 5070 Ti; 495,9 GB/s en Spark GB10; 9,44/11,45 tok/s en la configuracion dual de 16 GB a 1,9 bpw.
- Plataforma: probado en Linux x86_64; hardware distinto al listado es "no probado, no no soportado", segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-loaf | 95,2 B totales / ~6,7 B activos | 1.048.576 | QBench interno: MATH 10/10, MMLU 10/10, LCB 7/10, KLD med. 0,00364 | mistral-5-ecosystem-open-weight-license | EXL3 (safetensors) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2 B totales / ~6,7 B activos | 1.048.576 | Referencia de perplejidad (1,5688) | Mistral (misma licencia) | safetensors BF16 |
| abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw | 95,2 B totales / ~6,7 B activos | 1.048.576 | Copia EXL3 a 8 bpw, version menor del borrador DFlash2 | Mistral (misma licencia) | EXL3 |
| abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-loaf - variante plana 3,15 bpw | 95,2 B totales / ~6,7 B activos | 1.048.576 | Igual a este sin el fine-tune BreadChonk | Mistral (misma licencia) | EXL3 |

No hay comparables de terceros con datos publicos en la informacion disponible; las comparaciones se limitan a los checkpoints de la misma familia.

## Limitaciones y advertencias
- Datos de evaluacion solo del autor: no hay benchmarks externos; los resultados de QBench (MATH, MMLU, LCB, IFEval) son internos y el propio IFEval 2/10 se declara invalido tras una correccion de parser.
- Motor muy especifico: requiere exllamav3 con codigo custom (`custom_code`) y el backend `fitq2-cuda-opt2`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que reduce la portabilidad a otros stacks.
- Dependencia de hardware concreto: la unica ejecucion registrada es en una RTX PRO 6000 Max-Q (48 GB); en GPU consumer se necesita reparto entre dos GPU de 16 GB y una cuantizacion mas agresiva, con latencia de solo ~10 tok/s.
- Riesgo de alucinacion: no se aportan medidas de fidelidad ni de tasas de alucinacion; un modelo MoE cuantizado a 3,15 bpw puede degradar tareas de razonamiento fuera de QBench.
- Sesgos: no se documentan analisis de sesgos ni evaluaciones de seguridad; el fine-tune BreadChonk no tiene ficha de datos publica en la informacion disponible.
- Idiomas: la tarjeta no declara el conjunto de idiomas soportados; no se puede asumir rendimiento multilingue fuera del ingles.
- Licencia: `mistral-5-ecosystem-open-weight-license`, cuyas restricciones de uso comercial y redistribucion estan en el LICENSE.md del modelo base; hay que revisarlo antes de distribuir en produccion.
- Etiqueta de cuantizacion: los datos de KLD y PPL son frente a la referencia del mismo autor y procedimiento; no garantizan fidelidad comparable con otras tecnicas de cuantizacion.
- Tarea `conversational` y `image-text-to-text` declaradas, pero no hay documentacion sobre tool calling, agentes ni evaluaciones multimodales; el uso en agentes o pipelines de razonamiento multi-paso no esta verificado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-loaf
- Revision registrada de pesos: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-loaf/tree/16abf93801f2c2326102a80b59b0e97c6b428f19
- Modelo base (Mistral): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/001e8a39c5a0
- Adaptador BreadChonk: https://huggingface.co/chleba/breadchonk-nano-95b-lora
- Licencia (LICENSE.md del modelo base): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Coleccion FITQ2 - Mistral 5 Nano: https://huggingface.co/collections/abliter8-ai/fitq2-mistral-5-nano-6b2e6160fcb7fc2add767397
- Borrador DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Copia EXL3 8bpw del borrador: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Script de entrenamiento MTP (`s125`): https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/aba210c67bb6e5c1f0df42966937c5d2257f412e/scripts/mtp_train_v2.py
- Parametros del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/001e8a39c5a0/params.json
- AGENTS.md del repositorio: https://huggingface.co/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-loaf/-/blob/main/AGENTS.md (enlace relativo indicado en la model card)
