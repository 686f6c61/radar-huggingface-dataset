# eidonix/GLM-5.4-BVT-HYB-E4M3-3.30bpw

## Resumen

GLM-5.4-BVT-HYB-E4M3-3.30bpw es una cuantización post-entrenamiento (PTQ) del modelo base zai-org/GLM-5.4, publicada por el usuario eidonix. El modelo original es un transformer MoE de 754B parámetros totales con 76 capas MoE (L03–L78); esta versión comprime los pesos a una tasa efectiva de 3.3000 bits por peso (bpw) mediante el método BVT v4.1+ en configuración HYB-E4M3, sin QAD y sin capas Vernier.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 754B parámetros en un espacio drásticamente reducido: el checkpoint pesa 304 GB en safetensors (310 shards, 4.980 tensores), frente al tamaño del modelo base en precisión original. El autor reporta que la calidad se mantiene e incluso mejora respecto a builds previos de mayor tamaño: KLD de 0,07264 en eval_dev_384 (Top-1 93,38%) frente a 0,07575 del build de 3,42 bpw.

La cuantización está calibrada con el dataset EidoCal-PTQ v1.2.1 y empaquetada sobre la ABI de cable congelada de BVT v4 (bvt_pair_e4m3_v1, hyb_n32k64, P1_8K_D2, schedule L=16). El despliegue verificado usa el stack flare 0.7.11 con TP=4 / DCP=4 sobre 4× RTX PRO 6000 Blackwell, alcanzando 1.048.576 tokens de KV en VRAM pura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (76 capas MoE, L03–L78), modelo base GLM-5.4 cuantizado con BVT v4.1+ (HYB-E4M3) |
| Parametros totales | 754B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el checkpoint soporta 1.048.576 tokens de KV en VRAM con 4× RTX PRO 6000 Blackwell, TP=4/DCP=4) |
| Tipos de cuantizacion | PTQ BVT v4.1+ HYB-E4M3, 3.3000 bpw efectivos (W1 = 3.1862 bpw, W2 = 3.5145 bpw), Zero QAD, Zero Vernier |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (310 shards, 4.980 tensores, 304 GB, SHA256SUMS.txt verificado) |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-5.4 es un transformer MoE de 754B parámetros con 76 capas MoE (L03–L78). Esta versión aplica cuantización PTQ Step-0 con el método BVT v4.1+ en modo HYB-E4M3, sin QAD (quantization-aware distillation) y sin capas Vernier (single-plane, 0 capas Vernier). El empaquetado sigue la ABI de cable congelada bvt_pair_e4m3_v1 con tile_layout hyb_n32k64, sign_xor_mode hash_msb_d2 y codebook canónico P1_8K_D2 (sha256: 40a285275c54999379474637b900bf8081a1001f2f65405637095329caec1a49).

El schedule de tasas es L=16 con rate_ids [0,1,3,5,6,7], rate_k_step [3,4,5,6,7,8] y rate_s_bits [11,11,11,10,9,8]. La calibración se realizó con el dataset eidonix/eidocal-ptq v1.2.1 (commit e2698d159faf). El layout de paralelismo es TP=4 / DCP=4 sobre 304 shards BVT (0 claves ruteadas sombreadas). El tiempo de codificación completo de las 76 capas fue de 5,09 horas, con eff = 3.3000 bpw, mean_w1_nse = 0,01856 (17,31 dB) y mean_w2_nse = 0,01166 (19,33 dB). No se detalla la composición del dataset de entrenamiento del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto en dominios evaluados: structured_tools, grounded_chat, legal, science, tech_docs, general_prose, math y code (según el desglose de eval_dev_384).
- Uso de herramientas estructuradas (structured_tools es el dominio con mejor KLD: 0,02786 y Top-1 96,94%).
- Razonamiento matemático y generación de código (dominios math y code evaluados, con KLD 0,09917 y 0,10160 respectivamente).
- Capacidades multilingües: no disponible (el autor indica que el desglose polyglot/multilingual de eval_confirm_1152 está en progreso).
- Modelo base GLM-5.4 con arquitectura MoE de 76 capas y 754B parámetros totales.
- No se documentan capacidades de visión, audio ni thinking mode en la información disponible.

## Casos de uso

- Despliegue de un MoE de 754B en infraestructura reducida: con 304 GB de checkpoint y 3,30 bpw, el modelo puede servirse en 4× RTX PRO 6000 Blackwell con TP=4 / DCP=4, permitiendo inferencia de un modelo de escala frontera sin clústeres de A100/H100.
- Atención al cliente y chat con contexto largo: el checkpoint soporta 1.048.576 tokens de KV en VRAM pura con el stack flare 0.7.11, lo que permite conversaciones multi-turno con historiales muy extensos sin degradación por offload.
- Agentes con tool calling: el dominio structured_tools obtiene el mejor KLD del eval (0,02786, Top-1 96,94%), lo que indica baja degradación en la generación de llamadas a funciones y JSON estructurado.
- Generación de código asistida: el dominio code mantiene Top-1 93,02% con KLD 0,10160; adecuado para autocompletado y generación de código en pipelines, aunque con mayor divergencia que structured_tools.
- Razonamiento matemático y científico: dominios math (Top-1 93,50%) y science (Top-1 93,14%) permiten usar el modelo en resolución de problemas técnicos donde se prioriza la reducción de huella de memoria frente a la precisión máxima del modelo base.
- Evaluación de cuantizaciones y research de PTQ: el repo publica métricas KLD, Top-1, p99 y desglose por dominio, útil para investigadores que comparan métodos de cuantización de MoE a ~3,3 bpw.
- Servicio de documentos técnicos y legales: dominios legal (Top-1 94,00%) y tech_docs (Top-1 92,89%) con KLD moderado, adecuados para resumen y extracción sobre corpus especializados.

## Benchmarks y rendimiento

| Build | bpw efectivo | KL_pos ↓ | IC 95% | Top-1 ↑ | p99 ↓ |
|---|---:|---:|---|---:|---:|
| Prior v1.1.1 GLM-5.4 | 3,42 | 0,07575 | — | — | 1,278 |
| Prior v1.1.1 GLM-5.4 | 3,30 | 0,07374 | — | — | — |
| BVT v4.1+ + EidoCal v1.2.1 (este repo) | 3,3000 | 0,07264 | [0,06260; 0,08350] | 93,38% | 1,2046 |

Desglose por dominio de eval_dev_384 (48 filas por dominio):

| Dominio | KL (media pos) ↓ | Top-1 ↑ | p99 ↓ |
|---|---:|---:|---:|
| structured_tools | 0,02786 | 96,94% | 0,5699 |
| grounded_chat | 0,05892 | 92,08% | 0,8481 |
| legal | 0,06002 | 94,00% | 0,6266 |
| science | 0,07234 | 93,14% | 0,9428 |
| tech_docs | 0,07502 | 92,89% | 1,0739 |
| general_prose | 0,08619 | 91,44% | 1,1062 |
| math | 0,09917 | 93,50% | 1,6758 |
| code | 0,10160 | 93,02% | 2,0985 |

OOD-15 (15 documentos, 960 posiciones): Top-1 94,79% [93,02%; 96,46%], kl_median 0,00541, tv_mean 0,05242, kl_p95 0,11525, kl_pos_mean 0,04012 [0,02388; 0,06261]. El eval_confirm_1152 está en progreso. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 304 GB en safetensors; el despliegue verificado usa TP=4 / DCP=4, es decir, 4 GPU con al menos ~76 GB de pesos por GPU más KV cache y overhead.
- GPU recomendadas: 4× RTX PRO 6000 Blackwell (configuración verificada con flare 0.7.11 y --verify-weights PASS). No se documentan configuraciones alternativas.
- Consumer GPU: no disponible; un checkpoint de 304 GB no cabe en GPU de consumo individual.
- Opciones de despliegue: flare 0.7.11 (eidonix-ai/flare-recipes@fcb26b4, TP=4 / DCP=4). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Capacidad de contexto en VRAM: 1.048.576 tokens de KV en 4× RTX PRO 6000 Blackwell con TP=4 / DCP=4.
- Latencia y throughput: no disponibles.
- Tiempo de codificación (no de inferencia): 5,09 horas para las 76 capas MoE.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-BVT-HYB-E4M3-3.30bpw (este repo) | 754B totales (base) | 1.048.576 tokens KV en VRAM (config verificado) | KLD 0,07264 / Top-1 93,38% (eval_dev_384) | MIT | Hugging Face (304 GB) |
| GLM-5.4 BVT v1.1.1 3,42 bpw (prior) | 754B totales (base) | no disponible | KLD 0,07575 / Top-1 no disponible; p99 1,278 | MIT (base) | no disponible |
| GLM-5.4 BVT v1.1.1 3,30 bpw (prior) | 754B totales (base) | no disponible | KLD 0,07374 | MIT (base) | no disponible |
| zai-org/GLM-5.4 (base sin cuantizar) | 754B totales | no disponible | referencia de calidad | MIT | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: la cuantización a 3,30 bpw introduce divergencia distribucional medible (KLD pos media 0,07264); los dominios general_prose, math y code presentan los KLD más altos (0,086–0,102) y p99 de hasta 2,0985 en code, lo que indica colas de error más pronunciadas.
- Dos tokens atípicos en Python (py_difflib.py y py_request.py) contribuyen de forma desproporcionada al KL medio en OOD-15, lo que sugiere mayor fragilidad en ciertos fragmentos de código.
- Limitaciones de idioma: no se ha publicado el desglose multilingüe (eval_confirm_1152 en progreso), por lo que el comportamiento en idiomas distintos del inglés no está verificado.
- Restricciones de licencia: licencia MIT según la model card; el modelo base zai-org/GLM-5.4 se distribuye también bajo MIT. No obstante, el autor remite a la LICENSE incluida.
- Caveats de producción: el checkpoint requiere 304 GB de almacenamiento y una configuración multi-GPU verificada (4× RTX PRO 6000 Blackwell, TP=4/DCP=4) con el stack flare 0.7.11. La cuantización es PTQ Step-0 sin QAD, por lo que no hay ajuste posterior al modelo base tras la cuantización. El repo tiene 0 descargas y 0 likes en la fecha de creación (2026-12-31), por lo que no hay validación externa de la comunidad. El eval_confirm_1152 no está finalizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eidonix/GLM-5.4-BVT-HYB-E4M3-3.30bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Repositorio de código BVT: https://github.com/eidonix-ai/bvt
- Dataset de calibración: https://huggingface.co/datasets/eidonix/eidocal-ptq
- Recetas de despliegue flare: eidonix-ai/flare-recipes (commit fcb26b4)
