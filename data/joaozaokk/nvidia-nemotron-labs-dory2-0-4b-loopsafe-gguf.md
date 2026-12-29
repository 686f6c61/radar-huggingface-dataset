# JoaoZaokk/NVIDIA-Nemotron-Labs-Dory2.0-4B-LoopSafe-GGUF

## Resumen

Dory 2.0 4B es un modelo de lenguaje de 4.100 millones de parametros desarrollado por NVIDIA Nemotron Labs, con arquitectura de transformer recurrente (recurrent transformer) en el que la misma pila de capas se aplica varias veces (K pasadas o "loops") por token generado. El autor JoaoZaokk publica en este repositorio una familia de cuantizaciones GGUF especificas para `llama.cpp`, bautizadas LoopSafe, disenadas para explotar la propiedad de contraccion de error de la recurrencia: en lugar de que las pasadas adicionales amplifiquen el error de cuantizacion, lo reducen (`LAR = KLD(K=4) / KLD(K=1) < 1.0` en las 19 cuantizaciones evaluadas).

El interes practico esta en que las recetas mezcladas de precision (v1 y v3) protegen tensores sensibles como `gdp_attn_v`, consiguen mejor fidelidad que cuantizaciones uniformes de tamano equivalente (por ejemplo, `Q5_K_M-RecQ8` supera a `Q6_K` en KLD con menos peso) y eliminan los bucles degenerados de generacion en la auditoria conductual v4 (0/240 loops reales en los cuatro perfiles LoopSafe-v3). El repositorio incluye 7 GGUFs en la frontera de Pareto (de 2,035 a 4,085 GiB), 2 matrices de importancia, un parche upstream para un `SIGSEGV` de `llama-imatrix` en nodos `ggml_arange` de `dory2.cpp`, recetas y JSON de evaluacion completos.

Relevante ahora porque ofrece una via de despliegue en GPU de consumo de un modelo Nimotron Labs recurrente de 4B con cuantizaciones de 2 a 4 GiB, rendimiento de hasta 343,7 tok/s (p=12) en una RTX PRO 6000 Blackwell y evidencia reproducible de que la recurrencia puede amortiguar, en vez de amplificar, el error de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (recurrent transformer) con atencion `gdp_attn_v`; pila de capas aplicada K veces por token |
| Parametros totales | 4.116.202.816 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (evaluado con `n_ctx=512` en los tests de KLD) |
| Tipos de cuantizacion | GGUF: Q8_0, Q5_K_M con RecQ8, IQ4_XS con RecQ6K, y recetas mixtas LoopSafe v1 y LoopSafe v3 (perfiles de 2,0 / 2,4 / 2,8 / 3,1 GiB) |
| Idiomas soportados | Ingles (en) y portugues (pt) |
| Licencia | OpenMDW-1.1 (`other`, enlace a https://openmdw.ai/license/1-1/) |
| Formato de pesos | GGUF (libreria `gguf`, `llama-cpp`) |

## Arquitectura y entrenamiento

Dory 2.0 4B parte de un transformer recurrente: el modelo no apila K bloques distintos, sino que reutiliza la misma pila de capas en K pasadas sucesivas sobre el estado oculto. La model card del repositorio de cuantizaciones documenta la propiedad clave en la linea base BF16: pasar de K=1 a K=4 reduce la perplejidad de 4,1434 a 3,7738 (-8,9% en `per_loop`) y a 3,8010 en `last_loop`, es decir, las pasadas extra mejoran la calidad en lugar de degradarla.

El repositorio no detalla el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; esa informacion no esta disponible en la fuente proporcionada. Lo que si documenta es el trabajo de cuantizacion: tres rondas experimentales con 20 modelos evaluados sobre una RTX PRO 6000 Blackwell con `llama.cpp` CUDA `sm_120`, calibracion con `llama-imatrix` usando las matrices `dory2_imatrix_k4.gguf` y `dory2_imatrix_k4_r3.gguf`, y una auditoria conductual `v4` sobre 60 prompts (`dory2_error_hunt_suite.json`, K=4, `per_loop`, p=12, `max_tokens=6144`, temp=1.0, top_p=0.95).

Hallazgos tecnicos destacados por el autor: replicar la asignacion NVFP4 de NVIDIA en GGUF degrada 23/23 tensores `gdp_attn_v` y empeora 7,0x en `KLD(K=4)` frente a `Q5_K_M-RecQ8` (0,012077 frente a 0,001717); proteger `gdp_attn_v` en LoopSafe-v3 reduce `KLD(K=4)` un 42,4% a 2,8 GiB (0,008391 -> 0,004836); en cuantizaciones uniformes de 3 bits la contraccion de error practicamente desaparece (`Q3_K_M: 0.941`, `IQ3_M: 0.974`). El repositorio tambien incluye un parche de 7 lineas (`patches/imatrix_nullsrc_fix.patch`) que corrige un `SIGSEGV 139` en nodos `ggml_arange` de `dory2.cpp` durante `llama-imatrix`.

## Capacidades

- Generacion de texto conversacional en ingles y portugues (`pipeline: text-generation`, etiqueta `conversational`).
- Razonamiento recurrente: multiples pasadas (K) sobre la misma pila de capas por token, con ganancia de perplejidad al aumentar K en BF16.
- Razonamiento matematico, codigo y JSON: los perfiles LoopSafe-v3 de 3,1 y 2,4 GiB reportan `math+code+json=36/36` en la suite conductual.
- Modo de razonamiento con etiquetas think (la auditoria v4 contabiliza loops de caracteres dentro de la etiqueta think; en Q8_0 y Q5_K_M aparecio 1 loop en `ptbr_02`).
- Estabilidad de generacion bajo recurrencia: 0 bucles reales en 0/240 en los cuatro perfiles LoopSafe-v3 auditados.
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue via `llama.cpp` con CUDA.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Generacion de texto en ingles y portugues en local: el modelo cabe en 2-4 GiB en GGUF y se ejecuta con `llama.cpp`, lo que permite asistentes conversacionales o generacion de contenido en GPU de consumo para mercados anglo y lusofono.
- Razonamiento matematico y generacion de JSON estructurado: el perfil `LoopSafeV3-3p1GB` obtiene 36/36 en el bloque `math+code+json` de la suite conductual, apto para pipelines que extraen datos estructurados de texto.
- Evaluacion de arquitecturas recurrentes en investigacion: el modelo permite estudiar como K pasadas afectan la perplejidad (4,1434 con K=1 frente a 3,7738 con K=4 en BF16) y como la contraccion de error (`LAR < 1.0`) se mantiene tras cuantizar.
- Despliegue de bajo consumo en servidores con GPU pequena: los perfiles de 2,0 y 2,4 GiB (`LoopSafeV3-2p0GB` y `LoopSafeV3-2p4GB`) ofrecen 0 loops reales y 58/60 en `v4_clean`, adecuados para entornos con presupuesto de VRAM reducido.
- Servicios de inferencia con requisitos de rendimiento: `LoopSafeV3-2p8GB` alcanza 343,7 tok/s con p=12 en RTX PRO 6000 Blackwell, util en aplicaciones de baja latencia de generacion corta.
- Replicacion y auditoria de cuantizaciones: el repositorio incluye recetas (`recipes/`), corpus de calibracion (`calib/`), JSON de evaluacion de 20 modelos (`eval/`) y `SHA256SUMS.txt`, lo que permite reproducir y verificar cada GGUF en un pipeline de validacion interna.
- Integracion en CI/CD de cuantizacion: el parche `imatrix_nullsrc_fix.patch` resuelve el `SIGSEGV` de `llama-imatrix` en nodos `ggml_arange`, desbloqueando la generacion automatizada de matrices de importancia para Dory 2.0.

## Benchmarks y rendimiento

Datos publicados en la model card del repositorio (medidos contra BF16 K=4 `per_loop`, 40 chunks, `n_ctx=512`, `flash_attn=on`; auditoria conductual v4 sobre 60 prompts, p=12):

| Archivo | Tamano (GiB / GB) | KLD(K=4) | Top-1(K=4) | LAR | KLD4 ultimo loop | v4_strict | v4_clean | Loops reales | tok/s (p=12) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Dory2.0-4B-Q8_0.gguf` | 4,085 / 4,386 | 0,000628 | 99,10% | 0,8241 | 0,000712 | 49/60 | 53/60 | 1 | 288,7 |
| `LoopSafe-Q5_K_M-RecQ8.gguf` | 3,604 / 3,870 | 0,001717 | 98,58% | 0,8417 | 0,001747 | 52/60 | 54/60 | 0 | 315,7 |
| `LoopSafeV3-3p1GB.gguf` | 3,131 / 3,361 | 0,002137 | 98,33% | 0,7894 | 0,002249 | 54/60 | 57/60 | 0 | 293,3 |
| `LoopSafeV3-2p8GB.gguf` | 2,802 / 3,009 | 0,004836 | 97,85% | 0,7635 | 0,004833 | 53/60 | 56/60 | 0 | 343,7 |
| `LoopSafe-IQ4_XS-RecQ6K.gguf` | 2,824 / 3,032 | 0,006786 | 97,49% | 0,8048 | - | 52/60 | 58/60 | 0 | 294,7 |
| `LoopSafeV3-2p4GB.gguf` | 2,495 / 2,679 | 0,012440 | 96,63% | 0,8174 | 0,012361 | 50/60 | 53/60 | 0 | 308,5 |
| `LoopSafeV3-2p0GB.gguf` | 2,035 / 2,185 | 0,054975 | 92,59% | 0,8399 | 0,054666 | 53/60 | 58/60 | 0 | 334,4 |

Datos de referencia adicionales de la model card: BF16 con K=1 tiene PPL 4,1434; con K=4 `per_loop` 3,7738 (-8,9%) y `last_loop` 3,8010. `Q5_K_M-RecQ8` (KLD4 0,001717) supera a `Q6_K` uniforme (0,002074). `LoopSafeV3-2p4GB` reduce KLD4 un 15,0% frente a `Q4_K_M`; `LoopSafeV3-2p0GB` lo reduce un 11,8% frente a `Q3_K_M`.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~2,2 GB (perfil LoopSafeV3-2p0GB, 2,035 GiB de pesos) y ~4,4 GB (Q8_0, 4,085 GiB de pesos), mas la memoria de contexto y el KV cache.
- GPU recomendadas: las mediciones del autor se realizaron sobre una NVIDIA RTX PRO 6000 Blackwell con CUDA `sm_120`; por tamano, cualquier GPU consumer con 6-8 GB de VRAM puede ejecutar los perfiles de 2-4 GiB.
- Cabe en GPU consumer: si, en tarjetas de 6 GB o mas (por ejemplo RTX 3060 6 GB, RTX 4060 8 GB) usando los perfiles de 2,0 a 3,1 GiB; las de 8 GB en adelante cubren tambien Q8_0 con contexto moderado.
- Opciones de despliegue: `llama.cpp` (libreria declarada, backend CUDA verificado por el autor), compatible con endpoints; no se documentan vLLM, Ollama ni TGI en la informacion disponible.
- Throughput medido (RTX PRO 6000 Blackwell, p=12): 343,7 tok/s con LoopSafeV3-2p8GB; 334,4 tok/s con LoopSafeV3-2p0GB; 315,7 tok/s con Q5_K_M-RecQ8; 288,7 tok/s con Q8_0. No se publican cifras de latencia (TTFT) ni de throughput en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Dory 2.0 4B LoopSafe GGUF (este) | 4,12 B | No disponible | KLD4 0,000628-0,054975; LAR 0,7635-0,8417; 288,7-343,7 tok/s (RTX PRO 6000 Blackwell) | OpenMDW-1.1 | GGUF en el Hub |
| `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` | 4,12 B | No disponible | PPL 4,1434 (K=1) / 3,7738 (K=4, per_loop) | OpenMDW-1.1 | BF16 en el Hub |
| `Q6_K` uniforme (misma base) | 4,12 B | No disponible | KLD4 0,002074 | OpenMDW-1.1 | Cuantizacion GGUF generica |
| `Q4_K_M` / `Q3_K_M` uniformes (misma base) | 4,12 B | No disponible | KLD4 superiores en 15,0% y 11,8% frente a LoopSafeV3-2p4GB y -2p0GB respectivamente | OpenMDW-1.1 | Cuantizacion GGUF generica |

No se dispone de datos de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; solo se evalua en ingles y portugues, por lo que el comportamiento en otros idiomas no esta verificado.
- Riesgo de alucinacion: no se publican evaluaciones de verdad factual; el perfil Q8_0 presenta 1 loop de caracteres dentro de la etiqueta think en `ptbr_02` y 49/60 en `v4_strict`, por lo que ni siquiera la cuantizacion maxima es inmune a bucles.
- Degradacion en cuantizaciones agresivas: en las uniformes de 3 bits (`Q3_K_M`, `IQ3_M`) la contraccion de error casi desaparece (LAR 0,941 y 0,974); el perfil LoopSafeV3-2p0GB tiene KLD4 de 0,054975 y Top-1 de 92,59%, muy por debajo de los perfiles de 2,8-3,6 GiB.
- No replicar en GGUF la asignacion NVFP4 de NVIDIA: degrada 23/23 tensores `gdp_attn_v` y empeora 7,0x en KLD4.
- Contexto: no se declara la longitud maxima soportada; las evaluaciones usan `n_ctx=512` y la capacidad para contextos largos no esta verificada.
- Licencia OpenMDW-1.1: requiere revisar los terminos en https://openmdw.ai/license/1-1/ antes de uso comercial; figuran tanto `license: other` como `openmdw-1.1` en los metadatos, por lo que conviene confirmar la condicion exacta de uso comercial.
- Caveat de produccion: el propio autor indica un `SIGSEGV 139` en `llama-imatrix` sobre nodos `ggml_arange` de `dory2.cpp`; sin aplicar `patches/imatrix_nullsrc_fix.patch` el flujo de calibracion puede fallar.
- El modelo es un 4B base con capacidad limitada de razonamiento complejo en comparacion con modelos mayores; no se documenta soporte de tool calling ni agentes.

## Enlaces

- Repositorio HF (cuantizaciones GGUF): https://huggingface.co/JoaoZaokk/NVIDIA-Nemotron-Labs-Dory2.0-4B-LoopSafe-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Referencia arXiv indicada en los tags: arxiv:2610.12582
- Archivos internos del repo (informacion proporcionada): `imatrix/dory2_imatrix_k4.gguf`, `imatrix/dory2_imatrix_k4_r3.gguf`, `patches/imatrix_nullsrc_fix.patch`, `recipes/`, `calib/`, `eval/`, `SHA256SUMS.txt`
