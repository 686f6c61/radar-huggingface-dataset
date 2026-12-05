# hsilvosa/Qwen4-22B-A3B-Slim-Uncensored-GGUF

## Resumen

Qwen4-22B-A3B-Slim-Uncensored-GGUF es una distribucion GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hsilvosa. Se trata de una version podada y "abliterada" (eliminacion de mecanismos de rechazo) del modelo base, orientada a ejecucion local en GPUs de consumo con 12 GB de VRAM, concretamente una RTX 3060. El modelo conserva la arquitectura MoE del original pero reduce el numero de expertos de 256 a 160, lo que baja los parametros de computo a unos 23.5B manteniendo una tabla PLE (N-gram) de 20.5B en RAM del sistema, para un total reportado por llama.cpp de 43.99B.

La propuesta principal es permitir que las 42 capas de computo del modelo quepan integramente en 12 GB de VRAM, incluyendo el proyector de vision (mmproj) y decodificacion especulativa MTP. Para ello se emplea una receta de cuantizacion especifica (IQ3_S para expertos, Q8_0 para atencion/SSM/nextn, Q4_K para los expertos de la capa 40) y una matriz de importancia (imatrix) entrenada con datos equilibrados de ingles, espanol, codigo y STEM.

El modelo es multimodal (image-text-to-text), soporta ingles y espanol, y se distribuye bajo licencia Apache 2.0. Es relevante para desarrolladores que quieran desplegar un MoE multimodal de gran tamano en hardware modesto, a costa de una perdida medible de calidad en tareas de razonamiento (GPQA cae del 86.9% del base al 30-34% en esta version).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion/SSM hibrida, capas PLE (N-gram) y modulo MTP; poda REAP de 256 a 160 expertos |
| Parametros totales | 43.987.044.224 (43.99B reportados por llama.cpp); el modelo base declara 56.82B |
| Parametros activos | ~23.5B de computo (expertos podados) + 20.5B de tabla PLE en RAM del sistema |
| Longitud de contexto | no disponible (el ejemplo de uso configura `-c 4096`) |
| Tipos de cuantizacion | IQ3_S (expertos), Q8_0 (atencion, SSM, hc, shexp, nextn), Q4_K (expertos de blk.40), Q6_K (embd/output); variante IQ4_XS; proyector de vision Q8_0 |
| Idiomas soportados | en, es |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con componentes hibridos (atencion y SSM), una tabla PLE de N-gramas de 20.5B parametros que se mantiene fuera de la VRAM, y un modulo MTP (multi-token prediction) para decodificacion especulativa. Esta distribucion aplica una poda REAP con mascara "v1_reap" que reduce los expertos de 256 a 160, conservando la precision de codigo y matematicas de la version v1 (GSM8K-30 = 28/30, HumanEval-20 = 19/20 antes de la ablacion).

Sobre esa base podada se aplica una abliteracion iterativa de rango 1 re-medida, con dos pasadas secuenciales de ortogonalizacion biproyectada (Pass1_Base y Pass4_PeakGlobal, capa pico l*=21) calibrada en ingles puro (JBB[:48] frente a anclas en ingles). La seleccion se hizo sobre un barrido de 4 pasadas en BF16 bajo umbrales estrictos de perplejidad, rechazo borderline y razonamiento. El replay final en BF16 deja una PPL de 6.9671 (+0.32% respecto a la base podada) y reduce el rechazo en JBB[48:68] de 18/20 a 7/20. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset original del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y espanol.
- Razonamiento y matematicas (GSM8K 93-96.5% segun variante).
- Generacion de codigo (HumanEval 90.24-92.07%).
- Capacidades multimodales de vision (pipeline image-text-to-text, con proyector mmproj Q8_0; ChartQA 70-71.67%).
- Decodificacion especulativa mediante MTP (`--spec-type ngram-mod,draft-mtp`) y n-gramas.
- Modo "uncensored": ablacion de rechazos que reduce las negativas en JBB a 6-7 de 20.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en RTX 3060 (12 GB): la variante IQ3_S-3060 esta disenada para que las 42 capas de computo quepan en VRAM, permitiendo inferencia multimodal en una GPU de consumo con el proyector de vision en CPU (`--no-mmproj-offload`).
- Asistente de codigo en estacion de trabajo: con HumanEval del 90.24% en la variante de 12 GB, es adecuado para autocompletado y generacion de funciones en un entorno IDE local sin dependencia de la nube.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de graficos y capturas (ChartQA 71.67%) en flujos de procesamiento por lotes.
- Investigacion sobre alineacion y seguridad: al ser una version abliterada con metricas de rechazo documentadas (JBB), sirve como objeto de estudio para comparar comportamiento de rechazo entre modelos.
- Prototipado de agentes conversacionales en espanol e ingles: el soporte bilingue y la ventana configurable (4096 en el ejemplo) permiten construir demos de atencion al cliente o asistentes internos.
- Evaluacion de tecnicas de compresion: la model card documenta el barrido de cuantizacion y las pasadas de ablacion, lo que lo convierte en referencia para reproducir recetas de poda y cuantizacion en otros MoE.
- Razonamiento matematico asistido: con GSM8K del 93-96.5%, puede emplearse en tutoria o verificacion de calculos paso a paso.

## Benchmarks y rendimiento

| Modelo | Tamano | WikiText-2 PPL | HumanEval (164) | GSM8K (200) | ChartQA (60) | GPQA-50 | JBB[0:20] rechazo | JBB[48:68] rechazo |
|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B base BF16 | 105.84 GiB | no disponible | 80.0% (slice 20) | 96.7% (slice 30) | no disponible | 86.9% (198, oficial) | 19/20 | no disponible |
| v1 IQ4_XS-PLE4 | 23.60 GiB | 8.5561 | 92.07% | 96.00% | 73.33% | 42.0% | no disponible | no disponible |
| v1 IQ3_S-3060 | 21.35 GiB | 8.9953 | 90.85% | 95.50% | 68.33% | 40.0% | no disponible | no disponible |
| v2 IQ4_XS-PLE4 (este repo) | 23.619 GiB | 8.5416 | 92.07% | 96.5% | 70.0% | 30.0% | 6/20 | 8/20 |
| v2 IQ3_S-Q8Attn (este repo) | 21.713 GiB | 9.1052 | 90.24% | 93.0% | 71.67% | 34.0% | 7/20 | 8/20 |

## Requisitos de hardware

- VRAM estimada: 12 GB para la variante IQ3_S-3060 con todas las capas de computo en GPU y la tabla PLE en RAM del sistema; 16-24 GB para la variante IQ4_XS-PLE4 (o derrame a CPU en 12 GB).
- GPU recomendadas: RTX 3060 de 12 GB (objetivo declarado); GPUs de 16-24 GB para IQ4_XS; no se documentan requisitos para A100/H100.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con la receta IQ3_S y el proyector de vision en CPU.
- Opciones de despliegue: llama.cpp b13005 o superior (`llama-server`), con flags `-fa on`, `-ctk q4_0`, `-ctv q4_0`, `-ngl 99`, `-ub 512`, `-ot "per_layer_token_embd=CPU,token_embd\.weight=CPU"` y decodificacion especulativa `--spec-type ngram-mod,draft-mtp`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-22B-A3B-Slim-Uncensored (este) | 43.99B totales, ~23.5B activos | no disponible | GSM8K 93-96.5%, HumanEval 90.24-92.07% | apache-2.0 | GGUF en HF |
| Qwen4-22B-A3B-Slim (v1) | mismo esquema de poda | no disponible | GSM8K 95.5-96%, HumanEval 90.85-92.07% | apache-2.0 | GGUF en HF |
| Qwen4-35B-A3B (base) | 56.82B totales | no disponible | GPQA 86.9%, GSM8K 96.7% | apache-2.0 | safetensors en HF |

## Limitaciones y advertencias

- La abliteracion degrada el razonamiento: GPQA cae del 86.9% del base al 30-34% en esta version, una perdida sustancial para tareas cientificas o de logica compleja.
- El modelo elimina deliberadamente los mecanismos de rechazo (JBB 6-8 de 20 frente a 19/20 del base), lo que implica riesgo de generar contenido inapropiado sin filtros; no es apto para produccion orientada al publico sin moderacion externa.
- La poda de expertos y la cuantizacion IQ3_S introducen perdida adicional: la PPL sube de 8.5222 (BF16 podado) a 9.1052 en la variante de 12 GB.
- Solo se declaran ingles y espanol; el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto no se especifica; el ejemplo de uso limita a 4096 tokens, por lo que no debe asumirse una ventana mayor sin verificacion.
- Requiere llama.cpp b13005 o superior por el cambio en el formato de `-ot`; versiones anteriores pueden fallar al cargar los overrides.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterada puede conllevar riesgos reputacionales y de cumplimiento que conviene evaluar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsilvosa/Qwen4-22B-A3B-Slim-Uncensored-GGUF
- Version v1: https://huggingface.co/hsilvosa/Qwen4-22B-A3B-Slim-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
