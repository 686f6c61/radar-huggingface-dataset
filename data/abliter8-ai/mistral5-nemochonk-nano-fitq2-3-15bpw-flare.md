# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FLARE

## Resumen

Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FLARE es una cuantización de precisión mixta de 3,15 bits por peso (3,1452 bpw exactos) del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo MoE de 95.000 millones de parámetros totales con 7.000 millones activos. La publica el usuario `abliter8-ai` como parte de una familia de paquetes cuantizados denominada FITQ 2.0, y esta variante concreta, FLARE, está orientada a motores HyperFlare (`b12x`) sobre GPUs NVIDIA Hopper y Blackwell.

El paquete incluye un trunk en formato EXL3-layout con shards safetensors, una extensión CUDA compilada `b12x_fitq2.so` con kernels IMMA `u8 x s8`, parches para FlashInfer e `hyperflare-recipes`, un loader de referencia, un overlay MTP en BF16 y una LoRA de abliteración de rango 3. El autor reporta una fidelidad numérica muy alta frente a la referencia (`cosine = 1.0000000`, `rel_l2 = 0.0000514`) y métricas de calidad ligeramente mejores que el control EXL3 de 3,16 bpw, con perplejidad teacher-forced de 1,58817 frente a 1,58959.

Su relevancia ahora es que demuestra que es viable servir un modelo MoE de 95B en configuraciones de un solo nodo con cuantizaciones sub-4 bit respaldadas por kernels específicos de arquitectura y decodificación especulativa mediante MTP, algo que reduce drásticamente los requisitos de VRAM y mejora el throughput en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta "moe", familia "mistral5") |
| Parametros totales | 95B (del nombre del modelo base; no disponible en la ficha) |
| Parametros activos | 7B (del nombre del modelo base; no disponible en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 a 3,15 bpw (16 códigos: `fq0p5`-`fq6` y `plain8`), escalas `fp32` por fila rotadas, asignación mixta en 4 niveles; trunk de atención y capas compartidas `>= 4,0 bpw`, `lm_head` a `6,0 bpw` |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | Safetensors con layout EXL3 (`trellis`, `suh`, `svh`, `.fitq`, `.fitq_srow`); overlay MTP en BF16; LoRA de abliteración en safetensors |
| Tamano del repo | 42,7 GB (shards 39,46 GiB + extras) |
| Biblioteca | fitq2 |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Mistral 5 con 95B parámetros totales y 7B activos por token. El proceso de cuantización emplea FITQ 2.0, un esquema de trellis convolucional con split-trellis "tail-biting" que usa 16 códigos de cuantización y escalas `fp32` por fila rotadas (`fitq_srow`), refinadas mediante un refit Hessiano en FP64 en forma cerrada. Además, aplica rotaciones de Walsh-Hadamard de Sylvester de 128×128 en proyecciones alineadas a 128, una técnica habitual para mitigar valores atípicos y mejorar la precisión efectiva de la cuantización.

La asignación es de precisión mixta en cuatro niveles, ponderada por la sensibilidad de los expertos MoE: el trunk de atención y las capas compartidas se mantienen por encima de 4,0 bpw, mientras que `lm_head` se conserva a 6,0 bpw. El paquete incluye un overlay MTP (`s125`) en BF16 con 18 tensores exactos para decodificación especulativa de profundidad 2, con una tasa de aceptación reportada del 56,96% (2,139 tokens por ronda). También incorpora una LoRA de abliteración de rango 3 en BF16 y un edit de dirección ("steering") más un controlador de drafts de 64K.

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO).

## Capacidades

- Generación de texto y razonamiento en modo de pensamiento con presupuesto configurable (los benchmarks se ejecutaron con 64 tokens de "thinking budget").
- Programación en Python: 8/10 en el conjunto `coding_10` de la batería de capacidades.
- Llamada a funciones y herramientas: 16/16 nombres correctos y 14/16 argumentos estrictos en `tool_16`.
- Cumplimiento de instrucciones y restricciones JSON: 5/6 en `ifeval_json_6`.
- Completados limpios: 10/10 con paradas correctas y 0/94 bucles de 8-gramos o truncamientos.
- Decodificación especulativa MTP: overlay `s125` de profundidad 2 con 56,96% de aceptación.
- Compatibilidad con un "abliteration" LoRA de rango 3 (fidelidad `worst_mean_abs_err = 2.09e-06`).
- Capacidades multilingües, visión y audio: no disponibles.

## Casos de uso

- Inferencia de un MoE de 95B en un solo nodo Hopper o Blackwell: gracias a los kernels IMMA `u8 x s8` de `b12x_fitq2.so` y a los ~39,5 GiB de pesos, el modelo cabe en configuraciones de GPU de gama alta y permite servir razonamiento de alta calidad sin un clúster grande.
- Asistentes de código en producción: la puntuación 8/10 en `coding_10` y la capacidad de tool calling (14/16 estrictas) permiten integrar el modelo en pipelines de revisión de código, generación de tests o explicación de diffs con llamadas a herramientas.
- Automatización con function calling estricto: los resultados `tool_16` (16/16 nombres, 14/16 argumentos) lo hacen adecuado para orquestación de APIs donde la firma de las llamadas es crítica.
- Agentes multi-paso con decodificación especulativa: el overlay MTP `s125` (56,96% de aceptación, 2,139 tokens por ronda) reduce la latencia en rutas largas de razonamiento con presupuesto de pensamiento.
- Servicio de chat con presupuesto de pensamiento acotado: el modelo se ha validado con 64 tokens de "thinking" en 48 preguntas × 3 semillas, obteniendo 137/144 (95,1%) de acierto.
- Despliegue en hardware con memoria limitada combinando offload de expertos MoE: la familia Basalt propone GPU única + offload de MoE a CPU, y la variante Crucible apunta a AMD Strix Halo.
- Investigación en cuantización sub-4 bit: el paquete publica `qualification.json` con métricas de paridad (`cosine`, `rel_l2`, KL, perplejidad), útil como baseline reproducible para nuevos esquemas.

## Benchmarks y rendimiento

| Métrica | 3,15 bpw FITQ 2.0 (FLARE) | Control 3,16 bpw EXL3 | Notas |
|---|---:|---:|---|
| Perplejidad teacher-forced | 1,58817 | 1,58959 | Menor es mejor (referencia MXFP4/BF16 = 1,54897) |
| KL mediana (nats/tok) | 0,004062 | 0,004142 | Fidelidad en tokens típicos |
| KL media (nats/tok) | 0,025738 | 0,027074 | Sensibilidad a la cola |
| Aceptación MTP depth-2 | 56,96% (2,139 tok/ronda) | — | 18/18 tensores BF16 (`max_abs_diff = 0.0`) |
| Fidelidad LoRA abliteration rango 3 | 2,09e-06 error medio absoluto | < 8,0e-4 | 72 proyecciones, 144 tensores BF16 |
| Paridad numérica del motor | `cosine = 1.0000000`, `rel_l2 = 0.0000514` | — | Umbrales: `>= 0.9998` y `< 0.003` |

Batería de capacidades (94 prompts, 64 tokens de pensamiento en Basalt):

| Prueba | Resultado |
|---|---:|
| `coding_10` (Python) | 8/10 |
| `tool_16` (function calling estricto) | 16/16 nombres, 14/16 argumentos |
| `ifeval_json_6` | 5/6 |
| `hermes_eng_10` completados limpios | 10/10 |
| Bucles de 8-gramos o truncamientos | 0/94 |
| 48 preguntas × 3 semillas (vs Spark 3,16 bpw EXL3) | 137/144 (95,1%) |

Nota del autor: la verificación cubre paridad de kernels y numérica; la validación end-to-end de serving compatible con OpenAI en hosts Spark/Blackwell está pendiente.

## Requisitos de hardware

- Tamaño del paquete: 42,7 GB de repo, con 39,46 GiB de shards safetensors. Como el trunk está a 3,15 bpw y el repo incluye el overlay BF16 y las herramientas, la VRAM mínima para pesos es aproximadamente 40-42 GB, más activaciones y caché KV.
- GPU recomendadas: NVIDIA Hopper y Blackwell (los kernels `b12x_fitq2.so` están compilados para SM80+/SM100/SM120a/SM121a); el autor menciona validación parcial en B200 SM100.
- Consumidor: no cabe en GPUs de consumidor típicas (RTX 4090 de 24 GB), al menos no la variante FLARE con pesos completos; la familia publica una tier 2 a 1,90 bpw y variantes Basalt con offload de MoE a CPU que podrían acercarse, pero el autor no da cifras concretas.
- Opciones de despliegue: HyperFlare (`b12x`) con FlashInfer y `hyperflare-recipes` (parches incluidos); variantes para AMD Radeon/Linux (Strata) y Strix Halo `gfx1151` (Crucible); GGUF para ARMv8.6 Oryon con `USMMLA`+`USDOT` (variante 1,9 bpw Snap).
- Latencia y throughput estimados: no disponibles. El único indicador es la aceptación del MTP de profundidad 2 (2,139 tokens por ronda).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / bpw | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FLARE (este) | 95B / 7B activos | no disponible | FITQ 2.0, 3,15 bpw, EXL3-layout, CUDA HyperFlare | PPL 1,58817; KL mediana 0,004062 | no disponible | HF, 0 descargas, 0 likes |
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw (canónica) | 95B / 7B | no disponible | FITQ 2.0, 3,15 bpw, PyTorch/CUDA | Mismo origen; sin verificación en la ficha de la FLARE | no disponible | HF (variante canónica) |
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-STRATA | 95B / 7B | no disponible | FITQ 2.0 para AMD Radeon y CUDA | No reportado en esta ficha | no disponible | HF |
| Control EXL3 (3,16 bpw) | 95B / 7B | no disponible | EXL3, 3,16 bpw | PPL 1,58959; KL mediana 0,004142 | no disponible | Referencia interna del autor |

No hay datos disponibles sobre modelos comparables de otros autores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La validación de serving end-to-end con API compatible con OpenAI en hosts Spark/Blackwell está pendiente según el propio autor; hay paridad numérica de kernels pero no serving completo verificado.
- El repo tiene 0 descargas y 0 likes en el momento de la información disponible; es un modelo pequeño, reciente y no probado por la comunidad.
- Los kernels CUDA están compilados para SM80+/SM100/SM120a/SM121a, por lo que no se ejecuta fuera del ecosistema NVIDIA compatible.
- La licencia del modelo base no está indicada en la información disponible; antes de uso comercial hay que consultar la licencia de `mistralai/NemoChonk-Nano-95B-A7B-Preview`.
- Se incluye una LoRA de "abliteration" y un edit de dirección; su efecto sobre filtros de seguridad y alineación debe evaluarse antes de un despliegue público.
- No se informa sobre sesgos, idiomas soportados ni riesgo de alucinación del modelo base.
- El tamaño del repo (42,7 GB) y el conteo de parámetros de la ficha no están verificados por el autor (nota: "alcance del recuento de parámetros sin verificar").
- Los benchmarks son teacher-forced o sobre baterías pequeñas (94 prompts, 48 preguntas × 3 semillas), no evaluación estándar tipo MMLU o HumanEval.

## Enlaces

- Repositorio FLARE: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante canónica: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw
- Variante tier 2: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw
- Variante Basalt: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-BASALT
- Variante Strata: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-STRATA
- Variante Crucible: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-CRUCIBLE
- Variante GGUF Snapdragon: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-SNAP-GGUF (enlace truncado en la información disponible)
- `qualification.json` y `SHA256SUMS`: dentro del repositorio FLARE
