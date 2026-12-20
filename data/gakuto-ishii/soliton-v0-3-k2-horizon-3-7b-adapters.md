# Gakuto-Ishii/soliton-v0.3-k2-horizon-3.7b-adapters

## Resumen

SOLITON v0.3 (Selective On-demand Lossless Indexing for Top-down Hourglass Language Models) es un conjunto de adaptadores de investigacion desarrollado por Gakuto-Ishii que se injerta sobre el modelo base congelado IFM/K2-Horizon-3.7B. El proyecto propone una arquitectura de transformer "hourglass" combinada con memoria episodica y compresion de KV-cache, orientada a reducir drasticamente el coste de memoria en contextos largos (hasta 32K tokens) manteniendo la capacidad de recuperacion de informacion.

El modelo base tiene 5,06B parametros congelados y los adaptadores anaden 167,1M parametros entrenables, lo que da un total de aproximadamente 5,23B parametros. La propuesta tecnica combina conceptos de complementary learning systems (memoria rapida episodica frente a memoria parametrica lenta) con un mecanismo de indexado top-down que comprime la KV-cache y la memoria episodica en un factor de 16:1.

Es relevante ahora porque demuestra, con resultados verificados en una RTX 5070 Ti de 16 GB, que es posible servir contextos de 32K con un throughput plano de 57,4-57,6 tok/s y solo 5,46-5,82 GiB de VRAM, superando al modelo teacher en BF16 (53,2 tok/s que cae a 47,1 tok/s a 32K y termina en OOM). No obstante, el propio autor lo posiciona explicitamente como una prueba de concepto arquitectonica y causal, no como un asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hourglass transformer con memoria episodica y compresion de KV-cache (adaptadores sobre base congelada) |
| Parametros totales | 5,06B (base congelada) + 167,1M (adaptadores) ≈ 5,23B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 32K tokens (evaluado en 4K, 16K y 32K) |
| Tipos de cuantizacion | BF16 (Q0b referencia) y 4-bit NF4 via bitsandbytes (Q1-bnb-merged y Q1+R1-unmerged) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt): hourglass_adapters.pt y step_r1_q1_bnb_adapters.pt (638 MiB cada uno) |

## Arquitectura y entrenamiento

SOLITON v0.3 se define como un transformer "hourglass" con un mecanismo de indexado top-down selectivo bajo demanda. La arquitectura injerta adaptadores sobre el modelo base IFM/K2-Horizon-3.7B congelado, anadiendo capacidades de memoria episodica (episodic shelf memory) y compresion de KV-cache con un ratio de 16:1. El diseno se inspira en los sistemas de aprendizaje complementario: una memoria episodica rapida y de acceso directo combinada con la memoria parametrica del modelo base.

El entrenamiento se realizo en dos fases: una fase principal (Q0b, adaptadores de referencia en BF16) y una fase Step R1 de recalibracion QLoRA con 0 CCU para servir en 4-bit sin fusionar (Q1+R1-unmerged), que recupera el 54,4% de la divergencia KL del post-training quantization NF4 del modelo base. La cuantizacion de los propios adaptadores (converter, proyecciones del eje Z y shelf en int8) anade solo +0,00034 de KL combinada, manteniendo el 99,2-100% de la recuperacion SR0/SR1. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto en ingles sobre el modelo base K2-Horizon-3.7B (modelo no instruct).
- Recuperacion episodica de un salto (1-hop) en contexto largo: SR0 = 100% (1.408/1.408) en 4K-32K, mqar greedy EM 100% hasta d=30.720.
- Recuperacion OOD tipo passkey con EM del 67,2-84,4% aplicando gate-bias-shift +1,5/+2,5 o Q1-mrg.
- Sensibilidad a intercambios contrafactuales: +5,74 a +7,93 (frente a swap_random = 0,00).
- Compresion de KV-cache y memoria episodica con reduccion del 95,18-95,52% (27,75 MiB a 4K, 104,25 MiB a 16K, 206,25 MiB a 32K).
- Servicio en 4-bit con throughput plano de 57,4-57,6 tok/s entre 4K y 32K.
- No soporta tool calling, function calling ni modo thinking (no documentado).
- No soporta vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion en compresion de KV-cache: el modelo sirve como referencia reproducible para medir el impacto de tecnicas de compresion 16:1 sobre perplejidad y recuperacion de informacion, con checkpoints y scripts publicados.
- Evaluacion de memorias episodicas en LLMs: util para experimentos de complementary learning systems, comparando recuperacion 1-hop frente a modelos con atencion completa en contextos de 4K a 32K.
- Pruebas de cuantizacion en produccion: los adaptadores Q1-bnb-merged y Q1+R1-unmerged permiten estudiar el compromiso velocidad/fidelidad en 4-bit sobre una GPU consumer de 16 GB.
- Prototipado de indexado top-down: sirve para validar mecanismos de gate selectivo (gate_override, gate-bias-shift) en tareas de recuperacion con contexto largo antes de integrarlos en modelos mayores.
- Benchmarking de hardware consumer: con throughput plano de 57,5 tok/s y 5,46-5,82 GiB de VRAM, es un caso de prueba para medir el rendimiento de GPUs de 16 GB en inferencia de contexto largo.
- Estudio de limites de generalizacion: los resultados de RULER zero-shot (EM 0% en respuestas de 7 digitos) y de negacion post-hoc (0% en pares minimos) lo convierten en un banco de pruebas para analizar fronteras de generalizacion en modelos no instruct.

## Benchmarks y rendimiento

| Metrica | SOLITON v0.3 | Teacher BF16 |
|---|---|---|
| Perplejidad validacion 4K (64b) | 45,43 | 14,65 |
| val_kl (4K) | 1,255 | referencia |
| Throughput 4K | 57,4-57,6 tok/s | 53,2 tok/s |
| Throughput 32K | 57,4-57,6 tok/s | 47,1 tok/s |
| VRAM pico | 5,46-5,82 GiB | OOM a 32K |
| Memoria KV+episodica 4K | 27,75 MiB | no disponible |
| Memoria KV+episodica 16K | 104,25 MiB (22,1x menor que BF16) | no disponible |
| Memoria KV+episodica 32K | 206,25 MiB | no disponible |
| SR0 1-hop (4K-32K) | 100,0% (1.408/1.408) | no disponible |
| mqar greedy EM | 100,0% hasta d=30.720 | no disponible |
| passkey OOD EM | 67,2-84,4% | no disponible |
| KL anadida por cuantizar adaptadores | +0,00034 | no disponible |
| RULER zero-shot EM (7 digitos) | 0,0% | no disponible |
| Negacion post-hoc 2-hop | 0,0% | no disponible |

## Requisitos de hardware

- VRAM estimada: 5,46-5,82 GiB en modo 4-bit Q1-bnb-merged para contextos de 4K a 32K.
- GPU de referencia verificada: RTX 5070 Ti de 16 GB.
- Cabe en GPU consumer de 16 GB; no se han publicado mediciones para GPUs de 8 GB o 12 GB.
- Opciones de despliegue: scripts propios del repositorio Gakuto-Ishii/soliton (scripts.infer_k2) con backend bitsandbytes NF4; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 57,4-57,6 tok/s plano en Q1-bnb-merged; 45,0 tok/s en Q1+R1-unmerged (val_kl 1,307).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOLITON v0.3 (adaptadores) | 5,06B + 167,1M | 32K | Hourglass transformer + memoria episodica + compresion KV 16:1 | Apache-2.0 | Hugging Face + GitHub |
| IFM/K2-Horizon-3.7B (base) | 5,06B | no disponible | Modelo base congelado no instruct | Apache-2.0 | Hugging Face |
| Modelos de contexto largo con atencion completa de ~5B | no disponible | 32K | Atencion estandar | variable | variable |

No se dispone de datos publicados de modelos comparables directos con la misma combinacion de compresion 16:1 y memoria episodica; la comparativa principal es frente al propio modelo base en BF16.

## Limitaciones y advertencias

- Fluency tax de la compresion 16:1: perplejidad de validacion en 4K de 45,43 frente a 14,65 del teacher (val_kl 1,255); las continuaciones greedy de prosa natural se mantienen topicas hasta 32K pero muestran bucles de repeticion.
- Frontera zero-shot en RULER y frases no vistas: los prompts estandar de RULER mantienen los gates cerrados por defecto (g0 < 0,05); forzando gate_override = 1,0 se recupera hasta un 43,8% de prefijos de 3 digitos a 4K (12,5% a 16K-32K), pero el EM completo de 7 digitos sigue en 0,0% porque el modelo se entreno con respuestas de 2 tokens.
- Frontera de negacion post-hoc 2-hop: la recuperacion {old, new} alcanza el 100%, pero los pares minimos con "was rejected" quedan en 0,0% (both_tf) sobre una base no instruct de 3,7B.
- Es una prueba de concepto arquitectonica y causal, no un asistente conversacional autonomo.
- Solo soporta ingles.
- No se han documentado sesgos especificos ni evaluaciones de seguridad.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base IFM/K2-Horizon-3.7B impone sus propios terminos que deben revisarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto de investigacion reciente sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Gakuto-Ishii/soliton-v0.3-k2-horizon-3.7b-adapters
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Codigo y technical report: https://github.com/Gakuto-Ishii/soliton (version v0.3.0)
