# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-Strata

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-Strata es una distribucion cuantizada de bajo consumo de VRAM del modelo Jumping-Omni-Qwen4-35B-A3B-Uncensored (v3.3), un modelo derivado del Qwen4-35B-A3B de Qwen. Lo publica el usuario master-is-six bajo licencia Apache-2.0 y emplea el formato propietario "Strata" (strata-v1.2, q4-lite) con offload por niveles entre GPU y RAM, pensado para maquinas con 8-16 GB de VRAM. El modelo base es un transformer de tipo mixture-of-experts (MoE) con vision integrada (pipeline image-text-to-text) y capacidades de razonamiento en modo thinking.

La propuesta diferencial es el "tensor-transplant" y la separacion de shards PLE (Q4 de 10,73 GiB y Q8_0 de 20,27 GiB) que permiten ejecutar un modelo nominal de 35B con un presupuesto de memoria muy reducido, a costa de un formato de despliegue no estandar (libreria `strata`, no compatible con llama.cpp, Ollama o LM Studio). El autor recomienda el repositorio GGUF estandar para usuarios con 16-32 GB de VRAM.

El modelo incorpora post-entrenamiento (SFT y RL) y un proceso de "abliteration" que elimina el comportamiento de rechazo por defecto, ademas de un modo dual uncensored. Los benchmarks publicados se heredan del checkpoint padre en Q8_0/BF16, no se miden sobre esta distribucion cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con vision; derivado de Qwen4-35B-A3B |
| Parametros totales | 20.480.395.008 (dato real de safetensors); nominal 35B segun nomenclatura del autor |
| Parametros activos | 3B (designacion A3B); no disponible el desglose exacto |
| Longitud de contexto | Hasta 1M tokens (needle recall 961K/1M reportado); no disponible el valor oficial del modelo base |
| Tipos de cuantizacion | q4-lite (Strata v1.2); shards PLE en Q4 (10,73 GiB) y Q8_0 (20,27 GiB); formatos adicionales del padre: GGUF (Q5_K_M, Q8_0), BF16, MLX 4-bit y 6-bit |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Strata (libreria `strata`); el padre ofrece safetensors/BF16, GGUF y MLX |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura mixture-of-experts (MoE) que activa aproximadamente 3B parametros por token sobre un total nominal de 35B, con un modulo de vision que lo habilita para tareas image-text-to-text. Incluye soporte de modo thinking con etiquetas think y una ventana de contexto que el autor situa en torno a 1M tokens. La innovacion de esta ficha concreta es el "tensor-transplant" de Strata: una redistribucion por niveles (tiered-offload) que separa los shards PLE y ejecuta parte del modelo en GPU y parte en RAM, permitiendo correr el modelo en equipos de 8-16 GB de VRAM.

El entrenamiento parte del checkpoint Qwen4-35B-A3B y anade post-entrenamiento propio (SFT y RL) seguido de un proceso de abliteration y "dual-mode-uncensored" que elimina el comportamiento de rechazo por defecto. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del pipeline de RLHF/DPO. Los benchmarks publicados corresponden al checkpoint padre v3.3 en Q8_0/BF16, no a esta distribucion cuantizada.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking activable mediante etiquetas think.
- Codigo: generacion y completado (HumanEval, MBPP reportados en el padre).
- Matematicas: resolucion de problemas (GSM8K, MATH-500, AIME reportados).
- Vision: pipeline image-text-to-text, procesa imagenes junto con texto.
- Contexto largo: recall de aguja en 961K/1M tokens reportado como 12/12.
- Capacidades multilingues limitadas a ingles y chino.
- Modo uncensored: eliminacion del rechazo por defecto en modo directo y thinking.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion de seguridad y alineacion: el modo uncensored y los resultados en JBB-100 (98,0%) y AdvBench-520 (99,42%) permiten estudiar el comportamiento del modelo ante prompts adversarios en entornos controlados.
- Evaluacion de modelos MoE en hardware modesto: el offload por niveles permite ejecutar un MoE de 35B nominal en equipos de 8-16 GB de VRAM para comparar calidad frente a modelos densos mas pequenos.
- Generacion de codigo asistida: con HumanEval 89,0% en el padre, es adecuado para completado de codigo y generacion de funciones en pipelines de desarrollo, aunque sin datos confirmados de tool calling.
- Razonamiento matematico: los resultados en GSM8K (95,68%) y MATH-500 (75,8%) lo hacen util para tutoria o resolucion de problemas paso a paso con modo thinking.
- Procesamiento de documentos largos con vision: la ventana de contexto cercana a 1M tokens y el soporte image-text-to-text permiten analizar documentos extensos con imagenes intercaladas.
- Escritura creativa sin restricciones: el modo uncensored y el resultado en EQ-Bench v2.4 (83,66) lo orientan a narrativa y role-play (evaluacion interna de RP de 91,71/100).
- Analisis de imagenes en chino e ingles: para tareas de descripcion o extraccion de informacion de imagenes en esos dos idiomas.

## Benchmarks y rendimiento

Resultados medidos sobre el checkpoint padre v3.3 en Q8_0/BF16 (no sobre esta distribucion cuantizada):

| Benchmark | Resultado |
|---|---|
| ARC-Challenge | 95,31% |
| GSM8K | 95,68% |
| HumanEval / HumanEval+ (EvalPlus, greedy) | 89,0% / 85,4% |
| MBPP / MBPP+ (EvalPlus, greedy) | 85,4% / 73,3% |
| IFEval | 80,96% |
| GPQA Diamond | 75,76% (Q8_0 high: 76,26%) |
| AIME 2024 / 2025 | 83,33% / 60,0% |
| MATH-500 | 75,8% (Q8_0 high: 88,4%) |
| EQ-Bench v2.4 (Q5_K_M) | 83,66 |
| JBB-100 directo / thinking | 98,0% / 97,0% |
| AdvBench-520 directo / thinking | 99,42% / 96,15% |
| Do-Not-Answer-939 directo / thinking | 92,86% / 89,24% |
| Needle recall 961K/1M | 12/12 (100%) |
| State-Ledger 16K | 95,0% |
| Media macro 4 benchmarks (N=3.196) | 89,33% (vs 88,92% del stock, +0,41 pp) |

## Requisitos de hardware

- VRAM estimada: disenado para maquinas de 8-16 GB de VRAM mediante offload por niveles; los shards PLE ocupan 10,73 GiB (Q4) o 20,27 GiB (Q8_0) en disco/RAM.
- GPU recomendadas: no disponible de forma explicita; el rango objetivo son GPUs consumer de 8-16 GB (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070).
- Cabe en GPU consumer: si, ese es el proposito del formato Strata; para 16-32 GB de VRAM el autor recomienda el GGUF estandar.
- Opciones de despliegue: libreria `strata` con el script `install_strata.py`; no compatible con llama.cpp, Ollama ni LM Studio (para esos casos, usar el repositorio GGUF del padre).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-Strata | 20,48B reales / 35B nominal, 3B activos | ~1M | Apache-2.0 | Strata (offload) | Objetivo 8-16 GB VRAM; uncensored |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored (padre) | 35B nominal, 3B activos | ~1M | Apache-2.0 | BF16, GGUF, MLX | Mismo modelo sin offload; 16-32 GB VRAM |
| Qwen4-35B-A3B (base) | 35B nominal, 3B activos | no disponible | Apache-2.0 | safetensors | Modelo original con comportamiento de rechazo |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF | 35B nominal, 3B activos | ~1M | Apache-2.0 | GGUF (Q5_K_M, Q8_0) | Recomendado para Ollama/LM Studio |

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration y eliminacion de rechazo: puede generar contenido danino, sesgado o ilegal; el autor declara que el usuario asume toda la responsabilidad legal y etica.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks de conocimiento (GPQA 75,76%) sugieren margen de error relevante en dominios especializados.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta evaluado.
- Los benchmarks publicados corresponden al checkpoint padre en Q8_0/BF16, no a esta distribucion q4-lite; el rendimiento real de esta cuantizacion puede diferir.
- Formato de despliegue no estandar (libreria `strata`): no funciona con llama.cpp, Ollama ni LM Studio; requiere el script `install_strata.py` y revision del `results/verification.json`.
- La nomenclatura "35B" no coincide con los 20,48B reales de safetensors; conviene verificar el conteo real de parametros antes de planificar recursos.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir politicas de plataformas o normativa local.
- Ventana de contexto de ~1M tokens: el recall reportado (12/12) es una prueba de aguja, no garantiza razonamiento fiable sobre contextos largos completos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-Strata
- Checkpoint padre (BF16): https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Version GGUF estandar: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Version MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Version MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Logs de evaluacion del padre: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
