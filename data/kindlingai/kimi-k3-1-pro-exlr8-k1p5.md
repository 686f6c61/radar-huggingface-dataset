# kindlingai/Kimi-K3.1-Pro-exlr8-k1p5

## Resumen

Kimi-K3.1-Pro EXLR8 (`k1p5`) es una cuantizacion de tipo trellis en formato EXLR8 v4 del modelo `moonshotai/Kimi-K3.1-Pro` de Moonshot AI, publicada por el usuario `kindlingai`. No es un modelo nuevo ni un fine-tuning: es una redistribucion comprimida del modelo base de 2,8 billones de parametros totales y 104.000 millones de parametros activos, pensada para reducir el espacio en disco de 564 GiB y hacerlo ejecutable en hardware de memoria unificada de gran capacidad (varias unidades NVIDIA DGX Spark).

La relevancia de esta ficha es practica: demuestra que un MoE de escala frontier puede caber en nodos de memoria unificada de 768 GB con margen para cache KV, a costa de una perdida de fidelidad medida (KL de logits de 0,1017 de media en held-out y 91,79 % de acuerdo top-1 con el modelo de referencia). El modelo base conserva contexto nativo de 1 millon de tokens, 896 expertos enrutados con top-16 y una mezcla de atencion KDA y Gated DSA.

El paquete esta verificado con SHA-256 completo (753/753 archivos) y checksums xxh64 de matrices densas e indices de expertos, lo que es relevante para produccion porque permite auditar la integridad de una descarga de 605 GB antes de desplegarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion hibrida: 69 capas KDA + 24 capas Gated DSA; 1 capa densa + 92 capas MoE |
| Parametros totales | 2,8 T (modelo base) |
| Parametros activos | 104 B (modelo base) |
| Longitud de contexto | 1.000.000 tokens (contexto nativo del modelo base) |
| Tipos de cuantizacion | EXLR8 v4 trellis: K1.5 (1,5 bpw) para expertos enrutados, K2 (2,0 bpw) para expertos compartidos, tronco denso y vocabulario en BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Kimi K3.1-Pro License (licencia `other`, con umbral comercial de Model-as-a-Service) |
| Formato de pesos | safetensors (shards `experts/exlr8-layer-*.k1p5.safetensors`, `*.k2.safetensors`, `dense/exlr8-*.safetensors`), con manifiesto JSON `manifests/exlr8-manifest-k1p5.json` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 93 capas (1 densa y 92 MoE) con 896 expertos enrutados, enrutamiento top-16 y 2 expertos compartidos por capa. La atencion es hibrida: 69 capas KDA (Kimi Delta Attention) y 24 capas Gated DSA (Dynamic Sparse Attention), lo que explica que el modelo pueda sostener 1M de contexto nativo. El vocabulario es de 163.840 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base en la informacion proporcionada.

Esta publicacion concreta no entrena nada: aplica cuantizacion trellis EXLR8 v4 sobre los pesos del modelo base (revision upstream `80aff651e9b2d2f5b9f70f92a0a7a77054418e16`). Los expertos enrutados se comprimen a 1,5 bits por peso y los compartidos a 2,0 bits por peso, mientras que el tronco denso y el vocabulario se conservan en BF16 (94 archivos, 89.780.598.784 bytes). El proceso de codificacion se repartio entre 33 contribuidores a traves de KindlingAI Campfire, cubriendo 82.524 bloques de expertos (82.432 enrutados y 92 compartidos). La verificacion de calidad se hizo comparando logits contra el modelo de referencia: KL medio de 0,101669 en held-out y 0,055065 en 4K sparse DSA, con perplejidad de 2,2435 y 2,2249 respectivamente.

## Capacidades

- Generacion de texto conversacional y razonamiento de largo alcance sobre ventanas de hasta 1M de tokens.
- Procesamiento de codigo y matematicas heredado del modelo base (sin datos de benchmarks especificos en esta publicacion).
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del modelo.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion proporcionada; debe validarse contra la model card del modelo base.
- Razonamiento multi-paso y uso en agentes: plausible por el contexto largo, pero no documentado en esta ficha.
- Modo thinking: no documentado en la informacion proporcionada.
- Vision y audio: no disponibles en esta publicacion (pipeline `text-generation`).

## Casos de uso

- Analisis de repositorios completos: con 1M de tokens de contexto nativo, el modelo puede ingerir arboles de codigo extensos y responder preguntas de arquitectura o dependencias sin trocear el repositorio. Es adecuado porque el contexto es nativo, no extendido por RoPE scaling.
- Procesamiento de documentacion legal o contractual en chino e ingles: permite comparar clausulas a lo largo de cientos de paginas en una sola pasada, aprovechando el soporte bilingue declarado.
- Despliegue en laboratorio con memoria unificada: sobre 6x DGX Spark (768 GB) el modelo queda residente con 175-215 GiB de margen para cache KV, lo que habilita servir peticiones concurrentes de contexto largo en un nodo pequeno.
- Evaluacion comparativa de cuantizaciones: el paquete incluye manifiesto y checksums, por lo que sirve como referencia reproducible para medir el impacto de 1,5 bpw frente a BF16 en tareas de razonamiento.
- Generacion asistida en pipelines offline: al no requerir GPUs de 80 GB en gran numero, encaja en entornos de investigacion con hardware modesto pero abundante en RAM.
- Fine-tuning ligero o destilacion sobre el modelo cuantizado: util para experimentar con adaptadores sobre un MoE frontier sin disponer de un cluster H100.
- Archivado y distribucion de modelos de gran escala: el formato safetensors con sidecars SHA-256 y xxh64 facilita la replicacion en espejos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica evaluacion publicada es de fidelidad frente al modelo de referencia:

| Split | KL medio | KL mediana | KL p99 | Perplejidad | Acuerdo top-1 |
|---|---:|---:|---:|---:|---:|
| Held-out (40 x 2048) | 0,101669 | 0,009268 | 1,82372 | 2,2435 | 91,793 % |
| 4K sparse DSA (16 x 4096) | 0,055065 | 0,006997 | 0,80966 | 2,2249 | 92,924 % |

## Requisitos de hardware

- Espacio en disco: 564 GiB (480 GiB de expertos + 84 GiB de tronco denso BF16); el repositorio completo ocupa 605,1 GB.
- RAM residente con tronco denso en FP8: aproximadamente 522 GiB.
- Configuracion recomendada: 6x NVIDIA DGX Spark (768 GB de memoria unificada), con 175-215 GiB libres para cache KV.
- Configuracion minima: 4x NVIDIA DGX Spark (512 GB), con offload ligero de expertos a NVMe.
- GPU consumer: no cabe en ninguna GPU consumer individual ni en configuraciones multi-GPU de 24-48 GB; el cuello de botella es la memoria agregada, no la potencia de calculo.
- Opciones de despliegue: la libreria declarada es `trellis` (custom_code); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro EXLR8 k1p5 (esta ficha) | 2,8 T totales / 104 B activos | 1M | EXLR8 trellis + BF16 denso | Kimi K3.1-Pro License | Hugging Face, 0 descargas |
| moonshotai/Kimi-K3.1-Pro (base) | 2,8 T totales / 104 B activos | 1M | BF16 | Kimi K3.1-Pro License | Hugging Face |
| Otras cuantizaciones del mismo base | 2,8 T totales / 104 B activos | 1M | no disponible | Kimi K3.1-Pro License | no disponible |

No se dispone de datos de rendimiento de tareas para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Perdida de fidelidad medible: 91,79 % de acuerdo top-1 en held-out implica que aproximadamente 1 de cada 12 predicciones de token difiere del modelo BF16; en tareas sensibles conviene validar contra el original.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- La licencia Kimi K3.1-Pro incluye un umbral comercial para Model-as-a-Service que debe revisarse antes de ofrecer el modelo como API.
- El modelo base puede presentar sesgos y alucinaciones no mitigadas en esta cuantizacion; no se documentan evaluaciones de seguridad.
- Requiere hardware especializado (memoria unificada de 512-768 GB); no es desplegable en GPUs convencionales.
- La libreria `trellis` con `custom_code` implica dependencia de codigo no estandar; auditar antes de produccion.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta, por lo que la validacion externa es practicamente nula.
- El contexto de 1M es nativo del base, pero el rendimiento real a esa longitud no esta medido en esta publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/Kimi-K3.1-Pro-exlr8-k1p5
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Repositorio EXLR8: https://github.com/kindlingai/exlr8
- KindlingAI Campfire: https://campfire.kindlingai.dev
