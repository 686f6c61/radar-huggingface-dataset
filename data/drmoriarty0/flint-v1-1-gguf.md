# DrMoriarty0/flint-v1.1-GGUF

## Resumen

flint-v1.1-GGUF es el repositorio de cuantizaciones GGUF del modelo base RecursiveSI/flint-v1.1, generado por el usuario DrMoriarty0. El autor original del modelo base es RecursiveSI y el empaquetado en formatos cuantizados lo firma DrMoriarty0, con fecha de creacion del repositorio el 30 de diciembre de 2026 y ultima actualizacion el 31 de diciembre de 2026.

El modelo tiene 39.785.287.456 parametros (aproximadamente 39,8 mil millones, 39,8B) segun los metadatos del Hub. El repo ocupa 103,3 GB e incluye una escala de cuantizacion propia denominada mAPEX2, con 15 niveles ("tiers") medidos por divergencia KL (KLD) frente a los logits del modelo en BF16, junto con cuantos estandar de llama.cpp como IQ2_M, IQ3_M, IQ4_XS, Q2_K, Q3_K_M y Q4_K_M.

Es relevante porque documenta de forma cuantitativa la relacion entre tamano del archivo y perdida de calidad (KLD) en cada nivel de cuantizacion, lo que permite elegir la configuracion adecuada segun la VRAM disponible. La etiqueta "imatrix" y el uso de `--tensor-type-file` indican que las cuantizaciones se han calibrado con informacion de importancia por tensor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base no documenta la arquitectura en la informacion disponible; el paquete GGUF incluye capas MTP/NextN segun la model card) |
| Parametros totales | 39.785.287.456 (39,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con mAPEX2 (tiers 7 a 14 sobre escala de 15 pasos) e IQ2_M, IQ3_M, IQ4_XS, Q2_K, Q3_K_M, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix) |

Tamano de los ficheros por cuantizacion:

| Variante | Tamano (GiB) | KLD (vs BF16) |
|---|---:|---:|
| Tier 7 | 18.186 | 1.1027 ± 0.0111 |
| Tier 8 | 15.777 | 1.3216 ± 0.0120 |
| Tier 9 | 13.658 | 1.6379 ± 0.0127 |
| Tier 10 | 11.567 | 2.0237 ± 0.0138 |
| Tier 11 | 10.544 | 2.2205 ± 0.0142 |
| Tier 12 | 9.609 | 2.4860 ± 0.0142 |
| Tier 13 | 8.699 | 3.0842 ± 0.0155 |
| Tier 14 | 8.121 | 3.2628 ± 0.0155 |
| IQ2_M | 12.206 | 7.5494 ± 0.0273 |
| IQ3_M | 16.315 | 3.0190 ± 0.0169 |
| IQ4_XS | 19.860 | 1.2651 ± 0.0113 |
| Q2_K | 13.644 | 4.3286 ± 0.0159 |
| Q3_K_M | 17.789 | 1.6235 ± 0.0136 |
| Q4_K_M | 22.507 | 1.3802 ± 0.0125 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base RecursiveSI/flint-v1.1 (tipo de transformer, atencion, composicion de datos de entrenamiento, volumen de tokens, ni si hubo RLHF/DPO). Si aparece una referencia a capas "MTP/NextN" en la generacion de las cuantizaciones: el eje X del grafico size-kld.png mide el tamano excluyendo esas capas, y las tablas recogen el tamano real del archivo. La presencia de capas MTP/NextN sugiere soporte de decodificacion especulativa multimodal-predictive (multi-token prediction), aunque no se detalla su implementacion.

Lo especifico y documentado de este repositorio es el metodo de cuantizacion: el esquema mAPEX2, que aplica un mix per-tensor sobre una escala de 15 pasos, con el paquete `mapex2` y `llama-quantize` mediante `--tensor-type-file`. Los cuantos estandar se generan con una llamada directa a `llama-quantize` sin receta mapex2. La KLD se midio con `llama-perplexity --kl-divergence` frente a `base_logits.kld`, usando el dataset `combined_all_micro-light.txt`. El autor etiqueta el repositorio como "conversational", lo que indica un modelo afinado para conversacion.

## Capacidades

- Conversacion multi-turno: el repositorio esta etiquetado como "conversational" y su modelizacion apunta a ese uso.
- Generacion de texto general y razonamiento: no cuantificado en benchmarks publicos en la informacion disponible.
- Capacidad de decodificacion con capas MTP/NextN (mencionadas en la model card) orientadas a acelerar la generacion.
- Cuantizacion variable por tensor (mAPEX2) y cuantos estandar de llama.cpp con matrices de importancia (imatrix).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), es decir, exportable a infraestructuras de inferencia compatibles.
- Capacidades especificas (codigo, matematicas, vision, tool calling, agentes, thinking) no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en servidor con VRAM monitorizada: elegir entre Q4_K_M (22,5 GiB, KLD 1,38) o Tier 7 (18,2 GiB, KLD 1,10) segun el presupuesto de memoria, sirviendo un asistente conversacional con calidad controlada y medible.
- Ajuste fino de agresividad de cuantizacion en produccion: usar la tabla KLD para decidir, por ejemplo, un Tier 9 (13,66 GiB, KLD 1,64) en lugar de IQ3_M (16,31 GiB, KLD 3,02), obteniendo menor memoria y menor perdida simultaneamente.
- Evaluacion comparativa de metodos de cuantizacion: emplear los valores KLD medidos contra `base_logits.kld` para comparar mAPEX2 con el esquema estandar de llama.cpp en estudios de compresion de modelos.
- Inferencia local en estaciones de trabajo: con Tier 14 (8,12 GiB) o Tier 13 (8,70 GiB) se puede ejecutar un modelo de 39,8B en una GPU consumer de 24 GB o, con descarga parcial, en equipos con 12-16 GB.
- Servicio conversacional autoalojado: la etiqueta "conversational" y la licencia Apache 2.0 permiten publicar un asistente de chat sobre el propio hardware sin obligaciones de atribucion restrictivas.
- Complemento de repositorio de codigo abierto en entornos de investigacion: al ser GGUF compatible con llama.cpp y Ollama, se puede integrar en pipelines de experimentacion sin infraestructura propietaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) del modelo en la informacion proporcionada. El unico dato cuantitativo de calidad disponible es la divergencia KL de cada cuantizacion frente a los logits del modelo BF16, ya recogida en la tabla de especificaciones.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos; hay que anadir cache KV y overhead): Tier 14 8,12 GiB, Tier 13 8,70 GiB, Tier 12 9,61 GiB, Tier 11 10,54 GiB, Tier 10 11,57 GiB, IQ2_M 12,21 GiB, Tier 9 13,66 GiB, Q2_K 13,64 GiB, Tier 8 15,78 GiB, IQ3_M 16,32 GiB, Q3_K_M 17,79 GiB, Tier 7 18,19 GiB, IQ4_XS 19,86 GiB, Q4_K_M 22,51 GiB.
- El autor advierte que el eje X de su grafico excluye las capas MTP/NextN; para VRAM real hay que considerar el tamano de archivo mostrado en las tablas.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para Q4_K_M y cuantizaciones altas; A100 (40 GB) o RTX 6000 Ada (48 GB) para Tier 7 y IQ4_XS; RTX 4090 (24 GB) para Tier 14 a Q4_K_M siempre que la cache KV quede dentro del margen.
- Cabe en GPU consumer: si, los tiers 13 y 14 (8,1-8,7 GiB) caben en una RTX 4090 de 24 GB con margen amplio e, incluso, en GPUs de 12 GB con contexto limitado; el modelo es de 39,8B y el cuantizado mas pequeno es de 8,12 GiB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, `llama-quantize` y `llama-perplexity` usados por el autor), Ollama y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). La model card no detalla integraciones con vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay en la informacion proporcionada datos de otros modelos de 39,8B para comparar de forma rigurosa. Los propios cuantos de llama.cpp del mismo repo (IQ4_XS, Q4_K_M, IQ3_M, Q2_K) si pueden compararse entre si en tamano y KLD:

| Variante | Tamano (GiB) | KLD | Observacion |
|---|---:|---:|---|
| Tier 7 | 18.186 | 1.1027 | Mejor KLD del repo salvo IQ4_XS |
| IQ4_XS | 19.860 | 1.2651 | Estandar llama.cpp; mayor tamano y mayor KLD que Tier 7 |
| Q4_K_M | 22.507 | 1.3802 | Estandar de referencia; 4,3 GiB mas que Tier 7 |
| Q3_K_M | 17.789 | 1.6235 | Estandar; KLD comparable a Tier 9 |
| IQ3_M | 16.315 | 3.0190 | Estandar; KLD mucho peor que Tier 13 a menor tamano |
| Tier 14 | 8.121 | 3.2628 | Menor tamano del repo, KLD ligeramente superior a IQ3_M |

Con modelos externos de tamano equivalente (por ejemplo, otras familias de 30-40B): no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; se recomienda evaluar antes de uso en produccion.
- Riesgo de alucinacion: no cuantificado; el modelo no expone datos de evaluacion de factualidad ni de calibracion.
- Contexto maximo e idiomas soportados: no disponibles. El repositorio no declara lista de idiomas.
- La cuantizacion introduce perdida medible: las tier 13 y 14 tienen KLD 3,08 y 3,26, y los cuantos agresivos como IQ2_M alcanzan 7,55. Evitar IQ2_M si la calidad es critica.
- Nombres de tiers (7-14) no son cuantos estandar: no existe una equivalencia directa con Q3, Q4, etc.; hay que consultar la tabla de KLD.
- El aviso de la model card sobre que el eje X del grafico no incluye capas MTP/NextN implica que el consumo real de VRAM puede ser superior al estimado en el grafico.
- Licencia Apache 2.0: permite uso comercial sin restriccion de atribucion adicional, pero no implica soporte ni garantia del autor.
- El repositorio tiene 0 descargas y 1 like en el momento de redactar la ficha, por lo que carece de validacion comunitaria.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/DrMoriarty0/flint-v1.1-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
