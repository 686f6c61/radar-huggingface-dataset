# EduardoMora/ColdSnow-Qwen3.6-35B-A3B

## Resumen

ColdSnow-Qwen3.6-35B-A3B es un ajuste fino (fine-tune) del modelo MoE Qwen/Qwen3.6-35B-A3B, desarrollado por el usuario EduardoMora y publicado bajo licencia Apache 2.0. Se trata de un modelo de decisión calibrado de una sola pasada ("System One") disenado para emitir decisiones probabilisticas tipadas (choice, noul, score) sin generar ningun token de salida (output_tokens = 0), es decir, mediante una unica pasada de prefill y lectura directa de logits.

El modelo hereda la arquitectura MoE del Qwen3.6-35B-A3B (35B parametros totales, ~3B activos) y anade una calibracion post-hoc de temperatura por tipo de decision en calibration.json. Su proposito es servir como clasificador/decision model de alta fiabilidad y bien calibrado, evaluado bajo el benchmark JevBench.

Es relevante porque ofrece predicciones probabilisticas calibradas (ECE bajo) a coste de un solo forward pass, sin coste de decodificacion autoregresiva, lo que lo hace adecuado para pipelines de decision de baja latencia. El modelo fue evaluado con disclosure explicito de ausencia de contaminacion (zero JevBench items en entrenamiento o calibracion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe_text), fine-tune BF16 |
| Parametros totales | 34.660.610.688 (~34,7B) |
| Parametros activos | ~3B (segun model card: 35B total / 3B active MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en BF16; soporta GGUF via herramientas externas no confirmado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, una arquitectura Mixture-of-Experts de 35B parametros totales con ~3B parametros activos por token. Sobre esa base se realiza un fine-tune fusionado (merged BF16). La inferencia se realiza con una unica pasada de prefill (enable_thinking=False, prefijo final "Answer:\n", output_tokens=0), leyendo directamente la distribucion de logits sobre un vocabulario candidato restringido (top-64 logprobs). Posteriormente se aplica una calibracion de temperatura post-hoc por tipo de decision almacenada en calibration.json.

La model card declara explicitamente que no se utilizaron items de JevBench (publicos ni sellados) durante el ajuste ni la calibracion. No se publican detalles del dataset de entrenamiento, composicion, numero de tokens ni uso de RLHF/DPO; esa informacion es no disponible.

## Capacidades

- Decisiones probabilisticas tipadas: choice (eleccion entre candidatos), noul (binario) y score (puntuacion continua).
- Salida de distribucion calibrada sobre un vocabulario candidato (Candidate Vocab Mass media 0.999, min 0.941).
- Inferencia de una sola pasada sin generacion autoregresiva (output_tokens = 0), con latencia reducida.
- Calibracion de probabilidades (ECE bajo, 0.0350 en split held-out).
- Consistencia ante parafrasis (Paraphrase Consistency 1.000, 36/36 pares).
- Pensamiento desactivado forzado (enable_thinking=False).
- Soporte de tool calling / agentes: no disponible (no es su proposito; pipeline text-classification).
- Capacidades multilingues: no disponible.

## Casos de uso

- Enrutamiento de decisiones en pipelines de clasificacion probabilistica: el modelo emite una distribucion calibrada sobre opciones en una sola pasada, ideal para decidir categorias o acciones sin bucle de decodificacion.
- Sistemas de deteccion binaria (tipo noul): clasificar si una condicion se cumple con probabilidades calibradas (Float/Easy, 0.811 → 0.865 de accuracy en el finetune).
- Puntuacion/ranking (tipo score): asignar valores probabilisticos continuos para ordenar candidatos o priorizar colas.
- Control de latencia en produccion: al no generar tokens (output_tokens = 0), se reduce el coste frente a modelos generativos en decisiones de alta frecuencia.
- Gatekeeping o filtros de calidad: usar la masa de vocabulario candidato (min 0.941) para detectar entradas fuera de distribucion antes de tomar una decision.
- Evaluacion y calibracion de agentes: servir como modulo de calibracion de decision en JevBench/TypeSafe via shim /v1/systemone.
- Clasificacion text-classification en entornos restringidos donde se requiere consistencia ante parafrasis (36/36).

## Benchmarks y rendimiento

Split held-out (450 items, base vs ColdSnow-Qwen3.6-35B-A3B):

| Metrica | Base Qwen3.6-35B-A3B | ColdSnow | Delta |
|---|---:|---:|---:|
| Accuracy (mayor mejor) | 68,9% | 76,4% | +7,6 pts |
| ECE 10 bins (menor mejor) | 0,1047 | 0,0350 | -67% |
| Flip Rate (menor mejor) | 16,4% | 7,6% | -54% |
| Candidate Vocab Mass (media/min) | 0,927 / 0,286 | 0,999 / 0,941 | +0,072 / +0,655 |

Split publico JevBench (231 items no vistos):

| Slice | N | Acc base → fine-tuned | Brier base → fine-tuned | ECE fine-tuned |
|---|---:|---:|---:|---:|
| Overall | 231 | 0,840 → 0,870 (+3,0%) | 0,2110 → 0,1933 | 0,0391 (raw 0,0357) |
| tier/easy | 48 | 1,000 → 1,000 | 0,0004 → 0,0002 | 0,0079 |
| tier/original | 72 | 0,972 → 1,000 (+2,8%) | 0,0519 → 0,0336 | 0,0834 |
| tier/hard | 111 | 0,685 → 0,730 (+4,5%) | 0,4052 → 0,3804 | 0,0747 (raw 0,0765) |
| type/choice | 139 | 0,856 → 0,885 (+2,9%) | 0,1763 → 0,1699 | 0,0441 |
| type/noul (binario) | 74 | 0,811 → 0,865 (+5,4%) | 0,2789 → 0,2259 | 0,0613 (raw 0,0903) |
| Paraphrase Consistency | 36 pares | 0,972 → 1,000 (36/36) | — | — |

No se han publicado resultados de benchmarks genericos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~69 GB en BF16 (pesos 34,7B a 2 bytes); el repositorio ocupa 69,3 GB. Con cuantizacion a 8 bits se estima ~35 GB y a 4 bits ~20 GB (estimaciones por tamano, no publicadas por el autor).
- GPU recomendadas: A100 80GB, H100 80GB o multi-GPU para BF16.
- Consumidor (24 GB): no cabe en BF16; solo posible con cuantizacion agresiva (~4 bits) no confirmada oficialmente.
- Opciones de despliegue: vLLM (comando documentado con --enable-prefix-caching, --max-logprobs 64, --dtype bfloat16) y shim /v1/systemone (shim.py) para calibracion. Tambien adapter in-process jevbench_adapter.py (Qwen36JevAdapter, logits_to_keep=1).
- Latencia y throughput: no disponibles numericamente; el modo System One (single prefill, output_tokens=0) minimiza la latencia al no decodificar tokens.
- Requiere soporte de logprobs top-64 y prefix caching para el flujo documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ColdSnow-Qwen3.6-35B-A3B | 34,7B (~3B activos) | no disponible | Apache 2.0 | Decision model calibrado, output_tokens=0; ECE 0,0391 JevBench |
| Qwen/Qwen3.6-35B-A3B (base) | 35B (~3B activos) | no disponible | Apache 2.0 (heredada) | Base generativa MoE; ColdSnow mejora Accuracy +7,6 pts y reduce ECE 67% en held-out |
| Otros modelos comparables de decision/clasificacion | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en decisiones tipadas, no un generador general: no debe usarse para generacion libre ni razonamiento abierto.
- Requiere tooling especifico (shim /v1/systemone o jevbench_adapter.py) y aplicar calibration.json; sin la calibracion el rendimiento cae (raw ECE vs calibrado).
- El rol se fuerza con enable_thinking=False y prefijo "Answer:\n"; un uso distinto de la interfaz puede degradar las probabilidades.
- La calibracion se evalua en JevBench y split held-out; la transferencia a dominios distintos no esta garantizada.
- El rendimiento en tier/hard es el mas debil (accuracy 0,730, Brier 0,3804); las tareas difusas o ambiguas siguen siendo el punto debil.
- Language support no documentado: no hay garantia de cobertura multilingue (idiomas no disponibles).
- Riesgo de alucinacion/no disponible en generacion: al no generar tokens, el riesgo se traslada a la precision de la distribucion candidata; la masa de vocabulario min es 0,941 pero puede fallar en entradas fuera de distribucion.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones de la base Qwen3.6-35B-A3B (no documentadas aqui) deben verificarse.
- Repositorio con 49 descargas y creado en 2026-12-22: modelo muy reciente, baja adopcion y sin validacion comunitaria amplia.
- Tamano del repo 69,3 GB: alto coste de almacenamiento y descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EduardoMora/ColdSnow-Qwen3.6-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Benchmark JevBench: no disponible (referenciado en model card sin enlace directo)
- Otros enlaces (papers, repos, demos): no disponibles en la informacion proporcionada.
