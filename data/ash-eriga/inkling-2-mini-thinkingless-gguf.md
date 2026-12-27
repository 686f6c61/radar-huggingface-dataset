# Ash-Eriga/Inkling-2-Mini-Thinkingless-GGUF

## Resumen

Inkling-2-Mini-Thinkingless-GGUF es la coleccion de cuantizaciones GGUF del modelo multimodal Ash-Eriga/Inkling-2-Mini-Thinkingless, una variante "Thinkingless" del modelo thinkingmachines/Inkling-2-Mini obtenida mediante Weight-Space Programming (fusion de pesos sin entrenamiento adicional). El autor del repositorio es Ash-Eriga y la cuantizacion esta pensada para su uso en llama.cpp con soporte de `inkling2_loop`.

El modelo base es un transformer con arquitectura MoE y mecanismo denominado looped-transformer, con 26.070.385.152 parametros totales segun los metadatos del Hub, y pipeline image-text-to-text (incluye proyector de vision mmproj y un modelo borrador opcional `dspark` para decodificacion especulativa). Se distribuye bajo licencia Apache 2.0 y ofrece 12 cuantizaciones de pesos que van de 11,25 GiB (IQ3_XS) a 25,94 GiB (Q8_0).

Es relevante ahora porque permite ejecutar en hardware local un modelo de razonamiento multimodal de 26 B parametros con control de profundidad de razonamiento (`reasoning_effort`) y con la actualizacion "Thinkingless" preservada en BF16 en las cinco capas de atencion rank-1 afectadas, de modo que la cuantizacion no degrada esa intervencion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre looped-transformer (multimodal, image-text-to-text) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card remite a benchmarks GPQA-Diamond a 64k) |
| Tipos de cuantizacion | IQ3_XS, Q3_K_S, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, NVFP4, IQ4_NL, Q5_K_M, Q6_K, Q8_0; ademas mmproj (BF16 y Q8_0), dspark (Q8_0) y LoRA F32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con LoRA GGUF y proyectores multimodal GGUF |
| Tamano del repositorio | 235,4 GB |
| Variante base | Ash-Eriga/Inkling-2-Mini-Thinkingless |
| Herramienta de cuantizacion | imatrix `calibration-v6` (de ggml-org/Inkling-2-Mini-GGUF) |
| Dependencia de runtime | llama.cpp con soporte `inkling2_loop` (build b13721 o posterior) |

## Arquitectura y entrenamiento

El modelo base es un modelo multimodal de arquitectura Mixture-of-Experts (MoE) con un mecanismo de tipo looped-transformer: las capas se reejecutan de forma iterativa, y la profundidad del bucle se controla mediante el parametro `reasoning_effort` (`none`, `minimal`, `low`, `medium`, `high` por defecto, `xhigh`/`max`, o un valor continuo entre 0.0 y 0.99). La variante Thinkingless es una fusion en espacio de pesos (Weight-Space Programming) sobre thinkingmachines/Inkling-2-Mini, sin entrenamiento adicional: afecta a cinco capas de atencion rank-1 identificadas como `blk.{0,11,12,16,17}.attn_output.weight`.

En las 12 cuantizaciones GGUF, esas cinco capas Thinkingless se conservan en BF16 exacto para no degradar la actualizacion en espacio de pesos; el resto de pesos se cuantiza segun la receta de cada fichero. Las cuantizaciones con imatrix (`IQ3_XS` a `Q6_K`) se calibraron con la matriz de importancia conversacional `calibration-v6` de ggml-org/Inkling-2-Mini-GGUF. Las variantes NVFP4 e IQ4_NL siguen la receta de ggml-org: expertos en `IQ4_NL` o `NVFP4` originales en las capas L0-19 y `Q8_0` en el resto. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto e interaccion conversacional multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento de profundidad configurable mediante `reasoning_effort`, con opcion `none`/`minimal` para modo sin cadenas de razonamiento extensas.
- Modo "Thinkingless" mergeado en pesos, sin necesidad de invocar un adaptador externo, aunque tambien se ofrece como LoRA F32 (`adapters/thinkingless_lora.gguf`) para aplicar sobre cualquier GGUF base.
- Soporte de plantillas de prompt mediante `--jinja` en llama-server, lo que habilita el formato conversacional y potencialmente tool calling si la plantilla lo expone.
- Decodificacion especulativa opcional con el modelo borrador `dspark-Inkling-2-Mini-Thinkingless-Q8_0.gguf`.
- Capacidades multi-idioma: no documentadas en el repositorio.
- Capacidades de agente, function calling o vision detallada: no documentadas de forma explicita en la model card disponible.

## Casos de uso

- Asistente multimodal local: el modelo puede recibir imagenes junto con texto mediante el proyector `mmproj` y responder en una unica inferencia con llama-server, adecuado para prototipos de descripcion de imagen o preguntas sobre capturas.
- Razonamiento con presupuesto de computo ajustable: el control de `reasoning_effort` permite usar `minimal` o `none` para consultas rapidas y `high` o `xhigh` para tareas complejas, optimizando latencia frente a calidad segun el caso.
- Despliegue en una sola GPU de consumo: la cuantizacion Q4_K_M (16,33 GiB) o IQ4_XS (13,44 GiB) permite ejecutar el modelo en GPUs de 24 GB, habilitando asistentes personales autoalojados.
- Evaluacion de metodos de fusion de pesos: la disponibilidad de `thinkingless_lora.gguf` y del adaptador de control ortogonal (`thinkingless_control.gguf`) permite a investigadores comparar el efecto causal de la actualizacion Thinkingless frente a un control en condiciones controladas.
- Pipeline de generacion de codigo con razonamiento: la model card menciona benchmarks LiveCodeBench v6, lo que sugiere uso en tareas de programacion con razonamiento, aprovechando `reasoning_effort` para equilibrar coste y precision.
- Aceleracion de inferencia local mediante decodificacion especulativa: el fichero `dspark` actua como modelo borrador, reduciendo latencia en despliegues con llama.cpp y modelos cuantizados a 4-5 bits.
- Servidor compatible con OpenAI: al usar llama-server con `--jinja`, se expone un endpoint compatible con clientes tipo OpenAI, integrable en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo base (Ash-Eriga/Inkling-2-Mini-Thinkingless) para los resultados completos de 6 niveles de `reasoning_effort` en GPQA-Diamond (64k) y LiveCodeBench v6, pero esos numeros no estan presentes en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar cache KV ni contexto cancelado):
  - IQ3_XS: ~11,25 GiB; Q3_K_S: ~11,80 GiB; IQ3_M: ~12,06 GiB; Q3_K_M: ~12,83 GiB.
  - IQ4_XS: ~13,44 GiB; Q4_K_S: ~15,01 GiB; Q4_K_M: ~16,33 GiB; NVFP4 / IQ4_NL: ~16,45 GiB.
  - Q5_K_M: ~18,58 GiB; Q6_K: ~21,92 GiB; Q8_0: ~25,94 GiB.
  - Añadir ~612 MiB (mmproj BF16) si se usa vision.
  - Añadir varias decenas de MiB adicionales para cache KV segun la context length efectiva.
- Cabe en GPU de consumo de 24 GB con cuantizaciones de 3 y 4 bits (IQ3_M, Q3_K_M, IQ4_XS, Q4_K_M) siempre que se ajuste la context length; en 16 GB solo entran variantes IQ3_XS o Q3_K_S con contexto reducido.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_M con contexto moderado; A100 40 GB / H100 80 GB para Q6_K o Q8_0 con contexto amplio; Apple Silicon con memoria unificada de 32 GB o mas tambien es viable con cuantizaciones de 4 bits en llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server` o `llama-cli`) con build b13721 o posterior, requisito indispensable por `inkling2_loop`. No se confirma compatibilidad con vLLM, TGI u Ollama al no figurar en la informacion proporcionada.
- Latencia y throughput: no disponible. La presencia del modelo borrador `dspark` sugiere que la decodificacion especulativa es una via recomendada para reducir latencia en configuraciones compatibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / nota |
|---|---|---|---|---|
| Ash-Eriga/Inkling-2-Mini-Thinkingless-GGUF | 26.070.385.152 totales (MoE) | no disponible | apache-2.0 | Esta ficha; 12 cuantizaciones, mmproj y dspark |
| Ash-Eriga/Inkling-2-Mini-Thinkingless | no disponible | no disponible | apache-2.0 | Modelo base fusionado en pesos, con benchmarks GPQA-Diamond y LiveCodeBench v6 |
| ggml-org/Inkling-2-Mini-GGUF | no disponible | no disponible | no disponible | Cuantizaciones de referencia del Inkling-2-Mini base, sin el merge Thinkingless; incluye imatrix `calibration-v6` |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Modelo original no fusionado, del que deriva la variante Thinkingless |

No se dispone de informacion suficiente para comparar con alternativas externas de la misma categoria (por ejemplo, otros MoE multimodales de ~26 B); los datos anteriores se limitan a las variantes de la misma familia Inkling-2-Mini mencionadas en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: inherente a modelos de razonamiento con MoE; no se cuantifica en la informacion facilitada.
- Idiomas soportados: no especificados; no hay garantia de buen rendimiento en castellano.
- Contexto maximo oficial no documentado; la referencia a 64k en GPQA-Diamond sugiere que el modelo base entrena con esa longitud, pero no se afirma explicitamente.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la ficha del modelo base para restricciones adicionales del Inkling-2-Mini original.
- Requisito de runtime especifico: es necesaria una build de llama.cpp con soporte `inkling2_loop` (b13721 o posterior); no funcionara en versiones anteriores ni en herramientas que carguen GGUF sin ese soporte.
- El modelo requiere una GPU con al menos 12-16 GB de VRAM o configuraciones mixtas CPU/GPU para cuantizaciones de 3-4 bits; en 8 GB no es viable sin offload agresivo a RAM.
- La variante Thinkingless modifica 5 capas de atencion rank-1; asumir que su comportamiento se mantiene identico al base en todas las tareas no esta documentado y conviene validar antes de produccion.
- En benchmarks, la model card solo remite a una ficha externa; no hay numeros publicados verificables en este repositorio.
- Las cuantizaciones de 3 bits pueden degradar tarea razonamiento multimodal; se recomienda Q4_K_M o superior como opcion general.
- Conteo de descargas cero en el momento de la ficha; soporte de la comunidad limitado.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Ash-Eriga/Inkling-2-Mini-Thinkingless-GGUF
- Modelo base fusionado: https://huggingface.co/Ash-Eriga/Inkling-2-Mini-Thinkingless
- Cuantizaciones de referencia (imatrix `calibration-v6`): https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Modelo original: thinkingmachines/Inkling-2-Mini (referenciado en la model card; URL no incluida en el repositorio)
- Repositorio llama.cpp (no incluido en la informacion proporcionada)
- No se han publicado papers, blogs ni demos adicionales en la informacion proporcionada.
