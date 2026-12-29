# karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ

## Resumen

BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ es un paquete GGUF hibrido (NVFP4 + VTQ) del modelo Muse-Glimmer-1.5-30B-NVFP4, publicado por el usuario karwin7664 (ecosistema CUDAXceed). Su objetivo es permitir que GPUs de consumo Blackwell (sm_120a) con 16 GB de VRAM en Windows bajo WDDM (donde solo hay ~14,0-14,5 GiB utilizables) carguen el modelo de 30B completo junto con un drafter especulativo DFlash-2 y KV cache en INT8, todo dentro de VRAM (13,90 GiB en total, sin derrame a CPU/PCIe).

El modelo base tiene 27.854.794.502 parametros (etiquetado comercialmente como 30B) y estructura densa ("blackwellxceed-dense"). Incluye tambien un encoder de vision QAT de 50 capas, por lo que el paquete soporta entrada multimodal. La licencia es Apache 2.0 y los idiomas declarados son ingles, coreano y multilingue.

Es relevante ahora porque demuestra una receta de cuantizacion mixta orientada a hardware concreto: las capas de atencion, LM head y embeddings conservan la cuantizacion NVFP4 QAT bit-exacta de Meta, mientras que las capas FFN usan VTQ_T3P5 (3,85 bpw efectivos) para recortar el peso en 2,11 GiB respecto a la version NVFP4 pura, a costa de un SQNR medio de 18,93 dB. El repositorio pesa 18,3 GB, con 5.878 descargas en el momento del registro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia "blackwellxceed-dense") con encoder de vision QAT de 50 capas y drafter especulativo DFlash-2 de 5 capas |
| Parametros totales | 27.854.794.502 (etiquetado como 30B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | Hasta 100K en Windows WDDM / 208K en Linux con drafter VTQ_T3; hasta 40K en Windows / 148K en Linux con drafter NVFP4 |
| Tipos de cuantizacion | NVFP4 (QAT, bit-exact en atencion, LM head y embeddings), VTQ_T3P5 en FFN (3,85 bpw efectivos), VTQ_T3 en el drafter, MXFP8/NVFP4 en el encoder de vision, KV cache INT8 |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (motor propietario BlackwellXceed-Dense / CUDAXceed) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer densa de aproximadamente 52 capas (se citan "52L Attn" y "52L FFN"), con atencion estandar y una rama de vision dedicada: un encoder QAT de 50 capas cuantizado en MXFP8/NVFP4. El paquete incluye ademas un drafter especulativo DFlash-2 de 5 capas (B=16) que acelera la decodificacion mediante decodificacion especulativa. No se han detallado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO; el tag de vision indica soporte multimodal, pero no se especifica el proceso de alineacion.

La innovacion principal de este paquete es la cuantizacion hibrida orientada al hardware: las capas de atencion, LM head y embeddings se reempaquetan de forma bit-exacta desde los safetensors NVFP4 oficiales de Meta (sin recuantizar), mientras que las FFN se cuantizan con VTQ (vector/lattice quantizer sin calibracion), reduciendo el peso del modelo principal de 14,61 GiB (NVFP4 puro) a 12,50 GiB con un SQNR medio de 18,93 dB. El drafter DFlash-2 compacto en VTQ_T3 usa ventanas de atencion deslizante con cap=2600 en las 5 capas y un KV fijo de 50,8 MiB, lo que permite ampliar la ventana de contexto en Windows hasta 100K. La cuantizacion NVFP4 pura puede regenerarse localmente en unos 15 segundos en CPU con la herramienta de conversion del repositorio BlackwellXceed-Dense (preset nvfp4).

## Capacidades

- Generacion de texto y razonamiento en ingles, coreano y otros idiomas (multilingue).
- Procesamiento de imagenes mediante el encoder de vision QAT de 50 capas (512x512 en 430 ms sobre RTX 5060 Ti).
- Decodificacion especulativa con drafter DFlash-2 (version NVFP4 o compacta VTQ_T3).
- Soporte de KV cache en INT8 para alargar el contexto efectivo.
- Ejecucion 100% en VRAM en tarjetas Blackwell de 16 GB bajo Windows WDDM (:

); el soporte de tool calling, function calling y agentes no esta documentado en la informacion disponible (no disponible).

## Casos de uso

- Asistente multimodal en estacion de trabajo con RTX 5060 Ti 16GB: el paquete completo (13,90 GiB) cabe en VRAM sin derrame a CPU, permitiendo dialogos con imagenes y texto en tiempo cuasi interactivo gracias a la decodificacion especulativa con el drafter DFlash-2.
- Tratamiento de imagenes en flujos de trabajo educativos o de analisis de documentos: el encoder de vision QAT procesa imagenes de 512x512 en 430 ms, adecuado para describir capturas, diagramas o formularios.
- Explicacion de codigo: el modelo admite contexto amplio (hasta 100K en Windows con drafter VTQ_T3) gracias al KV cache INT8 y las ventanas cap=2600, util para analizar repositorios pequenos o ficheros extensos.
- Chat multilingue ingles-coreano: el modelo declara soporte de ambos idiomas, util para atencion a usuarios en esos mercados o para traduccion de textos tecnicos.
- Prototipado de agentes con inferencia 100% local: al no requerir CPU ni PCIe spill, se reducen la latencia y los cuellos de botella en entornos sin conexion o con requisitos de privacidad.
- Evaluacion de cuantizacion para investigadores: permite comparar en hardware real el impacto del SQNR (18,93 dB en FFN) en tareas de generacion de texto e imagen frente a la version NVFP4 pura regenerable localmente.

## Benchmarks y rendimiento

La model card menciona mediciones en una RTX 5060 Ti 16GB (448 GB/s) con sparkDash EN y sparkDash-KO (T=0,0, best-of-3), pero los valores numericos no aparecen en la informacion proporcionada.

| Benchmark | Resultado |
|---|---|
| sparkDash EN (RTX 5060 Ti 16GB, T=0,0) | no disponible en la informacion proporcionada |
| sparkDash-KO (RTX 5060 Ti 16GB, T=0,0) | no disponible en la informacion proporcionada |
| MMLU, HumanEval, GSM8K, etc. | no disponible |

## Requisitos de hardware

- La configuración objetivo ocupa 13,90 GiB de VRAM en total (modelo 11,78 GiB + drafter VTQ_T3 ~1,42 GiB + KV cache INT8 con 50,8 MiB fijos) y cabe en 16 GB de VRAM en Windows WDDM (~14,0-14,5 GiB utilizables).
- GPUs recomendadas por el autor: RTX 5060 Ti 16GB y RTX 5080 16GB (Blackwell sm_120a). Para NVFP4 puro (14,61 GiB) se recomienda RTX 5090 32GB o Linux con 16GB.
- Encoder de vision: 1,61 GiB de VRAM adicional o posibilidad de streaming.
- Opciones de despliegue: motores del ecosistema Xceed (CUDAXceed, BlackwellXceed-Dense, AdaXceed-Dense, HopperXceed-Dense y sus variantes MoE), que ofrecen binarios nativos o compatibles segun arquitectura GPU (sm_61..sm_121a). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se proporcionan cifras medibles mas alla del tiempo del encoder de vision (430 ms por imagen 512x512 en RTX 5060 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ | 27,85B | 100K Win / 208K Linux (drafter VTQ_T3) | No publicado; SQNR FFN 18,93 dB | Apache 2.0 | Hugging Face, 5.878 descargas |
| Muse-Glimmer-1.5-30B-NVFP4 (base) | no disponible (mismo modelo padre) | no disponible | NVFP4 bit-exacto, 14,61 GiB | Apache 2.0 (segun producto derivado) | Referenciado como base_model |
| Pack NVFP4 puro (regenerable con BlackwellXceed-Dense) | 27,85B | 40K Win / 148K Linux (drafter NVFP4) | Sin cuantizacion adicional | Apache 2.0 | Generable localmente en CPU (~15 s) |
| Alternativas generales de 30B (p. ej. Llama 3.x 32B) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El paquete depende de kernels propietarios del ecosistema Xceed (CUDAXceed / BlackwellXceed-Dense); no se acredita ejecucion en runtimes genericos como llama.cpp estándar, vLLM u Ollama.
- La cuantizacion VTQ_T3P5 en FFN introduce perdida (SQNR medio de 18,93 dB); no hay benchmarks publicados que cuantifiquen el impacto en tareas reales.
- Los requisitos de VRAM y el contexto maximo varian segun el drafter elegido y el sistema operativo; en Windows WDDM el margen de VRAM es muy ajustado.
- El modelo declara soporte de vision, pero no se documentan capacidades de tool calling, agentes ni alineacion (RLHF/DPO).
- Idiomas principales: ingles y coreano; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion no cuantificado; sin benchmarks de evaluacion no se recomienda su uso en produccion sin validacion previa.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio es una cuantizacion de terceros del modelo base de meta-models; conviene revisar los terminos del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ
- README en coreano: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ/blob/main/README.ko.md
- CUDAXceed (motor unificado): https://github.com/wjsghk7664/CUDAXceed
- Configuracion GPU y simulador interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (CudaXceed): https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- VTQ (herramienta de cuantizacion): https://github.com/wjsghk7664/VTQ
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- AdaXceed-Dense / AdaXceed: https://github.com/wjsghk7664/AdaXceed-Dense ; https://github.com/wjsghk7664/AdaXceed
- HopperXceed-Dense / HopperXceed: https://github.com/wjsghk7664/HopperXceed-Dense ; https://github.com/wjsghk7664/HopperXceed
