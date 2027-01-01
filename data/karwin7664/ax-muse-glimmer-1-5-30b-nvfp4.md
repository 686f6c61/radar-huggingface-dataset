# karwin7664/AX-Muse-Glimmer-1.5-30B-NVFP4

## Resumen

AX-Muse-Glimmer-1.5-30B-NVFP4 es un reempaquetado en formato GGUF, declarado por su autor como 100 % bit-exacto y sin pérdida, de los pesos oficiales QAT (quantization-aware training) de `meta-models/Muse-Glimmer-1.5-30B-NVFP4` de Meta. Lo publica el usuario `karwin7664` bajo la marca "Xceed" y está orientado a ejecución en GPU NVIDIA mediante el ecosistema de motores CUDAXceed (fork AdaXceed-Dense para `sm_89`).

El checkpoint conserva la cuantización nativa NVFP4 de 4 bits del modelo base (`4.50 bpw`, archivo de aproximadamente 14,61 GiB en disco y unos 13,89 GiB de VRAM activa con embeddings residentes en host), de modo que no se aplica re-cuantización VTQ sobre las capas FFN, a diferencia del tier mixto NVFP4 + VTQ_T3P5 de 12,50 GiB publicado antes por el mismo autor. Su relevancia ahora es que permite ejecutar un modelo denso de 27,85 GiB de parámetros en GPUs de consumo de 24 GB (RTX 4090) con calidad QAT completa y decodificación especulativa DFlash-2 opcional.

Los metadatos del Hub indican 27.854.794.814 parámetros de pesos completos, 1.384 descargas y un tamaño de repositorio de 15,7 GB; el autor no declara pipeline, idiomas soportados ni longitud de contexto en la model card, más allá del ejemplo de ejecución con `--ctx 32768`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (calificado como "dense" en AdaXceed-Dense / BlackwellXceed-Dense) |
| Parametros totales | 27.854.794.814 (metadatos del Hub); nombre comercial: 30B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecución usa 32.768 tokens |
| Tipos de cuantizacion | NVFP4 (formato nativo QAT, 4 bits, ~4,50 bpw); tiers auxiliares MXFP8/NVFP4 para el proyector de visión |
| Idiomas soportados | no disponible |
| Licencia | other (licencia de "otro" tipo, sin texto detallado en la información disponible) |
| Formato de pesos | GGUF (reempaquetado bit-exacto) + safetensors en el modelo base NVFP4 |

## Arquitectura y entrenamiento

La model card identifica el modelo base como un NVFP4 oficial de Meta sometido a QAT, pero no describe la arquitectura interna, el número de capas, el tamaño de la ventana de atención ni la composición del dataset de entrenamiento. El autor tampoco detalla si hubo RLHF, DPO ni el protocolo de cuantización-aware training seguido por Meta. Lo que sí se especifica es que el reempaquetado en GGUF preserva de forma bit-exacta los tensores de peso y sus escalas (`weight_scale`, `weight_scale_2`) del checkpoint oficial, sin modificar la cuantización de las capas FFN (a diferencia del tier VTQ previo).

Las innovaciones documentadas se sitúan en el stack de inferencia: prefill nativo de FP8 `F16Block128` a plena velocidad en Ada Lovelace (660,6 TFLOPS), decodificación especulativa con un drafter DFlash-2 de 1,42 GiB (sin pérdida a `T=0.0` y `T=0.7` según el autor), proyector de visión de 1,61 GiB y ejecución con embeddings residentes en memoria de host para reducir la VRAM activa a ~13,89 GiB. El motor está disponible para los segmentos de arquitectura `sm_61..sm_121a`, con builds específicos para Ada (`sm_89`), Hopper (`sm_90a`) y Blackwell (`sm_100a/103a/120a/121a`).

## Capacidades

- Generación de texto autoregresiva mediante el motor AdaXceed-Dense (`adx dense run`).
- Capacidad multimodelo (visión-lenguaje): el autor menciona un proyector de visión separado `muse_glimmer_1_5_vision_qat_mxfp8_nvfp4.gguf`, lo que implica soporte de entrada visual.
- Decodificación especulativa opcional con drafter DFlash-2 compatible, con modo sin pérdida a temperatura 0.0 y 0.7.
- Ejecución con contexto de hasta 32.768 tokens en el ejemplo proporcionado.
- Compatibilidad con endpoints mediante el tag `endpoints_compatible` del Hub.
- Tool calling / function calling: no disponible (no se documenta).
- Modo de razonamiento tipo thinking: no disponible (no se documenta).
- Idiomas y capacidades multilingües: no disponible.

## Casos de uso

- Programación asistida en estación de trabajo con una RTX 4090 de 24 GB: el ejemplo oficial de la model card es generar C++20 con `--ctx 32768`, un escenario adecuado porque el checkpoint cabe íntegro en VRAM sin descargar capas a RAM.
- Servicios de generación de código en un entorno de laboratorio o POC: al ser un GGUF bit-exacto del NVFP4 oficial, se evita la pérdida de calidad de otras cuantizaciones y se puede validar comportamiento antes de escalar a un despliegue mayor.
- Análisis de documentos e imágenes: con el proyector de visión MXFP8/NVFP4 de 1,61 GiB se pueden montar flujos de VQA o transcripción de capturas manteniendo el modelo de lenguaje en QAT puro.
- Inferencia interactiva de baja latencia con spec decoding: la combinación del modelo principal y el drafter DFlash-2 permite acelerar tareas de autocompletado o chat en un único nodo, con modo sin pérdida cuando se necesita reproducibilidad a temperatura 0.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran medir el efecto de NVFP4 puro frente al tier VTQ_T3P5 de 12,50 GiB en las mismas tareas y hardware.
- Integración en pipelines con API compatible: el tag `endpoints_compatible` facilita conectar el modelo a plataformas de despliegue gestionadas, aunque requiere que el backend entienda el formato NVFP4.
- Investigación sobre decodificación especulativa: los dos ficheros (modelo + drafter) permiten reproducir experimentos de aceptación de tokens y medir el impacto en throughput en `sm_89` y `sm_120`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato numérico de rendimiento que aporta la model card es el prefill FP8 `F16Block128` de 660,6 TFLOPS en Ada Lovelace; no se muestran MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: ~13,89 GiB activos con embeddings en host (archivo de pesos de ~14,61 GiB / repositorio de 15,7 GB).
- GPU recomendadas: RTX 4090 24 GB, RTX 4080 16 GB (Linux), RTX 5090, RTX 6000 Ada y L40S para el tier Ada (`sm_89`); Blackwell (`sm_100a/103a/120a/121a`) mediante BlackwellXceed-Dense; Hopper (H100/H200/GH200) mediante HopperXceed-Dense con puente W4A8-FP8.
- GPU de consumo: sí cabe en RTX 4090 24 GB en VRAM completa; en RTX 4080 16 GB requiere Linux según el autor (en el tier previo de 16 GB Windows WDDM se usaba un checkpoint mixto NVFP4 + VTQ_T3P5 distinto).
- Opciones de despliegue: CUDAXceed (hub unificado), AdaXceed-Dense (`adx`), HopperXceed-Dense, BlackwellXceed-Dense, AdaXceed, HopperXceed y BlackwellXceed. No se menciona soporte de llama.cpp, Ollama, vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles, salvo la cifra de prefill de 660,6 TFLOPS en Ada FP8 y la aceleración cualitativa de la decodificación especulativa DFlash-2.
- Espacio en disco: 15,7 GB el repositorio; 14,61 GiB el GGUF principal; 1,42 GiB el drafter y 1,61 GiB el proyector de visión (estos dos reutilizables desde el repositorio VTQ hermano).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Muse-Glimmer-1.5-30B-NVFP4 (este) | 27,85 B | no disponible (ejemplo a 32.768) | NVFP4 puro QAT (~4,50 bpw) | other | HF, motores CUDAXceed |
| BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ | no disponible (mismo base) | no disponible | NVFP4 + VTQ_T3P5 (12,50 GiB) | other | HF, orientado a Windows WDDM 16 GB |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | no disponible | no disponible | NVFP4 oficial QAT (safetensors) | other | HF (modelo base) |
| Otros modelos de ~30 B densos en 4 bits | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante dentro del ecosistema es entre este checkpoint NVFP4 puro y el tier híbrido VTQ del mismo autor: el primero sacrifica huella (14,61 GiB frente a 12,50 GiB) para evitar la re-cuantización del FFN, mientras el segundo entra en GPUs Windows de 16 GB. Frente al checkpoint oficial en safetensors, la ventaja es la integración con los motores CUDAXceed y el formato GGUF; la desventaja es que depende de ese stack y no está documentado soporte en runtimes estándar.

## Limitaciones y advertencias

- El repositorio no documenta longitud de contexto, idiomas, benchmark ni pipeline: cualquier planificación de producción debe validar comportamiento con pruebas propias.
- La licencia es `other` y no se incluye el texto de la misma en la información disponible; es imprescindible revisar las condiciones de uso comercial en el modelo base de Meta antes de desplegar.
- El modelo depende de motores no estándar (CUDAXceed y sus forks): sin ellos no hay ruta de ejecución documentada, lo que implica riesgo de mantenimiento y de composición de la cadena de suministro del software.
- La model card mezcla contenido promocional (banner de patrocinadores, referencias cruzadas a un repositorio de GitHub personalizado y enlaces de afiliado a proveedores de GPU): conviene tratar las afirmaciones de rendimiento como no verificadas.
- Riesgo de alucinación y sesgos: no disponibles; al ser un modelo base QAT de terceros sin informe de evaluación publicado, no hay datos sobre sesgos ni tasas de alucinación.
- La ejecución del proyector de visión y del drafter requiere descargar ficheros de otro repositorio del mismo autor; hay que verificar su procedencia y versiones antes de integrarlos en un pipeline.
- El número de parámetros de los metadatos (27,85 B) no coincide con el nombre comercial (30B): usar el dato de metadatos para planificación de memoria, aunque el checkpoint cuantizado reempaquetado es la cifra relevante para VRAM (13,89 GiB activos).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/AX-Muse-Glimmer-1.5-30B-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Checkpoint hermano (VTQ 16 GB): https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ
- Motor CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks del motor: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla de despliegue cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Perfil en X: https://x.com/CudaXceed
