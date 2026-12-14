# cloverx-id/LuminaV-Optimizer

## Resumen

LuminaV-Optimizer (publicado bajo el paraguas del proyecto Loomy 2 / `luminamoon`) no es un modelo de lenguaje, sino una librería de optimización numérica de baja precisión, capas de red neuronal de la familia Ra y utilidades de preprocesado de datos, desarrollada por Silver Moon (@cloverxion) y los contribuidores de Lumina Moon (@cloverx-id). Se distribuye como paquete de Python (namespace `luminamoon`) con núcleo escrito en Rust y kernels opcionales en CubeCL, Triton y SIMD (AVX-512, AVX2, NEON), y su componente central es el optimizador LuminaV v2.0.0.

El problema que aborda es el coste de memoria y cómputo del entrenamiento de transformers en entornos con VRAM limitada: ofrece variantes del optimizador CLM (Dual-Buffer CLM, Single-Buffer Triangle-Damped CLM, familia Triangle T1/T2), CWD, RTV y RPM opcional, junto con redondeo estocástico (MurmurHash3 y 3D Weyl-Kronecker) para mantener precisión en bf16/fp16. Incluye además soporte de sincronización FSDP2/DTensor/HSDP y backend GPU opcional.

Es relevante ahora porque propone una pila completa de entrenamiento (optimizador, capas, data engine y metodología de evaluación LSE v2.0.0) bajo licencia Apache-2.0, con compatibilidad declarada con CUDA, ROCm y XPU. El repositorio de Hugging Face tiene un tamaño de 0.0 GB, 523 descargas y 2 likes, lo que sugiere que el artefacto pesado se distribuye vía PyPI y GitHub más que como pesos en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (librería de optimizadores y capas neuronales; no es un modelo de lenguaje) |
| Parametros totales | No disponible (no es un modelo con pesos publicados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenamiento en baja precisión: bf16, fp16; redondeo estocástico MurmurHash3 y 3D Weyl-Kronecker |
| Idiomas soportados | Inglés (metadatos del repo); la librería es independiente del idioma |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica; distribución como paquete Python (`luminamoon`) con núcleo Rust y kernels Triton/CubeCL |

## Arquitectura y entrenamiento

El componente principal es el optimizador LuminaV v2.0.0 (paquete v2.1.1), con implementaciones CPU SIMD (AVX-512, AVX2, NEON) y backend GPU opcional mediante CubeCL, además de kernels Triton AOT (182 binarios ELF64 para GPU) y JIT. Soporta varias familias de actualización: Dual-Buffer CLM, Single-Buffer Triangle-Damped CLM (`buffer=1`), familia Triangle (`buffer="T1"`, `"T2"`), CWD y RTV, con RPM opcional (`momentum_type="rpm"`, rotación de Cayley por pares) y `bound_floor` configurable. La sincronización distribuida cubre FSDP2, DTensor y HSDP.

La librería incluye la familia de capas Ra (`RaNorm`, `RaBatchNorm2d`, `DynamicRaTanh`, `RaSwiGLU`, `RaAttention`, `LinearCrossEntropy`, `RaMoE`), definidas como racionales y libres de `tanh` y de raíz cuadrada, junto con módulos de posición y memoria (`QRoPE`, `LatentKVAttention`, `ReversibleDKDBlock`, `ReversibleDKDStack`, `OrthogonalHub`, `TwoTierMemory`, `CausalMemoryTap`). El data engine (`v2.1.1`) aporta `DataPipeline`, `TokenBatch`, `SequencePacker`, normalización SIMD, `StringTensor` con Arrow PyCapsule y buffers GPU, filtrado por entropía de Shannon, deduplicación MinHash LSH con WAL XXH3-128, enmascarado de PII, `TokenRingBuffer` y checkpoints ping-pong `LMDL v2` de 256 B. No se documentan en la información disponible volúmenes de tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO, porque el artefacto no es un modelo entrenado.

## Capacidades

- Optimización de baja precisión para entrenamiento de transformers en bf16 y fp16, con redondeo estocástico para reducir el sesgo de cuantización.
- Variantes de optimizador configurables: CLM de doble buffer, CLM triangular amortiguado de buffer único, familia Triangle T1/T2, CWD y RTV.
- Momento RPM opcional basado en rotación de Cayley por pares.
- Backends de cómputo: CPU SIMD (AVX-512, AVX2, NEON), GPU vía CubeCL y kernels Triton AOT/JIT.
- Entrenamiento distribuido con FSDP2, DTensor y HSDP.
- Capas neuronales de la familia Ra (normalización, activaciones, atención, MoE, cross-entropy lineal) y módulos de atención latente, bloques reversibles y memoria en dos niveles.
- Data engine para preprocesado de texto: empaquetado de secuencias, filtrado por entropía, deduplicación, enmascarado de PII y recuperación de checkpoints.
- Metodología de evaluación LSE v2.0.0 con verificación SMT (Z3), paridad numérica y pruebas distribuidas en tres niveles (`fake`, `gloo`, `nccl`).
- CLI interactiva (`luminamoon --help`, `lm.help()`) y paquete compatible con Python 3.10 a 3.15 free-threaded (`abi3t`).
- No dispone de tool calling, agentes, visión, audio ni modo de razonamiento: no es un modelo generativo.

## Casos de uso

- Entrenamiento de transformers con VRAM ajustada: el optimizador LuminaV con CLM de buffer único y redondeo estocástico reduce el estado del optimizador, lo que permite ajustar modelos mayores en una GPU consumer.
- Fine-tuning distribuido multi-GPU: la integración con FSDP2, DTensor y HSDP permite repartir el estado del optimizador y los parámetros entre nodos sin reescribir el bucle de entrenamiento.
- Sustitución de capas en arquitecturas de investigación: `RaAttention`, `RaSwiGLU` y `RaMoE` permiten experimentar con activaciones racionales y sin `tanh` manteniendo la interfaz de PyTorch.
- Preprocesado de corpus a gran escala: `DataPipeline` con normalización SIMD, filtrado por entropía de Shannon y deduplicación MinHash LSH acelera la limpieza de datasets antes del tokenizado.
- Cumplimiento y privacidad en datasets: el enmascarado de PII del data engine se aplica en la fase de preparación para reducir datos personales antes del entrenamiento.
- Recuperación ante fallos en clústeres: los checkpoints ping-pong `LMDL v2` de 256 B y el WAL XXH3-128 permiten reanudar pipelines de datos tras un fallo sin reprocesar todo el corpus.
- Evaluación reproducible de optimizadores: la metodología LSE con verificación Z3 y paridad numérica sirve para comparar variantes del optimizador antes de adoptarlas en producción.
- Desarrollo en entornos heterogéneos: los backends CUDA, ROCm y XPU permiten el mismo código en estaciones con GPU NVIDIA, AMD o Intel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card referencia una metodología de evaluación (LSE v2.0.0) y un PDF de metodología, pero no incluye cifras de pérdida, throughput ni comparativas numéricas con AdamW u otros optimizadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es una librería de entrenamiento, no un modelo desplegable.
- VRAM para entrenamiento: depende del modelo y del lote; el paquete está diseñado explícitamente para escenarios de baja VRAM, pero no se publican cifras concretas.
- GPU recomendadas: no se especifican modelos concretos; se declara compatibilidad con CUDA (NVIDIA), ROCm (AMD) y XPU (Intel).
- GPU consumer: el objetivo declarado de bajo consumo de VRAM sugiere viabilidad en GPUs consumer, pero no hay lista de modelos validados.
- Opciones de despliegue: instalación vía PyPI (`pip install luminamoon`); no aplica vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Criterio | LuminaV-Optimizer | AdamW (PyTorch) | bitsandbytes 8-bit | Lion (Luciddrains) |
|---|---|---|---|---|
| Categoría | Optimizador + capas + data engine | Optimizador estándar | Optimizador cuantizado | Optimizador |
| Estado del optimizador | CLM/Triangle/CWD/RTV con redondeo estocástico | Dos momentos fp32 | Momentos de 8 bits | Un momento con signo |
| Precisión baja | bf16/fp16 con redondeo estocástico | No nativa | 8-bit | fp16/bf16 |
| Distribuido | FSDP2, DTensor, HSDP | Sí (FSDP/DTensor) | Parcial | Sí (FSDP) |
| Backends | CPU SIMD, CubeCL, Triton | CPU/GPU estándar | CUDA | CPU/GPU estándar |
| Licencia | Apache-2.0 | BSD-3 | MIT | Apache-2.0 |
| Madurez y adopción | 523 descargas, 2 likes | Muy alta | Alta | Media |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; cualquier evaluación como modelo arrojaría resultados sin sentido.
- Ausencia de benchmarks publicados: no hay evidencia numérica de que las variantes CLM/Triangle superen a AdamW en pérdida o velocidad; conviene validar en el propio pipeline antes de adoptarlas.
- Madurez limitada: 523 descargas y 2 likes indican adopción muy baja; el proyecto declara estado pre-release "none" en el badge, lo que sugiere API potencialmente cambiante entre versiones de software y de matemáticas del optimizador.
- Compatibilidad de Python restringida: requiere Python 3.10 a 3.15 free-threaded (`abi3t`), lo que puede excluir entornos con versiones anteriores o builds no free-threaded.
- Dependencia de kernels nativos: los backends SIMD (AVX-512/AVX2/NEON) y los 182 binarios Triton AOT introducen dependencia de la arquitectura y del driver; el rendimiento puede degradarse en hardware no soportado.
- Idiomas: los metadatos declaran solo inglés, aunque la librería es agnóstica al idioma; la documentación disponible está en inglés.
- Riesgo de sobreajuste a la metodología propia: la evaluación LSE está definida por los propios autores, por lo que sus resultados no son directamente comparables con evaluaciones externas.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el archivo LICENSE y las dependencias transitivas (Rust, CubeCL, Triton) por compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/cloverx-id/LuminaV-Optimizer
- PyPI: https://pypi.org/project/luminamoon/
- Repositorio GitHub: https://github.com/cloverx-id/luminamoon
- Releases: https://github.com/cloverx-id/luminamoon/releases
- Documentación: https://cloverx-id.github.io/luminamoon/
- DOI (Zenodo): https://doi.org/10.5281/zenodo.23973325
- Guía del optimizador: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/optimizer/README.md
- Guía del data engine: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/data/README.md
- Metodología de evaluación: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/eval/README.md
- PDF de metodología LSE: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/eval/LSE_Methodology.pdf
- Changelogs: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/changelogs/README.md
- Guía de la familia Ra: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/docs/nn/README.md
- Referencia de API: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/docs/en/03_configuration_api.md
- FAQ: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/docs/faq/README.md
- Licencia: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/LICENSE
