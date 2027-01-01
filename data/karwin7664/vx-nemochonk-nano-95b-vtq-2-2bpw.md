# karwin7664/VX-NemoChonk-Nano-95B-VTQ-2.2bpw

## Resumen

VX-NemoChonk-Nano-95B-VTQ-2.2bpw es una cuantizacion GGUF v3 de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo MoE multimodal de Mistral con 95.200 millones de parametros totales y 6.700 millones activos, ventana de contexto de 1 millon de tokens y licencia mistral-5-ecosystem-open-weight-license. La conversion la firma el usuario karwin7664 dentro del ecosistema CUDAXceed, con herramientas propias VTQ y forka de inferencia para arquitecturas Volta (sm_70).

El objetivo del paquete es ejecutar un modelo MoE de ~95B sobre grandes tarjetas Volta (Tesla V100, Titan V) sin disponer de hardware Ampere o superior y sin pasar por cuantizaciones tradicionales. Para ello reduce el peso del nucleo MoE (28 capas, 512 expertos enrutados por capa, 90.19B parametros) a bloques VTQ de 128 elementos a 2,47 bits por peso (2,47 bpw), sumando un sidecar MTP nativo de 3 tokens y un codificador de vision Pixtral en BF16 sin perdida.

El repositorio pesa 33,8 GB e incluye los pesos cuantizados en dos shards principales (29,45 GB), el sidecar MTP (0,95 GB) y el encoder de vision (3,34 GB). Es relevante ahora porque permite experimentar con un modelo multimodal de contexto extremo sobre GPUs de generacion anterior, a cambio de dependerse completamente del toolchain propietario del autor y de una licencia de tipo "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE basado en mistral5 (dense BF16 lineales + MoE enrutado), con encoder de vision Pixtral, capas GDP (32L) y DSA (8L), SSM state y 3-stream Wide Residual |
| Parametros totales | 95,2B en el modelo base; el Hub reporta 1.669.615.616 parametros de pesos completos tras cuantizacion (951; etc. ver nota); el nucleo MoE declarado son 90,19B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | VTQ 1.0 calibration-free (VTQ_T2), 2,47 bpw en bloques de 128; Q8_0 (avg 45,28 dB SQNR) para proyecciones densas BF16; encoder de vision Pixtral en BF16 sin perdida |
| Idiomas soportados | en, ko, fr, de, es, ja, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (tag "other") |
| Formato de pesos | GGUF v3 en shards, con sidecars MTP y vision |

Nota sobre parametros: la model card describe 95,2B totales y 6,7B activos del modelo base; los metadatos del Hub pueden reflejar parametros por capa o cuantizacion parcial, por lo que se ofrecen ambos datos tal cual aparecen.

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de Mistral (mistral5) con 28 capas MoE en el nucleo, 512 expertos enrutados por capa y un modulo MTP (Multi-Token Prediction) adicional de 3,22B parametros en una capa MoE. Ademas del nucleo MoE, incorpora proyecciones densas en BF16 (token_embd, output, atencion q/k/v/o/gate en 32 capas GDP y 8 capas DSA, FFN densa, shared_experts, ffn_routed_down/up), un estado SSM y un bloque residual de tres flujos ("3-stream Wide Residual"). La parte multimodal corre a cargo de un encoder de vision Pixtral.

La cuantizacion VTQ 1.0 se aplica de forma directa desde los bloques OCP MXFP4 nativos de Mistral a bloques canonico de 128 elementos (VTQ_T2 up/down), con un SQNR medido de 10,21/10,21 dB frente al origen MXFP4. Los tensores sensibles (control, enrutamiento, indexado, estado SSM y residual) se mantienen en Q8_0 (avg 45,28 dB de SQNR). El proceso se presenta como calibration-free: no requiere corpus de calibracion propio. No se han publicado detalles de la composicion del dataset, tokens de entrenamiento ni si el modelo base incorpora RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno, con ventana de contexto de 1M tokens.
- Capacidades multimodales de entrada imagen + texto (pipeline image-text-to-text) mediante el encoder Pixtral en BF16.
- Razonamiento con decodificacion especulativa asistida por MTP (3 tokens predichos por paso) y soporte de capas MoE enrutadas.
- Compatibilidad multilingue en siete idiomas: ingles, coreano, frances, aleman, espanol, japones y chino.
- Soporte de cuantizacion mixta con tensores de control y enrutamiento en mayor precision.
- Integracion con el ecosistema CUDAXceed (hubs y forks por generacion de GPU: Volta, Turing, Ampere, Ada, Hopper, Blackwell).
- No se menciona soporte explicito de tool calling, function calling ni modo "thinking"; no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE de ~95B en servidores con Tesla V100 (32 GB) o Titan V: al bajar el peso del nucleo a 2,47 bpw y mantener las proyecciones densas en Q8_0, el paquete cabe en dos tarjetas Volta (dos shards de ~15 GB cada uno) y se puede probar el modelo sin hardware Blackwell.
- Procesamiento de documentos largos con contexto de hasta 1M tokens: analisis de contratos, informes tecnicos o bases de codigo completas en una sola pasada, aprovechando la ventana extendida del modelo Mistral 5.
- Analisis de imagen con extraccion de texto: el codificador Pixtral en BF16 permite tareas de image-text-to-text (OCR y descripcion) manteniendo la calidad del encoder.
- Generacion especulativa con MTP: para escenarios de inferencia latente en bucle, el sidecar MTP de 3 tokens acelera la decodificacion al validar varios pasos por iteracion.
- Prototipos de investigacion en cuantizacion lattice: el paquete sirve como referencia reproducible para comparar VTQ 1.0 frente a MXFP4 a 2,47 bpw (SQNR ~10,2 dB).
- Evaluacion comparativa multimodelo: por su formato GGUF y sus ya publicados shards y sidecars, permite montar benchmarks de MoE grande en GPUs de generacion anterior frente a alternativas densas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente reporta metricas de cuantizacion: SQNR de 10,21/10,21 dB frente a MXFP4 en los bloques VTQ_T2 y SQNR medio de 45,28 dB en las proyecciones densas cuantizadas a Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos cuantizados ~29,45 GB (2 shards), sidecar MTP ~0,95 GB y encoder Pixtral ~3,34 GB; el total ronda ~33,8 GB, por lo que en Volta (V100 32 GB) se necesitan al menos dos unidades, o cuantizar por separado el encoder de vision.
- GPUs recomendadas: Tesla V100 (sm_70) y Titan V, objetivo principal; tambien soportadas via forks CUDAXceed en Turing (T4, 2080 Ti, Quadro RTX), Ampere (A100, RTX 30), Ada (L40S, RTX 40), Hopper (H100, H200, GH200) y Blackwell (B200, RTX 50, DGX Spark).
- En consumer GPU: cabe en dos RTX 4090 (24 GB cada una) o una RTX 5090 (32 GB) si se separa el encoder de vision; no cabe en modelos de 16 GB o menos.
- Opciones de despliegue: VoltaXceed (mediante CUDAXceed) y los forks por arquitectura del ecosistema Xceed; no hay referencias a vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-VTQ-2.2bpw | 95,2B / 6,7B activos | 1M | GGUF v3 VTQ 1.0 + sidecars | other (mistral-5-ecosystem-open-weight-license) | Hugging Face, ecosistema CUDAXceed |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B activos | 1M | safetensors (original) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Modelos MoE comparables de ranura similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de benchmarks comparativos que permitan establecer una ventaja de rendimiento frente a otros modelos MoE de tamano similar.

## Limitaciones y advertencias

- Dependencia del toolchain CUDAXceed: la model card indica que el modelo se ejecuta en el hub unificado o en los forks por arquitectura; no se documenta compatibilidad con motores estandar como llama.cpp o vLLM.
- Licencia "other" (mistral-5-ecosystem-open-weight-license): el uso comercial y la redistribucion deben verificarse contra el archivo LICENSE.md del repositorio, no asumir permisos por ser "open weight".
- Riesgo de alucinacion propio de modelos generativos de gran escala; no hay datos de evaluacion publicados que lo acoten.
- SQNR de ~10,2 dB en la cuantizacion VTQ_T2 frente a MXFP4: es una perdida apreciable en capas MoE; conviene validar calidad antes de usarlo en produccion.
- Los tensores sensibles dependen de un esquema de precision mixta muy especifico (Q8_0 en control, enrutamiento, SSM), fuera del cual puede degradarse el rendimiento.
- El pipeline image-text-to-text asume el encoder Pixtral en BF16 (~3,34 GB adicionales): si se omite, se pierde la parte multimodal.
- No se documentan sesgos, ni evaluaciones de seguridad, ni capacidades de tool calling.
- Idiomas: solo los siete declarados; el comportamiento fuera de esa lista no esta verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-2.2bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed (sm_70): https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed (sm_75): https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed (sm_80/86): https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed (sm_89): https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed (sm_90a): https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed (sm_100a/103a/120a/121a): https://github.com/wjsghk7664/BlackwellXceed
- Herramienta VTQ 1.0: https://github.com/wjsghk7664/VTQ
- Simulador y setup de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla 1-Click en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-NemoChonk-Nano-95B-VTQ-2.2bpw
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov
- Plantilla y hardware gate: https://github.com/wjsghk7664/cudaxceed-cloud
