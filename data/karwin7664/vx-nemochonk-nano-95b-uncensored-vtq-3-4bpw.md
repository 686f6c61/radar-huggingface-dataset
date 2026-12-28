# karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-3.4bpw

## Resumen

VX-NemoChonk-Nano-95B-Uncensored-VTQ-3.4bpw es una cuantización GGUF v3 realizada con VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, del que hereda la arquitectura mistral5, un transformer de mezcla de expertos (MoE) con 40 capas de tronco (28 MoE, 4 FFN densas y 8 solo mezclador), 512 expertos enrutados con 10 activos por token y una ventana de contexto de 1M tokens. El modelo original deriva a su vez de mistralai/NemoChonk-Nano-95B-A7B-Preview y combina capacidades de texto e imagen (pipeline image-text-to-text, etiqueta pixtral).

La conversión, publicada por karwin7664 el 25 de diciembre de 2026, viene calibrada sin datos (calibration-free) y orientada a GPUs NVIDIA Volta (sm_70, Tesla V100 y Titan V) y Turing (sm_75), ejecutándose con los motores CUDAXceed y VoltaXceed. La pieza central ocupa 43,541 GB (40,551 GiB) repartidos en 3 shards con 3,6592 bpw efectivos, lo que permite servir un MoE de más de 95.000 millones de parámetros —1.669.615.616 según los metadatos del Hub, cifra que no concuerda con el total nominal— en hardware de 16-32 GB de VRAM.

Su relevancia actual radica en que demuestra una ruta práctica para desplegar modelos MoE masivos en GPUs de generación antigua (Volta/Turing) mediante cuantización de red reticular directa desde MXFP4, incluyendo sidecars de decodificación especulativa MTP (multi-token prediction) de 3 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mistral5); 40 capas de tronco: 28 MoE, 4 FFN densas, 8 solo mezclador; 512 expertos enrutados, 10 activos; D_lat = 768, exp_ff = 4096; componentes SSM (ssm_alpha, ssm_beta, ssm_conv1d, ssm_a, ssm_dt) y DSA indexer |
| Parametros totales | 95B nominales ("Nano-95B"); metadatos del Hub: 1.669.615.616 |
| Parametros activos | 7B ("A7B" en el nombre base); 10 de 512 expertos enrutados por token |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | VTQ 1.0 (VTQ_T3 up / VTQ_T3P5 down, bloques de 128 elementos, 3,6592 bpw efectivos); Q8_0 para 323 proyecciones densas; BF16 sin pérdida para ssm_alpha, ssm_beta y DSA indexer; F32 exacto para RMS norms, routers, ssm_conv1d, ssm_a, ssm_dt.bias y wide_res_* |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta "other") |
| Formato de pesos | GGUF v3 (3 shards, 43,541 GB / 40,551 GiB); sidecar MTP GGUF de 3 tokens |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura mistral5 con mezcla de expertos: 40 capas de tronco de las cuales 28 son MoE con 512 expertos enrutados (10 activos por token, D_lat = 768, exp_ff = 4096), 4 son FFN densas y 8 son solo mezclador. Incluye componentes propios de SSM (ssm_alpha, ssm_beta, ssm_conv1d, ssm_a, ssm_dt) y un indexer DSA. La cuantización se realiza directamente desde el formato OCP MXFP4 del modelo upstream a bloques VTQ 1.0 de 128 elementos en layout 3D uniforme (768, 4096, 512) / (4096, 768, 512), sin calibrar y sin tensores de metadatos ragged ("--no-ragged-dead-prune"). Se reporta SQNR de 16,17 dB en proyecciones "up" y 18,93 dB en "down" frente al MXFP4 original.

En el backbone denso, 323 proyecciones BF16 se cuantizan a Q8_0 con SQNR medio de 45,27 dB y mínimo de 41,07 dB, mientras que ssm_alpha, ssm_beta y el indexer DSA permanecen en BF16 sin pérdida y los routers, normas RMS, ssm_conv1d, ssm_a, ssm_dt.bias y wide_res_* se mantienen en F32 exacto. La model card menciona además un sidecar nativo MTP (multi-token prediction) para decodificación especulativa de 3 tokens, aunque el texto disponible está truncado en ese punto y no se detallan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) ni el proceso de "abliteration/uncensored" que da nombre al modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 1M tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con etiqueta pixtral que indica componente de visión heredado del modelo base.
- Razonamiento y mezcla de expertos: 10 expertos activos de 512 por token, lo que permite inferencia con 7B parámetros activos.
- Decodificación especulativa mediante sidecar MTP de 3 tokens Prediction/MTP (multi-token prediction).
- Soporte multilingüe declarado: inglés, coreano, chino simplificado y japonés (no incluye castellano).
- Modelo "uncensored/abliterated": pesos modificados para reducir los mecanismos de rechazo del modelo original.
- Tool calling / function calling: no disponible en la información proporcionada.
- Agentes y multi-step reasoning: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Audio: no disponible.

## Casos de uso

- Inferencia de un MoE de 95B en GPUs Volta (V100, Titan V, 16-32 GB): es el caso principal, ya que la cuantización VTQ 3,4 bpw reduce el peso a 43,5 GB y los forks VoltaXceed/TuringXceed ejecutan el modelo nativamente en sm_70 y sm_75.
- Procesamiento de documentos largos: la ventana de 1M tokens permite sumarizar, indexar o responder preguntas sobre contratos, libros o bases de código extensas en una sola pasada.
- Servicio conversacional multilingüe EN/KO/ZH/JA: con 7B parámetros activos por token, el coste de generación es bajo comparado con un denso de 95B, adecuado para chat en producción en esos idiomas.
- Descripción y análisis de imágenes con salida en texto (image-text-to-text) para catálogos, moderação de contenido o accesibilidad, siempre que se use el stack que respeta la parte pixtral.
- Generación de código y asistencia en IDE en inglés: el modelo puede integrarse en pipelines locales sin depender de API externas, siempre que se valide la calidad tras la cuantización a 3,4 bpw.
- Investigación en seguridad y alineación: al ser un modelo "uncensored/abliterated", es adecuado para estudiar los efectos de eliminar los mecanismos de rechazo, en entornos controlados y con revisión ética.
- Decodificación especulativa local: el sidecar MTP de 3 tokens permite acelerar la generación en motores CUDAXceed, útil para aplicaciones interactivas en GPU Volta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos cuantitativos aportados son las métricas de fidelidad de la cuantización: SQNR up = 16,17 dB y down = 18,93 dB frente al MXFP4 original en las capas MoE, y SQNR medio de 45,27 dB (mínimo 41,07 dB) en las proyecciones densas Q8_0.

## Requisitos de hardware

- VRAM estimada: ~43,5 GB de pesos centrales a 3,6592 bpw efectivos más overhead de contexto KV y del sidecar MTP; para contexto largo (hasta 1M tokens) la VRAM del KV cache puede dominar el consumo.
- GPUs objetivo nativas: NVIDIA Volta (V100 16/32 GB, Titan V) con VoltaXceed (sm_70); Turing (Quadro RTX 6000/8000, 2080 Ti, T4) con TuringXceed (sm_75).
- Compatibilidad declarada: Ampere (A100, CMP 170HX, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100, H200, GH200) y Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark), todas con los forks Xceed correspondientes.
- En consumer GPU: no cabe íntegro en una RTX de 24 GB (32.768 GB de pesos efectivos con folga mínima solo si se reparte entre varias); con dos V100 de 16 GB o una V100 de 32 GB sí es viable, y en RTX 4090/5090 requiere sharding o offload de expertos.
- Despliegue: motores CUDAXceed (hub unificado, sm_61..sm_121a), VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed; herramienta de cuantización VTQ (calibration-free GGUF v3). Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: no disponibles; la model card no publica cifras y el texto del README está truncado antes de la sección de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-Uncensored-VTQ-3.4bpw | 95B totales / 7B activos (MoE) | 1M | mistral-5-ecosystem-open-weight-license | GGUF v3, 43,5 GB, 2172 descargas (28-12-2026) |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored (modelo base) | 95B / 7B activos (MoE) | 1M | no disponible | Hugging Face; pesos completos |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo original) | 95B / 7B activos (MoE) | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face; pesos oficiales |

No hay datos de rendimiento comparativos (benchmarks) para ninguna de las tres variantes en la información disponible. La diferencia principal entre esta variante y las anteriores es el formato GGUF VTQ 3,4 bpw ejecutable en GPUs Volta/Turing y la modificación "uncensored/abliterated".

## Limitaciones y advertencias

- La cuantización a 3,6592 bpw introduce pérdida medible en las capas MoE (SQNR 16,17-18,93 dB frente a MXFP4), por lo que puede degradar tareas sensibles a precisión numérica como matemáticas o razonamiento de varios pasos.
- Modelo "uncensored/abliterated": los mecanismos de rechazo han sido reducidos deliberadamente, lo que aumenta el riesgo de contenido inapropiado o dañino y exige filtros externos en producción.
- Riesgo de alucinación no cuantificado; no se han publicado evaluaciones de veracidad.
- Idiomas soportados solo en, ko, zh y ja: el castellano no está declarado, por lo que la calidad en español no está garantizada.
- Licencia "mistral-5-ecosystem-open-weight-license" (etiqueta other): existen restricciones que deben revisarse en LICENSE.md antes de uso comercial; no disponible el detalle.
- Los metadatos del Hub indican 1.669.615.616 parámetros, cifra incompatible con el nombre "95B" y el tamaño del repo (48,4 GB); conviene verificar el conteo real antes de planificar infraestructura.
- La ejecución depende de los motores CUDAXceed/VoltaXceed y de forks mantenidos por el autor (wjsghk7664); no consta soporte en runtimes estándar como llama.cpp o vLLM.
- El README está truncado en la sección de sidecars: el detalle completo del MTP y de los archivos auxiliares no está disponible.
- La ventana de 1M tokens implica consumo elevado de KV cache y posible degradación de atención más allá de longitudes muy extremas.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-3.4bpw
- Modelo base uncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (V100/Titan V): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (herramienta de cuantización): https://github.com/wjsghk7664/VTQ
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
