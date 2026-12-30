# Beer-Gut-Boomer/Nemotron-3.5-Lightning-30B-A3B-Pascal-sm61-GGUF

## Resumen

Nemotron-3.5-Lightning-30B-A3B-Pascal-sm61-GGUF es una redistribución cuantizada en formato GGUF del modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, publicada por el usuario Beer-Gut-Boomer bajo el marco "Pascal Factory". El objetivo no es mejorar el modelo de NVIDIA, sino hacerlo ejecutable en GPUs NVIDIA de arquitectura Pascal (`sm_61`: GTX 1080 Ti, Tesla P40, Quadro P6000), que carecen de soporte nativo para formatos de baja precisión modernos como NVFP4, MXFP4 o FP8.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con nomenclatura 30B-A3B, es decir, del orden de 30.000 millones de parámetros totales y unos 3.000 millones activos por token, aunque el recuento de parámetros del repositorio figura como no verificado y no debe inferirse a partir de él. La inferencia está pensada para despliegues conversacionales con una ventana de contexto de 16.000 tokens, aparentemente dividida entre presupuesto de razonamiento y `max_tokens`, con un conmutador `enable_thinking`.

Su relevancia es fundamentalmente de nicho: permite aprovechar hardware Pascal de segunda mano, con 11 a 48 GB de VRAM según tarjeta, en un contexto en el que la mayoría de cuantizaciones modernas asumen arquitecturas Volta o posteriores. El repositorio ocupa 144,7 GB en total y acumula 840 descargas y 1 like en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), nomenclatura 30B-A3B; detalles de capas y expertos no disponibles |
| Parametros totales | ~30B segun nomenclatura del modelo base; recuento no verificado |
| Parametros activos | ~3B segun nomenclatura 30B-A3B; no verificado |
| Longitud de contexto | 16.000 tokens (presupuesto de razonamiento) + 16.000 `max_tokens` segun la model card |
| Tipos de cuantizacion | Q4_1 (FP64 I-Matrix + QDoRA), Q8_0 (FP64 I-Matrix + QDoRA); variantes con adapter LoRA FP64 consolidado |
| Idiomas soportados | No disponibles |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | GGUF v3 (safetensors solo en el modelo base BF16 de NVIDIA) |

Ficheros publicados en el repositorio:

| Fichero | Tamano | Tier de optimizacion | SHA-256 (prefijo) |
|---|---|---|---|
| `nemotron-3.5-lightning-30b-a3b-PF-Q4_1.gguf` | 19,48 GiB (31,15 GiB segun la tabla de ficheros de la model card) | Tier-3: FP64 I-Matrix + QDoRA -> Pascal Requant | `64e17566f8cf4ed6...` |
| `nemotron-3.5-lightning-30b-a3b-PF-Q8_0.gguf` | 31,28 GiB | Tier-3: FP64 I-Matrix + QDoRA -> Pascal Requant | `9253ade433f798ca...` |
| `nemotron-3.5-lightning-30b-a3b-lora-fp64-PF-Q4_1.gguf` | 20,11 GiB | Tier-3: FP64 I-Matrix + QDoRA -> Pascal Requant | No disponible |
| `nemotron-3.5-lightning-30b-a3b-lora-fp64-PF-Q8_0.gguf` | 32,60 GiB | Tier-3: FP64 I-Matrix + QDoRA -> Pascal Requant | No disponible |

Nota: los tamaños del primer fichero figuran de forma inconsistente en la model card (19,48 GiB en la tabla de provenance y 31,15 GiB en la tabla de ficheros). No hay datos para dirimir la discrepancia.

## Arquitectura y entrenamiento

El modelo original es un transformer con expertos mezclados. El autor de la cuantización no documenta el entrenamiento del modelo base (tokens vistos, composición del dataset, uso de RLHF o DPO), por lo que esos datos no están disponibles. La información técnica disponible se refiere exclusivamente al proceso de re-cuantización, que el autor describe como un pipeline de cuatro etapas con el nivel de optimización Tier-3:

1. Reconstrucción sin pérdida del maestro BF16, de-cuantizando las entradas NVFP4, MXFP4 o FP8 con escalas en FP64 y desactivando TF32.
2. Adaptación con LoRA/QLoRA usando estimador de gradiente recto (STE) con ruido de grupo 32 sobre el maestro BF16, con fusión posterior en FP64. La model card indica un entrenamiento QDoRA de 250 pasos y fusión en CUDA FP64.
3. Calibración `llama-imatrix` en BF16 sobre el maestro sin cuantizar, con un corpus propio de código, Python y texto general.
4. Cuantización lineal en un solo pase para `sm_61` con anchos de bit pares: Q4_K, Q6_K y Q8_0, con caída automática a Q4_1 y Q8_0 cuando el tamaño de dimensión lo exige. Las normas, routers y tensores SSM se mantienen en F32, sin tensores BF16 ni F16 en el tronco, sin IQ ni Q3_K y sin F64 en disco.

La motivación técnica declarada por el autor es evitar la pérdida de precisión de formatos de 4 bits flotantes (E2M1 solo tiene 14 valores no nulos distintos) y de cuantizaciones IQ4_NL, que según su model card empeoran la divergencia KL 3,2 veces respecto a Q8_0 con un coste de 112-192 ciclos de warp por cada 32 pesos. El soporte de Pascal se apoya en instrucciones `dp4a`.

## Capacidades

- Generación de texto de tipo conversacional (`pipeline_tag`: text-generation).
- Modo de razonamiento con etiquetas think, activable y desactivable mediante el conmutador `enable_thinking`.
- Presupuesto de contexto separado: 16.000 tokens para razonamiento y 16.000 `max_tokens` de salida.
- Compatible con endpoints de inferencia según la etiqueta `endpoints_compatible`.
- Cuantizado para GPUs `sm_61` con instrucciones `dp4a`, lo que amplía el hardware compatible.
- Multi-GPU desaconsejado o no documentado más allá de configuraciones duales en la tabla de tarjetas sugeridas.
- Soporte de tool calling, función calling, agentes, visión, audio, matemáticas o capacidades multilingües específicas: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPUs Pascal de segunda mano: una GTX 1080 Ti o una Tesla P40 con la variante Q4_1 permite ejecutar un MoE de 30B sin depender de formatos de cuantización incompatibles con `sm_61`.
- Laboratorios con hardware legacy: centros de investigación o aulas con x86 antiguo y tarjetas P40 o P6000 pueden ofrecer inferencia conversacional sin renovar el parque de GPUs.
- Prototipado local de razonamiento: el conmutador `enable_thinking` ayuda a comparar respuestas directas frente a respuestas razonadas en servidores con recursos contenidos.
- Agregación dual-GPU: con dos P40 o dos P6000 (48 GB) la variante Q8_0, con 31,28 GiB, deja margen para la caché KV; resulta adecuada para tareas con contexto largo dentro de los 16.000 tokens documentados.
- Evaluación comparativa de cuantizaciones: usar los cuatro ficheros (Q4_1, Q8_0 y sus variantes con LoRA consolidado) para medir el efecto del ajuste QDoRA frente al original en tareas de código y texto general.
- Infraestructura de CI para validación de formatos: comprobar la integridad de los GGUF con los prefijos SHA-256 publicados antes de distribuir los pesos en un equipo con GPUs heterogéneas.
- Inferencia mediante llama.cpp en estaciones de trabajo sin GPU: al ser GGUF v3, se puede ejecutar en CPU, aunque sin las optimizaciones `dp4a` y con latencias no disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo cita datos de terceros sobre divergencia KL entre `IQ4_NL` y `Q8_0`, sin resultados propios de MMLU, HumanEval, GSM8K ni comparativas medidas para estos GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia, según la tabla de ficheros: Q4_1 ocupa 31,15 GiB (19,48 GiB según la tabla de provenance) y Q8_0 31,28 GiB; las variantes con LoRA consolidado ocupan 20,11 GiB y 32,60 GiB respectivamente. El autor recomienda dejar margen para la caché KV.
- Tarjetas sugeridas por el autor: dual Tesla P40 o dual Quadro P6000 (48 GB) para los ficheros Q4_1 y Q8_0. La tabla de cabecera sitúa el tier GP102 Flagship en un rango de 11 a 48 GB con GTX 1080 Ti, P40 y P6000.
- GPU compatibles en general: GT 1030, GTX 1050 Ti, 1060, 1070, 1080, 1080 Ti simple y doble, Tesla P40 y Quadro P6000, todas con arquitectura `sm_61`.
- Requisitos de software: driver 580 LTS (o `nvdriver` con P2P), CUDA 12.6 a 12.9 (inferior a 13.0) y GGUF v3 estándar.
- Cabe en consumer GPU: sí en GTX 1080 Ti en configuraciones duales; en single-GPU de 11-12 GB solo con margen muy ajustado y sin garantía, ya que los ficheros publicados rondan los 20-32 GiB.
- Opciones de despliegue: llama.cpp compatible con `sm_61` y `dp4a`; otros motores como vLLM, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Lightning-30B-A3B-Pascal-sm61-GGUF | ~30B totales, ~3B activos (no verificado) | 16.000 tokens de razonamiento + 16.000 de salida | Sin benchmarks publicados | OpenMDW 1.1 | Hugging Face, GGUF |
| `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` | ~30B totales, ~3B activos (no verificado) | No disponible | No disponible | OpenMDW 1.1 (heredada, presumiblemente) | Hugging Face, BF16 |
| Cuantizaciones estándar GGUF Q4_K/Q8_0 de Nemotron-3.5-Lightning-30B-A3B | Misma base | No disponible | No disponible | OpenMDW 1.1 | No disponible |
| `Inkling-2-Mini` (referencia citada por el autor para divergencia KL) | No disponible | No disponible | KL divergencia 0,0030 en Q8_0 y 0,0095 en IQ4_NL | No disponible | No disponible |

La única comparativa que ofrece el autor es frente a cuantizaciones estándar IQ4_NL, apoyándose en un benchmark externo de `ggml-org` sobre Inkling-2-Mini. No hay mediciones propias del modelo.

## Limitaciones y advertencias

- El recuento de parámetros indicado por el repositorio figura como no verificado; no debe usarse para inferir el tamaño en disco ni la VRAM necesaria.
- Los túmulos de rendimiento en formato GGUF generados por un tercero pueden degradar la calidad del modelo base; el autor no aporta evaluaciones cuantitativas del impacto.
- La model card no documenta idiomas soportados, por lo que el comportamiento multilingüe no está garantizado.
- La ventana de contexto documentada es de 16.000 tokens, inferior a la de muchos modelos actuales; las tareas de contexto largo quedarán fuera.
- Requisitos estrictos de software: driver 580 LTS y CUDA 12.6 a 12.9; CUDA 13.0 o superior no está soportado según la model card.
- La cuantización Q4_1 y Q8_0 está orientada a `sm_61`; en GPUs más modernas puede no aprovechar las instrucciones optimizadas del autor.
- Existen discrepancias internas en la model card sobre el tamaño del fichero Q4_1 (19,48 GiB frente a 31,15 GiB), lo que dificulta planificar el despliegue.
- El uso comercial depende de la licencia OpenMDW 1.1 heredada del modelo base; conviene revisar sus términos antes de distribuir derivados.
- Riesgo de alucinación: no se ha documentado por parte del autor; en modelos de razonamiento de este tamaño es esperable en tareas abiertas y conviene validar en producción.
- El modelo se presenta como texto únicamente, sin evidencia de visión, audio ni tool calling en la información disponible.
- El repositorio es de 144,7 GB; la descarga requiere espacio en disco muy superior a un solo fichero.
- No hay tests de seguridad, filtraciones de datos de entrenamiento ni evaluación de sesgos en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Nemotron-3.5-Lightning-30B-A3B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Guía visual sm_61 y selector de GPU: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Colección Tier GP102 Flagship: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp102-flagship-tier-1148-gb-6b28a1b89c724b64abd44f31
- Colección completa sm_61: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Documentación del pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Apoyo al autor (Stripe): https://buy.stripe.com/6oU28r4U30UCfmmd4G2Nq00 y https://buy.stripe.com/fZueVd3PZavceii9Su2Nq01
