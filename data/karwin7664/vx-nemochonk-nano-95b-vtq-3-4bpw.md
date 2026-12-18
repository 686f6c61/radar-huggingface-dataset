# karwin7664/VX-NemoChonk-Nano-95B-VTQ-3.4bpw

## Resumen

VX-NemoChonk-Nano-95B-VTQ-3.4bpw es una cuantizacion GGUF v3 en formato VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, un transformer Mixture-of-Experts de Mistral 5 con 95,2B parametros totales, 6,7B activos y 1M de contexto. La cuantizacion la publica el usuario karwin7664 y es libre de calibracion: parte directamente de los bloques MXFP4 nativos de Mistral y los recodifica a bloques canonicos de 128 elementos VTQ 1.0 en GPUs Volta.

El objetivo es ejecutar un modelo MoE de 95B en hardware NVIDIA Volta (Tesla V100 y Titan V, arquitectura sm_70) que no soporta los formatos de cuantizacion modernos de llama.cpp. El checkpoint ocupa 43,54 GB en tres shards (3,66 bpw efectivos) y se acompana de dos sidecars: una cabeza MTP de decodificacion especulativa de 1,45 GB y un codificador de vision Pixtral en BF16 sin perdida de 3,34 GB.

Es relevante porque demuestra una via de cuantizacion agresiva (3,66 bpw sobre pesos MoE) con proteccion de capas sensibles en Q8_0/F32/BF16 y kernels HMMA directos para sm_70, lo que permite desplegar un modelo de razonamiento multimodal de 1M de contexto en 48 GB de VRAM distribuidos entre varias V100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral 5, `general.architecture = "mistral5"`), 40 bloques decodificadores, 28 capas MoE con 512 expertos enrutados por capa, con SSM, DSA/GDP attention y Wide Residual de 3 flujos |
| Parametros totales | 95,2B (90,19B en expertos enrutados + 3,22B en la capa MTP); metadatos del Hub: 1.669.615.616 (corresponden a un shard) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | VTQ 1.0: `VTQ_T3` (up) y `VTQ_T3P5` (down) en expertos enrutados; `Q8_0` en proyecciones densas; `F32`/`BF16` sin cuantizar en routers, indexadores, estado SSM, normas y Wide Residual; 3,66 bpw efectivos |
| Idiomas soportados | en, ko, fr, de, es, ja, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | GGUF v3 con tipos de tensor nativos `VTQ_T2..VTQ_T5` (IDs 64..69) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral 5 con 40 bloques decodificadores, 28 de ellos MoE con 512 expertos enrutados por capa, combinado con mecanismos de atencion DSA/GDP y estado SSM. El tokenizador es Tekken v15 con 262.144 tokens y 532.391 fusiones BPE, y se incluye la plantilla de chat `Mistral-v15-Reasoning.jinja` con etiquetas think. El checkpoint tambien incorpora un codificador de vision Pixtral en BF16 y una cabeza MTP (multi-token prediction) para decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica de esta ficha concreta es el proceso de cuantizacion: conversion directa GPU MXFP4 a VTQ 1.0 sin dataset de calibracion, con receta de precision mixta que preserva sin cuantizar los tensores de control (router `ffn_gate_inp`, `exp_probs_b`), el estado SSM (`ssm_conv1d` fusionado, `ssm_a = -exp(A_log)`, `ssm_dt.bias`), los tensores `*_wide_res_*`, las normas 1D, `ssm_alpha`, `ssm_beta` y `indexer.*`. La calidad medida frente a la fuente MXFP4 es SQNR 16,17 dB (up) y 18,93 dB (down), y 45,28 dB de media en las capas densas Q8_0. El formato esta pensado para los kernels HMMA directos `[8x128]` Quadpair de VoltaXceed sobre sm_70.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo de pensamiento (etiquetas think) mediante la plantilla `Mistral-v15-Reasoning.jinja`.
- Comprension de imagen y texto (pipeline `image-text-to-text`) gracias al codificador de vision Pixtral incluido como sidecar BF16.
- Razonamiento multi-paso y soporte de agentes, con contexto de hasta 1M de tokens.
- Decodificacion especulativa mediante la cabeza MTP de 3 tokens incluida como sidecar.
- Capacidades multilingues en siete idiomas: ingles, coreano, frances, aleman, espanol, japones y chino.
- No se documenta en la informacion disponible soporte explicito de tool calling ni function calling.

## Casos de uso

- Analisis de documentos extensos: con 1M de tokens de contexto, el modelo puede procesar contratos, expedientes o bases de codigo completas en una sola pasada, sin troceado ni recuperacion.
- Atencion al cliente multilingue: cubre conversaciones multi-turno en siete idiomas con modo de razonamiento, adecuado para soporte tecnico en espanol, aleman o frances.
- Procesamiento de documentos escaneados: el codificador de vision Pixtral permite extraer informacion de facturas, formularios e imagenes combinadas con texto en un unico pipeline image-text-to-text.
- Asistentes de codigo con razonamiento: el modo think y el contexto de 1M permiten revisar repositorios completos y razonar sobre cambios antes de generar parches.
- Despliegue en infraestructura heredada: es una de las pocas vias para servir un MoE de 95B en granjas de Tesla V100, aprovechando los kernels HMMA de VoltaXceed y la decodificacion especulativa MTP para reducir latencia.
- Investigacion sobre cuantizacion extrema: sirve como referencia reproducible de cuantizacion sin calibracion a 3,66 bpw con metricas SQNR publicadas y verificacion SHA256.
- Generacion aumentada por recuperacion (RAG) de gran volumen: el contexto de 1M permite inyectar muchos fragmentos recuperados sin reordenacion agresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de calidad son las metricas SQNR de la cuantizacion frente a la fuente MXFP4: 16,17 dB (up) y 18,93 dB (down) en expertos enrutados, y 45,28 dB de media en capas densas Q8_0.

## Requisitos de hardware

- VRAM recomendada: 48 GB (punto dulce declarado por el autor: 3x V100-16GB o una combinacion 16+32 GB). El core ocupa 43,54 GB, mas 1,45 GB de MTP y 3,34 GB de vision si se usan ambos sidecars.
- GPU objetivo: NVIDIA Volta sm_70 (Tesla V100-16GB, V100-32GB, Titan V). No es compatible con GPUs sin soporte sm_70 en el motor VoltaXceed.
- No cabe en GPUs de consumo actuales (RTX 4090 con 24 GB queda muy por debajo); el modelo esta disenado para V100.
- Motor de despliegue: exclusivamente VoltaXceed (https://github.com/wjsghk7664/VoltaXceed). llama.cpp upstream no decodifica los tipos de tensor VTQ.
- Latencia y throughput: no disponibles. La decodificacion especulativa con la cabeza MTP de 3 tokens esta pensada para reducir la latencia de generacion, pero no se publican cifras.
- Escalones alternativos de la misma familia: 2,2bpw para 32 GB (1x V100-32GB o 2x V100-16GB), 4,2bpw para 64 GB y 5,1bpw para 80-96 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-VTQ-3.4bpw | 95,2B totales / 6,7B activos | 1M | GGUF VTQ 1.0, 3,66 bpw | mistral-5-ecosystem-open-weight-license | Hugging Face, solo VoltaXceed |
| VX-NemoChonk-Nano-95B-VTQ-4.2bpw | 95,2B / 6,7B | 1M | GGUF VTQ 1.0, 4,37 bpw (SQNR 22,31 dB) | misma licencia | Hugging Face, 64 GB recomendados |
| VX-NemoChonk-Nano-95B-VTQ-2.2bpw | 95,2B / 6,7B | 1M | GGUF VTQ 1.0, 2,47 bpw (SQNR 10,21 dB) | misma licencia | Hugging Face, 32 GB recomendados |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | 1M | MXFP4 nativo | mistral-5-ecosystem-open-weight-license | Hugging Face, modelo base |

No se dispone de datos de rendimiento de benchmarks para comparar contra modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos de tensor VTQ (IDs 64..69) solo los decodifica VoltaXceed; no funcionan en llama.cpp, vLLM, Ollama ni TGI sin soporte anadido.
- Perdida de calidad medible: SQNR de 16,17/18,93 dB frente a MXFP4 en los expertos enrutados, inferior a los escalones 4,2bpw y 5,1bpw de la misma familia; puede degradar tareas sensibles a precision numerica.
- Hardware limitado a sm_70: no se aprovechan Tensor Cores de Ampere, Ada o Hopper con este formato.
- Riesgo de alucinacion inherente a modelos de lenguaje, no cuantificado en la informacion disponible.
- Licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`): es necesario revisar `LICENSE.md` antes de cualquier uso comercial; no es una licencia permisiva estandar.
- El checkpoint es una preview del modelo base; no se documentan sesgos conocidos ni evaluaciones de seguridad.
- El repo ocupa 48,4 GB; la descarga y el almacenamiento requieren espacio considerable y verificacion con `SHA256SUMS.txt`.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes que dependan de llamadas a herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-3.4bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Especificacion y codec VTQ: https://github.com/wjsghk7664/VTQ
- Escalon 2,2bpw: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-2.2bpw
- Escalon 4,2bpw: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-4.2bpw
- Escalon 5,1bpw: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-5.1bpw
