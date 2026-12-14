# Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q4_K-Pascal-GP102-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Q4_K-Pascal-GP102-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B (arquitectura MoE, licencia Apache 2.0) publicada por el usuario Beer-Gut-Boomer. No es un modelo nuevo, sino un empaquetado especifico orientado a hardware antiguo: GPUs NVIDIA Pascal GP102 (sm_61, Quadro P6000, Tesla P40, GTX 1080 Ti) que carecen de Tensor Cores FP16/BF16. El autor aplica una mezcla de cuantizacion Q4_K para los tensores MoE enrutados y Q8_0/F32 para los tensores criticos (atencion, tronco Gated DeltaNet, cabezas de salida), con el objetivo de maximizar el rendimiento en dichas GPUs.

El repositorio incluye ademas un drafter especulativo DFlash2 (K=7) en Q8_0 y un proyector de vision F16 (mmproj), lo que habilita inferencia multimodal. Se distribuye como un engine multi-GPU propio (sFNX) alojado en GitHub, no como un GGUF generico compatible con llama.cpp. El modelo base Qwen4-35B-A3B es un MoE con capacidades de razonamiento, codigo y vision; esta variante se etiqueta como "uncensored" (sin censura de alineamiento).

La relevancia actual es de nicho: permite ejecutar un modelo MoE de gran tamano en rigs de doble GTX 1080 Ti o Quadro P6000, hardware con escasa VRAM (11 GB por tarjeta) y sin soporte nativo de precision reducida, mediante un esquema de offload de embeddings a RAM y cache dinamica de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido con tronco Gated DeltaNet (ssm_*) y atencion; vision projector qwen3vl_merger |
| Parametros totales | 35B (segun el identificador; alcance del recuento sin verificar) |
| Parametros activos | A3B (aprox. 3B activos, segun el identificador; sin verificar) |
| Longitud de contexto | Hasta 131K en 2x Quadro P6000/Tesla P40; 32K en 2x GTX 1080 Ti (segun la model card) |
| Tipos de cuantizacion | Q4_K (tensores MoE enrutados), Q8_0 (atencion, ssm, shared experts, LM head, embeddings por capa), F32 (normas, routers, escalas); 6.17 BPW global |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards principales, drafter DFlash2 Q8_0, mmproj F16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que combina atencion con un tronco Gated DeltaNet (tensores identificados como ssm_*), shared experts y expertos enrutados por capa (ffn_gate_exps, ffn_up_exps, ffn_down_exps). La cuantizacion del autor mantiene los 123 tensores MoE enrutados en Q4_K con bloques de 144 B (qs[128] alineado a linea de cache GP102), mientras que 431 tensores criticos (atencion, ssm, shared experts, LM head de 6+2 y per_layer_token_embd) permanecen en Q8_0, y 358 tensores (normas, routers, escalas) en F32. El autor declara una auditoria de 912/912 tensores sin BF16, FP16 ni cuantizaciones IQ* con tablas LUT.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base empleo RLHF/DPO. La model card menciona el uso de decodificacion especulativa mediante un drafter DFlash2 de 5 capas en Q8_0 con K=7, y un esquema de offload de embeddings (token_embd y per_layer_token_embd, 20,77 GiB) a RAM del host para liberar VRAM. El engine sFNX implementa kernels gu_q4k_launch y dn_q4k_launch optimizados para sm_61 (47 registros, 0 spills, coseno 0.999968).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento matematico: el autor reporta 9/10 en AIME 2024.
- Razonamiento multi-paso y modo agentico (la model card enlaza una guia de agent harness).
- Vision: incluye proyector multimodal mmproj-Qwen4-35B-A3B-F16 (qwen3vl_merger, projection_dim=2048) para entrada de imagenes.
- Soporte de decodificacion especulativa mediante drafter DFlash2 (K=7).
- Etiquetas think para modo de razonamiento (mencionadas en la model card).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Inferencia en hardware Pascal legacy: desplegar un MoE de 35B en rigs de 2x GTX 1080 Ti (11 GB) o 2x Quadro P6000/Tesla P40, aprovechando el offload de embeddings a RAM y la cache dinamica de expertos (FNX_ARENA=1).
- Razonamiento matematico asistido: usar el modelo para resolver problemas tipo competicion (AIME), donde el autor reporta 90% de acierto, con el drafter DFlash2 reduciendo latencia.
- Analisis de imagenes en entornos sin VRAM libre: el proyector de vision puede ejecutarse en CPU (build_race.sh bin/sfnx-vision) liberando VRAM para los pesos principales.
- Agentes multi-paso: la model card incluye una guia de agent harness y el modelo soporta contexto de hasta 131K en configuraciones de 48 GB, adecuado para tareas agenticas con historial largo.
- Experimentacion con cuantizacion para sm_61: el repo sirve como referencia reproducible (auditoria 912/912 tensores, SHA256SUMS) para investigadores que estudien tecnicas de cuantizacion en GPUs sin Tensor Cores.
- Despliegue en servidores con CPU Intel Xeon E5 v2 (Ivy Bridge): el paquete declara compatibilidad con CPUs sin AVX2/FMA3/BMI2/AVX-512, util para granjas de servidores antiguos.
- Sustitucion de modelos censurados en investigacion: la variante "uncensored" permite estudiar comportamiento sin filtros de alineamiento (con las advertencias eticas correspondientes).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Resultado | Notas |
|---|---|---|
| AIME 2024 (N=10) | 90,0% (9/10) | Coincide con la variante Q8_0 pura, segun el autor |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 19,75 GiB de pesos en GPU (10,11 GiB por tarjeta en 2 GPUs); 20,77 GiB de embeddings residentes en RAM del host.
- 2x Quadro P6000 (48 GB) o 2x Tesla P40 (48 GB): ~13,0 GiB por tarjeta, 100% VRAM, contexto 131K + DFlash2, con +15,0 GiB totales libres.
- 2x GTX 1080 Ti (11 GB, 484 GB/s GDDR5X): 8.704/8.702 MiB por tarjeta con FNX_ARENA=1 y reserva de 1024 MiB, 32K de contexto + DFlash2, ~2,5 GiB libres por tarjeta.
- 4x GTX 1080 Ti (44 GB) u 8x GP102: configurar FNX_NCARD=4 u 8.
- CPU: Intel Xeon E5 v2 (Ivy Bridge, 2013) o superior, sin necesidad de AVX2/FMA3/BMI2/AVX-512.
- RAM del sistema: recomendado >= 32 GB (>= 64 GB ideal); opcion FNX_NGRAM=disk sobre NVMe.
- Despliegue: engine propietario sFNX (build_race.sh, con GUI GTK3 opcional) y frontend Python (regex, jinja2, psutil). No se menciona compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Q4_K-Pascal-GP102 (este) | 35B (3B activos, sin verificar) | 32K-131K | Q4_K/Q8_0/F32 | Apache 2.0 | Optimizado para sm_61 |
| Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102 (hermano) | 35B (3B activos, sin verificar) | no disponible | 100% Q8_0 + F32 | Apache 2.0 | Maxima precision en Pascal |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos, sin verificar) | no disponible | original (BF16/FP16) | Apache 2.0 | Modelo upstream |

No se dispone de datos de rendimiento comparativos entre estas variantes mas alla del AIME 2024 (9/10 en ambas variantes Pascal, segun el autor).

## Limitaciones y advertencias

- Modelo etiquetado como "uncensored": puede generar contenido sin filtros de alineamiento; requiere revision y politicas de uso en produccion.
- El recuento de parametros (35B totales, 3B activos) no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Dependencia de un engine propio (sFNX) y configuraciones especificas; no es un GGUF generico para llama.cpp/Ollama.
- El benchmark AIME 2024 se declara con N=10, muestra muy pequena y no verificada de forma independiente.
- Idiomas soportados no disponibles; el rendimiento multilingue no esta documentado.
- Compatibilidad limitada a hardware Pascal GP102 y CPUs Ivy Bridge o superiores; otras arquitecturas no estan validadas.
- Riesgo de alucinacion inherente al modelo base; no hay evaluacion publicada al respecto en esta variante.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de alineamiento puede implicar riesgos legales y reputacionales segun el contexto de despliegue.
- 0 descargas y 0 likes en el momento de la ficha: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q4_K-Pascal-GP102-GGUF
- Engine multi-GPU sFNX: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Variante Q8_0 hermana: https://huggingface.co/Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102-GGUF
- Guia de vision y agentes: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race/blob/main/docs/AGENT_HARNESS_AND_VISION_GUIDE.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Engine sFNX original: https://github.com/johnfink8/sfnx
