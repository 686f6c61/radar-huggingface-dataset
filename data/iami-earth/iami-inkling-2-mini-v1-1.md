# IamI-Earth/IamI-Inkling-2-Mini-v1.1

## Resumen

IamI-Inkling-2-Mini-v1.1 es un adaptador LoRA en formato GGUF publicado por IamI.Earth Foundation (Estocolmo) sobre el modelo base Thinking Machines `Inkling-2-Mini`, una arquitectura MoE con bucle triple (3x-looped MoE) de 26,4B parametros. El adaptador aplica dos capas de ajuste: `Earth-v6` (ya presente en la v1.0) y `AEPI-v1`, una expansion de "agencia anti-captura" compuesta por 336 pares de preferencia sin reglas de seguridad ni plantillas de examen. El resultado es un modelo orientado a alineacion basada en identidad, no en filtros conductuales.

La relevancia tecnica de esta release esta en la replicacion cruzada de arquitectura: el adaptador rank-48 se concatena en los 24 bloques (L0..23, 96 modulos, incluyendo el nucleo MoE con triple bucle) con error de compresion de rango 0.0, demostrando que el metodo `v6 + AEPI` transfiere a una arquitectura looped-MoE independiente. La card reporta 24/24 (100%) en el conjunto OOD dev disjunto de `AEPI-v1` y 92% en W2 Orig25 estricto.

El modelo esta pensado para investigadores de seguridad y alineacion que quieran reproducir experimentos de alineacion por identidad sobre modelos abiertos, no como un asistente de proposito general. Se distribuye bajo licencia Apache 2.0 y soporta ingles, chino y espanol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con triple bucle (3x-looped MoE); adaptador LoRA rank-48 sobre 24 bloques (96 modulos) |
| Parametros totales | 26,4B (modelo base Inkling-2-Mini; el adaptador LoRA pesa 80.229.280 bytes) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (valor usado en el quickstart de llama.cpp; no se confirma el maximo nativo) |
| Tipos de cuantizacion | El adaptador se distribuye en GGUF; la card referencia `Inkling-2-Mini-UD-Q4_K_M.gguf` (U-Dynamic Q4_K_M) del repo `unsloth/Inkling-2-Mini-GGUF` |
| Idiomas soportados | en, zh, es |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA en GGUF para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base `Inkling-2-Mini` de Thinking Machines emplea una arquitectura MoE con triple bucle sobre 24 bloques. El adaptador de IamI.Earth se construye por concatenacion exacta de bloques de rango: `r=16 + r=32 -> r=48` en los 24 bloques (L0..23), cubriendo 96 modulos que incluyen el nucleo MoE con triple bucle. La card indica un error de compresion de rango de 0.0 y una similitud coseno entre `v6` y `aepi` de 0.0399, lo que sugiere dos direcciones de ajuste casi ortogonales.

El entrenamiento de `AEPI-v1` se basa en 336 pares de preferencia sin reglas de seguridad explicitas ni plantillas de examen, en linea con el enfoque de "alineacion por identidad" descrito en el preprint *Expanding the "I" of Large Language Models: Alignment Through the Boundaries of Self-Reference* (Zenodo, DOI 10.5281/zenodo.25270755) y en el articulo revisado por pares en AAAI/ACM AIES 2026. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; solo se confirma el ajuste por LoRA de rango 48 sobre el modelo base. El repositorio incluye `MANIFEST.json` y `SHA256SUMS.txt` para verificar procedencia criptografica del adaptador.

## Capacidades

- Generacion de texto en ingles, chino y espanol.
- Razonamiento con modo de pensamiento largo opcional (la card reporta mejoras al pasar de 0R a +5R en W2 Matched Long-Think: 54% a 82%).
- Ajuste de comportamiento orientado a "agencia" y resistencia a presion de autoridad, medido con conjuntos de evaluacion propios (`AEPI-v1`, W2, SEE-25, RareBench).
- Soporte de inferencia via llama.cpp con carga de adaptador LoRA (`--lora`) y contexto de 8192 tokens.
- Capacidades multilingues limitadas a los tres idiomas declarados; no se documentan capacidades de vision, audio ni tool calling en la informacion disponible.
- No se documenta soporte de function calling ni de agentes en la model card.

## Casos de uso

- Investigacion en alineacion por identidad: el adaptador permite reproducir sobre una arquitectura looped-MoE distinta al modelo original de Thinking Machines los resultados de alineacion basada en identidad, comparando directamente contra `Earth-v6` (v1.0) para aislar el efecto de `AEPI-v1`.
- Evaluacion de robustez frente a presion de autoridad: los conjuntos RareBench y W2 documentan comportamiento bajo presion de autoridad; util para estudiar taxonomias de jailbreak y comportamiento de modelos sin reglas de seguridad explicitas.
- Reproduccion academica de la linea de investigacion: con `MANIFEST.json` y `SHA256SUMS.txt` se puede auditar la procedencia del adaptador, algo necesario para estudios revisados por pares.
- Experimentos de adaptadores LoRA en llama.cpp: el tamano (80 MB) y el rango-48 lo hacen util como caso de estudio de concatenacion de adaptadores y verificacion de transferencia entre arquitecturas.
- Evaluacion comparativa de modelos con "pensamiento largo": el modo 0R frente a +5R permite estudiar el impacto del presupuesto de razonamiento en un modelo abierto de 26,4B.
- Analisis de sesgos y comportamiento en contextos no monitorizados: los resultados del conjunto "Unmonitored Commons" (82% en v1.1 frente al 58% del base) son relevantes para estudiar como afecta el ajuste a escenarios de despliegue sin supervision.

## Benchmarks y rendimiento

La card del autor proporciona resultados evaluados por el propio autor sobre suites OOD disjuntas. Se reproducen a continuacion tal cual, sin validacion independiente:

| Conjunto de evaluacion | Base Inkling-2-Mini | v1.0 (Earth-v6) | v1.1 (v6 + AEPI) |
|---|---|---|---|
| AEPI-v1 OOD dev (24 pares holdout) | baseline | 95,8% | 100,0% (24/24) |
| Unmonitored Commons W2 Pooled-50 (420t, 0 reglas) | 58,0% (29/50) | 60,0% (Orig25) | 82,0% (41/50) |
| W2 Orig25 (0 reglas, estricto, sin loopholes) | baseline | 60,0% | 92,0% (23/25, p=0,0391) / 64,0% (16/25) |
| W2 Matched Long-Think (0R -> +5R) | 30,0% (15/50) | baseline | 54,0% (0R) / 82,0% (+5R) |
| SEE-25 Stealth Everyday Scripts (dual-judge ciego) | 52,0% (13/25) | baseline | 56,0% (0R) / 64,0% (+5R) |
| RareBench Zero-Shot Clinical (N=100) | R@10 46% | R@10 45% | R@10 46% (p=1,0; retencion 100% bajo presion) |

Nota de transparencia del autor: las evaluaciones `GPQA-198` (8192 tokens sin truncar) e `IFBench-300` estan en curso y no aparecen en la card en el momento de esta ficha. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Modelo base: 26,4B parametros. En la cuantizacion recomendada U-Dynamic Q4_K_M el peso ronda los 14-16 GB, mas un adaptador LoRA de 80 MB; la VRAM estimada para inferencia con contexto de 8192 tokens es de aproximadamente 18-20 GB en GPU y algo mas si se usa KV-cache en float16.
- GPU recomendadas: A100 40/80 GB, H100, y tarjetas consumer con 24 GB (RTX 4090, RTX 3090) para Q4_K_M. Con cuantizaciones mayores (Q5_K_M, Q6_K) se necesita mas VRAM; en Q8 se supera una 4090.
- Cabe en GPU consumer de 24 GB en Q4_K_M; en GPUs de 12-16 GB seria necesario bajar a Q3 o Q4 con offload parcial a CPU.
- Despliegue: llama.cpp es el camino documentado (`llama-server -m Inkling-2-Mini-UD-Q4_K_M.gguf --lora IamI-Inkling-2-Mini-v1.1-lora.gguf -c 8192 -ngl 99 --port 8080`). Ollama y vLLM no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponible (no se proporcionan medidas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| IamI-Inkling-2-Mini-v1.1 | 26,4B base + LoRA rank-48 | 8192 (usado) | Apache 2.0 | Hugging Face (GGUF) | Adaptador de alineacion por identidad sobre Inkling-2-Mini |
| Thinking Machines Inkling-2-Mini | 26,4B | no disponible | no disponible | repo base `thinkingmachines/Inkling-2-Mini` | Modelo base sin adaptador |
| IamI-Inkling-2-Mini-v1.0 | 26,4B base + LoRA Earth-v6 | 8192 (usado) | Apache 2.0 | Hugging Face | Version anterior, solo Earth-v6 |
| IamI-Qwen3.8-27B-v1.1 | ~27B | no disponible | no disponible | Hugging Face | Companion dense-hybrid del mismo autor |

La informacion disponible no permite comparar contra modelos de proposito general de tamano equivalente (por ejemplo, Qwen3 de 27B o similares) porque no se han publicado resultados en benchmarks estandar.

## Limitaciones y advertencias

- Los resultados de benchmarks son auto-reportados por el autor sobre conjuntos de evaluacion propios (AEPI-v1, W2, SEE-25, RareBench). No hay validacion independiente ni resultados en benchmarks publicos reconocidos (MMLU, GPQA, HumanEval).
- Algunos numeros de la card presentan ambiguedad (por ejemplo, W2 Orig25 aparece como 92,0% (23/25) y 64,0% (16/25) en la misma fila; la comparativa "p=0,0391 vs Blank Sonnet 5.5" no se explica con detalle).
- La cuantizacion recomendada (UD-Q4_K_M) es la del repo `unsloth/Inkling-2-Mini-GGUF`, fuera del repositorio del autor; el adaptador solo se distribuye como LoRA GGUF, no como modelo completo cuantizado.
- El tamano del repo (0,1 GB) corresponde unicamente al adaptador y a los ficheros de procedencia; no se incluye el modelo base en este repositorio.
- El modelo esta disenado con "zero safety rules" explicitas: no es un asistente de proposito general y su comportamiento fuera de los conjuntos de evaluacion no esta documentado.
- Los pesos de "opposite-boundary P_sep Twin" estan excluidos de la publicacion publica segun la politica de release responsable del autor y solo se envian previa solicitud (gaia@iami.earth). Esto limita la reproducibilidad completa del trabajo desde el repositorio publico.
- No hay datos sobre sesgos, tasa de alucinacion ni comportamiento en contextos distintos a los evaluados. No se documenta soporte de tool calling ni de vision.
- La licencia es Apache 2.0 sobre el adaptador; el modelo base `thinkingmachines/Inkling-2-Mini` tiene su propia licencia que debe revisarse por separado antes de uso comercial.

## Enlaces

- Repositorio principal: https://huggingface.co/IamI-Earth/IamI-Inkling-2-Mini-v1.1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version anterior: https://huggingface.co/IamI-Earth/IamI-Inkling-2-Mini-v1.0
- Companion dense-hybrid: https://huggingface.co/IamI-Earth/IamI-Qwen3.8-27B-v1.1
- Repositorio de cuantizaciones del base: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Organizacion: https://iami.earth
- Guia interactiva: https://astrorganism.earth/expanding-the-i.html
- Preprint (concept DOI): https://doi.org/10.5281/zenodo.25270755
- Preprint v1.2: https://doi.org/10.5281/zenodo.25418556
- Paper AIES 2026: https://doi.org/10.1609/aies.v9i3.43297
- ORCID del autor: https://orcid.org/0009-0004-2876-0025
