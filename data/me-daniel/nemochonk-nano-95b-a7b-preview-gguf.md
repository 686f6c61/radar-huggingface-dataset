# Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo mixture-of-experts (MoE) con 95.000 millones de parametros totales y 6,7B activos por token, publicado por Mistral en colaboracion con NVIDIA. Este repositorio de Hugging Face, mantenido por el usuario Me-Daniel, distribuye tres cuantizaciones GGUF del modelo base original para su uso en equipos con memoria limitada: Macs de 48 GB y 64 GB, y GPUs de 32 GB y 48 GB.

La relevancia de esta ficha radica en que las cuantizaciones propuestas emplean una mezcla de tipos (DMix) que, segun las mediciones del autor, reduce la divergencia KL respecto al modelo original entre un 51% y un 88% en comparacion con cuantizaciones publicas de tamano similar. El modelo es solo de texto y esta pensado para ejecutarse en llama.cpp (release b13445 o superior).

El modelo base combina capas de atencion con capas recurrentes, lo que permite mantener contextos largos (hasta 128K) con un coste de memoria reducido, ya que solo 8 capas de atencion acumulan cache creciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con capas de atencion y capas recurrentes; 8 capas de atencion con cache creciente y 32 capas recurrentes con estado de tamano fijo |
| Parametros totales | 95.192.439.439 (95B) |
| Parametros activos | 6,7B por token |
| Longitud de contexto | Hasta 128K tokens (segun la model card) |
| Tipos de cuantizacion | GGUF con mezcla de tipos: Q2_K (2,58 bits/peso), IQ3_XXS (3,05 bits/peso), Q3_K_S (3,48 bits/peso); pesos MXFP4 originales conservados en 10 capas de las proyecciones down de expertos en la variante de 41,4 GB |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas; los tests de KL incluyen ingles, chino y codigo) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 95B de parametros totales de los cuales 6,7B se activan por token. La arquitectura combina 8 capas de atencion (que mantienen una cache KV que crece con el contexto) con 32 capas recurrentes que mantienen un estado de tamano fijo, lo que reduce drasticamente el coste de memoria en contextos largos. El modelo fue publicado por Mistral con NVIDIA, y en 10 de sus capas las proyecciones down de expertos conservan los pesos MXFP4 originales de Mistral.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio cuantizado no incluye esos datos, y la ficha se limita a lo reportado en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y de uso general (pipeline text-generation).
- Razonamiento, matematicas y codigo: la model card menciona evaluaciones en GSM8K, IFEval y prompts de matematicas, codigo e instrucciones.
- Soporte de tool calling / function calling: la evaluacion de KL incluye un conjunto de test especifico de "tool calls".
- Capacidades multilingues parciales: los tests de KL cubren ingles, chino y codigo, aunque no se detalla la lista completa de idiomas.
- Modo de razonamiento configurable: la model card menciona "reasoning effort low" en la evaluacion, lo que indica soporte de niveles de esfuerzo de razonamiento.
- Solo texto: la model card indica explicitamente "Text only for now".
- No se mencionan capacidades de vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Ejecucion local en Mac de 48 GB o 64 GB: el modelo puede cargarse con llama.cpp (release b13445 o superior) usando el archivo de 30,7 GB (48 GB Mac) o el de 41,4 GB (64 GB Mac), con contexto de hasta 128K y un rendimiento medido de unos 22 tokens por segundo en un M5 Pro.
- Despliegue en GPU de consumo de 32 GB (RTX 5090): el archivo de 30,7 GB cabe con contexto de 32K, lo que permite ejecutar un MoE de 95B en hardware de escritorio.
- Servidores con GPU de 48 GB o mas (RTX 6000 Ada, RTX PRO 6000, L40S, A6000): el archivo de 41,4 GB permite contexto largo con la menor divergencia KL de las tres variantes.
- Generacion de codigo y asistencia en herramientas de desarrollo: el modelo soporta tool calling y la evaluacion de KL incluye un conjunto especifico de tool calls, lo que lo hace adecuado para integraciones con function calling.
- Razonamiento matematico y resolucion de problemas: la model card reporta evaluaciones en GSM8K sin diferencias apreciables respecto al original en la variante de 36,3 GB.
- Atencion al cliente y conversaciones multi-turno: el contexto de hasta 128K y el bajo coste de memoria de las capas recurrentes permiten mantener conversaciones largas sin agotar la VRAM.
- Experimentacion e investigacion con cuantizaciones MoE: el repositorio documenta metodologia de mezcla de tipos (DMix) y mediciones de divergencia KL, util para quienes estudian tecnicas de cuantizacion.

## Benchmarks y rendimiento

La model card no reporta resultados de benchmarks clasicos (MMLU, HumanEval, etc.) con puntuaciones absolutas, pero si mediciones de divergencia KL respecto al modelo original y comparaciones con cuantizaciones publicas:

| Archivo | Memoria GPU | KL (menor es mejor) | Ratio G frente a cuantizacion de tamano similar |
|---|---|---|---|
| IQ2_XXS (AtomicChat), 28,9 GB | 28,1 GB | 0,580 | - |
| 30,7 GB (este repo) | 29,8 GB | 0,334 | - |
| IQ2_M (AtomicChat), 34,7 GB | 33,8 GB | 1,303 | 30,7 GB: 0,247 (0,226-0,272) |
| 36,3 GB (este repo) | 35,4 GB | 0,143 | - |
| IQ2_M (ggml-org), 37,0 GB | 36,2 GB | 1,223 | 36,3 GB: 0,113 (0,104-0,123) |
| APEX-I-Mini (mudler), 39,5 GB | 39,0 GB | 0,153 | 36,3 GB: 0,928; 41,4 GB: 0,476 |
| 41,4 GB (este repo) | 40,5 GB | 0,0745 | - |
| APEX-I-Compact (mudler), 46,2 GB | 45,7 GB | 0,0645 | 41,4 GB: 1,144 (1,105-1,187) |

Divergencia KL por conjunto de test en texto plano:

| Conjunto de test | 30,7 GB | 36,3 GB | IQ2_M (ggml-org) |
|---|---|---|---|
| English wiki | 0,366 | 0,149 | 1,100 |
| Code | 0,217 | 0,111 | 0,643 |
| Chinese | 0,440 | 0,192 | 1,020 |
| Prose | 0,399 | 0,156 | 1,250 |
| Tool calls | 0,128 | 0,062 | 0,415 |

La model card indica que en GSM8K e IFEval el test no encuentra diferencias entre la variante de 36,3 GB y el modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos en GPU): 29,8 GB (30,7 GB), 35,4 GB (36,3 GB) y 40,5 GB (41,4 GB). La tabla de embeddings (0,9 GB) permanece en RAM del sistema.
- Memoria total con contexto (Mac, Metal): 28,3 GiB a 32K y 29,5 GiB a 128K para el archivo de 30,7 GB (medido en un M5 Pro de 48 GB con flash attention activado y cache F16).
- Memoria total con contexto (CUDA): 31,3 GB a 32K y 32,5 GB a 128K para el archivo de 30,7 GB; 36,9-38,1 GB para el de 36,3 GB; 42,0-43,2 GB para el de 41,4 GB.
- GPU recomendadas: RTX 5090 (32 GB) con el archivo de 30,7 GB a 32K; RTX 6000 Ada, RTX PRO 6000, L40S y A6000 (48 GB o mas) con el archivo de 41,4 GB y contexto largo.
- Macs: 48 GB (M5 Pro u otros) con el archivo de 30,7 GB (y el de 36,3 GB solo si el limite de GPU por defecto es de 36 GiB o se eleva con `sudo sysctl iogpu.wired_limit_mb=<MB>`); 64 GB o mas con el archivo de 41,4 GB.
- Opciones de despliegue: llama.cpp mainline (release b13445 o superior); el repositorio incluye la etiqueta endpoints_compatible.
- Rendimiento medido: aproximadamente 22 tokens por segundo generando en un Mac M5 Pro de 48 GB con el archivo de 30,7 GB.
- No se dispone de datos de throughput en GPU CUDA.

## Comparativa con modelos similares

| Modelo / cuantizacion | Parametros | Contexto | KL frente al original | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview 36,3 GB (este repo) | 95B totales / 6,7B activos | 128K | 0,143 | mistral-5-ecosystem-open-weight-license | Hugging Face (GGUF) |
| IQ2_M de ggml-org (37,0 GB) | 95B totales / 6,7B activos | 128K | 1,223 | misma licencia base | Hugging Face (GGUF) |
| APEX-I-Mini de mudler (39,5 GB) | 95B totales / 6,7B activos | 128K | 0,153 | misma licencia base | Hugging Face (GGUF) |
| APEX-I-Compact de mudler (46,2 GB) | 95B totales / 6,7B activos | 128K | 0,0645 | misma licencia base | Hugging Face (GGUF) |
| IQ2_M de AtomicChat (34,7 GB) | 95B totales / 6,7B activos | 128K | 1,303 | misma licencia base | Hugging Face (GGUF) |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base, por lo que la comparacion se centra en la fidelidad (KL) y el consumo de memoria. La variante de 36,3 GB de este repositorio obtiene un KL de 0,143 con 35,4 GB de GPU, mientras que APEX-I-Mini necesita 39,0 GB para un KL de 0,153; APEX-I-Compact es la unica mas fiel (0,0645) pero requiere 45,7 GB, 5,2 GB mas que la variante de 41,4 GB de este repositorio.

## Limitaciones y advertencias

- Solo texto: la model card indica "Text only for now"; no hay soporte de vision ni audio.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no se documentan sesgos especificos en la model card.
- Idiomas: no se detalla la lista completa de idiomas soportados; las evaluaciones cubren ingles, chino y codigo.
- Licencia: mistral-5-ecosystem-open-weight-license (categoria "other"); es necesario revisar el archivo LICENSE.md del repositorio para conocer las restricciones de uso comercial.
- Requisito de version: es necesario llama.cpp release b13445 o superior; versiones anteriores pueden no soportar la arquitectura.
- Las cifras de memoria para los archivos de 36,3 GB y 41,4 GB en Mac son estimaciones (solo el archivo de 30,7 GB se midio directamente).
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es una publicacion reciente y poco validada por la comunidad.
- En Mac de 48 GB, el archivo de 36,3 GB solo cabe si el limite de GPU por defecto es de 36 GiB o se eleva manualmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (LICENSE.md del repositorio): https://huggingface.co/Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/LICENSE.md
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
