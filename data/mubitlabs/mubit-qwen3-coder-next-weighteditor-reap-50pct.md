# MubitLabs/Mubit-Qwen3-Coder-Next-WeightEditor-REAP-50pct

## Resumen

Mubit-Qwen3-Coder-Next-WeightEditor-REAP-50pct es un checkpoint compactado del modelo Qwen/Qwen3-Coder-Next, publicado por MubitLabs. Se trata de una variante orientada a codigo y verificacion estructurada que reduce el numero de expertos por capa de 512 a 256 mediante tecnicas de edicion de pesos y poda REAP (REstricted Attention Pruning o similar), rebajando el peso en BF16 de 159,35 GB a 81,99 GB. El modelo conserva la arquitectura MoE del original, con 48 capas MoE y 40.994.519.808 parametros totales.

El objetivo declarado es permitir el despliegue en una unica GPU de 48 GB (por ejemplo, una L40S) en precision FP8, con un coste proyectado de 0,3624 USD por millon de tokens de salida en vLLM. Frente al modelo base completo, el checkpoint compactado mantiene un rendimiento agregado en tareas de codigo y verificacion estructurada (63,3 % en las Tracks 1 a 3, frente al 60,0 % del base), aunque pierde capacidad en tareas STEM y HumanEval combinadas (55,0 % frente al 80,0 % del base).

Es relevante ahora porque demuestra que la poda selectiva de expertos en modelos MoE de codigo puede reducir a la mitad el footprint de inferencia con una penalizacion acotada en tareas de dominio especifico, habilitando despliegues en hardware consumer o de gama media-alta. La licencia Apache 2.0 y la ausencia de dependencia de `trust_remote_code` simplifican su integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_next), 48 capas MoE, 256 expertos por capa |
| Parametros totales | 40.994.519.808 (41,0B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (82,0 GB), FP8 (41,0 GB), W4A16 (22,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (40 shards) |

## Arquitectura y entrenamiento

El modelo es una variante podada del Qwen3-Coder-Next original. Mantiene la arquitectura transformer con mezcla de expertos (MoE) del base, pero reduce el numero de expertos por capa de 512 a 256, lo que se traduce en una reduccion del 50 % en el numero de expertos y una rebaja del footprint en BF16 de 159,35 GB a 81,99 GB. La tecnica empleada combina edicion de pesos (WeightEditor) y poda REAP, que selecciona y elimina expertos preservando el comportamiento en el dominio objetivo (codigo y verificacion estructurada).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO especificas para esta variante. El modelo se distribuye como checkpoint standalone, sin adaptadores, sin ficheros de modelado personalizados y sin hooks de runtime, y funciona con `trust_remote_code=False`. La evaluacion se realizo en BF16 sobre una NVIDIA B300 SXM6 AC con `use_kernels=False`.

## Capacidades

- Generacion de codigo en multiples lenguajes, con enfasis en tareas de verificacion y sintesis estructurada.
- Generacion de planes JSON estrictos con validez de esquema del 100 % en las pruebas publicadas (Track 1).
- Sintesis de umbrales adversariales y auditores con validez de esquema del 100 % (Track 2).
- Generacion de tests unitarios ejecutables en PyTorch y diagnostico de bugs (Track 3, con 87,5 % de acierto en diagnostico).
- Razonamiento STEM y resolucion de problemas tipo MMLU-STEM.
- Generacion de codigo tipo HumanEval.
- Soporte de structured output (salidas JSON validadas por esquema).
- Capacidades conversacionales y formato instruct (tag `conversational`).
- Compatibilidad con endpoints estandar de transformers y vLLM.
- No se documentan capacidades de vision, audio, tool calling explicito ni modo thinking en la informacion disponible.

## Casos de uso

- Generacion de planes JSON para pipelines de automatizacion: el modelo produce planes estrictos con validez de esquema del 100 %, adecuado para orquestadores que consumen JSON estructurado y no toleran errores de formato.
- Sintesis de auditores y umbrales de validacion: en sistemas de control de calidad o seguridad, el modelo puede generar reglas y umbrales adversariales (Track 2, 70 % exacto) para probar la robustez de otros sistemas.
- Generacion de tests unitarios en PyTorch: util para pipelines de CI/CD que necesitan tests ejecutables generados automaticamente, con una tasa de ejecucion correcta del 60 % en la evaluacion publicada.
- Diagnostico de bugs: con un 87,5 % de acierto en diagnostico en la Track 3, puede emplearse como asistente de triaje de fallos en repositorios de codigo.
- Despliegue en una unica GPU de 48 GB: al caber en FP8 en una L40S, es apto para entornos con hardware limitado que necesitan un modelo de codigo de 41B con coste por token bajo (0,3624 USD/M proyectado en vLLM).
- Asistencia de codigo en IDE o entornos de desarrollo: el modelo puede integrarse via API compatible con transformers o vLLM para autocompletado y generacion de fragmentos de codigo.
- Evaluacion de modelos en investigacion: sirve como referencia de modelo MoE podado para estudiar el impacto de la reduccion de expertos en tareas de codigo y STEM.

## Benchmarks y rendimiento

Evaluacion en BF16 sobre 1x NVIDIA B300 SXM6 AC, `trust_remote_code=False`, `use_kernels=False`, con n=80 tareas held-out (Tracks 1-4 de 20 tareas cada una). KL de C4 medido sobre 16 secuencias de validacion disjuntas.

| Modelo | Expertos/capa | BF16/FP8 (GB) | GPU FP8 minima | T1 JSON | T2 Auditor | T3 Code | T4 STEM+HE | Macro-4 | C4 KL (media/mediana) |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3-Coder-Next (base completo) | 512 | 159,3 / 79,7 | 1x 141 GB H200 | 60,0 % | 55,0 % | 65,0 % | 80,0 % | 65,0 % | 0,0000 / 0,0000 |
| Baseline compacto generico C4 (256 expertos) | 256 | 82,0 / 41,0 | 1x 48 GB L40S | 0,0 % | 5,0 % | 0,0 % | 25,0 % | 7,5 % | 0,4477 / 0,1459 |
| Baseline code single-domain (256 expertos) | 256 | 82,0 / 41,0 | 1x 48 GB L40S | 60,0 % | 70,0 % | 60,0 % | 70,0 % | 65,0 % | 1,5050 / 0,9709 |
| Mubit-Qwen3-Coder-Next-WeightEditor-REAP-50pct | 256 | 82,0 / 41,0 | 1x 48 GB L40S | 60,0 % | 70,0 % | 60,0 % | 55,0 % | 61,2 % | 1,0658 / 0,5707 |

Metricas adicionales reportadas por el autor:

- Media de Tracks 1 a 3: 63,3 % (+3,3 pp sobre el base, que obtiene 60,0 %).
- Track 1: 60,0 % exacto con 100,0 % de validez de esquema JSON.
- Track 2: 70,0 % exacto con 100,0 % de validez de esquema (+15,0 pp sobre el base).
- Track 3: 60,0 % de tests ejecutables correctos, 87,5 % de diagnostico de bugs.
- Track 4: 60,0 % (6/10) en HumanEval y 50,0 % (5/10) en MMLU-STEM (55,0 % combinado).
- KL de C4 mediana 1,70x menor que el baseline single-domain (0,5707 frente a 0,9709).
- Throughput de decodificacion eager (`batch_size=8`, `use_kernels=False`): 99,5 tok/s frente a 91,9 tok/s del base (+8,3 %).
- Coste proyectado en vLLM FP8 sobre 1x L40S (1,09 USD/h): 0,3624 USD/M tokens de salida (69,0x mas barato que APIs frontier a 25 USD/M, asumiendo multiplicador de 12x por continuous batching y 70 % de duty cycle; tasa eager medida: 3,044 USD/M).

## Requisitos de hardware

- VRAM estimada para inferencia: 82,0 GB en BF16, 41,0 GB en FP8, 22,6 GB en W4A16.
- GPU recomendadas: 1x NVIDIA L40S (48 GB) para FP8; 1x H200 (141 GB) para BF16; el modelo base completo requiere 1x H200 para FP8.
- Cabe en GPU consumer: no se confirma en la informacion disponible; W4A16 (22,6 GB) podria caber en GPUs consumer de 24 GB o mas, pero el autor no lo documenta.
- Opciones de despliegue: vLLM (`vllm serve ... --quantization fp8`), transformers (`AutoModelForCausalLM` con `device_map="auto"` y `dtype=torch.bfloat16`). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 99,5 tok/s en decodificacion eager con `batch_size=8` y `use_kernels=False`; coste proyectado de 0,3624 USD/M tokens de salida en FP8 sobre L40S.

## Comparativa con modelos similares

| Modelo | Parametros | Expertos/capa | Contexto | Licencia | Hardware minimo FP8 | Macro-4 |
|---|---:|---:|---|---|---|---:|
| Mubit-Qwen3-Coder-Next-WeightEditor-REAP-50pct | 41,0B | 256 | no disponible | apache-2.0 | 1x 48 GB L40S | 61,2 % |
| Qwen/Qwen3-Coder-Next (base) | 79,7B (FP8) | 512 | no disponible | apache-2.0 | 1x 141 GB H200 | 65,0 % |
| Baseline code single-domain (256 expertos) | 41,0B | 256 | no disponible | no disponible | 1x 48 GB L40S | 65,0 % |
| Baseline compacto generico C4 (256 expertos) | 41,0B | 256 | no disponible | no disponible | 1x 48 GB L40S | 7,5 % |

El modelo de Mubit sacrifica 3,8 pp de Macro-4 respecto al base completo (61,2 % frente a 65,0 %) y 10 pp en Track 4 (55,0 % frente a 80,0 %), pero reduce el hardware minimo de una H200 a una L40S y mejora el throughput un 8,3 %. Frente al baseline code single-domain, pierde 3,8 pp de Macro-4 pero reduce la KL de C4 mediana un 41 % (0,5707 frente a 0,9709).

## Limitaciones y advertencias

- Perdida de capacidad STEM y HumanEval: Track 4 cae a 55,0 % frente al 80,0 % del base completo, lo que limita su uso en tareas de razonamiento cientifico y generacion de codigo generico.
- Divergencia fuera de dominio: la KL de C4 media es 1,0658, muy superior a la del base (0,0000), lo que indica degradacion en tareas fuera del dominio de codigo y verificacion.
- Menor rendimiento en Track 3 (codigo ejecutable) que el base completo: 60,0 % frente a 65,0 %.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo de codigo, puede generar APIs o funciones inexistentes.
- Limitaciones de contexto e idioma: no documentadas; los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen/Qwen3-Coder-Next.
- El checkpoint no incluye adaptadores ni ficheros de modelado personalizados; requiere `trust_remote_code=False`.
- Los benchmarks publicados son del autor y con n=80 tareas, muestra pequena que limita la significancia estadistica.
- El coste por token proyectado asume supuestos de continuous batching y duty cycle que pueden no cumplirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen3-Coder-Next-WeightEditor-REAP-50pct
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
