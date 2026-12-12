# DrLuc/SENECA-X-E0-E4

## Resumen

SENECA-X (E0–E4) es una familia de cinco checkpoints experimentales de aproximadamente 2.000 millones de tokens de entrenamiento cada uno, publicados por el autor independiente DrLuc como ablación controlada de arquitecturas para el proyecto CrowdGPT v1.7 / v2. El repositorio no contiene un modelo único, sino cinco variantes entrenadas desde cero sobre exactamente el mismo corpus pre-tokenizado de 2.000 millones de tokens con contexto nativo de 4.096 tokens, lo que permite aislar el efecto de cada decisión arquitectónica.

La propuesta central es comparar un transformer denso de referencia (E0, 16 capas) frente a cuatro alternativas que combinan weight sharing recursivo, Mixture-of-Recursions (MoR), Gated DeltaNet y una tabla Engram dispersa de n-gramas con hashing. El resultado destacado es que la variante E4, con solo 127,44M parámetros totales (de los cuales 33,95M son Engram), supera al baseline denso de 139,62M en perplejidad de holdout en todos los dominios evaluados.

El interés del release es doble: por un lado, ofrece telemetría de evaluación completa y código reproducible en un solo comando; por otro, documenta una técnica de preentrenamiento descentralizado (DiLoCo semi-asíncrono) sobre un clúster heterogéneo de GPUs AMD ROCm y NVIDIA CUDA, con un modo de bajo VRAM que reduce el pico de entrenamiento a 4k de 14,80 GiB a 2,26 GiB reservados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con weight sharing recursivo, Mixture-of-Recursions y Gated DeltaNet (variantes E1–E4); densa en E0 |
| Parametros totales | E0: 139,62M; E1: 89,30M; E2: 89,31M; E3: 93,49M; E4: 127,44M (33,95M corresponden a Engram) |
| Parametros activos | No aplica (no es MoE); MoR activa entre 1 y 4 recursiones segun la variante |
| Longitud de contexto | 4.096 tokens (contexto nativo de entrenamiento) |
| Tipos de cuantizacion | No se documentan cuantizaciones de inferencia; los deltas DiLoCo se serializan en Int8+Zstd |
| Idiomas soportados | Ingles y aleman (segun metadatos y evaluacion de holdout) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,1 GB con los cinco checkpoints, configs, tokenizer y codigo) |

## Arquitectura y entrenamiento

Las cinco variantes comparten el mismo tokenizer BPE de 49.152 entradas y se entrenaron sobre el corpus DrLuc/SENECA-X-2B-4k (320 shards, 2.000 millones de tokens, contexto de 4.096). E0 es un transformer denso de 16 capas que sirve de referencia. E1 introduce weight sharing recursivo con 3 repeticiones del bloque; E2 aplica Mixture-of-Recursions con profundidad adaptativa de 1 a 4; E3 combina MoR con Gated DeltaNet en una proporcion 3:1; y E4 anade a E3 una tabla Engram dispersa de 33,95M parametros con hashing de 2/3-gramas.

El entrenamiento se realizo con DiLoCo semi-asincrono sobre una flota mixta de GPUs AMD ROCm (Radeon AI PRO R9700) y NVIDIA CUDA (RTX 3090, A100, RTX 4090, RTX PRO 4000 Blackwell). La innovacion operativa mas relevante es el modo Stage-D Low-VRAM (`code/optim.py`), que combina cross-entropy troceada, Engram con offload a CPU, pesos nucleo en BF16 y Muon+AdamW con hooks de gradiente descargados a CPU, logrando paridad de deltas DiLoCo en FP64 (coseno 0,9925, norma 0,9991). La tabla Engram fuerza `weight_decay=0.0`, de modo que los buckets no visitados producen deltas exactamente nulos y el coste de comunicacion apenas crece (de 88,29 MB a 88,45 MB).

## Capacidades

- Generacion de texto autoregresiva en ingles y aleman con contexto de 4.096 tokens.
- Razonamiento basico y modelado de lenguaje medido mediante LAMBADA y Winograd (WinoG).
- Generacion de codigo Python y resolucion de problemas matematicos elementales, evaluados en el holdout de cinco dominios.
- Profundidad de computo adaptativa por token en las variantes MoR (1 a 4 recursiones), lo que permite ajustar coste frente a calidad.
- Memoria asociativa de n-gramas via tabla Engram con hashing, orientada a recuperacion de patrones lexicos y de secuencia.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.
- No se documenta capacidad multilingue fuera de ingles y aleman.

## Casos de uso

- Investigacion en arquitecturas eficientes: el conjunto E0–E4 permite reproducir una ablacion controlada con el mismo corpus y tokenizer, aislando el efecto de weight sharing, MoR, DeltaNet y Engram sobre la perplejidad.
- Estudio de preentrenamiento descentralizado: sirve como referencia practica para validar DiLoCo semi-asincrono en flotas heterogeneas AMD/NVIDIA con presupuestos de comunicacion medidos en MB por ronda.
- Experimentos con hardware de gama consumer: el modo Stage-D Low-VRAM hace viable entrenar y ajustar variantes de ~127M parametros a contexto 4k en GPUs con menos de 4 GB de VRAM reservada.
- Prototipado de modelado de lenguaje en aleman: la mejora del 42,6% en perplejidad de holdout aleman frente al denso lo hace util como banco de pruebas para tareas de NLP en ese idioma.
- Evaluacion de tecnicas de memoria dispersa: la tabla Engram con hashing y decaimiento nulo es un caso de estudio para disenar mecanismos de memoria que no incrementen el coste de sincronizacion.
- Docencia y formacion: el repositorio incluye informe tecnico de 9 paginas, configuraciones exactas y script `reproduce_eval.py`, lo que facilita replicar resultados en cursos de sistemas de ML.
- Base para ajuste fino experimental: al ser checkpoints pequenos con licencia Apache 2.0, se pueden usar como punto de partida para tareas de dominio con recursos limitados.

## Benchmarks y rendimiento

Resultados de holdout de cinco dominios sin fuga de datos a 2.000 millones de tokens, segun la model card:

| Modelo | Parametros totales | PPL geometrica 512 | PPL geometrica 2048 | PPL largo 4096 | EN-Edu | Python | Math | Aleman | LAMBADA | WinoG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| E0 Dense 16L | 139,62M | 75,86 | 73,97 | 128,88 | 89,54 | 12,60 | 67,85 | 217,80 | 4,5% | 54,0% |
| E1 Looped 3x | 89,30M | 59,68 | 56,85 | 104,66 | 74,01 | 9,49 | 50,52 | 154,60 | 8,5% | 53,0% |
| E2 MoR 1–4x | 89,31M | 73,92 | 72,00 | 125,63 | 89,77 | 12,00 | 65,80 | 211,48 | 8,0% | 50,5% |
| E3 DeltaNet+MoR | 93,49M | 57,96 | 55,90 | 100,19 | 71,77 | 9,32 | 50,97 | 155,16 | 9,0% | 52,0% |
| E4 +Engram | 127,44M | 50,86 | 47,29 | 86,06 | 62,71 | 7,69 | 44,10 | 125,02 | 12,5% | 55,5% |

E4 mejora la perplejidad de holdout un 36,1% frente a E0, con una reduccion del 42,6% en aleman, del 38,9% en Python y un factor 2,78 en LAMBADA. El coste de comunicacion DiLoCo en Int8+Zstd pasa de 131,75 MB (E0) a 88,45 MB (E4).

## Requisitos de hardware

- VRAM de inferencia: con 89M–140M parametros, los checkpoints caben holgadamente en cualquier GPU consumer; en BF16, E4 ocupa aproximadamente 0,25 GB de pesos y E0 unos 0,28 GB, a lo que se suma el estado de inferencia.
- GPU recomendadas para entrenamiento: el autor documenta el uso de AMD Radeon AI PRO R9700 (ROCm), NVIDIA RTX 3090, A100, RTX 4090 y RTX PRO 4000 Blackwell.
- GPU consumer: si, cualquier GPU con 4 GB o mas puede ejecutar inferencia; el modo Stage-D permite entrenar E4 a contexto 4k con 2,26 GiB reservados (1,79 GiB asignados).
- Despliegue: el repositorio incluye codigo PyTorch independiente y el script `code/reproduce_eval.py`; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con modelos de terceros en la informacion proporcionada. La comparacion interna entre las cinco variantes de la familia se recoge en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SENECA-X E0 | 139,62M | 4.096 | Apache 2.0 | Hugging Face |
| SENECA-X E4 | 127,44M (33,95M Engram) | 4.096 | Apache 2.0 | Hugging Face |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelos de investigacion de escala reducida (89M–140M parametros) entrenados con solo 2.000 millones de tokens; su calidad queda lejos de modelos de produccion de mayor tamano.
- Cobertura linguistica limitada a ingles y aleman; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Contexto nativo de 4.096 tokens; no se documenta extension de contexto ni tecnicas de RoPE scaling.
- Riesgo de alucinacion inherente a modelos de lenguaje de este tamano y presupuesto de entrenamiento; no se reportan evaluaciones de factualidad.
- No se documentan sesgos medidos, pero la composicion del corpus no se detalla, lo que impide auditar sesgos de origen.
- Ausencia de soporte documentado de tool calling, agentes, vision o audio, lo que limita su uso en pipelines de produccion modernos.
- La licencia Apache 2.0 permite uso comercial, pero el estado experimental de los checkpoints y la falta de benchmarks estandar (MMLU, HumanEval, GSM8K) desaconsejan su despliegue en produccion sin evaluacion adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DrLuc/SENECA-X-E0-E4
- Dataset de preentrenamiento: https://huggingface.co/datasets/DrLuc/SENECA-X-2B-4k
- Informe tecnico PDF (incluido en el repo): `CrowdGPT_v1.7_v2_SENECA-X_Technical_Report.pdf`
- Codigo de evaluacion reproducible: `code/reproduce_eval.py` dentro del repositorio
- Codigo del optimizador de bajo VRAM: `code/optim.py` dentro del repositorio
