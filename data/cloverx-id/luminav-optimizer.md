# cloverx-id/LuminaV-Optimizer

## Resumen

LuminaV-Optimizer (publicado bajo el paraguas del proyecto Loomy 2 / `luminamoon`) no es un modelo de lenguaje, sino una libreria de optimizacion numerica de baja precision, capas de red neuronal racionales y utilidades de preprocesado de texto, desarrollada por Silver Moon (@cloverxion) y los contribuidores de Lumina Moon (@cloverx-id). El repositorio de Hugging Face actua como punto de distribucion de la documentacion, binarios y artefactos del proyecto, no como un checkpoint de pesos de un LLM.

El componente central es el optimizador LuminaV (version matematica v2.0.0, version de paquete v2.1.0), que incorpora kernels SIMD para CPU (AVX-512, AVX2, NEON), un backend GPU opcional basado en CubeCL, kernels Triton AOT (182 binarios ELF64 para GPU) y JIT, y variantes de buffer (Dual-Buffer CLM, Single-Buffer Triangle-Damped CLM, familia Triangle T1/T2). Ademas incluye redondeo estocastico estilo MurmurHash3 y 3D Weyl-Kronecker, pensado para entrenamiento con bajo consumo de VRAM en precision bf16/fp16.

Su relevancia actual reside en el interes por reducir el coste de memoria del entrenamiento de transformers, ofreciendo alternativas a AdamW con estados de optimizador mas compactos y soporte para sincronizacion distribuida FSDP2/DTensor/HSDP. El repositorio tambien agrupa el Data Engine (pipeline de datos con deduplicacion MinHash LSH, filtrado por entropia de Shannon y enmascarado de PII), la familia de capas Ra y la metodologia de evaluacion LSE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (libreria de optimizacion y capas, no un modelo de lenguaje) |
| Parametros totales | No disponible (no es un modelo con pesos publicados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (opera en bf16/fp16 para el optimizador) |
| Idiomas soportados | Ingles (documentacion y etiquetado `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica; el repo contiene codigo Python/Rust, kernels Triton y binarios GPU ELF64, sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete se estructura en varios modulos: el optimizador LuminaV, el Data Engine, la familia de capas Ra (`RaNorm`, `RaBatchNorm2d`, `DynamicRaTanh`, `RaSwiGLU`, `RaAttention`, `LinearCrossEntropy`, `RaMoE`) y modulos de memoria y atencion (`QRoPE`, `LatentKVAttention`, `ReversibleDKDBlock`, `ReversibleDKDStack`, `OrthogonalHub`, `TwoTierMemory`, `CausalMemoryTap`). El optimizador implementa variantes CLM (Dual-Buffer y Single-Buffer Triangle-Damped), CWD, RTV y un modo RPM opcional (`momentum_type="rpm"`) basado en rotacion de Cayley por pares, con un `bound_floor` configurable.

El nucleo esta escrito en Rust y Python, con aceleracion SIMD en CPU (AVX-512/AVX2/NEON) y soporte GPU mediante CubeCL y Triton. La sincronizacion distribuida cubre FSDP2, DTensor y HSDP. El redondeo estocastico emplea una construccion MurmurHash3 combinada con 3D Weyl-Kronecker para la cuantizacion de estados de baja precision. El Data Engine incluye normalizacion SIMD, `SequencePacker`, `StringTensor` con buffers Arrow PyCapsule y GPU, filtrado por entropia de Shannon, deduplicacion con XXH3-128 WAL y MinHash LSH, enmascarado de PII y checkpoints Ping-Pong de 256 bytes (`LMDL v2`). No se proporcionan datos sobre el volumen o composicion de datasets de entrenamiento, ni sobre uso de RLHF/DPO, al no tratarse de un modelo entrenado con esos procedimientos.

## Capacidades

- Optimizacion de redes neuronales con estados de baja precision y bajo consumo de VRAM.
- Kernels SIMD en CPU (AVX-512, AVX2, NEON) y backend GPU opcional (CubeCL, Triton AOT/JIT).
- Redondeo estocastico (MurmurHash3 + 3D Weyl-Kronecker) para mantener precision numerica en bf16/fp16.
- Sincronizacion distribuida con FSDP2, DTensor y HSDP.
- Capas neuronales racionales sin `tanh` ni raiz cuadrada (familia Ra), incluida `RaMoE` y `RaAttention`.
- Modulos de atencion y memoria: `QRoPE`, `LatentKVAttention`, bloques reversibles, `TwoTierMemory`.
- Pipeline de datos: empaquetado de secuencias, deduplicacion MinHash LSH, filtrado por entropia, enmascarado de PII.
- CLI interactiva (`luminamoon --help` / `lm.help()`) y namespace Python con carga diferida compatible con builds free-threaded (`abi3t`).
- Soporte de Python 3.10 a 3.15t.

## Casos de uso

- Entrenamiento de LLM con VRAM limitada: el optimizador reduce el estado en memoria mediante redondeo estocastico y buffers compactos, lo que permite ajustar modelos mayores en GPUs con menos memoria que con AdamW estandar.
- Fine-tuning distribuido multi-GPU: la integracion con FSDP2/DTensor/HSDP facilita el sharding de estados del optimizador en clusters con gloo o nccl.
- Investigacion en capas alternativas: la familia Ra permite experimentar con atencion y normalizacion sin `tanh` ni raiz cuadrada, util para estudiar estabilidad numerica en baja precision.
- Preprocesado de corpus a escala: el Data Engine con deduplicacion MinHash LSH, filtrado por entropia y enmascarado de PII sirve para limpiar datasets antes del entrenamiento.
- Reproducibilidad de experimentos: los checkpoints Ping-Pong `LMDL v2` de 256 bytes y el WAL XXH3-128 permiten recuperacion ante fallos en entrenamientos largos.
- Evaluacion estandarizada de componentes: la metodologia LSE con Z3 SMT y paridad numerica permite validar optimizadores y capas antes de integrarlos en produccion.
- Prototipado en entornos CPU-only: los kernels SIMD AVX-512/AVX2/NEON permiten ejecutar el optimizador sin GPU en maquinas de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el optimizador opera en bf16/fp16 y esta disenado para reducir el estado en memoria, pero no se publican cifras de ahorro.
- GPU compatibles: se mencionan backends CUDA, ROCm y XPU, sin lista de modelos concretos.
- CPU: soporte AVX-512, AVX2 y NEON; requiere CPUs relativamente modernas para aprovechar los kernels SIMD.
- Cabe en GPU consumer: no disponible (no se especifican requisitos minimos).
- Despliegue: paquete Python `luminamoon` via PyPI, CLI propia, kernels Triton AOT/JIT y backend CubeCL; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo | Estados de baja precision | Backend GPU | Licencia |
|---|---|---|---|---|
| LuminaV Optimizer | Optimizador + capas + data engine | Si (bf16/fp16, redondeo estocastico) | CubeCL, Triton | Apache-2.0 |
| AdamW (PyTorch) | Optimizador | No nativo | Nativo CUDA | BSD |
| bitsandbytes 8-bit | Optimizador cuantizado | Si (8-bit) | CUDA | MIT |
| Lion | Optimizador | No nativo | Nativo CUDA | Apache-2.0 |

No se dispone de datos de rendimiento comparativo entre estas herramientas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde a prompts; no debe evaluarse como un LLM.
- No se publican pesos, checkpoints ni benchmarks de calidad de entrenamiento; el rendimiento real del optimizador no esta cuantificado en la informacion disponible.
- La documentacion y el etiquetado estan en ingles; no hay soporte declarado de otros idiomas.
- El proyecto es de investigacion (`research` en tags) y con pocas descargas (572) y likes (2), lo que sugiere baja adopcion y menor madurez que alternativas establecidas.
- La API incluye modulos marcados como `experimental` (PyTorch experimental), con posible inestabilidad entre versiones.
- Aunque la licencia es Apache-2.0, conviene revisar las dependencias (Rust, CubeCL, Triton) por si imponen condiciones adicionales.
- El autor y el proyecto tienen poca trazabilidad publica; verificar el DOI y el repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/cloverx-id/LuminaV-Optimizer
- PyPI: https://pypi.org/project/luminamoon/
- Repositorio GitHub: https://github.com/cloverx-id/luminamoon
- Documentacion: https://cloverx-id.github.io/luminamoon/
- DOI: https://doi.org/10.5281/zenodo.23973325
- Metodologia de evaluacion (PDF): https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/eval/LSE_Methodology.pdf
- FAQ: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/docs/faq/README.md
- Guia del optimizador: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/optimizer/README.md
- Guia del Data Engine: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/data/README.md
- Guia de la familia Ra: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/docs/nn/README.md
- Referencia de API: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/docs/en/03_configuration_api.md
