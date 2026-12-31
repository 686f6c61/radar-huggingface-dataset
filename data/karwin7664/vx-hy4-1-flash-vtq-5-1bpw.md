# karwin7664/VX-Hy4.1-flash-VTQ-5.1bpw

## Resumen

VX-Hy4.1-flash-VTQ-5.1bpw es una cuantización GGUF v3 de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) realizada por karwin7664 sobre el modelo base tencent/Hy4.1-flash. Se distribuye en 6 shards principales (96,43 GiB / 103,54 GB) con una tasa efectiva de 5,324 bpw sobre el núcleo de 155,58B parámetros, y está orientada específicamente a GPU NVIDIA Volta (sm_70: Tesla V100 y Titan V), además de contar con forks compatibles para Turing, Ampere, Ada, Hopper y Blackwell dentro del ecosistema CUDAXceed.

El modelo base es un MoE multimodal (image-text-to-text) de Tencent con 220,26B parámetros totales y 12B activos, 42 capas (41 de ellas MoE con 512 expertos enrutados, 16 activos más 1 compartido), atención MLA, iHC, módulo Engram y ventana de contexto de 1M tokens. La cuantización emplea VTQ_T5 en los expertos MoE enrutados (148,579B parámetros, SQNR medido de 28,367 dB), Q8_0 en proyecciones densas y MLA (6,182B parámetros, SQNR medio de 45,30 dB), BF16 sin pérdida en embeddings y LM head, y F32 sin pérdida en routers, normas e iHC.

La relevancia de esta ficha reside en que permite ejecutar un MoE de más de 200B parámetros y contexto de 1M en hardware Volta de segunda mano (V100), algo históricamente inviable por falta de soporte nativo de Tensor Cores para formatos cuantizados modernos. El pipeline admite decodificación especulativa (tag dfly2.1) y está pensado para entornos de inferencia con endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con MLA (multi-head latent attention), iHC, Engram y decodificacion especulativa (dfly2.1); arquitectura GGUF `hy_v4_flash` |
| Parametros totales | 220,26B en el modelo base; 155,58B en el nucleo cuantizado del repo |
| Parametros activos | 12B |
| Longitud de contexto | 1M tokens (segun model card del autor) |
| Tipos de cuantizacion | VTQ_T5 (GGML type 69, superbloques canonicos de 128 elementos) en expertos MoE; Q8_0 en proyecciones densas y MLA; BF16 sin perdida en embeddings y LM head; F32 sin perdida en routers, normas e iHC; 5,324 bpw efectivos |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | GGUF v3 (96,43 GiB / 103,54 GB, 6 shards) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash (revision 0db369642c550cab91645d0c4a6bc1739da2ac0c) es un transformer MoE de 42 capas, con 41 capas MoE que contienen 512 expertos enrutados, 16 activos por token y 1 experto compartido. Incorpora MLA (atención multi-cabeza latente) para reducir el coste de KV cache, iHC, un módulo Engram y soporte de decodificación especulativa (dfly2.1). El pipeline es image-text-to-text, por lo que el modelo procesa entrada multimodal de imagen y texto.

Esta variante concreta no ha sido reentrenada: es una conversión y cuantización calibración-free con VTQ 1.0 a GGUF v3, compuesta por 1.379 tensores core. Los 123 tensores de expertos MoE enrutados (148,579B parámetros) usan VTQ_T5 con SQNR medido frente al BF16 de origen de 28,367 dB (mínimo por capa de 28,366 dB). Los 530 tensores densos (6,182B parámetros), que incluyen MLA q/k/v/o (con `kv_b_proj` dividido en `attn_k_b` transpuesto y `attn_v_b` no transpuesto), FFN densa de `blk.0`, expertos compartidos y `engram_kv` fusionado, se cuantizan en Q8_0 con SQNR medio de 45,30 dB (mínimo 43,67 dB). Embeddings y LM head (0,742B parámetros) quedan en BF16 sin pérdida y los 724 tensores de control, enrutamiento, indexación e iHC (0,075B parámetros) en F32 sin pérdida. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni alineamiento RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno en cuatro idiomas principales (inglés, chino, coreano y japonés).
- Entrada de imagen y texto (pipeline image-text-to-text), con respuesta generativa sobre el contenido visual.
- Razonamiento y composición lingüística aparentemente amplios gracias a 220,26B parámetros totales y 12B activos, si bien no se documentan benchmarks.
- Enrutamiento MoE con 16 de 512 expertos activos más uno compartido y capa Engram, que reduce el coste por token en inferencia.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y corpora completos.
- Compatibilidad con motores de inferencia del ecosistema Xceed (CUDAXceed, VoltaXceed y forks por arquitectura) y con el formato GGUF v3.
- Decodificación especulativa (tag dfly2.1) para mejorar el throughput de generación.
- Capacidad de despliegue en GPUs Volta (V100/Titan V) gracias a kernels específicos, así como en Turing, Ampere, Ada, Hopper y Blackwell con forks compatibles.
- No se documentan de forma explícita en la información disponible: tool calling/function calling, modo de pensamiento explícito ni capacidades de audio.

## Casos de uso

- Atención al cliente multilingüe (en, zh, ko, ja): el modelo puede sostener conversaciones multi-turno con ventana de hasta 1M tokens, lo que permite incluir historiales extensos de cliente, políticas internas y base de conocimiento en una sola llamada sin truncar.
- Análisis de documentos largos con apoyo visual: conjuntos de informes anuales, contratos o manuales técnicos con gráficos o tablas que se pasan como imagen; el contexto de 1M tokens permite procesar el documento completo junto con las preguntas del analista.
- Despliegue económico en V100 de segunda mano: el formato VTQ_T5 permite ejecutar un MoE de 220,26B parámetros (12B activos) en sm_70 mediante VoltaXceed, habilitando laboratorios e investigadores con presupuesto reducido a experimentar con un modelo de escala frontera.
- Resumen y extracción de información en pipelines de datos: procesar lotes de documentos con q8_0 en proyecciones densas y BF16 en embeddings/lm_head, priorizando calidad en la salida final frente a velocidad en el router interno.
- Investigación en cuantización propia: la ficha documenta SQNR medido por grupo de tensores (VTQ_T5 a 28,367 dB en expertos; Q8_0 a 45,30 dB medios en densos), lo que la convierte en una referencia metodológica para validar técnicas de cuantización calibración-free en MoE.
- Evaluación de decodificación especulativa: la etiqueta dfly2.1 permite montar entornos de benchmark de inferencia especulativa sobre MoE con expertos cuantizados, midiendo ganancias de throughput sin recalibrar el modelo.
- Prototipado de asistentes multimodales para lenguas asiáticas: al cubrir zh, ko y ja con el inglés de forma nativa, sirve para productos de asistencia documental multilingüe con entrada de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Arrange:

- Único dato objetivo reportado por el autor: SQNR de la cuantización frente al leyenda BF16 del modelo base. Para VTQ_T5 en expertos MoE enrutados, 28,367 / 28,367 / 28,367 dB (mínimo 28,366 dB). Para Q8_0 en tensores densos, media de 45,30 dB (mínimo 43,67 dB).
- No se reportan latencias, tokens por segundo ni pruebas de calidad semántica de esta ficha frente al modelo base sin cuantizar.

## Requisitos de hardware

- Tamaño de pesos en disco: 96,43 GiB / 103,54 GB distribuidos en 6 shards, por lo que la carga en GPU requiere al menos ~104 GB de VRAM o descarga parcial (offload) a CPU o NVMe.
- VRAM estimada para inferencia: la cuantización efectiva es de 5,324 bpw sobre 155,58B parámetros del núcleo, lo que se traduce en ~96-100 GiB de pesos residentes; el modelo se acerca a una configuración de 2×80 GB (H100 SXM5, H100 PCIe, A100 80 GB) o a 2×32 GB en V100 combinadas si se particiona por capas/expertos.
- GPU recomendadas por perfil: V100 32 GB (sm_70, foco principal declarado, con VoltaXceed) y Titan V; Turing (T4, Quadro RTX 6000/8000, 2080 Ti); Ampere (A100, CMP 170HX, RTX 30); Ada (RTX 40, L40S, RTX 6000 Ada); Hopper (H100/H200/GH200); Blackwell (B200, B300, RTX PRO 6000, RTX 50, DGX Spark).
- ¿Cabe en GPU de consumo? Con 96 GiB de pesos, no en una sola GPU de consumo; en RTX 4090 24 GB sería necesaria descarga masiva (offload) a CPU, con throughput muy reducido. En un sistema multi-GPU de consumo (p. ej. 4× RTX 3090/4090 con 24 GB cada una sumaría 96 GB, al límite) sería viable solo con un motor que soporte sharding del GGUF.
- Motores de despliegue: CUDAXceed (hub unificado), VoltaXceed (V100/Titan V, nativo), TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed, y la herramienta VTQ para conversión. No se documenta explícitamente soporte de llama.cpp, vLLM, Ollama o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles. Solo se reporta que el ecosistema permite decodificación especulativa (dfly2.1) orientada a reducir latencia, sin cifras concretas.
- Otras opciones: la model card ofrece despliegue en Vast.ai mediante 1-Click template y en RunPod; hay plantillas de configuración y "hardware gate" en el repositorio cudaxceed-cloud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VX-Hy4.1-flash-VTQ-5.1bpw (esta ficha) | 220,26B totales / 12B activos (155,58B en el nucleo cuantizado), 5,324 bpw efectivos | 1M | tencent-hy-license | HF, 796 descargas, repo GGUF de 103,5 GB |
| tencent/Hy4.1-flash (base) | 220,26B totales / 12B activos | 1M | tencent-hy-license | HF (modelo de referencia) |
| Otras cuantizaciones GGUF del mismo base | Segun bpw elegido | 1M | tencent-hy-license | No disponibles en esta busqueda |
| MoE de escala similar (p. ej. clase 200B/12B activos) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con benchmarks ni de modelos de referencia comparables en la información proporcionada. La única comparación objetiva disponible es frente al modelo base: la cuantización reduce ~220,26B parámetros en BF16 (que ocuparían del orden de 400+ GB) a 96,43 GiB en GGUF v3 sin pérdida documentada en embeddings y con SQNR de 28,367 dB en expertos y 45,30 dB en densos.

## Limitaciones y advertencias

- Sesgos: no se documenta el dataset de entrenamiento del modelo base, por lo que no es posible evaluar sesgos de idioma, dominio o contenido; sí se conoce que los idiomas declarados se centran en en, zh, ko, ja y "multilingual".
- Riesgo de alucinación: inherente a un modelo generativo de esta escala; no se reportan tasas de alucinación ni evaluaciones de fidelidad sobre documentos de entrada.
- Contexto e idioma: la ventana de 1M tokens aumenta el coste de atención y KV cache; los escenarios fuera de en/zh/ko/ja pueden degradarse y no se documenta su cobertura.
- Licencia: tencent-hy-license (other) impuesta por Tencent sobre el modelo base; el uso comercial está sujeto a los términos de dicha licencia, no a una licencia abierta estándar. La cuantización mantiene esa restricción y no la relaja.
- Calidad de cuantización: los expertos MoE enrutados se cuantizan con VTQ_T5 (28,367 dB de SQNR), lo que supone una pérdida notable frente a BF16 comparado con los tensores densos (Q8_0, 45,30 dB); el impacto en calidad semántica no está medido con benchmarks.
- Compatibilidad y soporte: la inferencia está ligada a los motores CUDAXceed y sus forks, con un ecosistema relativamente pequeño (796 descargas, 0 likes en el momento de la ficha); el soporte estándar en llama.cpp, vLLM o Ollama no está documentado.
- Requisitos de VRAM altos (~96-104 GB) lo hacen inviable en GPUs de consumo individuales salvo con offload y penalización severa de velocidad.
- Hardware Volta (V100/Titan V) no dispone de Tensor Cores compatibles con BF16; la capa BF16 de embeddings/LM head se ejecuta en V100 sin aceleración específica de Tensor Core para ese formato, lo que puede limitar el rendimiento real.
- El repositorio está orientado a sm_70; el rendimiento óptimo en Turing, Ampere, Ada, Hopper o Blackwell depende de usar el fork correspondiente y no necesariamente se ha validado con las mismas cifras.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Hy4.1-flash-VTQ-5.1bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Repositorio CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (V100/Titan V): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (cuantizador calibración-free VTQ 1.0 GGUF v3): https://github.com/wjsghk7664/VTQ
- CUDAXceed Cloud (plantillas y hardware gate): https://github.com/wjsghk7664/cudaxceed-cloud
- Simulador interactivo de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (CudaXceed): https://x.com/CudaXceed
- Despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd
- Despliegue en RunPod: https://runpod.io
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
