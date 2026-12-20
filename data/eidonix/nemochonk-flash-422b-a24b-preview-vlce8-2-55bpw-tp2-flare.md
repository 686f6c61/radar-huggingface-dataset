# eidonix/NemoChonk-Flash-422B-A24B-Preview-VLCE8-2.55bpw-TP2-FLARE

## Resumen

NemoChonk-Flash-422B-A24B-Preview-VLCE8-2.55bpw-TP2-FLARE es un paquete de despliegue precompilado ("deployment core") del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicado por el usuario `eidonix`. Se trata de un modelo MoE (Mixture of Experts) de 422B parametros totales y 24B parametros activos, con capacidad de vision (Pixtral), que incluye decodificacion especulativa MTP-5 y cuantizacion agresiva a 2.55 bits por peso (bpw) mediante el esquema VLC-E8 v2.2 con pulido PTQ `A4_deep`.

El proposito de esta variante es empaquetar el modelo en un formato optimizado para ejecutarse en hardware Blackwell (`gb202`), concretamente dos NVIDIA RTX PRO 6000 Blackwell de 96 GiB, usando tensor parallelism (TP2) y decodificacion especulativa. La compresion reduce el peso de las 36 capas MoE enrutadas (18.432 expertos, 405.9B pesos) a 2.55 bpw, un 40% menos que MXFP4, manteniendo BF16 sin perdida en capas densas, atencion, embeddings y lm_head.

Su relevancia radica en que demuestra un flujo de despliegue de un modelo de 422B parametros en GPU consumer/workstation (2x RTX PRO 6000) con metricas de calidad verificadas (KLD de 0.035468 nats) y rendimiento medido (72.26 tok/s en decode con MTP-5), lo que resulta relevante para investigadores que necesitan evaluar modelos MoE grandes en hardware accesible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con vision Pixtral, decodificacion especulativa MTP-5 |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | no disponible (KV cache usable: 1.638.400 tokens KV en 2x RTX PRO 6000) |
| Tipos de cuantizacion | VLC-E8 v2.2 + A4_deep PTQ Polish a 2.55 bpw (realized_bpw = 2.549995); BF16 sin perdida en capas densas/GDP/atencion/embeddings/lm_head; NVFP4 en draft head; MXFP4 nativo en mtp_layers.0 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo de 181.4 GB; formato Flare) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 36 capas backbone con expertos enrutados, sumando 18.432 expertos y 405.9B pesos. Incluye vision nativa (Pixtral) y decodificacion especulativa MTP-5 (Multi-Token Prediction con 5 tokens) con la opcion `--include-no-mtp`. La cuantizacion se realiza mediante VLC-E8 v2.2 con pulido PTQ `A4_deep`, que aplica cuantizacion convexa `Tied Frac255` con valores `{2.25, 2.50, 3.00, 3.50}` bpw, cabecera de 54 bits (`Hdr64`), y kernels fusionados `sm_120a` W4A8 en Phase-2.5. El esquema es "trellis-free" y reduce el peso de las capas MoE a 2.55 bpw.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF/DPO en la informacion proporcionada. El modelo base es `mistralai/NemoChonk-Flash-422B-A24B-Preview`, pero no se detallan sus datos de entrenamiento en esta ficha.

## Capacidades

- Generacion de texto y razonamiento en multiples dominios (la evaluacion KLD cubre math, structured, tools, legal, grounding, chat, code y prose).
- Capacidad de vision nativa (Pixtral) integrada en el modelo base.
- Decodificacion especulativa MTP-5 para acelerar la generacion (hasta 5 tokens por paso).
- Soporte de tool calling / function calling (el dominio "tools" aparece en la evaluacion de calidad).
- Razonamiento multi-paso y agentes (dominio "grounding" y "structured" evaluados).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia de un MoE de 422B en estaciones de trabajo con 2x RTX PRO 6000 Blackwell: el paquete Flare permite cargar el modelo con TP2 y DCP2, con 86.80 GiB cargados por GPU y 7.56 GiB de KV cache por GPU, haciendo viable la ejecucion local de un modelo de gran escala.
- Evaluacion de calidad de cuantizacion agresiva: investigadores pueden medir el impacto de 2.55 bpw frente a MXFP4 usando la metrica KLD verificada (0.035468 nats, 90.63% top-1) y comparar por dominios (math 0.0054, code 0.0493, prose 0.1078).
- Generacion de codigo asistida: el dominio "code" tiene KLD de 0.0493 y el modelo soporta tool calling, lo que permite integrarlo en pipelines de desarrollo para autocompletado y generacion de funciones.
- Procesamiento de documentos con vision: al incluir Pixtral, el modelo puede extraer informacion de imagenes y documentos, util en tareas de grounding (KLD 0.0334).
- Razonamiento matematico y estructurado: los dominios math (0.0054) y structured (0.0092) presentan los KLD mas bajos, lo que lo hace adecuado para tareas de calculo y generacion de salidas estructuradas (JSON, tablas).
- Atencion al cliente con contexto largo: el KV cache usable de 1.638.400 tokens permite conversaciones multi-turno extensas con historial completo.
- Servicio de inferencia con concurrencia: con C=4 y MTP-5 se alcanzan 113.27 tok/s comunes (35.60 tok/s por peticion), adecuado para servir a varios usuarios simultaneamente.

## Benchmarks y rendimiento

| Metrica | Resultado medido (2x RTX PRO 6000 SECURE, host PCIe no-P2P) |
|---|---|
| EidoCat v2.2.0 ctrl32 Live KLD (512 posiciones, 8 dominios) | 0.035468 nats (90.63% top-1, mediana 0.000425) |
| KLD por dominio: math | 0.0054 |
| KLD por dominio: structured | 0.0092 |
| KLD por dominio: tools | 0.0158 |
| KLD por dominio: legal | 0.0210 |
| KLD por dominio: grounding | 0.0334 |
| KLD por dominio: chat | 0.0419 |
| KLD por dominio: code | 0.0493 |
| KLD por dominio: prose | 0.1078 |
| Cold Prefill 8K (0 cached) | 5.066,9 tok/s |
| Cold Prefill 32K (0 cached) | 5.050,2 tok/s |
| Decode 2K -> 128 (C=1, MTP-5) | 72,26 tok/s |
| Decode 32K -> 128 (C=1, MTP-5) | 70,35 tok/s |
| Decode 2K -> 128 (C=4, MTP-5) | 113,27 tok/s comunes (35,60 tok/s/req, 142,4 tok/s suma) |
| Integridad Stage-2 (36 capas / 72 shards TP2) | overflows = 0, spot_unpack_diffs = 0, max_reload_diff = 0.0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 86.80 GiB cargados por GPU en configuracion TP2 (2x RTX PRO 6000 Blackwell de 96 GiB), con 7.56 GiB de KV cache por GPU (15.0 GiB totales, 1.638.400 tokens KV con MTP-5 activo).
- GPU recomendadas: 2x NVIDIA RTX PRO 6000 Blackwell (`gb202`, 96 GiB VRAM/GPU) con TP2 + DCP2.
- No cabe en GPU consumer de gama alta (RTX 4090 de 24 GiB) dado el tamano de 181.4 GB del repo y los 86.80 GiB por GPU requeridos.
- Opciones de despliegue: Flare (`flare run eidonix/NemoChonk-Flash-422B-A24B-Preview-VLCE8-2.55bpw-TP2-FLARE --revision gb202`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: cold prefill de ~5.050-5.067 tok/s; decode de 72,26 tok/s (C=1, MTP-5) y 113,27 tok/s comunes (C=4). Medido en host PCIe no-P2P; se espera mayor rendimiento en PCIe P2P nativo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-VLCE8-2.55bpw-TP2-FLARE | 422B | 24B | no disponible (1.638.400 tokens KV) | apache-2.0 | Hugging Face (eidonix) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B | 24B | no disponible | no disponible en la ficha | Hugging Face (mistralai) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una variante cuantizada a 2.55 bpw, lo que introduce perdida de calidad respecto al modelo base en BF16; el KLD de 0.035468 nats y el 90.63% top-1 indican degradacion medible, especialmente en prosa (KLD 0.1078) y codigo (0.0493).
- Requiere hardware Blackwell (`gb202`) especifico y dos GPU de 96 GiB; no es desplegable en hardware convencional.
- El paquete esta orientado a un runtime concreto (Flare) y una revision (`gb202`), lo que limita la portabilidad a otros frameworks de inferencia.
- No se dispone de informacion sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el KLD de prosa (0.1078) sugiere mayor divergencia en generacion libre.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, cuya licencia no se detalla en esta ficha.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente sin validacion comunitaria extensa.
- El rendimiento medido se realizo en un host PCIe no-P2P; en otros entornos los numeros pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/eidonix/NemoChonk-Flash-422B-A24B-Preview-VLCE8-2.55bpw-TP2-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
