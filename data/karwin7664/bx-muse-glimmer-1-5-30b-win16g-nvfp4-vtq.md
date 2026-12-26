# karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ

## Resumen

BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ es un paquete GGUF híbrido de cuantización (NVFP4 + VTQ) del modelo Muse-Glimmer-1.5-30B, publicado por el usuario karwin7664 sobre el modelo base meta-models/Muse-Glimmer-1.5-30B-NVFP4. El modelo tiene 30.000 millones de parámetros nominales (27.854.794.502 parámetros reales según los metadatos del Hub) y una arquitectura densa de 52 capas, con codificador de visión incluido.

Su razón de ser es la memoria: el empaquetado está diseñado para que las GPUs de consumo Blackwell con 16 GB (RTX 5060 Ti 16GB y RTX 5080 16GB) puedan alojar el modelo completo, un borrador especulativo DFlash-2 y una caché KV INT8 en VRAM, con un total de 13,90 GiB y 0 % de desbordamiento a CPU/PCIe. Esto incluye escenarios Windows con WDDM, donde la VRAM utilizable real (~14,0–14,5 GiB) no permite cargar el NVFP4 puro de 14,61 GiB más el borrador de 1,65 GiB.

La relevancia actual es práctica: permite inferencia local de un modelo de 30B con decodificación especulativa y visión en tarjetas de consumo de 16 GB, usando el motor BlackwellXceed-Dense (bxd) y la cadena de herramientas VTQ, en lugar de recurrir a GPUs de 32 GB o a servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas (según la model card: "52L Attn", "52L FFN") con codificador de visión de 50 capas; descripción detallada de atención/FFN no disponible |
| Parametros totales | 27.854.794.502 (metadatos del Hub); denominación comercial 30B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explícita. Según la configuración de borrador: hasta 100K en Windows WDDM y 208K en Linux con VTQ_T3 DFlash-2; hasta 40K en Windows / 148K en Linux con DFlash-2 NVFP4 |
| Tipos de cuantizacion | NVFP4 (QAT, bit-exacto en atención, LM head y embeddings), VTQ_T3P5 en FFN (3,85 bpw efectivos), VTQ_T3 para borrador, MXFP8/NVFP4 para visión, INT8 para caché KV |
| Idiomas soportados | Inglés (en), coreano (ko) y multilingüe (según etiquetas del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3, según la etiqueta del cuantizador VTQ) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer denso de 52 capas, con versiones NVFP4 generadas mediante QAT (quantization-aware training) por meta-models. El paquete de karwin7664 reparte la precisión según el tipo de capa: las 52 capas de atención, el LM head y los embeddings conservan el NVFP4 oficial de Meta sin recuantizar (bit-exacto), mientras que las 52 capas FFN se cuantizan con VTQ_T3P5, un formato de vector/lattice quantization sin calibración, con 3,85 bits por peso efectivos y un SQNR medio de 18,93 dB. El empaquetado total del modelo ocupa 12,50 GiB y requiere 11,78 GiB de VRAM.

El conjunto incluye además un codificador de visión de 50 capas con cuantización QAT MXFP8/NVFP4 (1,61 GiB) capaz de procesar imágenes de 512x512 en 430 ms en una RTX 5060 Ti, y dos borradores de decodificación especulativa DFlash-2: el oficial de Meta en NVFP4 (1,65 GiB, 5 capas, B=16) y una variante compacta VTQ_T3 (1,24 GiB) con las 5 capas en atención de ventana deslizante con cap=2600 y 50,8 MiB de KV fija, pensada para maximizar el contexto utilizable en 16 GB. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO del modelo base.

## Capacidades

- Generación de texto en inglés, coreano y entorno multilingüe.
- Razonamiento y generación de código, evidenciado por los benchmarks internos sobre tareas estructuradas, código (binary_search), prosa (hash map) y JSON.
- Visión: codificador de imagen integrado (50 capas, QAT MXFP8/NVFP4, entrada 512x512).
- Decodificación especulativa con borradores DFlash-2 (NVFP4 oficial y VTQ_T3 compacto), con factores de aceleración de hasta 15,94 tokens aceptados por paso E[τ].
- Caché KV cuantizada en INT8 para reducir el consumo de memoria.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible") y con el motor BlackwellXceed-Dense, así como con los forks compatibles AdaXceed-Dense, BlackwellXceed y AdaXceed del ecosistema CUDAXceed.
- Modo adaptativo "Adaptive Relax" para relajar la verificación especulativa y aumentar el throughput cuando se prima la velocidad sobre la exactitud bit a bit.
- No se documenta soporte explícito de tool calling, function calling ni uso como agente en la información disponible.

## Casos de uso

- Inferencia local de un modelo de 30B en GPU de 16 GB: el paquete cabe íntegro en una RTX 5060 Ti 16GB o RTX 5080 16GB con 13,90 GiB de VRAM y 0 % de desbordamiento a CPU, lo que permite ejecutar un modelo de esta escala en estaciones de trabajo de consumo.
- Generación de código asistida en local: los benchmarks con código estructurado (binary_search) alcanzan 255,01 tok/s con el borrador NVFP4 y τ de 14,50, lo que hace viable el autocompletado interactivo de funciones sin conexión a la nube.
- Generación de JSON estructurado para integración con APIs: el modo json_c1 reporta 275,78 tok/s y τ de 15,94 en inglés, adecuado para tareas de extracción y validación de datos en pipelines locales que requieren salidas con esquema fijo.
- Tareas de visión por computador en GPU de consumo: el codificador QAT procesa 512x512 en 430 ms en una RTX 5060 Ti, lo que permite clasificación, descripción y consulta de imágenes en aplicaciones de escritorio.
- Despliegue en Windows con WDDM sin Linux: es la única configuración de la ficha diseñada específicamente para el límite de ~14,0–14,5 GiB de VRAM utilizable en Windows, con contexto de hasta 100K usando el borrador VTQ_T3 más pequeño.
- Aplicaciones multilingües inglés/coreano: la combinación de idiomas (en, ko, multilingual) y la ventana de contexto ampliable (hasta 208K en Linux con el borrador compacto) permite resúmenes y análisis de documentos largos en esos idiomas.
- Investigación en cuantización: el paquete sirve como caso de estudio reproducible de VTQ_T3P5 frente a NVFP4 puro, con métricas de SQNR y de throughput publicadas en la model card.
- Escalado a GPU de 32 GB: para usuarios con RTX 5090 o Linux con 16 GB existe la ruta de reposicionar el NVFP4 puro bit-exacto (14,61 GiB) generándolo localmente en ~15 segundos con el script de conversión del repositorio BlackwellXceed-Dense.

## Benchmarks y rendimiento

Mediciones reales en una única NVIDIA GeForce RTX 5060 Ti 16GB (448 GB/s), configuración Win16G + DFlash-2 NVFP4, temperature 0,0, best-of-3, con 13,90 GiB en VRAM y 0 % de offload:

| Benchmark | Idioma | Modo | Lossless (tok/s) | E[τ] | Adaptive Relax (tok/s) |
|---|---|---|---:|---:|---:|
| Pure AR (sin borrador) | EN | to=user | 27,34 | 1,00 | No aplica |
| structured_c1 (1→200) | EN | to=user | 275,78 | 15,94 | — |
| code_c1 (binary_search) | EN | to=user | 255,01 | 14,50 | 257,16 |
| prose_c1 (hash map) | EN | to=self | 72,28 | 3,86 | 82,75 |
| json_c1 (JSON libre) | EN | to=user | No disponible | No disponible | No disponible |

Notas: los datos de benchmark de karwin7664 son mediciones de inferencia del motor bxd, no evaluaciones de calidad tipo MMLU o HumanEval. No se han publicado resultados de benchmarks de calidad del modelo en la información disponible.

## Requisitos de hardware

- VRAM estimada: 13,90 GiB en total para el paquete completo recomendado en Windows 16GB (modelo 11,78 GiB + borrador DFlash-2 NVFP4 ~1,55 GiB + caché KV INT8 fija de 50,8 MiB + vision 1,61 GiB si se carga). Sin visión, el modelo de 30B con borrador VTQ_T3 consume en torno a 11,78 + 1,42 GiB.
- GPU objetivo: NVIDIA Blackwell de consumo, específicamente RTX 5060 Ti 16GB y RTX 5080 16GB (sm_120a). También compatible con los forks AdaXceed-Dense y AdaXceed (sm_89, RTX 40/L40S/RTX 6000 Ada) mediante puente NVFP4 a FP8 QMMA.
- RTX 5090 32GB o sistemas Linux con 16 GB: pueden usar el NVFP4 puro de 14,61 GiB generado localmente, sin necesidad del híbrido VTQ.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti 16GB y RTX 5080 16GB, con 13,90 GiB y 0 % de derrame a CPU/PCIe en Windows WDDM (~14,0–14,5 GiB utilizables).
- Opciones de despliegue: motor BlackwellXceed-Dense (bxd), hub unificado CUDAXceed y forks compatibles BlackwellXceed, AdaXceed-Dense y AdaXceed. El formato GGUF sugiere compatibilidad con runtimes GGUF estándar (llama.cpp, Ollama), pero la model card solo documenta los motores Xceed y no confirma otros.
- Throughput: 27,34 tok/s en AR pura; hasta 275,78 tok/s con decodificación especulativa en tareas estructuradas en una 5060 Ti (448 GB/s). Latencia de visión: 430 ms para 512x512.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ (este) | 27,85B reales / 30B nominales | Hasta 100K Win WDDM / 208K Linux (config borrador VTQ_T3) | Apache 2.0 | GGUF híbrido NVFP4+VTQ | Pensado para 16 GB Blackwell WDDM |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 (base) | 30B nominales | No disponible | Apache 2.0 (según metadatos) | Safetensors NVFP4 | 14,61 GiB; requiere 32 GB o Linux 16 GB |
| NVFP4 puro generado localmente | 30B nominales | Igual que el base | Apache 2.0 | GGUF NVFP4 | Repack bit-exacto en ~15 s con el script del repo |
| Otros GGUF de Muse-Glimmer (no disponibles) | No disponible | No disponible | No disponible | GGUF | No hay datos en la información proporcionada |

No se dispone de datos de modelos comparables de otros desarrolladores en la información proporcionada; la comparativa se limita a variantes del mismo modelo base publicadas por el mismo autor.

## Limitaciones y advertencias

- La cuantización VTQ_T3P5 en las 52 capas FFN introduce pérdida de precisión frente al NVFP4 bit-exacto: el SQNR medio reportado es 18,93 dB, lo que puede degradar tareas sensibles a la precisión numérica. Para precisión máxima usar la ruta NVFP4 puro en GPUs de 32 GB.
- Los benchmarks publicados miden throughput en tokens por segundo, no calidad de las respuestas; no hay evaluaciones de calidad (MMLU, HumanEval, GSM8K) en la información disponible.
- El contexto máximo depende de la elección del borrador: con DFlash-2 NVFP4 se limita a 40K en Windows y 148K en Linux; solo el borrador VTQ_T3 compacto alcanza 100K/208K.
- La información sobre idiomas indica soporte de inglés, coreano y multilingüe, pero no se detalla calidad por idioma; no se confirma soporte de español.
- La licencia Apache 2.0 del paquete no garantiza por sí sola la vigencia de la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B-NVFP4; conviene verificar antes de uso comercial.
- El despliegue está documentado únicamente para la cadena de herramientas CUDAXceed/BlackwellXceed-Dense y forks; el uso con llama.cpp u Ollama no está verificado en la información disponible.
- No se documentan capacidades de tool calling ni de agentes; no asumirlas en producción.
- Riesgo de alucinación no cuantificado en la model card; como todo LLM de 30B, requiere verificación de salidas en aplicaciones críticas.
- El paquete requiere GPU NVIDIA Blackwell para la ruta NVFP4 nativa; en GPUs Ada se usa un puente NVFP4 a FP8 con posibles diferencias de rendimiento y precisión.
- 0 likes y 4.811 descargas en el Hub: el repositorio tiene una adopción limitada y poco historial de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- BlackwellXceed-Dense (motor principal): https://github.com/wjsghk7664/BlackwellXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Soporte/sponsor: https://github.com/sponsors/wjsghk7664
- X (Twitter): https://x.com/CudaXceed
