# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.8bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-2.8bpw es una cuantización GGUF v3 de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664. El objetivo explícito del autor es ofrecer una compilación de 2,8 bits por peso, sin calibración ni imatrix, diseñada para ejecutarse de forma nativa en GPU NVIDIA Volta (sm_70, Tesla V100 y Titan V) mediante su motor VoltaXceed.

El modelo conserva la arquitectura experta del modelo base (40 capas de tronco, H = 2048, 256 expertos enrutados con 8 activos más 1 compartido y d_ff = 512) e incorpora un drafter MTP oficial de diciembre para decodificación especulativa. La cuantización reparte los pesos entre una parte residente en VRAM (15,14 GB) y un fragmento PLE en IQ4_NL alojado en RAM (11,52 GB), lo que permite cargar el modelo en tarjetas Volta de 16 GB con soporte de offload parcial.

Es relevante porque demuestra una técnica de cuantización orientada a microarquitecturas descatalogadas por los frameworks estándar (sm_70 no está bien soportada por vLLM o TGI actuales), con bloques de 128 elementos que se reordenan en tiempo de carga en super-tiles de tipo mma.sync.aligned.m8n8k4. El soporte de idiomas declarado es coreano, inglés y chino, y la licencia del modelo base y de esta cuantización es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp), 40 capas de tronco, H = 2048, 256 expertos enrutados / 8 activos + 1 compartido, d_ff = 512, con drafter MTP |
| Parametros totales | 56.376.690.560 (según metadatos del Hub; la nomenclatura 35B-A3B no coincide con esa cifra) |
| Parametros activos | 8 expertos activos + 1 compartido por token (cifra exacta de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 a 2,8 bpw: VTQ_T2P5 en gate/up y VTQ_T3 en down de expertos MoE; Q8_0 sin pérdida en proyecciones densas; BF16 en routers; fragmento PLE en IQ4_NL |
| Idiomas soportados | coreano (ko), inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (26,7 GB de repositorio) |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantización, no a un modelo entrenado desde cero. La base es Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 40 capas de tronco, dimensión oculta de 2048, 256 expertos enrutados con 8 activos y 1 compartido, y dimensión intermedia de 512 por experto. El autor etiqueta la variante como "qwen4exp" e incluye un drafter MTP oficial (denominado "Dec 7 MTP") para decodificación especulativa. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica es VTQ 1.0, un esquema de cuantización vectorial/reticular sin calibración (zero-imatrix). Los pesos se almacenan en bloques GGUF independientes de fila de 128 elementos y, en tiempo de carga, se permutan mediante memcpy en super-tiles de 8 x 128 aptos para la instrucción Volta mma.sync.aligned.m8n8k4. Según la model card, este diseño evita staging en memoria compartida, sincronizaciones warp y multiplicaciones enteras, con un residual de centro exacto de 0.0f mediante Direct-HMMA. Los expertos MoE se cuantizan con VTQ_T2P5 en gate/up y VTQ_T3 en down, con un SQNR declarado de 12,81 / 16,17 dB, y las proyecciones densas se mantienen en Q8_0 con Ko-LoRA m=0.15, mientras que los routers quedan en BF16.

## Capacidades

- Generación de texto conversacional en coreano, inglés y chino.
- Arquitectura MoE con enrutamiento disperso, lo que reduce el coste de inferencia por token frente a un modelo denso del mismo tamaño.
- Decodificación especulativa mediante drafter MTP integrado, con ganancia medida por el autor en 2 x Tesla V100-SXM2-16GB: hasta 663,5 tok/s "exact lossless" en la variante VTQ-5.1bpw, entre un 10 % y un 31,7 % más rápida que FITQ-5.1bpw.
- Soporte de offload asimétrico entre VRAM y RAM a través del fragmento PLE en IQ4_NL.
- Compatibilidad declarada con el ecosistema CUDAXceed y sus bifurcaciones por arquitectura (Volta, Turing, Ampere, Ada, Hopper, Blackwell) y con endpoints compatibles.
- Capacidades de razonamiento, código o tool calling: no disponible (la model card no las documenta de forma explícita).
- Modo de pensamiento o visión: no disponible.

## Casos de uso

- Despliegue en hardware Volta legacy: equipos con Tesla V100 de 16 GB pueden ejecutar un modelo MoE de gran tamaño gracias a los 15,14 GB en VRAM más 11,52 GB de shard PLE en RAM, evitando la necesidad de GPU Hopper o Ampere.
- Investigación en cuantización extrema: reproducción de la receta VTQ 1.0 con bloques de 128 elementos y super-tiles HMMA en hardware sm_70, usando el repositorio VTQ como referencia de calibración cero.
- Servicio de generación de texto multilingüe en coreano, inglés y chino con throughput alto: la combinación de MoE disperso y drafter MTP permite hasta 663,5 tok/s en un par de V100 con paralelismo tensorial TP-2.
- Bancos de pruebas de decodificación especulativa: el drafter MTP oficial incluido permite medir ganancias de aceptación de tokens frente a bases cuantizadas alternativas como FITQ.
- Inferencia con memoria dividida: escenarios donde la VRAM está ocupada por otros procesos y solo se puede reservar el núcleo de 15 GB, alojando el resto en memoria del sistema.
- Despliegue en clústeres con GPU heterogénea: los bloques sliceables permiten repartir capas entre dispositivos de distinta capacidad con paralelismo tensorial y de expertos, según declara el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas de cuantización (SQNR de 12,81 / 16,17 dB para expertos MoE) y una cifra de throughput especulativo (hasta 663,5 tok/s) para la variante VTQ-5.1bpw, no para la versión 2,8 bpw. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones elaboradas con otros modelos.

## Requisitos de hardware

- VRAM estimada: 15,14 GB para el núcleo residente en GPU más 11,52 GB en RAM para el shard PLE en IQ4_NL, según la model card. Alternativamente, el GGUF completo ocupa 26,7 GB si se carga entero en memoria.
- GPU objetivo: NVIDIA Volta (Tesla V100 SXM2/PCIe, Titan V, sm_70) con soporte nativo en VoltaXceed.
- GPUs compatibles adicionales: Turing (T4, 2080 Ti, Quadro RTX 6000/8000, sm_75), Ampere (A100, CMP 170HX, RTX 30, sm_80/86), Ada (RTX 40, L40S, sm_89), Hopper (H100, H200, GH200, sm_90a) y Blackwell (sm_100a/103a portable, sm_120a/121a nativo, sm_121a, DGX Spark).
- Cabe en GPU consumer: sí en RTX 30/40/50 mediante offload parcial, al recortar el núcleo a 15,14 GB; en V100 de 16 GB también cabe con el shard PLE en CPU.
- Opciones de despliegue: CUDAXceed (hub unificado) y sus bifurcaciones VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed; endpoints compatibles; no se documenta soporte oficial de vLLM, llama.cpp, Ollama o TGI para este formato VTQ.
- Latencia y throughput estimados: hasta 663,5 tok/s en 2 x V100 SXM2-16 GB con TP-2 y DFlash2-B16 para la variante de 5,1 bpw; no hay cifra publicada para esta versión 2,8 bpw.
- Herramienta de cuantización: VTQ (calibración cero, GGUF v3, vector/lattice).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bits | GPU objetivo | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-2.8bpw | 56,38 B totales (metadatos), MoE | no disponible | GGUF VTQ 2,8 bpw | Volta sm_70 nativo; otras familias compatibles | Apache 2.0 | no disponible (solo SQNR 12,81 / 16,17 dB) |
| VX Qwen4-35B-A3B VTQ-5.1bpw | no disponible | no disponible | GGUF VTQ 5,1 bpw | Volta sm_70 | Apache 2.0 | hasta 663,5 tok/s en 2 x V100 |
| VX Qwen4-35B-A3B FITQ-5.1bpw | no disponible | no disponible | GGUF FITQ 5,1 bpw | Volta sm_70 | Apache 2.0 | entre un 10 % y un 31,7 % más lento que VTQ-5.1bpw |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | safetensors BF16 (presumible) | GPUs modernas | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- Los metadatos del Hub reportan 56.376.690.560 parámetros, muy por encima de los 35 B que sugiere el nombre del modelo; conviene verificar el tamaño real antes de dimensionar memoria.
- La cuantización a 2,8 bpw reduce la fidelidad numérica frente a recetas de mayor precisión; el autor solo la caracteriza con SQNR en los expertos MoE, no con benchmarks de tarea.
- El rendimiento de la decodificación especulativa depende del drafter MTP oficial de diciembre; si se desactiva o se versiona distinto, la ventaja de throughput puede desaparecer.
- El motor CUDAXceed y sus bifurcaciones son un ecosistema propio del autor; el soporte en frameworks estándar (vLLM, TGI, llama.cpp) no está documentado, lo que limita la portabilidad a producción.
- Las instrucciones de uso de la model card incluyen enlaces patrocinados y plantillas de despliegue en la nube; conviene revisarlos antes de integrarlos en pipelines corporativos.
- Idiomas limitados a coreano, inglés y chino; no se declara soporte para español ni otras lenguas.
- La longitud de contexto no está documentada; las tareas de contexto largo no se pueden planificar con fiabilidad.
- La licencia Apache 2.0 del modelo base y de esta cuantización permite uso comercial, pero las dependencias del ecosistema CUDAXceed (que precisan su propia revisión) y el término "VX" de marca pueden implicar condiciones adicionales no detalladas.
- La ventana de actualización y la base (Qwen4-35B-A3B, con fecha de diciembre de 2026) son recientes; antes de adoptarla conviene validar la compatibilidad de endpoints y el soporte del formato GGUF v3 en la pila de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.8bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Bifurcación VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla y gate de hardware para la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Perfil X (CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla de despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-Qwen4-35B-A3B-KO-VTQ-2.8bpw
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov
