# local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.65bpw-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-TrellisMX-2.65bpw-FLARE es un paquete de inferencia multimodal cuantizado del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por local-inference-lab. Se trata de una compresión "sub-3-bit" mediante una técnica propietaria denominada Hybrid TrellisMX con cuatro tasas de cuantización ({k2, p25, k3, k4}), que alcanza un payload de 2,600 bpw y un efectivo de 2,654 bpw con CSF inline sin pérdidas, sin poda de expertos.

El paquete incluye un núcleo unificado de 386,16 GiB ("gb202-tp1+tp2-202612181442") con despliegues preconfigurados para distintos entornos: dos GPU de 96 GB en tensor-parallel 2, una GPU de 96 GB en TP1 y un clúster de dos DGX Spark (GB10/SM121). El autor reporta que el modelo mantiene un rendimiento prácticamente indistinguible del modelo nativo sin cuantizar en SWE-bench Verified-100 y supera a alternativas cuantizadas de mayor tamaño en métricas de fidelidad OOD.

Su relevancia actual radica en que permite ejecutar un modelo multimodal de gran tamaño (repo de 811,1 GB) en hardware de consumo profesional o de estación de trabajo, con soporte declarado de contexto de hasta 1M tokens, caché KV de varios millones de tokens y capacidad de visión (pipeline image-text-to-text).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base DeepSeek-V4.1-Flash-1214; el paquete es una cuantización TrellisMX con formato FLARE) |
| Parametros totales | No disponible (repo de 811,1 GB; núcleo unificado de 386,16 GiB en 2,654 bpw) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 1M tokens (según el autor, con needle test superado a 1M en 2×96 GB) |
| Tipos de cuantizacion | TrellisMX 4-rate {k2, p25, k3, k4}, 2,600 bpw payload / 2,654 bpw efectivo; etiquetas adicionales: e2m1, e4m3, mxfp8, nvfp4, fp8, QAD |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible explícitamente; runtime FLARE/Hyperflare (Docker ghcr.io/local-inference-lab/flare:0.7.5-lil-dcp) |

## Arquitectura y entrenamiento

El paquete es una cuantización del modelo base DeepSeek-V4.1-Flash-1214, orientada a inferencia multimodal (image-text-to-text). La compresión emplea Hybrid TrellisMX con cuatro tasas de cuantización y destilación mediante un proceso que el autor denomina "v7 2-Wave Hybrid QAD" con 268,44M tokens, todo integrado en un núcleo unificado firmado (gb202-tp1+tp2-202612181442, 386,16 GiB, LCM=2, 0 divergencias). No se detalla la arquitectura interna del modelo base (transformer, MoE, etc.) ni la composición del dataset de entrenamiento original en la información disponible.

Entre las innovaciones técnicas declaradas destacan: cuantización TrellisMX de cuatro tasas con CSF inline sin pérdidas, colocación de expertos en VRAM mediante knapsack placement (92,4% de expertos en VRAM en 2×96 GB), caché KV en GPU de hasta 7,08M tokens, offload por niveles (tiered-offload), soporte de tensor-parallel TP1/TP2 y un modo de "Engram" respaldado en disco para el clúster GB10. También se menciona una decodificación con "reasoning_content" preservado entre turnos de tool calling y soporte de "sleep/wake" L1/L2.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Capacidad de visión: el pipeline declarado es image-text-to-text.
- Tool calling / function calling nativo (usado en la evaluación SWE-bench Verified-100 con DeepSeek-V4.1 tool-calling).
- Razonamiento agéntico multi-paso: el autor reporta evaluación con reasoning_effort="max" y preservación de reasoning_content entre turnos.
- Contexto largo: needle tests superados a 262K, 524K y 1M tokens.
- Capacidad de código: evaluación SWE-bench Verified-100 con 71/100 en Turn-50 y 74/100 en Turn-250, frente a 72 y 76 del modelo nativo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (reasoning_effort configurable).

## Casos de uso

- Agentes de programación autónomos: el modelo soporta tool calling nativo y razonamiento multi-paso con contexto de hasta 1M tokens, lo que permite mantener el estado de tareas SWE-bench largas (hasta 250 turnos) con reasoning_content preservado entre llamadas.
- Asistencia de código en producción: con 71-74/100 en SWE-bench Verified-100 y capacidad de contexto largo, puede integrarse en pipelines de revisión y generación de parches sobre repositorios extensos.
- Análisis de documentos e imágenes: al ser un modelo image-text-to-text, permite extraer información de capturas, diagramas o documentos escaneados combinados con texto largo.
- Atención al cliente con contexto extenso: la caché KV de 7,08M tokens en 2×96 GB y el needle test a 1M permiten conversaciones multi-turno con historial muy largo.
- Despliegue en estación de trabajo o clúster pequeño: los perfiles gb202-tp2-pool (2×96 GB), gb202-tp1-pool (1×96 GB) y gb10-tp2-cluster (2× DGX Spark) permiten ejecutar el modelo en hardware no datacenter con throughput declarado de 167,9 a 965,7 tok/s según concurrencia.
- Investigación sobre cuantización extrema: el paquete sirve como referencia reproducible de cuantización sub-3-bit con métricas de fidelidad OOD y KLD publicadas frente a alternativas EXL3.
- Evaluación de modelos multimodales en entornos con VRAM limitada: el modo tiered-offload y el pool de expertos permiten ejecutar el modelo en una sola GPU de 96 GB con 38,9% de expertos en VRAM.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia / comparación |
|---|---|---|
| SWE-bench Verified-100 (Turn-50) | 71/100 | 72/100 modelo nativo (p=1,0000) |
| SWE-bench Verified-100 (Turn-250) | 74/100 | 76/100 modelo nativo (p=0,7266) |
| OOD Top-1 (15-doc unseen) | 93,54% | 93,44% diffbot EXL3 3.00 |
| OOD KLD Raw-Text | 0,03203 | 0,04447 Mia-AiLab EXL3 2.50 (−28,0%) |
| Agentic 2K KLD | 0,0888 (PyTorch) / 0,0850 (Live FLARE) | −39,4% frente a Mia EXL3 2.50 |
| Agentic 8K KLD | 0,0779 (PyTorch) / 0,0909 (Live FLARE) | No disponible |
| Python KLD | 0,00997 | No disponible |
| Docs KLD | 0,04029 | No disponible |
| SparkModelBench TP=2 (GB10) | 76,6 | No disponible |
| Prompt NLL (GB10 TP=2) | 0,87084 global (1,29197 short / 0,55561 32K) | No disponible |
| Needles 2-hop (GB10, 16K–128K) | 24/24 | No disponible |
| Throughput decodificación (2×96 GB, C=16) | 965,7 tok/s | No disponible |
| Throughput decodificación (GB10, C=8) | 158,0 tok/s (TTFT 0,72 s) | No disponible |
| Prefill en frío (2×96 GB, 1M) | 22,6K tok/s | Needle 1M en 44,4 s frío / 0,39 s caliente |

## Requisitos de hardware

- VRAM estimada: el núcleo unificado ocupa 386,16 GiB; el despliegue recomendado es 2×96 GB con --pool-vram 76G --pool-ram 24G (92,4% de expertos en VRAM) o 2×H200 con --pool-vram 84G para residencia 100%.
- GPU recomendadas: 2×96 GB (GB202 o H200), 1×96 GB en TP1, o 2× NVIDIA DGX Spark (GB10/SM121) con 96,8 GiB por rank.
- Consumer GPU: no se indica compatibilidad con GPU de consumo (RTX 4090, etc.) en la información disponible.
- Opciones de despliegue: runtime Docker ghcr.io/local-inference-lab/flare:0.7.5-lil-dcp; perfiles gb202-tp2-pool, gb202-tp1-pool y gb10-tp2-cluster; soporte de tensor-parallel TP1/TP2 (TP3/TP4 vía rama source).
- Latencia y throughput: prefill en frío de 23,0K–24,0K tok/s (128K–262K) en 2×96 GB; decodificación de 167,9 a 965,7 tok/s (C=1 a C=16); en GB10, 73,7 tok/s en código, 44,5 en prosa y 100,3 en estructurado, con 158,0 tok/s a C=8 y TTFT de 0,72 s.
- Caché KV: 7,08M tokens en 2×96 GB (4,98M permanentes + 2,10M scratch); 11,67M en TP1; 2,32M en GB10.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño / VRAM | OOD Top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-TrellisMX 2.65bpw (este) | TrellisMX 2,654 bpw | 386,16 GiB núcleo; 2×96 GB recomendado | 93,54% | MIT | Hugging Face (local-inference-lab) |
| Mia-AiLab EXL3 2.50 | EXL3 2,50 bpw | No disponible | No disponible (KLD 0,04447 OOD Raw-Text) | No disponible | No disponible |
| diffbot EXL3 3.00 | EXL3 3,00 bpw | +22 GiB más pesado que este paquete | 93,44% | No disponible | No disponible |
| DeepSeek-V4.1-Flash-1214 nativo | MXFP4 | No disponible | No disponible | No disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-TrellisMX 2.35bpw v4 | TrellisMX 2,35 bpw | 100% residente en 2×96 GB, 22,28M KV | No disponible | MIT (según autor) | Hugging Face (local-inference-lab) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se proporcionan métricas de alucinación; el modelo es una cuantización sub-3-bit, por lo que la fidelidad puede degradarse en tareas fuera de las evaluadas (OOD, agentic, código).
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; el contexto máximo declarado es 1M tokens, pero la caché KV efectiva depende del hardware (7,08M tokens en 2×96 GB, 2,32M en GB10).
- Restricciones de licencia: licencia MIT declarada, pero el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 puede tener condiciones propias que deben verificarse antes de uso comercial.
- Caveats para producción: el paquete requiere un runtime específico (FLARE 0.7.5-lil-dcp) y no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI; el despliegue en 2×96 GB usa offload de expertos a RAM (24 GB) y no es 100% residente en VRAM salvo en 2×H200 o TP3/TP4 personalizado; el modelo base y el paquete tienen fechas de creación en diciembre de 2026, por lo que la información puede no estar contrastada de forma independiente.
- El repositorio ocupa 811,1 GB, lo que implica requisitos de almacenamiento considerables.

## Enlaces

- Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.65bpw-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Rama source (TP3/TP4): https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.65bpw-FLARE/tree/source
- Variante 2.35 bpw v4: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE
- Runtime Docker: ghcr.io/local-inference-lab/flare:0.7.5-lil-dcp
