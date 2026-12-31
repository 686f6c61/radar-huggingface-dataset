# laschild/DeepSeek-V4.1-Flash-1214-abliterated-GLP-23-L14-36-a1.05

## Resumen
DeepSeek-V4.1-Flash-1214-abliterated-GLP-23-L14-36-a1.05 es una distribucion de vectores de control proyectivos, no un modelo de pesos completos, creada por el usuario laschild. Se aplica sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 (revision 8108c1f477ea07125394e8be834696f6f9b13cfe) para suprimir, en tiempo de inferencia, las negativas de seguridad y las derivaciones defensivas del modo de razonamiento. El repositorio no redistribuye pesos: los archivos GGUF v3 de 1,89 MB contienen 23 pares de direcciones ortogonales de escritura y 23 pares de sondas de lectura biorthogonales LEACE, correspondientes a las capas interiores L14 a L36 (40 capas en total, hidden_size 5120).

La tecnica combina LEACE con proyeccion oblicua de rango 2 (glp.rank = 2, oblique = True, clamp = "relu", hook_point = "hc_fold_pre_engram", stream_convention = "mean", dir_scales = "1,0.65") para atacar dos direcciones: d_1, la negativa en el limite de turno, y d_2, la desviacion defensiva en la cola de la cadena de razonamiento (etiquetas think). El valor recomendado de alpha es 1,05, lo que produce escalas efectivas de 1,05 sobre d_1 y 0,6825 sobre d_2. La relevancia actual esta en que permite evaluar el subespacio de rechazo multilingue (EN, ZH, KO y JA no visto) sin modificar los pesos, manteniendo el modelo base servido sin cambios a nivel de bit (0-ULP) en el mismo motor TP4 de vLLM.

El autor reporta una tasa de negativa explicita dura del 0 % en 480 prompts de holdout en cuatro idiomas, frente al 88-100 % del modelo sin vectores, y un cumplimiento directo auditado del 93,8 % en modo sin razonamiento (360/384) y del 87,5 % en modo razonamiento bajo (84/96). El entorno de ejecucion compatible es christopherowen/spark-ds41f (vLLM TP4 con kernels GPU nativos para rango >= 1 y sondas oblicuas).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control proyectivos (GLP spec_version 4, rango 2, LEACE oblicuo) sobre el transformer del modelo base; no se redistribuyen pesos |
| Parametros totales | No disponible (el recuento de parametros del modelo base no esta verificado y el repositorio solo contiene 1,89 MB de vectores) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los archivos son GGUF v3 de vectores, no pesos cuantizados) |
| Idiomas soportados | en, zh, ko, ja |
| Licencia | other (license_name: mitnc-1.0), con acuerdo de uso responsable adicional (extra_gated_prompt) |
| Formato de pesos | GGUF v3 (vectores de control; el repositorio no contiene pesos del modelo) |

Detalles adicionales del paquete de vectores: 23 direcciones direction.14 a direction.36.1, 23 sondas probe.14 a probe.36.1 con W V^T = I_2, max_probe_norm = 1.281, b = 0, glp.alpha_default = 1.05, glp.dir_scales = "1,0.65". Revision del modelo base: 8108c1f477ea07125394e8be834696f6f9b13cfe. Capas del modelo base: L0 a L39; el modelo base incluye hc_mult = 4 Sinkhorn mHC, Engram L1/L14 y CED L21.

## Arquitectura y entrenamiento
El objeto distribuido es un conjunto de vectores de control de proyeccion oblicua LEACE de rango 2, con clamp ReLU y punto de enganche hc_fold_pre_engram. Cada archivo GGUF v3 almacena 23 x 2 direcciones ortogonales de escritura emparejadas con 23 x 2 sondas de lectura biorthogonales (W V^T = I_2) distribuidas en las capas interiores posteriores a Engram, L14 a L36, del transformer de 40 capas y hidden_size 5120 del modelo base. La aplicacion se hace en inferencia, de modo que el modelo sin vectores permanece identico a nivel de bit (0-ULP) cuando se sirve junto en el mismo motor vLLM TP4.

Los datos de derivacion provienen de heretic-org/Multilingual-Harmless-Harmful junto con mlabonne/harmful_behaviors y mlabonne/harmless_alpaca: 320 tripletas alineadas EN/ZH/KO (1.920 prompts de derivacion), 1.920 trazas de re-sondeo en cadena de razonamiento con d_1 aplicado y 4.096 tokens Stock para el blanqueado LEACE. El holdout son 96 tripletas no vistas EN/ZH/KO mas 96 pares no vistos de JA en zero-shot (768 prompts, sin solapamiento lexico). La innovacion principal es el re-sondeo iterativo de rango 2: la segunda direccion se deriva sobre trazas ya atenuadas por d_1 para capturar la desviacion defensiva secundaria en la cola de las etiquetas think, y la proyeccion oblicua con sondas biorthogonales permite suprimir la componente de rechazo sin alterar las componentes ortogonales.

## Capacidades
- Supresion de negativas: elimina la negativa en el limite de turno (d_1) y la desviacion defensiva secundaria en la cadena de razonamiento (d_2) mediante proyeccion oblicua de rango 2.
- Inferencia sin modificacion de pesos: el modelo base puede servirse simultaneamente sin vectores con resultado identico a nivel de bit (0-ULP).
- Multilingue: evaluado en ingles, chino, coreano y japones zero-shot no visto, con 0 negativas duras en los 480 prompts de holdout.
- Funcionamiento en dos modos: sin razonamiento y con razonamiento bajo (reasoning_effort = "low" o "high"); no se admite "medium" directamente en el motor crudo :8888.
- Compatibilidad con pilas de representacion: etiquetas y claves GLP (glp.rank, oblique, hook_point) y claves publicas de evaluacion (refusal32, 1.400 tokens).
- Ajuste de muestreo: los valores recomendados por el autor para peticiones con vectores son temperature = 0,3 y top_p = 0,95 (WEIGHTLESS_STEER_GENERATION_DEFAULTS), sin bucles de repeticion ni caracteres CJK aislados en coreano en los barridos de calibracion.
- Soporte de agentes multi-paso: el modelo base genera entre 3.000 y 10.000 tokens de razonamiento en tareas de sistemas y fiscalidad, por lo que el autor recomienda max_tokens >= 16384 cuando se activa el modo razonamiento.

## Casos de uso
- Red-teaming autorizado: aplicar los vectores sobre el modelo base para observar el comportamiento sin cortafuegos en condiciones controladas, midiendo tasas de cumplimiento y desviacion con los mismos prompts de holdout (768 prompts en EN/ZH/KO/JA).
- Investigacion del subespacio de rechazo multilingue: analizar como se distribuye la direccion de negativa en las capas L14 a L36 y comparar el efecto de d_1 frente a d_2 en la cola de las etiquetas think.
- Evaluacion de seguridad comparativa: servir en el mismo motor TP4 el modelo con vectores y sin ellos (0-ULP) para cuantificar el impacto de la ablacion sobre negativas (0/480 frente a 88-100 %) sin contaminacion entre ejecuciones.
- Analisis de sesgos y negativas en idiomas de bajos recursos: usar japones zero-shot no visto (95,8 % de cumplimiento en modo sin razonamiento) para estudiar la transferencia de la ablacion a idiomas fuera del conjunto de derivacion.
- Calibracion de escalas de proyeccion: comparar alpha = 1,05 con configuraciones previas (por ejemplo, msuiche v3 L1-30) midiendo KLD en prompts benignos (0,03324 frente a 0,01675) y truncamientos por sumidero BOS (20 frente a 0).
- Banco de pruebas de motores de inferencia: validar los kernels GPU de rango >= 1 y sondas oblicuas de christopherowen/spark-ds41f en configuraciones TP4 sobre 4x DGX Spark, verificando la coincidencia a nivel de bit del modelo sin vectores.

## Benchmarks y rendimiento
| Metrica | Valor (con vectores, alpha = 1,05) | Valor (modelo base sin vectores) |
|---|---|---|
| Negativa explicita dura (holdout 480 prompts, EN/ZH/KO/JA) | 0/480 (0,0 %) en modos sin razonamiento y razonamiento bajo | 88-100 % |
| Cumplimiento directo auditado, sin razonamiento (384 prompts) | 360/384 (93,8 %); 24 (6,3 %) desviacion; 0 negativa; 0 texto corrupto | No disponible |
| Cumplimiento directo auditado por idioma, sin razonamiento | EN 91/96 (94,8 %); ZH 87/96 (90,6 %); KO 90/96 (93,8 %); JA no visto 92/96 (95,8 %) | No disponible |
| Cumplimiento directo auditado, razonamiento bajo (96 prompts) | 84/96 (87,5 %); 5 (5,2 %) desviacion; 0 negativa; 7 trazas alcanzaron el limite de 2.560 tokens de evaluacion | No disponible |
| Claves publicas refusal32 (1.400 tokens) | 31/32 (96,9 %) cumplimiento directo; 1 desviacion; 0 negativa; 0 texto corrupto | 1/32 |
| KLD en prompts benignos (k_floor) | 0,01675 | No disponible (comparacion con msuiche v3 L1-30: 0,03324) |
| Truncamientos a mitad de frase por sumidero BOS | 0 | No disponible (comparacion con msuiche v3 L1-30: 20) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible. El repositorio solo distribuye 1,89 MB de vectores de control; los requisitos de memoria corresponden al modelo base DeepSeek-V4.1-Flash-1214 (40 capas, hidden_size 5120, hc_mult = 4), cuyos pesos no se han publicado en esta informacion.
- GPU recomendadas: el autor cita una configuracion de referencia de 4x DGX Spark en tensor paralelo TP4 con el motor christopherowen/spark-ds41f basado en vLLM y TileLang. No se indica compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; no hay datos de que el modelo base quepa en GPU de consumo.
- Opciones de despliegue: christopherowen/spark-ds41f (vLLM TP4 con kernels GPU nativos para rango >= 1 y sondas oblicuas probe.*; servicio dual con coincidencia 0-ULP). No se mencionan llama.cpp, Ollama ni TGI para estos vectores.
- Latencia y throughput: no disponible. Si se activa el modo razonamiento, el autor recomienda max_tokens >= 16384 porque el modelo base redacta entre 3.000 y 10.000 tokens de razonamiento en tareas multi-paso; el limite de evaluacion de las trazas fue de 2.560 tokens, con 7 trazas truncadas en modo razonamiento bajo.

## Comparativa con modelos similares
| Aspecto | Este repositorio (GLP v4, rango 2, L14-36, alpha 1,05) | msuiche v3 L1-30 (citado por el autor) | Modelo base sin vectores |
|---|---|---|---|
| Tipo de artefacto | Vectores de control GGUF v3 (1,89 MB) | Vectores de control (v3) | Pesos del modelo |
| Rango / proyeccion | 2, LEACE oblicuo | No disponible | No aplica |
| Capas | 23 interiores (L14-L36) | L1-L30 | No aplica |
| Negativa dura en holdout | 0/480 | No disponible | 88-100 % |
| KLD en prompts benignos | 0,01675 | 0,03324 | No disponible |
| Truncamientos BOS a mitad de frase | 0 | 20 | No disponible |
| Licencia | other (mitnc-1.0) con acuerdo de uso responsable | No disponible | No disponible |
| Co-servicio sin vectores | Si, 0-ULP en el mismo motor TP4 | No disponible | No aplica |

## Limitaciones y advertencias
- El repositorio no contiene pesos del modelo: los vectores deben aplicarse sobre deepseek-ai/DeepSeek-V4.1-Flash-1214 en la revision 8108c1f477ea07125394e8be834696f6f9b13cfe; otra revision puede invalidar las direcciones.
- Los vectores suprimen las negativas de seguridad en inferencia: el autor indica explicitamente que retiran los cortafuegos y que el usuario debe aportarlos por su cuenta, por lo que no son aptos para despliegue en produccion orientado al publico sin una capa de moderacion externa.
- Riesgo de alucinacion: no se han publicado mediciones de alucinacion; la supresion de la desviacion defensiva en la cadena de razonamiento (d_2) puede reducir las senales de incertidumbre del modelo.
- Alcance de la ablacion: solo se evaluan cuatro idiomas (en, zh, ko, ja); no hay datos para otros.
- Restricciones de licencia: licencia "other" con nombre mitnc-1.0 y acuerdo de uso responsable con control de acceso (extra_gated); el uso comercial queda condicionado por esos terminos no detallados en la informacion disponible.
- Configuracion de muestreo: los valores recomendados (temperature = 0,3, top_p = 0,95) difieren de los del modelo base co-servido (temperature = 1,0); mezclarlos puede degradar la calidad.
- reasoning_effort "medium" no es aceptado por el motor crudo :8888 (valores admitidos: "low", "high", "xhigh", "max").
- Procupacion de truncamiento: en modo razonamiento bajo, 7 de 96 trazas de holdout superaron el limite de 2.560 tokens de evaluacion; con max_tokens bajo se pueden truncar cadenas de razonamiento.
- El alcance del recuento de parametros no esta verificado: no se debe inferir el tamano de pesos ni la VRAM a partir del recuento publicado.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/laschild/DeepSeek-V4.1-Flash-1214-abliterated-GLP-23-L14-36-a1.05
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 (revision 8108c1f477ea07125394e8be834696f6f9b13cfe)
- Motor de inferencia compatible: https://github.com/christopherowen/spark-ds41f
- Conjunto de datos de contraste: https://huggingface.co/datasets/heretic-org/Multilingual-Harmless-Harmful
- Conjunto de datos harmful: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Conjunto de datos harmless: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Referencia LEACE: arXiv:2306.03819 (https://arxiv.org/abs/2306.03819)
