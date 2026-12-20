# eidonix/NemoChonk-Flash-422B-A24B-Preview-BVT22-2.55bpw-TP2-FLARE

## Resumen

NemoChonk-Flash-422B-A24B-Preview-BVT22-2.55bpw-TP2-FLARE es un paquete de despliegue preconstruido para el motor Flare, derivado del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview. Se trata de un transformer MoE de 422.000 millones de parametros totales con 24.000 millones activos por token, que conserva la vision completa de Pixtral y la decodificacion especulativa MTP-5. El autor, eidonix, lo publica bajo licencia Apache 2.0 con un repositorio de 181 GB.

La contribucion principal es la compresion de las 36 capas MoE enrutadas del backbone (18.432 expertos, 405.900 millones de pesos) a 2,55 bits por peso mediante BVT v2.2, lo que reduce el tamano un 40 % respecto a MXFP4 manteniendo en BF16 sin perdida las capas densas, GDP, atencion, embeddings y lm_head. El empaquetado esta orientado a dos NVIDIA RTX PRO 6000 Blackwell (gb202, 96 GiB por GPU) con tensor parallelism TP2 y DCP2, y permite una cache KV util de 15,6 GiB (1.695.744 tokens) con MTP-5 activado.

Su relevancia ahora radica en que demuestra que un MoE de 422B puede ejecutarse en hardware de escritorio profesional Blackwell con cuantizacion agresiva pero verificada numericamente: el autor reporta una divergencia KLD en vivo de 0,024755 nats sobre 512 posiciones y 8 dominios, con velocidades de decodificacion de 76,88 a 85,57 tok/s en C=1 y 169,87 tok/s en C=4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision Pixtral y decodificacion especulativa MTP-5 |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | No disponible de forma explicita; la cache KV util reportada es de 1.695.744 tokens en 2x RTX PRO 6000 |
| Tipos de cuantizacion | BVT v2.2 a 2,55 bpw (convex Tied Frac255: 2,25 / 2,50 / 2,75 / 3,00 bpw); BF16 sin perdida en densas, GDP, atencion, embeddings y lm_head; NVFP4 en draft head; MXFP4 nativo en mtp_layers.0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos del motor Flare (repositorio de 181 GB, 72 shards); no se indica GGUF ni safetensors estandar |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 422B parametros totales y 24B activos, con 36 capas MoE enrutadas en el backbone que suman 18.432 expertos y 405,9B pesos. Incluye vision completa Pixtral y una cabeza de decodificacion especulativa MTP-5 (multi-token prediction con 5 tokens), ademas de un flag --include-no-mtp para desactivarla. Las capas densas, GDP, atencion, embeddings y lm_head se mantienen en BF16 sin perdida; la draft head usa NVFP4 y mtp_layers.0 emplea MXFP4 nativo.

La innovacion tecnica del paquete es BVT v2.2, que comprime las 36 capas MoE a 2,55 bpw (realized_file_bpw = 2,549998, un 40,0 % menos que MXFP4) con H128=True, cuantizacion convexa Tied Frac255 sobre el conjunto {2,25, 2,50, 2,75, 3,00} bpw y kernels persistentes fusionados de una sola lanzada en Phase-2 para sm_120a. El autor no proporciona datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en dominios diversos (matematicas, legal, codigo, prosa, chat, grounding, herramientas y datos estructurados, segun los 8 dominios evaluados en la cualificacion en vivo).
- Capacidad de vision completa heredada de Pixtral.
- Decodificacion especulativa MTP-5 con 5 tokens de borrador para acelerar la generacion.
- Soporte de contexto largo: la cache KV util alcanza 1.695.744 tokens en la configuracion de referencia.
- Rendimiento en tool calling y dominios de herramientas inferido de la evaluacion KLD del dominio tools (0,0134 nats), aunque no se documenta explicitamente el soporte de function calling.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Despliegue de inferencia de alta capacidad en estaciones de trabajo Blackwell: el paquete esta optimizado para 2x RTX PRO 6000 con TP2 y DCP2, permitiendo servir un MoE de 422B en hardware de escritorio profesional con 86,58 GiB cargados por GPU.
- Procesamiento de documentos largos con vision: la combinacion de Pixtral y una cache KV de 1,69 millones de tokens permite analizar documentos extensos, informes o imagenes con contexto muy amplio en una sola pasada.
- Generacion de codigo asistida con baja latencia: con 76,88 tok/s en C=1 y 169,87 tok/s en C=4, es adecuado para asistentes de codigo interactivos que requieren respuestas rapidas y razonamiento en dominios tecnicos.
- Atencion al cliente automatizada multi-turno: el contexto largo y el rendimiento en el dominio chat (0,0459 nats de KLD) permiten mantener conversaciones extensas con historial completo.
- Analisis legal y de datos estructurados: los dominios legal (0,0121 nats) y structured (0,0108 nats) muestran baja divergencia, lo que lo hace apto para extraccion y clasificacion de informacion en entornos regulados.
- Investigacion sobre cuantizacion extrema: el paquete sirve como referencia reproducible para estudiar el impacto de BVT v2.2 a 2,55 bpw frente a MXFP4, con metricas de integridad verificables (o1_state_diffs = 0, reload <= 1e-6).
- Servicio de inferencia por lotes con concurrencia: en C=4 alcanza 230,8 tok/s sumados, util para pipelines de generacion masiva con multiples peticiones simultaneas.

## Benchmarks y rendimiento

| Metrica | Resultado medido (2x RTX PRO 6000 SECURE, PCIe no P2P) |
|---|---|
| EidoCat v2.2.0 ctrl32 Live KLD (512 posiciones, 8 dominios) | 0,024755 nats (90,63 % top-1) |
| KLD por dominio: math | 0,0031 nats |
| KLD por dominio: structured | 0,0108 nats |
| KLD por dominio: legal | 0,0121 nats |
| KLD por dominio: tools | 0,0134 nats |
| KLD por dominio: grounding | 0,0244 nats |
| KLD por dominio: code | 0,0415 nats |
| KLD por dominio: chat | 0,0459 nats |
| KLD por dominio: prose | 0,0469 nats |
| Cold Prefill 8K (0 cached) | 6.015,6 tok/s |
| Cold Prefill 32K (0 cached) | 6.260,8 tok/s |
| Decode 2K -> 128 (C=1, MTP-5) | 76,88 tok/s |
| Decode 32K -> 128 (C=1, MTP-5) | 85,57 tok/s |
| Decode 2K -> 128 (C=4, MTP-5) | 169,87 tok/s common-span (57,70 tok/s/req, 230,8 tok/s suma) |
| Integridad Stage-2 (36L / 72 shards) | o1_state_diffs = 0, reload <= 1e-6, layer sse = 0,00348..0,03090 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 86,58 GiB cargados por GPU en la configuracion de referencia (2x RTX PRO 6000 con TP2 + DCP2), mas 7,78 GiB de cache KV por GPU, para un total de 15,6 GiB de cache KV util.
- GPU recomendadas: 2x NVIDIA RTX PRO 6000 Blackwell (gb202, 96 GiB VRAM/GPU), que es el objetivo declarado del paquete.
- No cabe en GPU de consumo convencional: el repositorio ocupa 181 GB y el modelo cargado supera los 86 GiB por GPU en TP2; no es viable en RTX 4090 (24 GiB) ni en configuraciones de una sola GPU de consumo.
- Opciones de despliegue: motor Flare con el comando flare run eidonix/NemoChonk-Flash-422B-A24B-Preview-BVT22-2.55bpw-TP2-FLARE --revision gb202; requiere kernels sm_120a de Blackwell. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill en frio de 6.015,6 tok/s (8K) y 6.260,8 tok/s (32K); decodificacion de 76,88 tok/s (2K, C=1), 85,57 tok/s (32K, C=1) y 169,87 tok/s en C=4. Las mediciones se tomaron en un host PCIe no P2P, por lo que en PCIe P2P nativo el rendimiento seria superior segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-BVT22-2.55bpw-TP2-FLARE (este) | 422B totales / 24B activos | No disponible (cache KV de 1.695.744 tokens) | Apache 2.0 | Hugging Face (181 GB, revision gb202) | Cuantizacion BVT v2.2 a 2,55 bpw, MTP-5, vision Pixtral, orientado a Blackwell gb202 |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B totales / 24B activos | No disponible | No disponible en la informacion | Hugging Face | Modelo base sin compresion BVT; referencia de comparacion |
| Otros MoE de ~400B (no especificados) | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El paquete esta atado a hardware Blackwell gb202 con kernels sm_120a; no funcionara en GPUs anteriores ni en configuraciones sin el soporte de Flare.
- Requiere 2x RTX PRO 6000 (96 GiB cada una); no es desplegable en GPUs de consumo ni en una sola GPU de 80 GiB sin ajustes no documentados.
- La cuantizacion a 2,55 bpw introduce divergencia numerica frente al modelo BF16: aunque el KLD medido es bajo (0,024755 nats), los dominios code, chat y prose presentan valores mas altos (0,0415-0,0469 nats), lo que puede afectar a tareas de generacion creativa o codigo complejo.
- No se documentan sesgos conocidos, idiomas soportados ni datos de entrenamiento del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview debe verificarse por separado, ya que su licencia no se indica en la informacion disponible.
- Riesgo de alucinacion no cuantificado; no hay benchmarks estandar publicados.
- El rendimiento reportado se midio en un host PCIe no P2P; los valores en produccion pueden variar segun la topologia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/eidonix/NemoChonk-Flash-422B-A24B-Preview-BVT22-2.55bpw-TP2-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
