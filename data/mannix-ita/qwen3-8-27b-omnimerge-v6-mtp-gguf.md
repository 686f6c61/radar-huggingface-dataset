# ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF

## Resumen

Qwen3.8-27B-Omnimerge-v6-MTP-GGUF es la distribucion en formato GGUF del modelo ManniX-ITA/Qwen3.8-27B-Omnimerge-v6, un merge por aritmetica de tareas de tres fine-tunes de Qwen3.6 sobre la base Qwen3.8-27B. Lo publica el usuario independiente ManniX-ITA y su interes principal no esta en el modelo en si, sino en el proceso de cuantizacion: 23 niveles GGUF generados con redondeo consciente de la Hessiana (K-FAC) sobre las proyecciones de atencion y las capas MLP, con la cabeza MTP (multi-token prediction) conservada para decodificacion especulativa.

El modelo base tiene 27.320.697.856 parametros reales (27,78B segun la model card) y es multimodal: la pipeline es image-text-to-text y se publica junto al proyector de vision en F16. La arquitectura declarada es Qwen3.5, lo que implica una mezcla de atencion completa y atencion lineal con estado recurrente (SSM), y la presencia de tensores `blk.64.*` corresponde a la cabeza MTP anadida.

La relevancia practica esta en la trazabilidad: el autor archiva `imatrix.dat` en el repositorio, publica la divergencia KL de cada nivel frente al modelo BF16 y documenta la receta en un repositorio de GitHub. Eso permite elegir un nivel de cuantizacion con una metrica objetiva en lugar de a ciegas, algo poco habitual en publicaciones de GGUF de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer hibrido con atencion completa y atencion lineal/SSM), con cabeza MTP |
| Parametros totales | 27.320.697.856 (27,78B segun model card) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q6_K_L, Q5_K_S, Q5_K_M, Q5_K_L, Q4_K_S, Q4_K_M, Q4_K_L, IQ4_XS, IQ4_NL, Q3_K_S, Q3_K_M, Q3_K_L, Q3_K_XL, IQ3_XXS, IQ3_XS, IQ3_M, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS (QAD) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (proyector de vision en F16 aparte) |

## Arquitectura y entrenamiento

El modelo base es un merge por aritmetica de tareas de tres fine-tunes de Qwen3.6 sobre Qwen3.8-27B, segun la model card. La arquitectura declarada es Qwen3.5, que combina capas de atencion completa con capas de atencion lineal y estado recurrente; la model card menciona explicitamente tensores `ssm_out`, `ssm_alpha` y `ssm_beta`, lo que confirma el componente de espacio de estados. Sobre esa base se conserva la cabeza MTP en `blk.64.*` (866 tensores), que permite decodificacion especulativa nativa.

El trabajo tecnico diferencial de esta publicacion es la cuantizacion. Cada nivel se redondeo con K-FAC, un metodo de redondeo consciente de la Hessiana aplicado tanto a las capas MLP como a todas las proyecciones de atencion (completa y lineal). Los factores K-FAC y la imatrix se recogieron sobre generaciones del propio modelo v6 (receta "on-policy"), no sobre trazas de Gemma, y `imatrix.dat` se archiva en el repositorio para hacer los niveles reproducibles. El nivel IQ2_XXS no es un redondeo sino un estudiante de destilacion consciente de la cuantizacion (QAD): parte del redondeo K-FAC como semilla y entrena cada tensor cuantizado contra el modelo BF16 durante una pasada sobre 6.537 ventanas de 16k tokens (107M tokens). No se documentan en la informacion disponible el volumen total de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, con etiquetas think para razonamiento explicito (la model card lista `reasoning` entre las features).
- Vision e image-text-to-text: acepta imagenes mediante el proyector F16 publicado junto a los pesos.
- Decodificacion especulativa mediante la cabeza MTP conservada, que acelera la generacion al proponer varios tokens por paso.
- Razonamiento multi-paso, segun la feature `reasoning` declarada por el autor.
- Capacidades multilingues: limitadas al ingles segun el campo `language` de la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 24 GB: el nivel Q4_K_M (17,01 GB, KL 0,00420) es el que el autor marca como `:latest` de Ollama y esta pensado explicitamente para tarjetas de 24 GB, lo que permite ejecutar un modelo de 27B multimodal en una RTX 4090.
- Analisis de documentos con imagenes en local: al combinar pipeline image-text-to-text con pesos GGUF, se puede montar un pipeline de extraccion de datos de capturas, formularios o graficos sin enviar imagenes a un servicio externo.
- Servidores de inferencia con presupuesto de VRAM ajustado: el nivel IQ2_XS (9,75 GB, KL 0,06112) es el minimo recomendado por el autor y cabe en GPU de 12 GB, util para prototipos o entornos con una sola tarjeta de gama media.
- Aceleracion de inferencia con decodificacion especulativa: al conservar la cabeza MTP, se puede configurar `llama-server` o `llama.cpp` para usar el modelo como draft y reducir la latencia por token en cargas interactivas.
- Evaluacion y auditoria de tecnicas de cuantizacion: el repositorio incluye `imatrix.dat` y KL por nivel, lo que lo convierte en un banco de pruebas reproducible para comparar redondeo K-FAC frente a `llama-quantize` estandar.
- Asistente conversacional en ingles con contexto largo: util para resumir y consultar documentacion tecnica, siempre que se valide el comportamiento real del merge, ya que no hay benchmarks publicados.
- Fine-tuning o destilacion posterior: la licencia Apache 2.0 y la disponibilidad del nivel F16 permiten usarlo como base o como profesor en pipelines propios.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni similares. Lo unico medido es la divergencia KL de cada nivel de cuantizacion frente al modelo BF16, sobre trafico propio del v6 (211.855 posiciones). Se reproduce a continuacion un subconjunto representativo:

| Nivel | Tamano | KL con `llama-quantize` + imatrix | KL con K-FAC | Reduccion |
|---|---|---|---|---|
| Q8_0 | 29,05 GB | 0,00069 | 0,00063 | −9,3 % |
| Q6_K | 22,43 GB | 0,00129 | 0,00098 | −24,6 % |
| Q5_K_M | 19,64 GB | 0,00218 | 0,00162 | −25,5 % |
| Q4_K_M | 17,01 GB | 0,00611 | 0,00420 | −31,3 % |
| IQ4_XS | 15,54 GB | 0,00755 | 0,00505 | −33,1 % |
| Q3_K_M | 13,71 GB | 0,02658 | 0,01397 | −47,4 % |
| IQ3_M | 12,97 GB | 0,02519 | 0,01700 | −32,5 % |
| IQ2_M | 10,61 GB | 0,07590 | 0,04791 | −36,9 % |
| IQ2_XS | 9,75 GB | 0,09447 | 0,06112 | −35,3 % |
| IQ2_XXS (QAD) | 9,22 GB | 0,11417 | 0,06880 | −39,7 % |

El autor advierte que estas cifras se miden sobre el trafico propio del v6 y que solo deben compararse dentro de la misma tabla. La model card indica ademas que todos los benchmarks del modelo base se midieron sobre el Q6_K de septiembre de 2026, pero no incluye esos resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 9,2 GB (IQ2_XXS) y 29 GB (Q8_0) solo para pesos; anadir entre 2 y 4 GB para contexto KV y el proyector de vision en F16.
- GPU recomendadas: A100 40/80 GB o H100 para F16 y Q8_0; RTX 4090, RTX 3090 o L40S (24 GB) para Q4_K_M y Q5_K_M; RTX 4070 Ti Super, RTX 4080 o A4000 (16 GB) para IQ4_XS y Q4_K_S; RTX 3060 12 GB o RTX 4070 para IQ2_XS.
- Cabe en GPU de consumo: si, desde 12 GB con IQ2_XS y desde 24 GB con Q4_K_M, que es el nivel que el autor recomienda para tarjetas de 24 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (el nivel Q4_K_M es el `:latest`), y cualquier runtime compatible con GGUF y decodificacion especulativa MTP. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles. La cabeza MTP esta pensada para reducir la latencia mediante decodificacion especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Omnimerge-v6-MTP-GGUF | 27,78B | no disponible | Si (vision) | Apache 2.0 | GGUF en HF, 23 niveles |
| ManniX-ITA/Qwen3.8-27B-Omnimerge-v6 (base) | 27,78B | no disponible | Si (vision) | Apache 2.0 | Pesos completos en HF |
| Qwen3.8-27B (modelo original) | 27B aprox. | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y formato de distribucion.

## Limitaciones y advertencias

- Modelo comunitario: es un merge de terceros sobre Qwen3.8-27B, sin validacion oficial de Alibaba ni benchmarks publicados de calidad. El rendimiento real del merge no esta verificado.
- Solo ingles declarado: el campo `language` de la model card indica unicamente `en`; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos generativos y agravado por la ausencia de evaluaciones publicadas; no se debe usar en dominios criticos sin validacion propia.
- Niveles de baja precision: por debajo de Q4, la KL crece de forma marcada (Q3_K_M en 0,01397, IQ2_XS en 0,06112). El autor desaconseja explicitamente Q3_K_XL y Q3_K_L por relaciones tamano/KL desfavorables.
- El nivel IQ2_XXS es un estudiante QAD entrenado sobre generaciones del propio modelo, no un redondeo; puede exhibir sesgos distintos al resto de niveles.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y no se documentan las licencias de los tres fine-tunes de Qwen3.6 usados en el merge, lo que conviene verificar antes de un despliegue comercial.
- Repositorio de 857,7 GB: descargar el conjunto completo es inviable para la mayoria de entornos; hay que seleccionar un unico nivel.
- Sin datos de contexto maximo ni de soporte de tool calling: no se puede planificar un pipeline de agentes sin verificar estas capacidades empiricamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6
- Documentacion de la receta de redondeo K-FAC: https://github.com/mann1x/omk-model-optimizer/blob/omk-main/omk/docs/kfac-rounding.md
