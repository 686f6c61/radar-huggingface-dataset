# BoxyFit/DeepSeekV41Flash-280B

## Resumen

DeepSeekV41Flash-280B es un contenedor de cuantizacion publicado por BoxyFit sobre el checkpoint Groot-280B-A16B de GrootTeam, un derivado podado y reconstruido de la familia DeepSeek V4.1 Flash. El paquete no entrena ni ajusta pesos: redistribuye el checkpoint de terceros en un formato `.basalt` con una receta de cuantizacion por roles (IQ2_XXS en expertos gate/up, IQ3_XXS en expertos down, IQ4_NL en la tabla PLE, Q8_0 en capas densas) pensada para servir el modelo en tarjetas de 16 GB a 72 GB.

El modelo es un Mixture-of-Experts con 16B de parametros activos por token sobre un total de 476,7B contabilizados en la cabecera GGUF, incluyendo una tabla PLE (probablemente embedding posicional o de lookup experto) de 196,9B valores. Esto lo situa en la categoria de modelos frontier servibles en hardware de consumo mediante streaming de expertos desde memoria host, un nicho relevante para investigadores que quieren probar modelos de gran escala sin acceso a clusters.

La relevancia actual del paquete es doble: por un lado demuestra que un MoE de ~477B puede ejecutarse en una RTX 5070 Ti de 16 GB a 8-21 tok/s segun el motor, y por otro documenta metricas en vivo sobre una RTX PRO 5000 Blackwell de 72 GB con contexto de hasta 1M tokens. Es, en palabras del autor, una referencia de pruebas para la familia V4.1 Flash, no una afirmacion de calidad final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer) con capas densas, tabla PLE y cabecera DSpark; pesos base de DeepSeek V4.1 Flash / Groot-280B-A16B |
| Parametros totales | 476,7B contabilizados en cabecera GGUF (incluye tabla PLE de 196,9B valores) |
| Parametros activos | 16B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) configurado en la lane de referencia |
| Tipos de cuantizacion | IQ2_XXS (expertos gate/up), IQ3_XXS (expertos down), IQ4_NL (tabla PLE), Q8_0 (densas), F32 (matrices hyper-connection), BF16 (compresor/indexador); KV cache en fp8 o q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT (heredada del modelo fuente DeepSeek) |
| Formato de pesos | `.basalt` (contenedor Basalt) y GGUF para llama.cpp |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts con 16B de parametros activos por token y un total de 476,7B contabilizados, incluyendo una tabla PLE de 196,9B valores que el checkpoint reconstruye tras una poda del 50% de expertos. El checkpoint Groot-280B-A16B es un derivado de terceros: no hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. BoxyFit declara explicitamente que no entreno, ajusto ni edito el modelo, solo lo cuantizo.

La innovacion tecnica del paquete es la receta de cuantizacion por roles, que asigna precision distinta a cada tipo de tensor (expertos gate/up en IQ2_XXS, expertos down en IQ3_XXS, tabla PLE en IQ4_NL, capas densas en Q8_0) para preservar calidad donde mas impacta. Ademas, el contenedor incluye la cabecera DSpark de decodificacion especulativa y el proyector mmproj (vision) en el mismo archivo. La cabecera DSpark, sin embargo, acepto 0 de 255 borradores en la lane de referencia, por lo que el autor recomienda `--spec 0` hasta separar deriva del drafter de un bug de integracion.

## Capacidades

- Generacion de texto y razonamiento: el modelo emite un flujo `reasoning_content` separado del `content` final, por lo que los clientes deben recoger ambos.
- Capacidades multimodales: el contenedor incluye el proyector mmproj, lo que sugiere soporte de vision, aunque no se detalla en la model card.
- Contexto ultralargo: configurado hasta 1M tokens con KV en fp8, con metricas medidas a ~510.000 tokens de prompt.
- Razonamiento multi-paso: el modo de razonamiento esta habilitado en las pruebas de referencia (temp 1.0, reasoning enabled).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Decodificacion especulativa: cabecera DSpark incluida, pero con 0% de aceptacion en la lane medida.

## Casos de uso

- Evaluacion de modelos frontier en hardware de consumo: un investigador con una RTX 5070 Ti de 16 GB puede servir el modelo con Basalt (21,4 tok/s decode, 68 tok/s prefill a 32k contexto) para estudiar comportamiento de MoE de ~477B sin cluster.
- Procesamiento de documentos largos: con 1M de contexto y KV en fp8 (~1 GB), el modelo puede ingerir libros completos, bases de codigo o expedientes y responder preguntas sobre ellos en una sola pasada.
- Servicio de razonamiento en una sola GPU de 72 GB: en una RTX PRO 5000 Blackwell, el modelo ocupa 71.596 MiB de 73.415 MiB y ofrece 76 tok/s decode con prompts de ~510k tokens, adecuado para cargas de razonamiento largas en produccion interna.
- Analisis de imagenes con el proyector mmproj: al incluir el proyector de vision en el contenedor, puede emplearse en tareas de descripcion o extraccion de informacion de imagenes, aunque la model card no detalla el rendimiento en esta modalidad.
- Investigacion sobre cuantizacion por roles: el paquete sirve como referencia reproducible para comparar recetas IQ2/IQ3/IQ4/Q8 sobre un mismo checkpoint y medir el impacto en calidad y velocidad.
- Pruebas de decodificacion especulativa: la cabecera DSpark incluida permite experimentar con speculative decoding y reportar tasas de aceptacion al autor, que pide retroalimentacion explicita.
- Despliegue en entornos con 16 GB de VRAM + 48 GB de RAM: configuracion 16V48D valida para laboratorios con estaciones de trabajo modestas que necesitan razonamiento de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas son de rendimiento en vivo del motor, no de protocolo fijo:

| Escenario | Hardware | Prefill | TTFT | Decode |
|---|---|---|---|---|
| Prompt frio de 510.783 tokens | RTX PRO 5000 72 GB Blackwell, Basalt, kv fp8, spec 0 | 4.467 tok/s | 114,4 s | 76,4 tok/s |
| Prompt frio de 518.280 tokens | RTX PRO 5000 72 GB Blackwell, Basalt, kv fp8, spec 0 | 4.460 tok/s | 116,2 s | 75,9 tok/s |
| Prompts cortos | RTX PRO 5000 72 GB Blackwell, Basalt | no disponible | no disponible | 92-105 tok/s |
| Prompt de 512 tokens | RTX 5070 Ti 16 GB, llama.cpp b13043, -ngl 99 --n-cpu-moe 999 | 11,8 tok/s | no disponible | 8,07 tok/s |
| Prompt de 2048 tokens | RTX 5070 Ti 16 GB, llama.cpp b13043 | 15,2 tok/s | no disponible | 8,07 tok/s |
| 32k contexto | RTX 5070 Ti 16 GB, Basalt, kv fp8, spec 0, 48 GB RAM host | 68 tok/s | no disponible | 21,4 tok/s |

## Requisitos de hardware

- VRAM para inferencia: desde 16 GB (con streaming de expertos desde RAM host) hasta 72 GB para carga completa en una sola GPU.
- GPU recomendadas: RTX PRO 5000 72 GB Blackwell (lane completa, 71.596 MiB usados de 73.415 MiB); RTX 5070 Ti 16 GB (lane con streaming, 9,4 GB usados en llama.cpp o tier de expertos calientes de 5,9 GB en Basalt).
- Cabe en consumer GPU: si, en RTX 5070 Ti de 16 GB y previsiblemente en RTX 50-series con 16 GB o mas; el motor Basalt exige sm_120 (RTX PRO Blackwell o RTX 50-series) para su ruta principal.
- Memoria host: configuracion 16V48D (16 GB VRAM + ~48 GB RAM); tambien funciona con 32 GB de RAM con mas lectura desde disco y menor tasa de tokens. El servicio Basalt usa 28,9 GiB de un presupuesto de 64 GiB de RAM host en la lane de 72 GB.
- Opciones de despliegue: Basalt (`basalt serve`, engine deepseek41, compilar con `-DBASALT_MODELS="qwen4exp;deepseek41;inkling2"`) y llama.cpp b13043 con `-ngl 99 --n-cpu-moe 999`, PLE en CPU, flash-attn y KV q8_0.
- Latencia y throughput: ver tabla de benchmarks; la diferencia de 2,6x entre llama.cpp y Basalt en la misma tarjeta de 16 GB se atribuye a la colocacion de expertos (tier caliente vs. all-or-nothing por capa), no a computo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeekV41Flash-280B (este) | 476,7B (incl. PLE 196,9B) | 16B | 1M | MIT | Hugging Face, formato .basalt y GGUF |
| Groot-280B-A16B-261023 (base) | 280B nominales | 16B | no disponible | no disponible | Hugging Face (GrootTeam) |
| DeepSeek-V4.1-Flash-1017 (fuente) | no disponible | no disponible | no disponible | MIT | Hugging Face (deepseek-ai) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete es una cuantizacion agresiva (IQ2_XXS/IQ3_XXS en expertos): la calidad puede degradarse respecto al checkpoint original, y el autor lo describe como referencia de pruebas, no como afirmacion de calidad final.
- La cabecera DSpark de decodificacion especulativa acepto 0 de 255 borradores en la lane medida; se recomienda `--spec 0` hasta aclarar si es deriva del drafter o un bug de integracion.
- El modelo emite `reasoning_content` antes de `content`; los clientes que solo lean `content` veran respuestas parciales.
- El contenedor `.basalt` no es un GGUF: requiere el motor Basalt con modelo deepseek41 y GPU sm_120; el GGUF requiere llama.cpp con flags especificos.
- La lane de 72 GB ocupa casi toda la VRAM (1.819 MiB libres): no cabe ningun otro proceso en la GPU.
- La lane de 16 GB depende de streaming de expertos desde RAM host o disco; con 32 GB de RAM la tasa de tokens baja.
- No hay informacion sobre sesgos, alucinacion, idiomas soportados ni evaluaciones de seguridad en la model card.
- La licencia MIT se hereda del modelo fuente DeepSeek, pero el checkpoint Groot es un derivado de terceros: el repositorio no reclama propiedad sobre los pesos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-10): madurez y soporte comunitario no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/BoxyFit/DeepSeekV41Flash-280B
- Modelo base Groot: https://huggingface.co/GrootTeam/Groot-280B-A16B-261023
- Modelo fuente DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Licencia DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/blob/main/LICENSE
- Motor Basalt: https://github.com/jesdga95/basalt
