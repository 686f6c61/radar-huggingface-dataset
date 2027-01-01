# karwin7664/VX-NemoChonk-Nano-95B-VTQ-3.4bpw

## Resumen

VX-NemoChonk-Nano-95B-VTQ-3.4bpw es una cuantizacion GGUF v3 de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, una variante MoE de la familia Mistral 5 con 95,2B de parametros totales, 6,7B activos y 1M de contexto. La publica el usuario karwin7664 dentro del ecosistema Xceed y esta disenada especificamente para GPUs NVIDIA Volta (sm_70: Tesla V100 y Titan V), de modo que un modelo de casi 100B pueda ejecutarse en hardware sin Tensor Cores de baja precision modernos.

La pieza clave es el formateo VTQ: los 28 bloques MoE principales (512 expertos enrutados por capa, 90,19B de parametros) y una capa MoE MTP se decodifican directamente desde bloques OCP MXFP4 nativos de Mistral a bloques canonicos VTQ 1.0 de 128 elementos, sin calibracion, con una tasa de compresion de 3,66 bits por peso y 43,54 GB en tres shards principales. Ademas incluye un sidecar MTP nativo de 3 tokens (1,45 GB) para decodificacion especulativa y un codificador de vision Pixtral en BF16 sin perdida (3,34 GB).

Su relevancia es practica: convierte un modelo multimodal de 95B con licencia de pesos abiertos del ecosistema Mistral 5 en un artefacto ejecutable en V100 con memoria limitada, manteniendo capacidades de imagen-texto, conversacion multilingue en siete idiomas y decodificacion especulativa, aunque con soporte de motores restringido al toolchain Xceed/CUDAXceed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral 5, `general.architecture = "mistral5"`) con 32L GDP y 8L DSA, SSM state y 3-stream Wide Residual; conversor VTQ 1.0 sobre bloques de 128 elementos |
| Parametros totales | 95,2B (95,2 mil millones; metadatos del Hub: 1.669.615.616 tensores) |
| Parametros activos | 6,7B (A7B, MoE) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | VTQ 1.0 (3,66 bpw): VTQ_T3 en up, VTQ_T3P5 en down; Q8_0 para proyecciones lineales BF16 densas; encoder de vision Pixtral en BF16 sin perdida |
| Idiomas soportados | en, ko, fr, de, es, ja, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF v3 (3 shards nucleares de 43,54 GB / 40,55 GiB + sidecar MTP de 1,45 GB + encoder de vision de 3,34 GB; repo total 48,4 GB) |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), un transformer de mezcla de expertos con 95,2B parametros totales y 6,7B activos. Segun la model card de la cuantizacion, la arquitectura combina capas MoE con 512 expertos enrutados por capa (28 capas nucleares, 90,19B de parametros) y una capa MTP adicional (3,22B), junto con una estructura descrita como 32L GDP, 8L DSA, estado SSM y tres flujos de Wide Residual. El detalle de como se entrenaron esos bloques (numero de tokens, composicion del dataset, RLHF/DPO) no se detalla en la informacion disponible; solo se indica que los pesos base provienen de bloques nativos OCP MXFP4 de Mistral.

La innovacion tecnica de esta publicacion es el pipeline de cuantizacion VTQ 1.0 sin calibracion: los bloques MXFP4 se decodifican en GPU Volta a bloques VTQ de 128 elementos con un SQNR medido de 16,17 dB en VTQ_T3 y 18,93 dB en VTQ_T3P5 frente al origen MXFP4. Las proyecciones lineales densas (token_embd, output, attn_q/k/v/o/gate de las 32L GDP y 8L DSA, FFN denso, shared_experts y ffn_routed_down/up) se mantienen en Q8_0 con un SQNR medio de 45,28 dB, y las partes sensibles de control, routing, indexado, estado SSM y Wide Residual reciben proteccion de precision mixta. El sidecar MTP nativo de 3 tokens permite decodificacion especulativa sobre el mismo modelo.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo conversacional.
- Comprension de imagen y texto (pipeline image-text-to-text) mediante el encoder de vision Pixtral incluido en BF16 sin perdida.
- Razonamiento y generacion de codigo derivados del modelo base Mistral 5 Nano; no se publican puntuaciones propias en la model card.
- Decodificacion especulativa nativa mediante la capa MTP de 3 tokens y el sidecar incluido.
- Multilingue en ingles, coreano, frances, aleman, espanol, japones y chino.
- Enrutamiento MoE con 512 expertos por capa en 28 capas nucleares, con expertos compartidos.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking) o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de un modelo de 95B en GPUs Volta existentes: el formato VTQ 3,66 bpw reduce el peso a 43,54 GB, de modo que dos Tesla V100 de 32 GB pueden alojarlo con holgura y una V100 de 80 GB en un unico dispositivo, algo inviable con pesos BF16 sin perder precision de forma inaceptable.
- Atencion al cliente automatizada con contexto muy largo: la ventana de 1M tokens permite arrastrar historiales extensos o documentacion de producto en una sola pasada sin troceado agresivo, y el pipeline conversacional encaja con el tag conversacional del modelo.
- Analisis de documentos con imagenes: el encoder Pixtral en BF16 sin perdida permite tareas de image-text-to-text como extraccion de datos de facturas, capturas o diagramas combinadas con razonamiento textual.
- Despliegue multilingue en Europa y Asia: los siete idiomas soportados cubren espanol, frances, aleman, ingles, coreano, japones y chino, por lo que un unico endpoint puede atender varios mercados sin modelos auxiliares.
- Servicio de chat con baja latencia mediante MTP: el sidecar de 3 tokens permite decodificacion especulativa, reduciendo el coste por token generado en entornos con 6,7B parametros activos por paso.
- Despliegue en investigacion academica con GPU V100: investigadores que no disponen de A100/H100 pueden reproducir experimentos sobre un modelo de casi 100B usando CUDAXceed/VoltaXceed con ejecucion CUDA nativa para sm_70.
- Generacion de codigo asistida en entornos internos: el modelo base es de la familia Mistral 5, por lo que puede integrarse en flujos de autocompletado y revision de codigo, aunque la model card no verifica explicitamente calidad de codigo ni bancos de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica cuantitativa aportada es el SQNR de la cuantizacion frente al origen MXFP4: 16,17 dB (VTQ_T3, up) y 18,93 dB (VTQ_T3P5, down), y un SQNR medio de 45,28 dB en las capas densas Q8_0.

| Metrica | Valor |
|---|---|
| SQNR VTQ_T3 (up) vs MXFP4 | 16,17 dB |
| SQNR VTQ_T3P5 (down) vs MXFP4 | 18,93 dB |
| SQNR Q8_0 en lineales densas | 45,28 dB (media) |
| Tamano nucleo | 43,54 GB / 40,55 GiB (3 shards) |
| Bits por peso | 3,66 bpw |

## Requisitos de hardware

- VRAM estimada: 43,54 GB (40,55 GiB) para los tres shards nucleares, mas 1,45 GB del sidecar MTP y 3,34 GB del encoder de vision; en la practica, 48-52 GB en total si se cargan todos los componentes, con overhead adicional para cache KV con contexto largo.
- GPUs objetivo declaradas: NVIDIA Volta sm_70, es decir, Tesla V100 y Titan V, con VoltaXceed como destino nativo principal.
- GPUs compatibles segun la model card: Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Ampere (A100, CMP 170HX, RTX 30), Ada Lovelace (RTX 40, L40S, RTX 6000 Ada), Hopper (H100 SXM5/PCIe/NVL, H200, GH200) y Blackwell (B200, B300, RTX PRO 6000, RTX 50, DGX Spark) mediante los forks TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed.
- Cabe en consumer GPU: en RTX 4090 (24 GB) no cabe en un solo dispositivo; en dos RTX 4090 o en RTX 50 de 32 GB/48 GB puede distribuirse el modelo por capas, segun la informacion de compatibilidad de los forks.
- Opciones de despliegue: CUDAXceed como hub unificado y los forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed); existe tambien una plantilla de despliegue en la nube en Vast.ai y RunPod. El soporte de llama.cpp, vLLM, Ollama o TGI no se documenta en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-VTQ-3.4bpw | 95,2B totales / 6,7B activos (MoE) | 1M | en, ko, fr, de, es, ja, zh | mistral-5-ecosystem-open-weight-license | GGUF v3 VTQ 1.0; motores Xceed |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B activos | 1M | no disponible en detalle (hereda del modelo base) | no disponible en la informacion | Modelo base; pesos originales MXFP4 de Mistral |
| Modelos densos de ~70-90B tipo Llama | ~70-90B | 8K a 128K | multilingue variable | licencias comunitarias tipo Llama | safetensors, GGUF; llama.cpp, vLLM, TGI |

No se dispone de comparativa de rendimiento con modelos similares en la informacion proporcionada; la unica comparacion disponible es frente al modelo base sin cuantizar, con los SQNR antes citados.

## Limitaciones y advertencias

- La cuantizacion a 3,66 bpw introduce perdida respecto a los pesos MXFP4 originales: el autor reporta SQNR de 16,17 y 18,93 dB en las capas MoE, valores que conviene validar con evaluacion propia antes de producir.
- Riesgo de alucinacion propio de un modelo conversacional: no se documentan tasas de error ni estudios de calibracion.
- El soporte de ejecucion esta limitado al toolchain Xceed (CUDAXceed y forks); no se confirma compatibilidad con llama.cpp, vLLM, Ollama o TGI.
- El pipeline es image-text-to-text y el encoder de vision pesa 3,34 GB adicionales, por lo que el despliegue completo exige memoria adicional y una ruta de codigo compatible con vision.
- El modelo base es una version Preview, con soporte de idiomas limitado a siete y sin informacion sobre sesgos en la model card.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other": se debe revisar el archivo LICENSE.md antes de uso comercial.
- La tarjeta menciona dependencias externas (CUDAXceed, VoltaXceed, VTQ) y enlaces con identificadores de afiliacion; conviene auditar dichas dependencias antes de un despliegue en produccion.
- El repositorio ocupa 48,4 GB y el modelo no cabe en una GPU de consumo de 24 GB en un solo dispositivo.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-3.4bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Plantilla de nube y hardware gate: https://github.com/wjsghk7664/cudaxceed-cloud
- Despliegue 1-Click en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-NemoChonk-Nano-95B-VTQ-3.4bpw
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov
- X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio del proyecto: https://github.com/sponsors/wjsghk7664
