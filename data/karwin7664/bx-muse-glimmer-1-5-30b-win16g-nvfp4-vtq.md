# karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ

## Resumen
BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ es un paquete de pesos GGUF cuantizados de forma híbrida (NVFP4 y VTQ) del modelo base meta-models/Muse-Glimmer-1.5-30B-NVFP4, publicado por el usuario karwin7664. Su objetivo es permitir la ejecución completa en GPU de 16 GB de consumo bajo Windows con WDDM (RTX 5060 Ti 16 GB y RTX 5080 16 GB), un escenario en el que la cuantización NVFP4 pura (14,61 GiB) más el borrador DFlash-2 (1,65 GiB) no cabe en una sola tarjeta.

El paquete distribuye el modelo objetivo, un borrador especulativo DFlash-2 y un codificador de visión en ficheros GGUF separados, con un total aproximado de 13,90 GiB residentes en VRAM y sin vuelco a CPU o PCIe. La arquitectura es de tipo transformer denso (BlackwellXceed-Dense) con 52 capas y 27.854.794.502 parámetros de pesos completos según los metadatos del Hub; el repositorio ocupa 18,3 GB.

Su relevancia actual radica en que combina cuantización de 4 bits (NVFP4 bit-exacta en atención, LM head y embeddings), cuantización vectorial VTQ en las FFN y decodificación especulativa con DFlash-2, lo que reduce la huella de memoria hasta hacer viable un modelo de aproximadamente 28.000 millones de parámetros en tarjetas de gama de consumo de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (BlackwellXceed-Dense), 52 capas; cuantizacion hibrida NVFP4 + VTQ |
| Parametros totales | 27.854.794.502 (metadatos del Hub) |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | Hasta 100K en Windows WDDM o 208K en Linux con VRAM completa usando el borrador DFlash-2 VTQ_T3; 40K en Windows o 148K en Linux con el borrador DFlash-2 NVFP4 |
| Tipos de cuantizacion | NVFP4 (bit-exacta en atencion, LM head y embeddings), VTQ_T3P5 en FFN (3,85 bpw efectivos), VTQ_T3 en el borrador DFlash-2, MXFP8/NVFP4 en el codificador de vision |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (GGUF v3 para VTQ); ficheros safetensors no incluidos en el repo |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 52 capas con cuantizacion QAT (quantization-aware training) en NVFP4 para atención, LM head y embeddings. El paquete de karwin7664 mantiene esas capas bit-exactas respecto a la receta original de Meta y sustituye las FFN de las 52 capas por una cuantizacion vectorial VTQ_T3P5 sin calibracion, con un SQNR medio de 18,93 dB y 3,85 bits por peso efectivos. El resultado son 12,50 GiB de pesos y unos 11,78 GiB de VRAM.

Incluye además dos borradores de decodificación especulativa DFlash-2: uno oficial en NVFP4 de 5 capas con B=16 (1,65 GiB en disco, unos 1,55 GiB en VRAM) y otro compacto en VTQ_T3 de 5 capas. Este último usa sliding window attention con cap=2600 y 50,8 MiB de KV fija, lo que permite ampliar el contexto efectivo hasta 100K en Windows WDDM o 208K en Linux a cambio de ceder capacidad de borrador frente al NVFP4. El codificador de visión es un módulo de 50 capas con QAT en MXFP8/NVFP4 y 1,61 GiB, capaz de procesar 512x512 en 430 ms sobre una RTX 5060 Ti.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni el uso de RLHF o DPO en la documentación proporcionada.

## Capacidades
- Generación de texto en inglés, coreano y otros idiomas multilingües anunciados por los tags del modelo.
- Capacidades de visión mediante el codificador adjunto MXFP8/NVFP4 (resolución de 512x512 en 430 ms en RTX 5060 Ti).
- Decodificación especulativa acelerada con los borradores DFlash-2 (NVFP4 o VTQ_T3), con soporte declarado para 100K de contexto en Windows WDDM y 208K en Linux.
- Atención por ventanas deslizantes (SWA) configurada con cap=2600 en el borrador VTQ_T3.
- Compatibilidad con los motores CUDAXceed y sus forks por arquitectura: BlackwellXceed-Dense (principal), BlackwellXceed, AdaXceed-Dense, AdaXceed, HopperXceed-Dense, HopperXceed.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modos especiales de razonamiento (etiquetas think), audio u otras modalidades: no disponibles en la información proporcionada.

## Casos de uso
- Despliegue local en equipos con RTX 5060 Ti 16 GB o RTX 5080 16 GB bajo Windows: el paquete cabe íntegramente en VRAM (13,90 GiB) con 0% de vuelco a CPU o PCIe, lo que permite servir un modelo de casi 28.000 millones de parámetros y un codificador de visión en hardware de consumo.
- Asistentes de código en estación local: al ser un modelo denso de 52 capas y 27,85 millones de parámetros, es adecuado para completar y revisar código dentro de IDE sin salida a la nube, usando el contexto extendido de 40K-100K para cargar ficheros completos o varios módulos.
- Procesamiento de documentos e imágenes: el codificador de visión integrado permite tareas de análisis de capturas, diagramas o documentos escaneados a 512x512, con 430 ms por imagen en RTX 5060 Ti, integrable en flujos locales de digitalización.
- Atención al cliente o agentes conversacionales multilingües (inglés y coreano): con ventanas de contexto de decenas de miles de tokens y decodificación especulativa DFlash-2, resulta viable mantener conversaciones multi-turno con historial extenso en un mismo equipo.
- Investigación en cuantización y decodificación especulativa: la combinación NVFP4 bit-exacta en atención con VTQ_T3P5 en FFN y dos variantes de borrador DFlash-2 convierte este paquete en un banco de pruebas comparativo para medir SQNR, longitud de contexto efectiva y latencia entre recetas.
- Servicio inferido en un solo nodo con múltiples motores: al estar los pesos en GGUF y ser compatibles con CUDAXceed y sus forks (Ada, Hopper y Blackwell), puede desplegarse en clústeres heterogéneos con RTX 40, H100 o B200 sin re-cuantizar.
- Evaluación comparada de cuantizaciones en producción: el mismo modelo base está disponible también en NVFP4 pura (14,61 GiB) para RTX 5090 o Linux 16 GB, lo que permite medir la pérdida introducida por VTQ frente a la versión bit-exacta en tareas reales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta cifras operativas: SQNR medio de VTQ de 18,93 dB, 3,85 bpw efectivos en FFN, 11,78 GiB de VRAM para el modelo objetivo, 1,55 GiB para el borrador DFlash-2 NVFP4, 50,8 MiB de KV fija en el borrador VTQ_T3, y 430 ms por imagen de 512x512 en el codificador de visión sobre RTX 5060 Ti.

## Requisitos de hardware
- VRAM estimada para inferencia: 11,78 GiB para el modelo objetivo en NVFP4+VTQ_T3P5, 1,55 GiB para el borrador DFlash-2 NVFP4 o 1,42 GiB para el borrador VTQ_T3, y 1,61 GiB para el codificador de visión. Total ≈ 13,90 GiB residente cuando se usa el borrador compacto.
- GPU recomendadas: RTX 5060 Ti 16 GB y RTX 5080 16 GB (objetivo principal, Windows WDDM con 14,0-14,5 GiB usables); alternativa Linux 16 GB o RTX 5090 32 GB con la variante NVFP4 pura (14,61 GiB de modelo más 1,65 GiB de borrador).
- Cabe en GPU de consumo: sí, en cualquier tarjeta de 16 GB o más; no cabe en tarjetas de 8 GB ni de 12 GB completas con borrador y visión.
- Opciones de despliegue: CUDAXceed (motor principal), BlackwellXceed-Dense (nativo Blackwell sm_100a/103a/120a/121a), BlackwellXceed, AdaXceed-Dense y AdaXceed (Ada Lovelace sm_89, con puente NVFP4→FP8 QMMA), HopperXceed-Dense y HopperXceed (Hopper sm_90a, W4A8-FP8 WGMMA).
- Latencia y throughput: no cuantificados en la información proporcionada; la ventana declarada es hasta 100K en Windows WDDM o 208K en Linux con el borrador VTQ_T3, y 40K en Windows o 148K en Linux con el borrador NVFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ | 27,85 B (total) | Hasta 100K-208K con borrador VTQ_T3 | NVFP4 + VTQ_T3P5, GGUF | Apache 2.0 | Hugging Face (ET), compatible con CUDAXceed y forks |
| Muse-Glimmer-1.5-30B-NVFP4 (base) | 27,85 B (total) | No disponible | NVFP4 pura, 14,61 GiB | Apache 2.0 | Hugging Face |
| BX-Muse-Glimmer-1.5-30B Win16G (variante NVFP4 pura) | 27,85 B (total) | 40K Windows / 148K Linux | NVFP4 pura, 14,61 GiB | Apache 2.0 | Hugging Face |
| Otros modelos abiertos de 30 B en GGUF | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con modelos ajenos a la familia no está documentada en la información proporcionada; no se dispone de datos de rendimiento ni de alternativas verificables en la misma categoría.

## Limitaciones y advertencias
- Riesgo de alucinación: no se han publicado evaluaciones propias del autor; al tratarse de una cuantización híbrida con VTQ_T3P5 en FFN (SQNR 18,93 dB), pueden aparecer degradaciones medibles frente a la versión NVFP4 pura en tareas sensibles, como generación de código o matemáticas.
- Cobertura idiomática: los tags declarados son inglés, coreano y multilingüe; no hay datos de rendimiento en castellano ni garantía de calidad fuera de inglés y coreano.
- Sesgos conocidos: no disponibles; se desconoce la composición del dataset de entrenamiento del modelo base.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero la responsabilidad de validar el modelo base (meta-models/Muse-Glimmer-1.5-30B-NVFP4) y sus propios términos recae sobre el desplegador.
- Restricciones de hardware: el paquete está optimizado para Blackwell sm_120a; en Ada y Hopper requiere los forks correspondientes y el puente NVFP4→FP8, lo que puede reducir fidelidad o rendimiento.
- Contexto efectivo: las cifras de 100K y 208K dependen del borrador VTQ_T3 con SWA cap=2600 y de un consumo de KV fija de 50,8 MiB; superar la ventana efectiva en tareas de recuperación larga puede degradar la calidad.
- Dependencia de motores propios: el rendimiento declarado asume CUDAXceed; otros motores GGUF (llama.cpp, Ollama, vLLM, TGI) no están listados como compatibles en la información proporcionada.
- Fecha de disponibilidad: el repositorio se creó el 20 de diciembre de 2026 y se actualizó el 30 de diciembre de 2026; no hay historial de versiones ni resultados de terceros que validen las cifras del autor.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- CUDAXceed (motor principal): https://github.com/wjsghk7664/CUDAXceed
- BlackwellXceed-Dense (fork nativo Blackwell): https://github.com/wjsghk7664/BlackwellXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- VTQ (cuantizador vectorial): https://github.com/wjsghk7664/VTQ
- Configurador interactivo y simulador de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla de despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FBX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov
- Plantilla y comprobación de hardware en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
