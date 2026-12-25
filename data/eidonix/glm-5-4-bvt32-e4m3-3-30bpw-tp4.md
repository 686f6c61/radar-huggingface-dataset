# eidonix/GLM-5.4-BVT32-E4M3-3.30bpw-TP4

## Resumen
GLM-5.4-BVT32-E4M3-3.30bpw-TP4 es un checkpoint cuantizado en posentrenamiento (PTQ) del modelo base zai-org/GLM-5.4, publicado por el usuario eidonix bajo licencia MIT. Utiliza el esquema de cuantizacion BVT v3.2 en formato BVT-E4M3, con un bitrate efectivo de 3,3028 bpw sobre los expertos enrutados, reduciendo el checkpoint a 303,65 GiB frente a los 727 GiB del modelo nativo en MXFP8. El objetivo es hacer viable la inferencia de un modelo MoE de gran tamano en un nodo unico de 4 GPU NVIDIA RTX PRO 6000 Blackwell con tensor parallelism TP=4.

El modelo conserva intactos los pesos no expertos en su formato nativo MXFP8/BF16 (embeddings, lm_head, atencion MLA, expertos compartidos, routers, loop_gates y proyecciones MTP) y solo cuantiza los expertos enrutados, distribuidos en 304 shards TP=4. La arquitectura GlmLoop del modelo base emplea 78 capas fisicas con 106 pasadas logicas, 256 expertos enrutados mas 1 compartido por capa MoE con top_k=8, y una cabeza MTP en la capa 78.

La relevancia actual reside en que demuestra que un modelo frontera de razonamiento puede servirse en hardware Blackwell de gama profesional con cuantizacion agresiva manteniendo fidelidad distribucional (KLD de 0,08069 nats en el conjunto sellado EidoCal) y un rendimiento de decodificacion de hasta 627,5 tok/s agregados con 32 peticiones concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GlmLoop (78 capas fisicas, 106 pasadas logicas, 2x loop en L26..L53), atencion MLA, cabeza MTP en L78 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (256 expertos enrutados + 1 compartido por capa MoE, top_k=8) |
| Longitud de contexto | 303.680 tokens KV en VRAM pura (No-MTP) / 297.280 tokens (MTP-5) con --kv-cache-extend off; ~1,2M tokens si se habilita DCP=4 |
| Tipos de cuantizacion | BVT v3.2 BVT-E4M3 (PTQ) a 3,30 bpw efectivo en expertos enrutados; resto en MXFP8/BF16 nativo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (model.safetensors.index.json + config.json con quantization_config.quant_method="bvt") |

## Arquitectura y entrenamiento
El modelo base GLM-5.4 emplea una arquitectura MoE con mecanismo GlmLoop: 78 capas fisicas que se ejecutan como 106 pasadas logicas gracias a un bucle doble sobre las capas L26 a L53. Cada capa MoE contiene 256 expertos enrutados mas un experto compartido, con top_k=8, y la capa 78 incorpora una cabeza MTP (multi-token prediction). La atencion es de tipo MLA (multi-head latent attention) y el checkpoint incluye proyecciones kv_b_proj y loop_gates.

La cuantizacion se realizo con PTQ puro, sin QAD ni ajuste fino de pesos. Solo se cuantizaron los expertos enrutados mediante BVT v3.2 en formato E4M3, generando 304 shards TP=4 (L03..L78 x r0..r3). El resto de la columna vertebral (embed_tokens, lm_head, atencion MLA, kv_b_proj, expertos compartidos, routers, loop_gates y proyecciones MTP) se preserva en MXFP8/BF16 nativo. El checkpoint incluye scripts de desempaquetado sin recodificacion y de reconstruccion del nucleo FLARE en un solo comando. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto autoregresiva con ventana de contexto efectiva de hasta 303.680 tokens en VRAM pura.
- Razonamiento de nivel frontera: 87,88% en GPQA Diamond (174/198) con MTP-5, incluyendo 97,67% en Fisica.
- Capacidad matematica y de codigo verificada mediante Gate B (5 pruebas de matematicas y 3 de codigo, 9/9 PASS).
- Recuperacion en contexto largo: prueba Needle-in-a-Haystack de 32K superada.
- Decodificacion especulativa mediante la cabeza MTP-5 integrada, con 87,3% de aceptacion de draft-1 a width=2.
- Soporte de tool calling y dominios estructurados inferido del desglose EidoCal (dominio structured_tools con 93,79% de acuerdo Top-1), aunque no se documenta explicitamente en la model card.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponible.

## Casos de uso
- Razonamiento cientifico de alto nivel en produccion: el modelo alcanza 87,88% en GPQA Diamond, por lo que es adecuado para asistentes de investigacion en fisica, quimica y biologia que requieran respuestas tecnicas verificadas con contexto largo.
- Atencion al cliente con contexto extenso: los 303.680 tokens de KV en VRAM pura permiten mantener conversaciones multi-turno muy largas o ingerir documentacion completa del cliente sin truncar.
- Generacion de codigo en pipelines de CI/CD: el dominio code obtiene 91,87% de acuerdo Top-1 frente al profesor nativo, suficiente para tareas de autocompletado, revision y generacion de pruebas en entornos automatizados.
- Analisis de documentos legales y tecnicos: los dominios legal (91,01% Top-1) y tech_docs (91,79% Top-1) muestran baja degradacion respecto al modelo original, adecuado para extraccion y resumen de contratos o documentacion tecnica.
- Servicio de inferencia multi-tenant en nodo unico: con 627,5 tok/s agregados a 32 peticiones concurrentes y 19,6 tok/s por usuario, es viable servir un modelo frontera en un solo servidor de 4 GPU Blackwell.
- Razonamiento matematico asistido: el dominio math mantiene 91,34% de acuerdo Top-1 y el modelo supera pruebas de matematicas en Gate B, util para tutoria o resolucion de problemas paso a paso.
- Despliegue en entornos con restricciones de VRAM: al reducir el checkpoint de 727 GiB a 303,65 GiB, permite ejecutar GLM-5.4 en 4x RTX PRO 6000 (384 GiB) donde el modelo nativo no cabria.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Resultado (v2 3,30 bpw) | Baseline v1 (3,25 bpw) | Delta |
|---|---|---|---|---|
| Festr OOD-15 KLD | 15 docs OOD, 960 pos, top-128 | 0,03167 nats (94,90% Top-1) | 0,04586 nats (94,38%) | -30,94% KL |
| EidoCal eval_dev_384 KLD | 384 filas / 6.510 pos, 8 dominios | 0,07775 nats (91,80% T1) | 0,08341 nats (91,51%) | -6,80% KL |
| EidoCal eval_confirm_1152 | 1.152 filas selladas / 19.504 pos | 0,08069 nats (91,53% T1) | no disponible | Sin sobreajuste |
| Gate 5A No-MTP | 32 pasos de paridad logprob | PASS (media 0,01951, 96,88% T1) | PASS (0,01316) | PASS |
| Gate B MTP-5 | 5 math + 3 code + 1 NIAH 32K | 9/9 PASS | no disponible | 100% PASS |
| GPQA Diamond (198) | T=1.0, top_p=0.95, seed=42, max_tokens 49.152 | 87,88% (174/198) | no disponible | Fisica 97,67%, Bio 84,21%, Quimica 79,57% |

Desglose por dominio del conjunto sellado EidoCal eval_confirm_1152 (19.504 posiciones, No-MTP):

| Dominio | KL (nats) | Acuerdo Top-1 | Posiciones |
|---|---:|---:|---:|
| structured_tools | 0,05867 | 93,79% | 2.448 |
| grounded_chat | 0,06889 | 90,73% | 2.428 |
| legal | 0,07320 | 91,01% | 2.448 |
| general_prose | 0,07578 | 90,44% | 2.437 |
| tech_docs | 0,07810 | 91,79% | 2.437 |
| science | 0,07945 | 91,20% | 2.410 |
| code | 0,10332 | 91,87% | 2.448 |
| math | 0,10796 | 91,34% | 2.448 |
| Overall | 0,08069 | 91,53% | 19.504 |

Rendimiento de servicio en 4x RTX PRO 6000 Blackwell (300 W Max-Q, MTP-5):

| Carga | Metrica | Valor |
|---|---|---|
| Huella del nucleo | Dispositivo / Host / Grafos | 78,12 GiB/GPU / 1,77 GiB / 110 grafos por rank |
| KV en VRAM pura | No-MTP / MTP-5 | 303.680 tokens (62,8 GiB) / 297.280 tokens (61,4 GiB) |
| Prefill en frio 2K / 8K / 32K | TTFT | 3.004 tok/s (0,68 s) / 2.997 tok/s (2,73 s) / 2.943 tok/s (11,13 s) |
| Decode C=1 (384 tok) | Por usuario | 98,5 tok/s |
| Decode C=4 | Agregado (por usuario) | 194,6 tok/s (48,7 tok/s) |
| Decode C=8 | Agregado (por usuario) | 291,8 tok/s (36,5 tok/s) |
| Decode C=16 | Agregado (por usuario) | 415,9 tok/s (26,0 tok/s) |
| Decode C=32 | Agregado (por usuario) | 627,5 tok/s (19,6 tok/s) |

## Requisitos de hardware
- VRAM estimada: 78,12 GiB por GPU en 4 GPU (total 303,65 GiB de checkpoint); 78,90 GiB por GPU con MTP-5 cargado.
- GPU objetivo: 4x NVIDIA RTX PRO 6000 Blackwell (sm_120a), 384 GiB de VRAM totales, TP=4 en nodo unico.
- No cabe en GPU de consumo: el checkpoint de 303,65 GiB requiere al menos 4 GPU profesionales con 80+ GiB cada una.
- Opciones de despliegue: motor FLARE v0.7.10 con soporte BVT y reconstruccion del nucleo en un comando; el checkpoint es engine-agnostic en formato Safetensors estandar, pero no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: TTFT de 0,68 s a 2K y 11,13 s a 32K; decode de 98,5 tok/s por usuario a C=1 y hasta 627,5 tok/s agregados a C=32.
- Nota de KV: con context_ranks=1 actual, la cache KV se replica en los 4 ranks; pasar --kv-cache-extend off evita demoras de VMM en host y da 297K-304K tokens en VRAM pura. Con DCP=4 futuro se cuadruplicaria a ~1,2M tokens sin recuantizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-BVT32-E4M3-3.30bpw-TP4 (este) | no disponible (MoE 256+1 expertos, top_k=8) | 303.680 tokens KV VRAM pura | GPQA Diamond 87,88%; KLD 0,08069 nats | MIT | Hugging Face, 0 descargas |
| zai-org/GLM-5.4 (modelo base, MXFP8) | no disponible | no disponible | Referencia del profesor top-128 | no disponible | Hugging Face |
| Baseline v1 3,25 bpw (mencionado en la card) | no disponible | no disponible | KLD 0,08341 nats en dev_384; 0,04586 en OOD-15 | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion introduce degradacion medible: el KLD en el dominio math (0,10796 nats) y code (0,10332 nats) es aproximadamente el doble que en structured_tools (0,05867 nats), por lo que tareas matematicas y de codigo son las mas afectadas.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria independiente.
- La licencia MIT del checkpoint no aclara si el modelo base zai-org/GLM-5.4 impone restricciones adicionales; conviene verificar la licencia del modelo base antes de uso comercial.
- La cache KV se replica en los 4 ranks con context_ranks=1, desperdiciando capacidad hasta que upstream habilite DCP=4.
- El despliegue esta orientado a FLARE v0.7.10 y hardware Blackwell sm_120a; no se documenta soporte para otras GPU (Ampere, Hopper) ni para motores de inferencia alternativos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion en la informacion disponible.
- Idiomas soportados: no disponible, por lo que el rendimiento multilingue no esta verificado.
- En GPQA Diamond, 11 de 198 respuestas alcanzaron el limite de 49.152 tokens, lo que indica que el modo de razonamiento extendido puede agotar presupuestos de generacion en problemas complejos.
- Sesgos conocidos: no disponible.

## Enlaces
- Hugging Face: https://huggingface.co/eidonix/GLM-5.4-BVT32-E4M3-3.30bpw-TP4
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
