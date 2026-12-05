# Alextsmail/GLM-5.3-Flash-Dense-EXL3-K6-TensorFold

## Resumen

GLM-5.3-Flash Dense EXL3 K6 TensorFold es un paquete de cuantizacion de precision mixta (EXL3, 5-6 bits por peso) que sustituye las proyecciones densas no pertenecientes a los expertos enrutados del modelo zai-org/GLM-5.3-Flash. Lo publica el usuario Alextsmail como complemento ("add-on") que se superpone sobre Mia-AiLab/GLM-5.3-Flash-EXL3-4bpw-TensorFold, de modo que el runtime TensorFold sirve pesos densos calibrados en K5/K6 en lugar de recurrir a cuantizacion RTN al vuelo (q4/q6/q8).

El paquete no duplica los expertos MoE enrutados: contiene unicamente 316 modulos lineales densos (1.264 tensores, unos 5,45 GiB) extraidos de turboderp/GLM-5.3-Flash-exl3, incluyendo MLP densos de las capas 0-2, expertos compartidos de las capas 3-44, 34 capas de atencion KDA y 11 capas de atencion DSA/MLA, mas el lm_head. El objetivo declarado es recuperar la calidad de BF16/Q8 en las proyecciones densas sin pagar la penalizacion de ancho de banda de q8, en un despliegue sobre 2x NVIDIA DGX Spark (GB10, sm_121, TP=2).

Es relevante ahora porque demuestra que la cuantizacion calibrada de las capas densas de un MoE grande permite servir el modelo en hardware de escritorio de gama alta (DGX Spark) manteniendo NLL indistinguible de BF16 y HumanEval dentro del margen estadistico, con throughput de decodificacion superior al de configuraciones q8. La licencia es MIT y el repositorio pesa 5,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion KDA y DSA/MLA (modelo base GLM-5.3-Flash); este repo es un paquete de pesos densos cuantizados EXL3 |
| Parametros totales | no disponible (solo se documenta el paquete denso: 316 modulos, 1.264 tensores, 5,45 GiB) |
| Parametros activos | no disponible |
| Longitud de contexto | 512K (configuracion servida con pool KV paginado FP8 E4M3 en el despliegue de referencia) |
| Tipos de cuantizacion | EXL3 K5/K6 con codebook `mul1` (315 modulos a 5-6 bpw; lm_head a 6 bpw; media ~5,97 bpw); requiere loader `TF_GLM_DENSE_EXL3` de TensorFold |
| Idiomas soportados | no disponible (la evaluacion cubre dominios en ingles, frances, chino, python, zig, json, legal, medico, matematicas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`dense-exl3-4.05bpw.safetensors`, `dense-exl3-lmhead.safetensors`) |

## Arquitectura y entrenamiento

Este repositorio no entrena un modelo: es un paquete de pesos densos cuantizados extraidos de turboderp/GLM-5.3-Flash-exl3 (rama 4.05bpw, codebook `mul1`, licencia MIT). Cubre las 316 proyecciones lineales no expertas del modelo base GLM-5.3-Flash, que combina capas de atencion KDA (34 capas, con qkv_proj fusionado dividido en q_proj/k_proj/v_proj) y capas de atencion DSA/MLA (11 capas, con q_a/q_b/kv_a_proj_with_mqa/o), ademas de MLP densos en las capas 0-2 y expertos compartidos en las capas 3-44. Los expertos MoE enrutados no se incluyen y se toman del checkpoint base sobre el que se superpone.

La innovacion tecnica es el empaquetado para el loader opt-in `TF_GLM_DENSE_EXL3` de TensorFold (PR upstream #6249), que permite servir pesos densos calibrados EXL3 K5/K6 en lugar de cuantizacion RTN al vuelo, preservando la ejecucion byte-exacta del runtime y la verificacion especulativa. El paquete se puede reconstruir desde turboderp/GLM-5.3-Flash-exl3 mediante lecturas HTTP por rangos de bytes con `tools/dense_exl3_pack.py`, sin descargar el checkpoint completo. Los datos de entrenamiento del modelo base (tokens, composicion, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en dominios tecnicos, narrativos, legales, medicos, historicos e instrucciones, segun la bateria de evaluacion NLL de 12 dominios.
- Generacion de codigo verificada por ejecucion: HumanEval (164 tareas) y tareas de codigo en frances, con thinking off y contenedor aislado sin red.
- Capacidades multilingues parcialmente evidenciadas: evaluacion en ingles, frances y chino (no se documenta la lista completa de idiomas).
- Razonamiento matematico (dominio `math` incluido en la evaluacion NLL).
- Soporte de contexto largo: 512K tokens servidos con pool KV paginado FP8 E4M3 y prueba de recuperacion de 5 agujas (5/5 exacto) a 458,7K tokens.
- Capacidades de agente y multi-turno: no documentadas explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio: no disponible.
- Modo thinking: la evaluacion de codigo se realizo con thinking off; no se detalla el comportamiento con thinking activado.

## Casos de uso

- Despliegue de GLM-5.3-Flash en 2x DGX Spark: el paquete esta calibrado especificamente para GB10 sm_121 con TP=2 sobre ConnectX-7 RoCE, permitiendo servir el modelo con calidad densa cercana a BF16 en hardware de sobremesa de gama alta.
- Sustitucion de cuantizacion RTN en produccion: reemplaza q4/q6/q8 al vuelo por pesos densos calibrados K5/K6, recuperando NLL de nivel BF16/Q8 con menor huella de memoria densa (5,45 GiB) y mayor throughput que q6/q8.
- Generacion de codigo en pipelines automatizados: HumanEval al 95,5% con ejecucion verificada en contenedor aislado y `finish=stop` en 859/860 muestras, adecuado para integracion en CI/CD con validacion por tests.
- Analisis de documentos largos: con 512K de contexto y recuperacion exacta de 5 agujas a 458,7K tokens, sirve para resumir o consultar expedientes, normativa o documentacion tecnica extensa.
- Asistencia tecnica multilingue: cobertura evaluada en ingles, frances y chino, con buen rendimiento en dominios legales y medicos, para atencion al cliente o soporte interno especializado.
- Investigacion en cuantizacion: sirve como referencia reproducible para estudiar el impacto de EXL3 K5/K6 frente a RTN q4/q6/q8 en modelos MoE con capas densas y expertos compartidos.
- Reconstruccion y auditoria de pesos: el script `dense_exl3_pack.py` permite regenerar los tensores densos exactos desde el checkpoint EXL3 original mediante lecturas por rangos, util para verificacion de integridad y auditoria de licencias.

## Benchmarks y rendimiento

NLL emparejada por token frente a baselines de MiaAI (1.051 tokens, 12 dominios):

| Referencia | NLL referencia | NLL de este paquete | Delta NLL +/- SE | Delta PPL |
|---|---:|---:|---:|---:|
| BF16 denso | 1,50609 | 1,50505 | -0,00104 +/- 0,00563 | -0,10% |
| Q8 denso + head | 1,50609 | 1,50505 | -0,00104 +/- 0,00563 | -0,10% |
| Q8 solo head | 1,50659 | 1,50505 | -0,00154 +/- 0,00558 | -0,15% |
| Q6 RTN denso | 1,50565 | 1,50505 | -0,00060 +/- 0,00568 | -0,06% |

Puerta de calidad `quality.py` (4 pasajes + 10 preguntas greedy):

| Configuracion densa | NLL 4 pasajes | Delta vs Q8 | 10 preguntas greedy |
|---|---:|---:|---:|
| Q8 referencia MiaAI | 0,75353 | 0,00000 | 10/10 |
| Este paquete | 0,75513 | +0,00160 | 10/10 |
| Q4 RTN (rechazado por calidad) | 0,80052 | +0,04699 | 9/10 (falla Q7) |

Benchmark de codigo verificado por ejecucion (860 muestras, bootstrap pareado 95% CI):

| Suite | Muestras | Este paquete | Baseline BF16 | Delta (IC 95%) |
|---|---:|---:|---:|---:|
| HumanEval (164 tareas) | 820 | 95,5% | 96,3% | -0,9 pts [-2,0; +0,1] |
| Codigo en frances (8 tareas) | 40 | 100,0% | 100,0% | +0,0 pts [+0,0; +0,0] |
| Combinado (172 tareas) | 860 | 95,7% | 96,5% | -0,8 pts [-1,9; +0,1] |

Throughput en 2x DGX Spark (TP=2 sobre ConnectX-7 RoCE):

| Metrica | Este paquete (exl3-k6, 512K FP8 paginado) | MiaAI 1104 (q8) |
|---|---:|---:|
| Decodificacion estructurada (mediana de 3) | 104,6 tok/s | ~89,7 tok/s |
| Decodificacion prosa EN (mediana de 3) | 54,7 tok/s | ~34,5-39,5 tok/s |
| Decodificacion codigo FR (mediana de 3) | 67,1 tok/s | ~62,0 tok/s |
| Prefill en frio 64K | 1.683 tok/s (38,6 s) | 1.333-1.396 tok/s (76K) |
| Prefill en frio 458,7K (5 agujas) | 1.576 tok/s (298,1 s, 5/5 exacto) | no disponible |

## Requisitos de hardware

- VRAM: el paquete denso ocupa 5,45 GiB; el modelo completo requiere ademas los expertos MoE enrutados del checkpoint base, cuyo tamano no esta disponible en la informacion proporcionada.
- GPU de referencia: 2x NVIDIA DGX Spark (GB10, sm_121) con TP=2 sobre ConnectX-7 RoCE, unica configuracion validada en la model card.
- GPU consumer: no se documenta compatibilidad con RTX 4090 u otras GPU consumer; el loader `TF_GLM_DENSE_EXL3` esta orientado a TensorFold en DGX Spark.
- Opciones de despliegue: TensorFold Zig v1.3.8 o superior con el loader opt-in `TF_GLM_DENSE_EXL3` (PR upstream #6249); vLLM, llama.cpp, Ollama y TGI no estan documentados para este paquete.
- Latencia y throughput: decodificacion de 104,6 tok/s estructurada y 54,7 tok/s en prosa EN; prefill de 1.683 tok/s a 64K y 1.576 tok/s a 458,7K; throughput sostenido agregado de 101,5 tok/s con concurrencia c=4.
- Almacenamiento: 5,8 GB de repositorio; verificacion de integridad con `sha256sum -c SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (EXL3 K6) | 316 modulos densos, 5,45 GiB | 512K (con KV FP8 paginado) | NLL 1,50505; HumanEval 95,5% | MIT | Hugging Face, 0 descargas |
| Mia-AiLab/GLM-5.3-Flash-EXL3-4bpw-TensorFold | checkpoint EXL3 4bpw completo | 512K | referencia q8: NLL 1,50609; HumanEval no disponible | no disponible | Hugging Face |
| turboderp/GLM-5.3-Flash-exl3 | checkpoint EXL3 4.05bpw | no disponible | no disponible | MIT | Hugging Face |
| zai-org/GLM-5.3-Flash | modelo base completo | no disponible | referencia BF16: NLL 1,50609 | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: es un add-on de pesos densos que debe superponerse sobre Mia-AiLab/GLM-5.3-Flash-EXL3-4bpw-TensorFold; no funciona por si solo.
- Requiere el runtime TensorFold con el loader `TF_GLM_DENSE_EXL3` (PR #6249); otros runtimes como vLLM, llama.cpp u Ollama no estan soportados segun la informacion disponible.
- La validacion se limita a 2x DGX Spark (GB10, sm_121, TP=2); el comportamiento en otras GPU o topologias no esta documentado.
- Los benchmarks de calidad usan muestras pequenas (1.051 tokens en NLL, 860 muestras en codigo) y una unica configuracion de decodificacion (thinking off, T=0,7); los intervalos de confianza del benchmark de codigo incluyen el cero, por lo que la equivalencia con BF16 no es concluyente al 95%.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; deben evaluarse sobre el modelo base GLM-5.3-Flash.
- Idiomas: la lista completa de idiomas soportados no esta disponible; la evaluacion cubre solo un subconjunto.
- Licencia MIT declarada para el paquete, pero la licencia del modelo base zai-org/GLM-5.3-Flash y del checkpoint EXL3 de turboderp no se detalla en la informacion disponible; verificar antes de uso comercial.
- Repositorio sin descargas ni likes y creado en diciembre de 2026: madurez y soporte comunitario limitados.
- El repositorio no incluye los expertos MoE enrutados; el consumo total de memoria y el rendimiento final dependen del checkpoint base utilizado.

## Enlaces

- Hugging Face: https://huggingface.co/Alextsmail/GLM-5.3-Flash-Dense-EXL3-K6-TensorFold
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Checkpoint EXL3 de origen: https://huggingface.co/turboderp/GLM-5.3-Flash-exl3
- Checkpoint sobre el que se superpone: https://huggingface.co/Mia-AiLab/GLM-5.3-Flash-EXL3-4bpw-TensorFold
- Runtime TensorFold: https://github.com/ashhart/TensorFold
- PR del loader denso EXL3: https://github.com/ashhart/TensorFold/pull/6249
- Receta de despliegue 2x DGX Spark: https://github.com/Alexbob0/glm53-flash-tensorfold-zig-2x-dgx-spark
- Script de evaluacion NLL pareada: https://github.com/MiaAI-Lab/GLM-5.3-Flash-DGX-Sparks-1104/blob/main/docs/nllpaired.py
