# naiss-se/hemma-qwen4-35b-a3b-v0.9

## Resumen

`naiss-se/hemma-qwen4-35b-a3b-v0.9` es la version mas reciente de la serie Hemma de NAISS, orientada a razonamiento en sueco y aplicaciones del sector publico. Se construye sobre `Qwen/Qwen4-35B-A3B` (arquitectura MoE multimodal de Qwen4) y combina dos ingredientes: el checkpoint `hemma-qwen4-35b-a3b-v0.8`, entrenado con RLVR (GRPO on-policy con tight-KL) sobre derecho administrativo sueco (*förvaltningsrätt*), estadisticas de Kolada/SCB y uso de herramientas con abstención, y una fusion LoRA de refuerzo multilingue europea (`RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA`, factor `+0.35x`).

La receta de merge congela routers MoE, expertos enrutados, embeddings, `lm_head`, la torre de vision y los 31 tensores de Multi-Token Prediction (`mtp.*`), aplicando el delta LoRA solo sobre 320 proyecciones de atencion y `shared_expert`. El resultado es un modelo que mejora la aceptabilidad gramatical en sueco (`scala-sv` +2,80), la summarizacion parlamentaria CC0 (`riksdagen-summ-sv` +0,57 chrF3++) y elimina las fugas de tokens CJK (de 3 a 0), a costa de pequenas regresiones en `sv-open-data` (-1 item) y `suc3` (-1,05).

Es relevante porque representa un caso poco comun de post-entrenamiento soberano para una lengua minoritaria, con evaluacion interna sobre hardware nacional (Berzelius) y licencia Apache-2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4 MoE, con torre de vision y Multi-Token Prediction) |
| Parametros totales | 35B (segun denominacion del modelo base `Qwen4-35B-A3B`; recuento no verificado) |
| Parametros activos | 3B (segun denominacion `A3B`; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors BF16; no se documentan GGUF ni otras) |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 MoE de `Qwen/Qwen4-35B-A3B`: mezcla de expertos con routers por capa, torre de vision para entrada image-text-to-text y 31 tensores `mtp.*` para decodificacion especulativa. Sobre esa base se aplica una composicion en dos fases. Primero, `v0.8` se entrena con RLVR (GRPO on-policy con tight-KL) sobre un dataset sueco de derecho administrativo, estadisticas publicas (Kolada v3, SCB PxWebAPI 2.0) y tool-use en JSON con abstención, con un filtro multiplicativo de pureza lexica sueca. Despues, `v0.9` fusiona el delta LoRA de `RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA` (`r=16`, `alpha=32`) con factor `0.35` segun la formula `W_v0.9 = W_hemma-v0.8 + 0.35 * (alpha/r) * B A`, restringida a 320 proyecciones de atencion y `shared_expert`.

Los pesos congelados incluyen todos los gates de router MoE, todos los expertos enrutados, `embed_tokens`, `lm_head`, la torre de vision y los 31 tensores `mtp.*`. El entrenamiento y la evaluacion se realizaron en BF16 con `vLLM` y `--reasoning-parser qwen4` sobre el cluster Berzelius de NAISS. No se documenta el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto en sueco e ingles con modo de razonamiento (parser `qwen4` en vLLM).
- Razonamiento multi-paso y cadenas de pensamiento (etiquetas think gestionadas por el reasoning parser).
- Capacidades multimodales de entrada image-text-to-text heredadas de Qwen4 (torre de vision congelada).
- Tool calling y function calling en JSON, con comportamiento de abstención entrenado en `v0.8`.
- Decodificacion especulativa mediante los 31 tensores `mtp.*` preservados.
- Summarizacion de documentos parlamentarios suecos (dataset `naiss-se/riksdagen-summ-sv`).
- Consulta de datos abiertos suecos (Kolada, SCB PxWebAPI 2.0) en el benchmark `sv-open-data(60)`.
- Escritura en *klarspråk* (lenguaje claro administrativo sueco).
- Capacidad multilingue europea parcial por la fusion con EuroPolyglot LoRA, aunque los idiomas declarados son solo sv y en.

## Casos de uso

- Atencion al ciudadano en administraciones suecas: el modelo maneja conversaciones multi-turno en sueco con modo de razonamiento y puede reformular respuestas en *klarspråk*, como demuestra el ejemplo de rewrite incluido en la model card.
- Summarizacion de actas y documentos parlamentarios: entrenado especificamente sobre `riksdagen-summ-sv` (200 documentos CC0), con chrF3++ de 40,60, adecuado para resumenes de boletines oficiales.
- Consulta de estadisticas publicas: el benchmark `sv-open-data(60)` (Kolada v3 + SCB PxWebAPI 2.0) con 83,33% de acierto indica que puede usarse como capa de consulta a APIs de datos abiertos suecos con tool calling.
- Asistente de tramitacion administrativa: el entrenamiento en *förvaltningsrätt* y el comportamiento de abstención en tool-use lo hacen apto para flujos donde el modelo debe reconocer cuando no tiene datos suficientes.
- Generacion de codigo y automatizacion con function calling en pipelines internos: soporta JSON tool-use y decodificacion especulativa via MTP para reducir latencia en produccion.
- Analisis de imagenes con texto asociado (formularios, documentos escaneados) gracias a la torre de vision heredada de Qwen4, aunque no se documentan evaluaciones multimodales.
- Evaluacion comparativa de modelos suecos: sirve como referencia para investigacion en post-entrenamiento soberano de lenguas minoritarias, con paper tecnico y receta de merge publicados.

## Benchmarks y rendimiento

Resultados internos medidos en Berzelius (BF16, vLLM, `--reasoning-parser qwen4`), no verificados externamente:

| Benchmark | v0.8 | v0.9 | Delta |
|---|---:|---:|---:|
| Pillar 4 Pairwise Judge (`google/gemma-4-31B-it`, 16 prompts x 2 ordenes) | avg 122,6 palabras | 78,1% win rate (9W/0L/7T, avg 126,3 palabras) | PASS (0 perdidas) |
| CJK Token Leakage (16 prompts cualitativos en sueco) | 3 hits | 0 hits | -3 |
| EuroEval-Quick-SV Mean (4 tareas, n_iter=1, reasoning) | 67,84 | 68,21 | +0,37 |
| ↳ `scala-sv` (aceptabilidad gramatical sueca, MCC) | 70,59 | 73,39 | +2,80 |
| ↳ `swedish-facts` (MCC) | 53,13 | 53,03 | -0,10 |
| ↳ `suc3` (NER sueco, Micro-F1) | 79,26 | 78,21 | -1,05 |
| ↳ `multi-wiki-qa-sv` (QA extractiva, F1) | 68,39 | 68,22 | -0,17 |
| `naiss-se/riksdagen-summ-sv` (chrF++ / chrF3++, 200 docs CC0) | 36,07 / 40,03 | 36,65 / 40,60 | +0,58 / +0,57 |
| `sv-open-data(60)` (Kolada v3 + SCB PxWebAPI 2.0) | 85,00% (51/60) | 83,33% (50/60) | -1,67 pp |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repo ocupa 113,7 GB en safetensors; con 35B parametros totales y 3B activos, la inferencia en BF16 requiere del orden de 70 GB de pesos mas overhead de KV cache, aunque no se documenta oficialmente.
- GPU recomendadas: no disponible. La evaluacion se realizo en el cluster Berzelius de NAISS en BF16.
- Cabe en consumer GPU: no disponible; con 35B totales en BF16 no cabe en GPUs de 24 GB sin cuantizacion, y no se publican pesos cuantizados.
- Opciones de despliegue: vLLM con `--reasoning-parser qwen4` (documentado); compatible con `transformers` y `endpoints_compatible`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa via MTP se menciona como capacidad pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| `naiss-se/hemma-qwen4-35b-a3b-v0.9` | 35B totales / 3B activos | no disponible | Apache-2.0 | sv, en | Merge RLVR + EuroPolyglot LoRA |
| `naiss-se/hemma-qwen4-35b-a3b-v0.8` | 35B / 3B | no disponible | Apache-2.0 | sv, en | Clean RLVR, sin fusion LoRA |
| `Qwen/Qwen4-35B-A3B` | 35B / 3B | no disponible | no disponible | no disponible | Modelo base multimodal |
| `RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA` | LoRA sobre 35B/3B | no disponible | Apache-2.0 | multilingue europeo | LoRA `r=16`, `alpha=32` |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Todos los benchmarks y evaluaciones pairwise son internos (Berzelius, BF16, vLLM) y no han sido verificados de forma independiente ni por evaluacion humana ciega.
- Pueden aparecer erratas menores de subpalabras en prosa sueca larga y libre; la model card exige revision humana para decisiones legales o administrativas del sector publico.
- Regresiones respecto a `v0.8`: -1 item en `sv-open-data(60)` y -1,05 en `suc3` (dentro de la varianza de `n_iter=1`).
- Idiomas declarados limitados a sueco e ingles; el soporte multilingue europeo de la fusion LoRA no esta evaluado en la model card.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones con ventanas largas.
- No se documentan sesgos conocidos ni tasas de alucinacion medidas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base `Qwen/Qwen4-35B-A3B` tiene licencia no especificada en la informacion disponible, lo que conviene verificar antes de produccion.
- El recuento de parametros (35B/3B) proviene de la denominacion del modelo y no ha sido verificado.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.9
- Checkpoint v0.8: https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.8
- LoRA EuroPolyglot: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper tecnico Hemma (PDF): `./paper/hemma_swedish_post_training.pdf` (ruta relativa en el repo)
- Paper Kolla Snabbt (PDF): `./paper/kolla_snabbt.pdf` (ruta relativa en el repo)
- Dataset de summarizacion: `naiss-se/riksdagen-summ-sv` (referenciado en la model card)
