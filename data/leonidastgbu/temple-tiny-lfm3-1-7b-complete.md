# LeonidasTGBU/Temple-Tiny-LFM3-1.7B-Complete

## Resumen
Temple-Tiny-LFM3-1.7B-Complete es un paquete de publicacion autocontenido creado por el usuario LeonidasTGBU en torno a un modelo causal de la familia LFM3 (linaje Liquid Foundation Models), identificado en el Hub como `Lfm3ForCausalLM`, con 1.728.801.536 parametros. Incluye pesos en safetensors de un unico shard (3,22 GiB, repo de 4,0 GB), junto con parches de motor (`temple_vllm_plugin`, kernels de serving), scripts de engramas y artefactos cuantizados H-Tern de 5 trits. El problema que aborda es disponer de un paquete reproducible (checksums SHA-256) que combine pesos, plugins de inferencia y compresion de KV cache para servir el modelo con ventanas de contexto de hasta 262.144 posiciones.

El dato diferencial no es el modelo base, sino el conjunto de comprobaciones de "roofline" y de compresion de caché: se reporta una compresion de la KV cache con attention latente (MLA) y subtensionado kv de ratio 24,38 respecto a BF16 (924 frente a 22.528 bytes por token), que reduce el contexto de 200.000 tokens de 4,196 GiB a 0,1721 GiB. Tambien se reporta un test de recuperacion de aguja en contexto largo (needle-in-a-haystack) con 4 aciertos sobre 4 y un recall de 1,0 en las posiciones 20.000, 80.000, 140.000 y 190.000. El modelo esta orientado a generacion de texto conversacional, sin MoE ni multimodalidad, y se distribuye sin licencia ni idiomas declarados, por lo que su evaluacion en produccion exige precaucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal LFM3 (`Lfm3ForCausalLM`), 24 capas totales con 11 capas de attention, 16 heads de consulta y 4 de KV, head_dim 128, RoPE con theta 1.000.000 |
| Parametros totales | 1.728.801.536 |
| Parametros activos | No aplica: `is_moe: false` |
| Longitud de contexto | 262.144 posiciones (`max_position_embeddings`) |
| Tipos de cuantizacion | BF16 (pesos publicados) y artefactos H-Tern de 5 trits con `packed_5trit_kernel.py`; no se documentan GGUF ni AWQ |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (1 shard, 3,22 GiB) |
| Vocabulario | 128.000 tokens |
| Dimensior oculta | 2048 |
| Cache KV | BF16: 22.528 bytes/token; MLA con sub4 kv: 924 bytes/token (ratio 24,38) |

## Arquitectura y entrenamiento
La arquitectura declarada es `lfm3`, un transformer causal con 24 capas de las cuales 11 son capas de attention y el resto corresponde a las capas no atencionales propias de este linaje. La attention usa 16 cabezas de consulta y 4 de key/value con `head_dim` de 128, y se sirve mediante un esquema de attention latente (MLA) con dimension latente `d_c` de 128 y dimension RoPE `d_r` de 64, lo que permite recomprimir la memoria de la cache. El encoder posicional usa RoPE con `rope_theta` de 1.000.000 y, segun el recibo de serving, `yarn_factor: 1.0`, es decir, sin escalado YaRN adicional en la prueba a 200.000 posiciones.

No hay informacion alguna sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron etapas de RLHF, DPO o fine-tuning instruccional. El paquete incluye, junto a los pesos, dos sistema de sidecar llamados "Engram": uno de tipo Quad/Tri-Donor (`engrams/quad/`) con `base_nll` de 4,078233 y `true_engram_nll` de 3,837802, y un cartucho Cuckoo v2 (`engrams/v2/`) que declara reducir la NLL de 3,788162 a 0,381376 (`nll_gain` de 3,406786). Se trata de metricas autoreportadas por el autor en la model card, sin validacion externa ni descripcion metodologica suficiente para reproducirlas.

## Capacidades
- Generacion de texto autoregresiva en modo conversacional, con plantilla de chat no documentada.
- Regresion sobre contextos de hasta 262.144 tokens gracias a RoPE con theta de 1.000.000; en la prueba incluida se valida hasta 200.000.
- Recuperacion de informacion en contextos largos: needle-in-a-haystack con 4/4 aciertos en profundidades 0,1, 0,4, 0,7 y 0,95.
- Cuantizacion a 5 trits con kernel propio (`packed_5trit_kernel.py`) como opcion de despliegue.
- Serving con vLLM mediante plugin empaquetado (`temple_vllm_plugin`) y kernels de serving adyacentes.
- No se declaran capacidades de vision, audio, tool calling, function calling, uso de agentes ni modo de razonamiento explicito.
- No se declara soporte multilingue; no hay evaluacion de idiomas en la informacion disponible.

## Casos de uso
- Analisis de documentos extensos de una sola pasada: con 262.144 tokens de ventana y 0,1721 GiB de cache KV en modo MLA a 200.000 tokens, el modelo puede cargar contratos, expedientes o informes completos sin troceado, algo imposible en modelos de 4K a 8K sin recuperacion externa.
- Procesamiento de repositorios de codigo en local: la ventana permite incluir varios ficheros y su contexto de cabeceras; no obstante, al no declararse entrenamiento en codigo ni benchmarks, el uso debe validarse con pruebas propias antes de integrarlo en CI/CD.
- Despliegue de un asistente conversacional en una unica GPU consumer: 1,73 BB de parametros en BF16 ocupan unos 3,46 GB de pesos (`weight_bytes` de 3.457.635.448), de modo que cabe en tarjetas de 8-12 GB junto con la cache.
- Investigacion de tecnicas de compresion de cache KV: el paquete sirve como banco de pruebas para MLA con subtensionado k4v2 (perfil `k4v2_g128`) y para medir ratios de compresion (24,38x) frente a BF16 en tareas de recuperacion.
- Experimentacion con cuantizacion de baja precision: los artefactos H-Tern de 5 trits permiten evaluar si un modelo de 1,7 BB mantiene calidad con kernels propios frente a BF16.
- Evaluacion y auditoria de modelos: el manifiesto `SHA256SUMS.txt` permite verificar la integridad de pesos y scripts, requisito habitual en entornos de investigacion reproducible y comparativas internas.
- Prototipos de servidor con vLLM: el plugin `temple_vllm_plugin` y las recetas de `vllm serve --max-model-len 16384 --gpu-memory-utilization 0.85` permiten levantar un endpoint compatible con la API de OpenAI en cuestión de minutos (no se declara `endpoints_compatible` mas alla del tag).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas son autoreportadas en la model card y corresponden a pruebas de infraestructura:

| Prueba | Metrica | Valor |
|---|---|---|
| Engram Quad/Tri-Donor | `base_nll` / `true_engram_nll` / `shuffled_hash_nll` | 4,078233 / 3,837802 / 4,066825 |
| Engram v2 Cuckoo | `base_nll` / `plugged_nll` / `nll_gain` | 3,788162 / 0,381376 / 3,406786 |
| Compresion KV (MLA sub4) | Ratio / bytes por token / GiB a 200K | 24,38 / 924 / 0,1721 |
| Compresion KV (BF16) | Bytes por token / GiB a 200K | 22.528 / 4,196 |
| NIAH a 200.000 tokens | Aciertos / recall | 4/4 / 1,0 |
| Error numerico RoPE | Error maximo en fp64 | 1,192e-07 |

## Requisitos de hardware
- Pesos en BF16: 3.457.635.448 bytes (3,22 GiB), por lo que la inferencia requiere al menos ~4 GB de VRAM libre mas cache y activaciones.
- Caben en GPU consumer: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; en tarjetas de 8 GB es viable con contexto reducido.
- GPU de datacenter recomendadas: A100 40/80 GB, H100, L40S y A10G, principalmente si se abre el contexto completo de 262.144 tokens; en MLA la cache a 200K son 0,1721 GiB, mientras que en BF16 son 4,196 GiB, lo que marca la diferencia entre una configuracion y otra.
- Opciones de despliegue: `transformers` (AutoModelForCausalLM con `trust_remote_code=True`, bfloat16, `device_map="auto"`), vLLM con el plugin empaquetado y `--max-model-len` configurable, y ejecucion con engramas via `run_with_engrams.py`.
- Latencia y throughput: no disponibles de forma completa; la model card menciona una comprobacion `check3_3x_tok_s_roofline` cuyo resultado queda truncado en la informacion proporcionada, de modo que no pueden citarse cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado | Notas |
|---|---|---|---|---|---|
| Temple-Tiny-LFM3-1.7B-Complete | 1,73 BB (no MoE) | 262.144 | No disponible | Solo metricas de infraestructura del autor | Requiere `trust_remote_code`; paquete con parches |
| Qwen2.5-1.5B-Instruct | 1,54 BB | 32.768 | Apache 2.0 | Benchmarks publicos (MMLU, HumanEval, GSM8K) | Sin MLA ni paquete de engramas |
| Llama-3.2-1B-Instruct | 1,24 BB | 131.072 | Llama 3.2 Community License | Benchmarks publicos | Licencia con condiciones de uso aceptable |
| SmolLM2-1.7B-Instruct | 1,71 BB | 8.192 | Apache 2.0 | Benchmarks publicos | Mismo rango de tamano, contexto mucho menor |

La ventaja declarada de Temple-Tiny-LFM3 es la ventana de 262.144 tokens con cuantizacion de cache via MLA, muy por encima de alternativas de 1-2 BB de codigo abierto; la principal desventaja es la ausencia de licencia explicita, de benchmarks comparables y de documentacion sobre entrenamiento o idiomas, frente a rivales con licencia Apache 2.0 y evaluaciones verificables.

## Limitaciones y advertencias
- Licencia no disponible: no se especifica permiso de uso comercial, redistribucion ni modificacion; su uso en produccion es juridicamente incierto.
- Idiomas no disponibles: no hay listado de idiomas soportados ni evaluacion multilingue, por lo que no debe asumirse buen rendimiento en castellano.
- `trust_remote_code=True` es obligatorio para cargar el modelo con `transformers`, lo que implica ejecutar codigo del autor; conviene auditar la implementacion antes de desplegarlo.
- Las metricas de engramas y de compresion de cache son autoreportadas en la model card y no hay articulo, laboratorio ni evaluacion independiente que las respalde.
- Riesgo de alucinacion y calidad conversacional desconocidos: no hay benchmarks de MMLU, GSM8K, HumanEval ni evaluaciones humanas.
- El recibo de serving aparece truncado en la informacion proporcionada (bloque `check3_3x_tok_s_roofline`), por lo que las afirmaciones de rendimiento no son verificables.
- El repositorio tiene 0 descargas y 0 likes y una ventana de creacion de 31 segundos entre creacion y ultima actualizacion, lo que sugiere un paquete recien generado sin validacion de la comunidad.
- Los scripts incluidos (`dual_engram_coadapt.py`, `packed_5trit_kernel.py`, `engram_cartridge_v2.py`) se distribuyen sin documentacion de seguridad; su ejecucion puede afectar a la reproducibilidad si no se fijan versiones de dependencias.

## Enlaces
- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-LFM3-1.7B-Complete
- Manifiesto de integridad (incluido en el repo): `SHA256SUMS.txt`
- Plugin de vLLM (incluido en el repo): `engine_patches/temple_vllm_plugin`
- Scripts de engramas (incluidos en el repo): `engine_patches/scripts/engram_cartridge_v2.py`, `engine_patches/scripts/dual_engram_coadapt.py`, `engine_patches/scripts/packed_5trit_kernel.py`
- No se han encontrado papers, blogs ni repositorios externos en la informacion disponible.
