# Avifenesh/Nemotron-3.5-Super-VL-120B-A12B-ZeroKV-v4

## Resumen

Nemotron-3.5-Super-VL-120B-A12B Zero-KV v4 es un drafter de decodificacion especulativa (speculative decoding) entrenado por el equipo liderado por `@avifenesh` para el modelo base `nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16`, un transformer hibrido de 88 capas con arquitectura Latent-MoE (40 capas Mamba-2, 40 capas MoE con 512 expertos y top-22, y 8 capas GQA). El drafter no es un modelo autonomo: es un cabezal auxiliar de 92,39 millones de parametros que propone tokens candidatos que el modelo grande verifica, acelerando la generacion sin alterar la distribucion de salida.

La innovacion principal es que el drafter lee unicamente las cuatro caches KV superiores del modelo objetivo (capas GQA `[47, 58, 69, 78]`) sin mantener cache KV o SSM propia ("Zero-KV"), lo que reduce su huella a 176,24 MiB en BF16 (61 tensores). Segun la model card, es 31,4 veces mas pequeno que el cabezal MTP de 2,9B que NVIDIA distribuye con el modelo base, y aun asi reporta mayor throughput servido y un 20,5% mas de capacidad de tokens en cache KV (2.180.352 frente a 1.810.176 tokens con `K=1`).

El modelo fue entrenado en el contexto de la competicion White Circle Halo (pista `ft-nemotron`) y esta pensado para despliegues en produccion con vLLM sobre el modelo base. Su relevancia practica es directa: permite acelerar la inferencia de un modelo de 120B con parametros activos de 12B sin anadir memoria significativa ni sacrificar calidad, algo critico en entornos con GPUs limitadas o alta concurrencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa sobre modelo hibrido Nemotron-H (Mamba-2 + Latent-MoE + GQA); lee caches KV GQA del objetivo |
| Parametros totales | 92.394.496 (92,39M) |
| Parametros activos | No aplica (el drafter no es MoE; el modelo base tiene 12B activos) |
| Longitud de contexto | No disponible de forma explicita; las secuencias de entrenamiento son de 4K tokens empaquetados |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | nvidia-open-model-license (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (BF16, 61 tensores, 176,24 MiB) |

## Arquitectura y entrenamiento

El drafter se acopla al modelo objetivo `NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16` (revision `fb0ee0bc6b3f70342afd8d84cb80dbadbaa8a1fe`), un transformer hibrido de 88 capas compuesto por 40 capas Mamba-2, 40 capas Latent-MoE con 512 expertos y enrutamiento top-22, y 8 capas de atencion GQA. La estrategia Zero-KV consiste en que el drafter consume las caches KV de las cuatro capas GQA superiores (`[47, 58, 69, 78]`) del modelo objetivo y no mantiene cache KV ni estado SSM propio, con 0,00 bytes de cache adicional. Esto lo hace extremadamente ligero en memoria frente a alternativas que replican estado interno.

El entrenamiento se realizo sobre 17.780 conversaciones on-policy greedily decodificadas y disjuntas por SHA-256, empaquetadas en 4.096 secuencias de 4K tokens durante 12 epocas, lo que supone aproximadamente 195 millones de tokens. La extraccion de caracteristicas se hizo con el trunk congelado mediante Halo `Pure ETP=4`, y la optimizacion uso D-PACE con perdida Soft-KL sobre 4 GPUs en DDP. El resultado reportado es una aceptacion greedy de 0,5982 en el conjunto de validacion de 6 slots, con solapamiento TV de 0,5407 y un `tau` de bloque Top-64 de 3,4590, con aceptacion por slot de `[0,7938; 0,7042; 0,6028; 0,5301; 0,4694; 0,4145]`.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos que el modelo base verifica, acelerando la generacion sin modificar la distribucion final.
- Feedback de tokens Top-64: el drafter incorpora informacion de los tokens mas probables del objetivo para mejorar la aceptacion.
- Lectura de caches GQA del objetivo: consume las cuatro caches KV superiores sin mantener estado propio.
- Integracion con vLLM: disenado para el runtime `halo:vllm-0.32.0` con tensor parallelism.
- Soporte de decodificacion greedy y con temperatura (el entrenamiento y las metricas se centran en greedy).
- No es un modelo autonomo: no genera texto por si solo ni soporta tool calling, agentes, vision ni audio de forma independiente.
- Capacidades multilingues: no disponibles (heredadas del modelo base, no documentadas para el drafter).

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar el modelo base de 120B con el drafter en vLLM para reducir la latencia por token; la model card reporta 813,18 tok/s de geomean en 36 celdas frente a 590,17 tok/s sin drafter (1,38x).
- Servicio de chat de baja latencia: con `C=1` el drafter alcanza 1,77x frente a vLLM plano, lo que lo hace adecuado para asistentes interactivos donde el tiempo hasta el primer token y la fluidez importan.
- Escenarios con concurrencia alta: al no consumir cache KV adicional, permite mantener mas tokens en cache (2.180.352 frente a 1.810.176) y atender mas peticiones simultaneas en la misma GPU.
- Despliegues con VRAM ajustada: su tamano de 176,24 MiB permite anadir aceleracion sin reasignar memoria significativa, a diferencia del cabezal MTP de 2,9B (5,5 GiB).
- Investigacion en decodificacion especulativa: sirve como referencia reproducible para estudiar drafters Zero-KV y feedback Top-64 sobre arquitecturas hibridas Mamba-2/MoE.
- Evaluacion comparativa de cabezales MTP: util para medir el impacto de sustituir el MTP oficial de NVIDIA por un drafter mas pequeno en terminos de throughput y aceptacion.
- Pipelines de generacion por lotes: el throughput sostenido de 796,80-813,18 tok/s en TP=4 con 4x RTX PRO 6000 Blackwell lo hace apto para procesamiento batch de documentos largos.

## Benchmarks y rendimiento

Datos reportados en la model card con `halo:vllm-0.32.0`, `TP=4` sobre 4x RTX PRO 6000 Blackwell, matriz de 36 celdas:

| Configuracion | Geomean 36 celdas (tok/s) | Aceleracion vs vLLM plano | Aceleracion a C=1 | Victorias vs plano | Comparacion vs MTP 2,9B |
|---|---|---|---|---|---|
| Zero-KV v4 (`1-16:3,17-32:2,33-128:1`) | 813,18 | 1,3779x (590,17 tok/s base) | 1,7659x | 36/36 | +7,57% (755,96 tok/s), 26/36 celdas |
| Zero-KV v4 (`1-32:2,33-128:1`) | 796,80 | 1,3501x | 1,6233x | 36/36 | +5,40% |

| Metrica de aceptacion (held-out, 6 slots) | Valor |
|---|---|
| Aceptacion greedy | 0,5982 |
| Solapamiento TV | 0,5407 |
| Top-64 block tau | 3,4590 |
| Aceptacion por slot | 0,7938 / 0,7042 / 0,6028 / 0,5301 / 0,4694 / 0,4145 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son de rendimiento y aceptacion del drafter, no del modelo base.

## Requisitos de hardware

- VRAM del drafter: 176,24 MiB en BF16 (61 tensores), sin cache KV ni SSM adicional.
- VRAM total: dominada por el modelo base de 120B (12B activos); el drafter anade una huella marginal.
- GPUs de referencia en la model card: 4x RTX PRO 6000 Blackwell con `TP=4` y `--gpu-memory-utilization 0.88`.
- Cabe en GPU consumer: el drafter por si solo si, pero el modelo base de 120B no cabe en una unica GPU consumer; se requiere tensor parallelism o cuantizacion del base.
- Opciones de despliegue: vLLM con el script `scripts.inference.serve_vllm_zero_kv` del repositorio del autor; el tag `halo:vllm-0.32.0` indica la version de runtime validada.
- Latencia y throughput: 813,18 tok/s geomean a TP=4 (configuracion `1-16:3,17-32:2,33-128:1`); 1,77x a `C=1` frente a vLLM plano.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Cache adicional | Throughput reportado | Licencia |
|---|---|---|---|---|---|
| Zero-KV v4 (este) | 92,39M | Drafter especulativo Zero-KV | 0,00 bytes | 813,18 tok/s geomean (TP=4) | nvidia-open-model-license |
| Release MTP de NVIDIA | 2,9B (5,5 GiB) | Cabezal MTP oficial | No disponible | 755,96 tok/s geomean | nvidia-open-model-license |
| vLLM plano (sin drafter) | No aplica | Inferencia estandar | No aplica | 590,17 tok/s geomean | No aplica |

La comparativa se limita al ecosistema del propio modelo base; no se dispone de datos de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base `nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16` en la revision indicada para funcionar.
- Dependencia de runtime: validado con `halo:vllm-0.32.0`; otras versiones de vLLM pueden no soportar la integracion Zero-KV.
- Las metricas de aceptacion (0,5982 greedy) implican que una parte relevante de las propuestas se rechaza; el beneficio depende del regimen de decodificacion.
- El entrenamiento se realizo sobre conversaciones on-policy greedy; el comportamiento con muestreo estocastico o temperaturas altas no esta documentado.
- Idiomas soportados no disponibles: el drafter hereda el comportamiento linguistico del base, sin garantias propias.
- Licencia `nvidia-open-model-license`: revisar las condiciones para uso comercial y redistribucion antes de desplegar en produccion.
- Riesgo de alucinacion: no aplica de forma directa al drafter (el base verifica), pero el modelo subyacente conserva sus propios sesgos y riesgos.
- Sin descargas ni likes en Hugging Face en el momento de la consulta: ecosistema de validacion limitado y poca evidencia externa independiente.
- Los benchmarks proceden del propio autor y de una unica configuracion de hardware (4x RTX PRO 6000 Blackwell); la extrapolacion a otras GPUs no esta verificada.

## Enlaces

- Hugging Face: https://huggingface.co/Avifenesh/Nemotron-3.5-Super-VL-120B-A12B-ZeroKV-v4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/Avifenesh/nemotron-zerokv-onpolicy-multidomain
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
