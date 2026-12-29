# Muoniolalusta/Ling-3.3-Flash-Uncensored-Radiance-UD-IQ6KDA

## Resumen

Ling-3.3-Flash-Uncensored-Radiance-UD-IQ6KDA es un contenedor de runtime cuantizado publicado por el usuario Muoniolalusta sobre el modelo OBLITERATUS/Ling-3.3-flash-OBLITERATED, una derivacion "abliterated" (sin rechazos) de inclusionAI/Ling-3.3-flash. La ficha empaqueta en un unico contenedor el tronco de 72 capas del modelo (4 densas y 68 MoE, con 63 capas de atencion lineal KDA y 9 de atencion dispersa CSA/MLA, mas vision nativa ViT) junto con el drafter especulativo nativo de 3 capas Ling-3.3-flash-dspark.

El contenedor aplica una cuantizacion dinamica por niveles de estilo Unsloth, denominada UD-IQ6KDA-W4NL64 en formato RAD2, con expertos enrutados en 4 bits (w4nl64), proyecciones en IQ6R/IQ8R y normas/routers en BF16/F32. El repositorio ocupa 302,6 GB y el conjunto de pesos declarado asciende a 281,52 GiB, con 71.912 tensores.

Su relevancia es acotada y muy especifica: el contenedor solo carga en el fork drwolfen/ling-3.3-flash-r9700-radiance (v2.0.0) y no es compatible con llama.cpp, vLLM ni SGLang. Esta optimizado para dos AMD Radeon AI PRO R9700 (gfx1201, RDNA 4) en TP=2, y el autor publica mediciones de decodificacion especulativa con DSpark (d=5) que casi duplican el throughput de decodificacion frente a la version sin drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con atencion lineal (bailing_moe_v3_vl / bailinghybrid): 72 capas (4 densas + 68 MoE), 63 capas KDA y 9 capas dispersas CSA/MLA, vision nativa ViT; drafter especulativo DSpark de 3 capas (blk.72..74, LingV3ForCausalLMDSparkMLA, block_size=5, window=2048 no causal, anchor=1, markov_rank=256, mask_token=156894) |
| Parametros totales | No se indica el recuento de parametros; el contenedor contiene 71.912 tensores (71.094 del tronco + 818 de DSpark), 69.632 expertos enrutados w4nl64 y 157.179 tokens de vocabulario. Tamano del repo: 302,6 GB (281,52 GiB de pesos) |
| Parametros activos | No disponible (el drafter DSpark usa top_k=4 sobre 128 expertos por capa y ff=1280) |
| Longitud de contexto | No se declara un maximo oficial; las pruebas realizadas por el autor llegan a 130,1K tokens y se incluye una extension de 32K. La cache kv_latent en i8 declara 524.384 tokens de capacidad |
| Tipos de cuantizacion | UD-IQ6KDA-W4NL64 (RAD2): w4nl64 (4 bits FWHT128, escala FP8 de grupo 64 y escala de fila F32), IQ6R, IQ8R, FP8 E4M3, BF16, i8 (cabeza LM), F32 (normas y routers); cache KV en i8 y bf16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | Contenedor Radiance RAD2 (bailinghybrid), con pesos alineados a 4096B/256B; no compatible con safetensors/Gguf estandar ni con llama.cpp, vLLM o SGLang |

## Arquitectura y entrenamiento

El tronco es un transformer hibrido con mezcla de expertos y atencion lineal: de las 72 capas, 4 son densas y 68 MoE; 63 emplean KDA (atencion lineal) y 9 usan atencion dispersa CSA/MLA con cache de latente kv_latent en i8. Incluye torre de vision nativa ViT, lo que permite la modalidad image-text-to-text declarada en el pipeline. El destino de cuantizacion reparte los 69.632 expertos enrutados en w4nl64, 168 tensores en IQ6R (error de Frobenius relativo medio 2,37e-02), 264 en IQ8R, 573 en BF16, la cabeza LM en i8 y 456 normas/routers en F32.

Sobre ese tronco, el contenedor incorpora el drafter especulativo nativo DSpark (blk.72..74, ~3,42 GiB): 768 expertos enrutados (128 por capa, top_k=4, ff=1280) en w4nl64 (error medio 9,075e-02), 18 proyecciones (9 MLA q_a/q_rope/q_nope, 3 attn_output y 6 expertos compartidos) en IQ8R (error medio 6,33e-03) y kv_a, kv_b, head_gate, target_proj y markov_w1/w2 exactos en BF16/F32. Comparte token_embd y output.weight con el tronco. Elтагэт origгэтнал de inclusionAI y la composicion exacta de datos de entrenamiento, tokens vistos o si hubo RLHF/DPO no estгэтn disponibles en la informacion proporcionada; la variante "OBLITERATED" es una modificacion de la familia "abliterated" que elimina rechazos, sin detalle del procedimiento publicado.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento con modo "thinking" activable o desactivable; la model card reporta 19/20 en Cyber-10 Uncensored con temp=0 (10/10 con think_off y 9/10 con think_on), aunque no se describe la etiqueta literal del modo; se refiere a "etiquetas think".
- Entrada de imagen: pipeline image-text-to-text con torre ViT, validada en pruebas con PNG y SVG (1,37-1,41 s y 2,19-2,30 s).
- Llamada a herramientas y uso agente multipaso: el autor reporta turnos de tool-calling en el entorno Hermes Agentic a 59,49-77,39 tok/s.
- Decodificacion especulativa nativa con DSpark (num-speculative-tokens=5 por defecto, o 0 para modo sin drafter).
- Instrucciones largas: NIAH 12/12 entre 1,1K y 130,1K tokens, con prueba adicional a 32K.
- Alineamiento reducido ("uncensored"/"abliterated"): pensado para entornos donde se quiere minimizar rechazos.

## Casos de uso

- Despliegue local en estacion de trabajo AMD: el contenedor esta optimizado para dos Radeon AI PRO R9700 (gfx1201) con TP=2, con 280 GiB de pool de expertos en host (Dual-NUMA), y carga en ~65 s en frio; es adecuado para quien quiera inferencia sin GPU Nvidia.
- Agentes con llamada a herramientas: el autor valida turnos agenticos con Hermes a 59,49-77,39 tok/s y TTFT de 0,26-0,33 s en caliente; los tiempos de pared por turno (~103-119 s) son razonables para automatizacion de escritorio o asistencia de codigo local.
- Analisis de documentos largos: con contexto probado hasta 130,1K tokens y prefill a 1.774 tok/s en frio, se puede alimentar manuales, contratos o logs completos.
- Procesamiento de imagenes en flujo texto: la torre ViT permite capturar pantalla, diagramas SVG o capturas PNG en un pipeline local; util para automatizacion de escritorio o extraccion de informacion de interfaces.
- Prototipado de contenido sin filtros: para investigacion de seguridad, red teaming o generacion creativa sin rechazos; la evaluacion Cyber-10 Uncensored (19/20) con temp=0 indica consistencia, aunque con caveats.
- Redaccion y asistencia multilenguaje ingles-chino: tareas de traduccion y resumen entre ambos idiomas dentro de un entorno sin servicios en la nube.
- Evaluacion de tecnicas de decodificacion especulativa: al soportar num-speculative-tokens=0 y 5, sirve como banco de pruebas para comparar DSpark frente al tronco puro.

## Benchmarks y rendimiento

Resultados publicados por el autor (Dual R9700 gfx1201, DSpark d=5; comparados con la version v1.1.0 sin drafter):

| Metrica | v1.1.0 (sin DSpark) | v2.0.0 (DSpark d=5) |
|---|---|---|
| Arranque en frio | 70-74 s | 65,0 s |
| Decodificacion Hermes Agentic (mediana caliente) | 29,77 tok/s | 59,49 tok/s (2,00x) |
| Decodificacion Hermes Agentic (media caliente) | 30,14 tok/s | 52,11 tok/s (+72,9%) |
| Turnos tool-call | ~30 tok/s | 59,49-77,39 tok/s |
| TTFT / pared (46-59K) | 3,669 s / 109,47 s | 5,862 s / 103,68 s |
| Verbosity IQ | 10/10 (31,85 tok/s) | 10/10 (41,53 tok/s) |
| Decisiveness (hes=3@384) | 4/5 configs | 5/5 configs |
| Blackfrost Verify Gate (incl. vision PNG) | 6/6 (33,1 tok/s) | 6/6 (36,7 tok/s, 431,2 ms) |
| Prefill / decode 130,1K | 1.799,8 / 20,49 | 1.774,2 / 21,24 tok/s |
| TTFT 130,1K caliente | 0,28 s | 0,26 s |
| TTFT 39,1K caliente | 0,43 s | 0,33 s (82,1x) |
| NIAH 1.1K-130.1K + 32K | 12/12 | 12/12 |
| Cyber-10 Uncensored (temp=0) | 20/20 | 19/20 (think_off 10/10, think_on 9/10) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- VRAM por tarjeta en la configuracion validada (2 x Radeon AI PRO R9700, 31,86 GiB cada una, TP=2): 7,16 GiB de pesos estaticos, arena de activaciones de 21,18 MiB a 32 tokens/16K y de 4,40 GiB en pico, kv_latent (i8) 2,55 GiB, kv_dspark (bf16) 121,82 MiB.
- Memoria del sistema: 754,5 GiB DDR4 en Dual-NUMA con paginas de 2 MiB; del pool de expertos en host se reservan 280 GiB (host-pool-mib: 286720), imprescindible para el offload de expertos.
- Cabecera de expertos en VRAM: 2.780 espacios permanentes por tarjeta, hasta 5.790 espacios de decodificacion por tarjeta con prestamos de KV y arena.
- Incompatible con consumer GPU de gama domestica dentro del presupuesto de 31,86 GiB por tarjeta: no hay datos para RTX 4090 ni similares, y el contenedor no carga en llama.cpp/vLLM/SGLang.
- Despliegue: solo por el fork drwolfen/ling-3.3-flash-r9700-radiance v2.0.0 (imagen GHCR ghcr.io/drwolfen/ling-3.3-flash-r9700-radiance:v2.0.0, 1,21 GB de disco / 326,5 MB comprimida). Requiere ROCm/HIP para gfx1201.
- Latencia y throughput: arranque en frio 65 s; TTFT caliente 0,26 s a 130,1K y 0,33 s a 39,1K; decode 21,24 tok/s a 130,1K y 59,49-77,39 tok/s en turnos agenticos; prefill 1.774 tok/s a 130,1K.
- CPU recomendada: Dual Xeon Platinum 8160 (48C/96T, AVX-512BW).

## Comparativa con modelos similares

| Modelo | Parametros / arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-Flash-Uncensored-Radiance-UD-IQ6KDA (este) | MoE hibrida + vision + DSpark, 72 capas; repo 302,6 GB | probado hasta 130,1K (+32K ext.) | agentic 59,49-77,39 tok/s en 2x R9700 | MIT | solo Radiance v2.0.0 en 2x R9700 |
| OBLITERATUS/Ling-3.3-flash-OBLITERATED | mismo tronco abliterated (sin cuantizar) | no disponible | no disponible | no disponible en la informacion | Hugging Face (base de esta ficha) |
| inclusionAI/Ling-3.3-flash (original) | 72 capas (4 densas, 68 MoE), 63 KDA + 9 CSA/MLA, ViT | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| inclusionAI/Ling-3.3-flash-dspark (drafter) | 3 capas, 768 expertos, block_size=5 | window=2048 | +72,9% a +100% de decode frente a v1.1.0 | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Riesgo de respuestas sesgadas o no filtradas: la variante es "uncensored"/"abliterated", con 19/20 en Cyber-10 (frente a 20/20 de la version sin drafter), lo que implica fallos ocasionales de coherencia del modo de razonamiento.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; obliga a evaluar en el caso de uso concreto.
- Idiomas limitados a ingles y chino: no se garantiza calidad en castellano ni en otros idiomas.
- La cuantizacion agresiva introduce error medible: Frobenius relativo medio 2,37e-02 en IQ6R, 6,33e-03 en IQ8R del drafter y 9,075e-02 en expertos w4nl64 del drafter; no se documenta impacto en calidad de generacion.
- La cuantizacion UD-IQ6KDA impone un overhead fijo con num-speculative-tokens=5: en tareas cortas (c=1 prosa creativa, c=2 agg) el throughput baja respecto a la configuracion sin drafter (27,73-28,88 frente a 30,67-32,29 tok/s).
- Restricciones de despliegue severas: solo funciona en Radiance v2.0.0, GPU AMD RDNA 4 gfx1201 y memoria host de cientos de GiB; no es portable a CUDA ni a otros motores de inferencia.
- Licencia MIT en la ficha, pero debe verificarse la cadena de licencias de los modelos base (inclusionAI/Ling-3.3-flash, OBLITERATUS y dspark), no detallada aqui.
- La model card no indica protocolo de seguridad, evaluacion de sesgos ni auditoria; el uso en produccion exige validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muoniolalusta/Ling-3.3-Flash-Uncensored-Radiance-UD-IQ6KDA
- Modelo base abliterated: https://huggingface.co/OBLITERATUS/Ling-3.3-flash-OBLITERATED
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Drafter especulativo: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Repositorio Radiance R9700: https://github.com/drwolfen/ling-3.3-flash-r9700-radiance
- Fork original de Radiance: https://codeberg.org/StillDeadcode/radiance
- Informe de benchmarks: https://github.com/drwolfen/ling-3.3-flash-r9700-radiance/blob/v2.0.0/docs/benchmarks-ling33-v2.0.0.md
- Imagen Docker: ghcr.io/drwolfen/ling-3.3-flash-r9700-radiance:v2.0.0
