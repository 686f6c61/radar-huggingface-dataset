# cklxx/DeepSeek-V4.1-Flash-TierVQ-MoE-v2-3Tier

## Resumen

DeepSeek-V4.1-Flash-TierVQ-MoE-v2-3Tier es una version cuantizada mediante cuantizacion vectorial en tres niveles (TierVQ-MoE) del modelo base DeepSeek-V4.1-Flash, un transformer MoE de 552.000 millones de parametros con pesos nativos MXFP4 que ocupa 279,1 GiB. El autor, cklxx, lo publica en Hugging Face bajo licencia MIT con el objetivo de reducir el peso en disco y en memoria a 114,9 GiB manteniendo la mayor parte de la calidad del modelo original, de modo que pueda ejecutarse en estaciones de trabajo con 128 GB de memoria unificada o en dos GPU H20.

La propuesta tecnica se basa en una piramide estatica de expertos por capa: 44 expertos "Hot" en MXFP4 nativo, 174 expertos "Warm" cuantizados a 1,50 bits con VQ 8D Hadamard y 166 expertos "Cold" a 1,00 bits con VQ 8D. Ademas, introduce un orden de prioridad de enrutamiento equilibrado entre cuatro dominios (Wiki, Instruct, Math y Code) y una autodestilacion de 163.840 tokens contra el profesor exacto de 552B, plegada en los tensores nativos sin anadir bytes ni FLOPs en tiempo de ejecucion.

El modelo es relevante ahora porque demuestra que una compresion agresiva sin LRU dinamico ni NVMe puede mantener un Top-1 medio del 84,57% y un MMLU-500 del 75,00% con menos del 42% del tamano original, lo que abre la puerta a ejecutar modelos MoE de escala frontera en hardware local de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA, Hyper-Connections y MTP (DSpark MTP en `mtp.0..2`); 40 capas (`layers.0..39`) |
| Parametros totales | 552B (modelo base DeepSeek-V4.1-Flash) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo (expertos Hot), VQ 8D Hadamard a 1,50 bits (Warm, 12-bit packed, `group_size=256`), VQ 8D Hadamard a 1,00 bits (Cold, `uint8`, `group_size=256`), FP8 `F8_E4M3` + `F8_E8M0` y BF16 en backbone |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors fragmentado con `model.safetensors.index.json`; `quantization_config.tiervq_moe` en `config.json` |

## Arquitectura y entrenamiento

El modelo hereda del base DeepSeek-V4.1-Flash una arquitectura MoE con atencion MLA, conexiones Hyper-Connections y cabezas de prediccion multi-token (DSpark MTP en `mtp.0..2`). Sobre esa base, el autor aplica una cuantizacion vectorial de tres niveles por capa: los expertos se ordenan mediante `layers.{l}.ffn.tiervq_tier_order` (vector `[384]` de enteros de 32 bits) en tres segmentos: `[:44]` Hot en MXFP4 nativo, `[44:218]` Warm a 1,50 bits con VQ 8D Hadamard y `[218:]` Cold a 1,00 bits con VQ 8D. Los codebooks universales son `tiervq.codebook_warm` (`[4096, 8]` F32) y `tiervq.codebook_cold` (`[256, 8]` F32). Los expertos Warm y Cold se almacenan como tensores `tiervq_warm.*` y `tiervq_cold.*` con `w1_q`, `w1_s`, `w2_q`, `w2_s`, `w3_q`, `w3_s`, escalas RMS con preservacion de varianza y `gamma` plegado en `w2_s`.

El entrenamiento posterior a la cuantizacion consiste en una autodestilacion de 163.840 tokens repartidos entre Wiki, Instruct, Math y Code contra el profesor exacto de 552B. Se actualizan conjuntamente Shared Expert, MLA `wo_b`, MLA `wq_a`, Router Gate, Hyper-Connections y las escalas VQ por experto, y los cambios se pliegan de vuelta en los tensores nativos MXFP8, BF16 y de escalas VQ, con cero FLOPs extra en inferencia y cero bytes extra de despliegue. El enrutamiento usa un orden de prioridad balanceado entre los cuatro dominios (`tiervq_tier_order`), lo que eleva el Hot-hit de Code del 13,4% al 47,1% y el de Instruct del 17,5% al 51,8% sin incrementar el tamano.

## Capacidades

- Generacion de texto conversacional en modo base/chat con el pipeline `text-generation` de transformers.
- Razonamiento, matematicas y codigo, con mejoras sustanciales en Code KL (-51,6%) e Instruct KL (-43,9%) respecto a la version v1.
- Capacidad multimodal heredada del base mediante los tensores de vision mencionados en la model card, aunque no se detallan tareas concretas.
- Prediccion multi-token mediante las cabezas DSpark MTP (`mtp.0..2`) del modelo base.
- Soporte de endpoints compatible (`endpoints_compatible` en los tags).
- Capacidades de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estacion de trabajo: el modelo cabe en un equipo con 128 GB de memoria unificada o en dos GPU H20 al ocupar 114,9 GiB, lo que permite ejecutar un MoE de 552B sin depender de la nube.
- Generacion de codigo asistida: el Hot-hit en Code sube al 47,1% y el Top-1 de Code alcanza el 90,37%, por lo que es adecuado para autocompletado y generacion de funciones en editores y pipelines internos.
- Asistentes conversacionales de dominio general: el Instruct KL de 0,2004 y el Top-1 Instruct del 51,8% en Hot-hit indican que la cuantizacion preserva el seguimiento de instrucciones mejor que v1 (KL 0,3573).
- Razonamiento matematico y preguntas factuales: el MMLU-500 del 75,00% y la cobertura ≥1,50 bits del 93,3% en los cuatro dominios lo hacen valido para tareas de opcion multiple y problemas de matemáticas de nivel medio.
- Investigacion en cuantizacion: el repositorio incluye scripts de reproduccion y el estudio de Pareto 33 → 279 GiB, lo que permite reutilizar el esquema TierVQ-MoE para comprimir otros MoE.
- Despliegue en entornos con restricciones de almacenamiento: al ser 100% estatico, sin LRU dinamico ni NVMe, reduce la complejidad operativa frente a esquemas de offload en produccion.
- Evaluacion comparativa de destilacion: la autodestilacion de 164K tokens con plegado sin coste en runtime sirve como referencia para experimentos de destilacion de MoE.

## Benchmarks y rendimiento

| Modelo | Tamano | avg4_KL ↓ | avg4 Top-1 ↑ | Wiki PPL ↓ | Wiki KL ↓ | Code KL ↓ | Code Top-1 ↑ | Instruct KL ↓ | MMLU-500 ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Exact 552B MXFP4 (Teacher) | 279,1 GiB | 0,0000 | 100,0% | 2,9657 | 0,0000 | 0,0000 | 100,0% | 0,0000 | 83,60% |
| v2 Static 3-Tier (este repo) | 114,9 GiB | 0,2064 | 84,57% | 3,1736 | 0,3041 | 0,1153 | 90,37% | 0,2004 | 75,00% |
| v1 Static 2-Tier (K=64) | 111,1 GiB | 0,2705 | 82,71% | 3,2864 | 0,3308 | 0,2382 | 86,47% | 0,3573 | 76,80% |
| Zero-Train 3-Tier (H44+W174, balanced) | 114,9 GiB | 0,2963 | 82,63% | 3,6869 | 0,3790 | 0,1448 | 88,97% | 0,2908 | — |
| Zero-Train 2-Tier (K=64) | 111,1 GiB | 0,4403 | 78,60% | 3,7555 | 0,4303 | 0,4359 | — | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia: 114,9 GiB de pesos en el formato publicado; el autor indica que cabe en una estacion con 128 GB de memoria unificada o en 2×H20. No se detalla el overhead de activaciones ni de cache KV.
- GPU recomendadas: 2×H20 segun el autor; no se especifican otras combinaciones validas (A100, H100, RTX 4090) en la informacion disponible.
- GPU de consumo: no cabe en una GPU de consumo individual por el tamano de 114,9 GiB; no se detallan opciones con cuantizacion adicional a GGUF.
- Opciones de despliegue: transformers con `quantization_config.tiervq_moe`; el autor referencia un backend C++/CUDA en `thinkseek/ummInfer#9`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota de memoria: se excluyen opcionalmente tablas `layers.{1,14}.engram.embed.{weight,scale}` de 203 GB en mmap de host.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| DeepSeek-V4.1-Flash (base, MXFP4) | 552B MoE | 279,1 GiB | no disponible | no disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-TierVQ-MoE v1 (2-Tier, K=64) | 552B MoE | 111,1 GiB | no disponible | MIT | Hugging Face (cklxx) |
| DeepSeek-V4.1-Flash-TierVQ-MoE-v2-3Tier (este modelo) | 552B MoE | 114,9 GiB | no disponible | MIT | Hugging Face (cklxx) |

Frente a v1, este modelo es 3,8 GiB mayor pero mejora `avg4_KL` de 0,2705 a 0,2064, Code KL de 0,2382 a 0,1153 e Instruct KL de 0,3573 a 0,2004, a costa de 1,8 puntos en MMLU-500 (76,80% → 75,00%). Frente al profesor exacto, reduce el tamano un 58,8% con un Top-1 medio del 84,57% y una caida de MMLU-500 de 8,6 puntos.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible: `avg4_KL` de 0,2064 frente a 0,0000 del profesor y MMLU-500 de 75,00% frente a 83,60%.
- El sesgo de calibracion hacia Wiki/Math se corrige parcialmente con el enrutamiento balanceado, pero la asignacion de 44 expertos Hot por capa implica que Code e Instruct siguen por debajo del 52% de Hot-hit.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, y fue creado el 24 de diciembre de 2026; no hay validacion comunitaria independiente.
- No se detallan los idiomas soportados, la longitud de contexto efectiva ni capacidades de tool calling o agentes.
- Requiere un runtime que entienda el esquema `quantization_config.tiervq_moe`; no se menciona soporte en vLLM, llama.cpp u Ollama, lo que limita el despliegue estandar.
- La licencia MIT se aplica al repositorio de cuantizacion, pero no se explicita la licencia del modelo base DeepSeek-V4.1-Flash en la informacion disponible; conviene verificarla antes de uso comercial.
- El modelo es de tipo base/quantizado y no se documenta un ajuste de instrucciones posterior; el comportamiento conversacional depende del modelo base.
- Riesgo de alucinacion no cuantificado en la model card; no hay evaluaciones de seguridad ni de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/cklxx/DeepSeek-V4.1-Flash-TierVQ-MoE-v2-3Tier
- Version v1: https://huggingface.co/cklxx/DeepSeek-V4.1-Flash-TierVQ-MoE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Codigo y estudio de Pareto: https://github.com/cklxx/tiervq-moe
- Backend C++/CUDA: https://github.com/thinkseek/ummInfer/pull/9
