# cloverx-id/LuminaV-Optimizer

## Resumen
`cloverx-id/LuminaV-Optimizer` no es un modelo de lenguaje, sino un repositorio de software que agrupa el proyecto **Loomy 2 (`luminamoon`)**: un optimizador personalizado (`LuminaV v2.0.0`), capas neuronales de tipo racional ("Ra-Family"), una librería de preprocesado de datos y una metodología de evaluación (LSE-Methodology v2.0.0). Lo desarrollan Silver Moon y los contribuidores de Lumina Moon (`cloverx-id`), y se publica bajo licencia Apache-2.0 con código en Rust y Python.

El problema que aborda es el entrenamiento e inferencia de LLM con baja memoria y baja precisión: incorpora rounding estocástico, kernel SIMD en CPU (AVX-512, AVX2, NEON), backend opcional CubeCL para GPU, kernels Triton AOT/JIT (hasta 266 binarios ELF64) y sincronización distribuida (FSDP2, DTensor, HSDP). El repositorio ocupa 0.0 GB, lo que indica que contiene código, documentación y artefactos auxiliares, no pesos de modelo.

Es relevante ahora para investigadores que entrenan transformers con restricciones de VRAM, dado que el optimizador declara modos de buffer reducido (`buffer=1`, familias T1/T2), cuantización simulada sobre bf16/fp16 y soporte para CUDA, ROCm y XPU. La ficha se redacta con la información disponible; los campos propios de un modelo (parámetros, contexto, benchmarks) no aplican o no están disponibles.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: es un optimizador y conjunto de librerías. Incluye capas neuronales Ra-Family (RaNorm, RaBatchNorm2d, DynamicRaTanh, RaSwiGLU, RaAttention, RaMoE) para transformers |
| Parametros totales | No disponible (no incluye pesos de modelo; repo de 0.0 GB) |
| Parametros activos | No disponible (RaMoE es una capa, no un modelo MoE público) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 y fp16 con rounding estocástico estilo MurmurHash3 y Weyl-Kronecker 3D; no se listan formatos GGUF/INT4/INT8 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | No disponible (repositorio de código; sin archivos safetensors/GGUF declarados) |

## Arquitectura y entrenamiento
El componente central es el optimizador **LuminaV v2.0.0** (paquete v2.1.4), escrito en Rust con bindings de Python. Implementa dos esquemas de gestión de estado: Dual-Buffer CLM y Single-Buffer Triangle-Damped CLM (`buffer=1`), además de las variantes Triangle Family (`buffer="T1"`, `"T2"`), CWD, RTV y un modo opcional RPM (`momentum_type="rpm"`, rotación de Cayley por pares). Incluye un `bound_floor` configurable, sincronización FSDP2/DTensor/HSDP y rounding estocástico para reducir el sesgo de cuantización en precisión baja.

Los aceleradores de cómputo son SIMD en CPU (AVX-512/AVX2/NEON), backend GPU opcional basado en CubeCL, kernels Triton AOT (266 binarios ELF64) y JIT, con soporte para CUDA, ROCm y XPU. La capa de modelo (`python/luminamoon/nn/`) ofrece bloques racionales libres de `tanh` y de raíz cuadrada, atención latente (`LatentKVAttention`), bloques reversibles (`ReversibleDKDBlock`, `ReversibleDKDStack`), posiciones con `QRoPE`, `OrthogonalHub` y memoria de dos niveles (`TwoTierMemory`, `CausalMemoryTap`). El motor de datos integra `SequencePacker`, filtrado por entropía de Shannon, deduplicación MinHash LSH con XXH3-128, WAL, enmascarado de PII y checkpoints ping-pong `LMDL v2` de 256 bytes.

No se describe en la información disponible un modelo preentrenado con número de tokens, mezcla de datos ni fases de RLHF/DPO. La evaluación se define mediante la LSE-Methodology v2.0.0: Z3 SMT, paridad numérica, distribuido en tres niveles (`fake`/`gloo`/`nccl`) y comprobaciones de hash, kernel y datos. El repositorio expone API Python lazy-loaded compatible con builds free-threaded (`abi3t`) en Python 3.10 a 3.15t, y una CLI interactiva.

## Capacidades
- Entrenamiento de transformers con un optimizador personalizado de estado reducido (CLM de doble y único buffer) y variantes T1/T2.
- Ejecución con precisión baja bf16/fp16 y rounding estocástico, orientada a reducir VRAM en entrenamiento.
- Aceleración SIMD en CPU (AVX-512, AVX2, NEON) y kernels GPU opcionales con CubeCL y Triton AOT/JIT.
- Backends CUDA, ROCm y XPU.
- Entrenamiento distribuido con FSDP2, DTensor y HSDP.
- Capas neuronales racionales y componentes de memoria/atención listos para construir arquitecturas experimentales.
- Pipeline de datos: empaquetado de secuencias, filtrado por entropía, deduplicación, enmascarado de PII y recuperación de checkpoints.
- Marco de evaluación LSE con comprobaciones de paridad numérica, Z3 SMT y distribuido en tres niveles.
- Empaquetado Python y CLI (`luminamoon --help`, `lm.help()`).
- No se documentan capacidades de generación de texto, visión, audio, tool calling, agentes ni modo thinking, al no tratarse de un modelo generativo.

## Casos de uso
- Entrenamiento de LLM con GPU de memoria limitada: el modo Single-Buffer CLM (`buffer=1`) y las variantes T1/T2 reducen el estado del optimizador frente a AdamW estándar, permitiendo lotes mayores con el mismo presupuesto de VRAM.
- Ajuste fino distribuido en clúster: gracias a la sincronización FSDP2/DTensor/HSDP, el optimizador se integra en entrenamientos multi-GPU y multi-nodo con PyTorch.
- Investigación en cuantización: el rounding estocástico (MurmurHash3 y Weyl-Kronecker 3D) permite estudiar sesgo y convergencia en bf16/fp16 con paridad verificada por LSE-Methodology.
- Construcción de arquitecturas experimentales: los bloques `RaAttention`, `RaSwiGLU`, `RaMoE`, `LatentKVAttention` y `ReversibleDKDStack` sirven para prototipar transformers con menos operaciones no lineales costosas.
- Preparación de datasets de pretraining: el Data Engine realiza limpieza SIMD, filtrado por entropía, deduplicación MinHash LSH y enmascarado de PII antes del empaquetado en secuencias.
- Recuperación ante fallos en entrenamientos largos: los checkpoints ping-pong `LMDL v2` de 256 bytes y el WAL con XXH3-128 permiten reanudar sin corrupción de estado.
- Ejecución en hardware heterogéneo: CUDA, ROCm, XPU y CPU SIMD habilitan entrenamiento o prototipado en estaciones de trabajo sin GPU NVIDIA.
- Auditoría de reproducibilidad: la metodología LSE con Z3 SMT y comprobaciones de kernel/hash sirve para validar paridad numérica antes de desplegar cambios en producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no aplica de forma directa; el consumo depende del modelo entrenado. El optimizador declara modos de estado reducido (`buffer=1`, T1/T2) y soporte bf16/fp16 para minimizar memoria.
- GPU compatibles: cualquier GPU con soporte CUDA, ROCm o XPU; se menciona CubeCL como backend GPU opcional y kernels Triton precompilados.
- GPU de consumo: no se especifican modelos concretos (RTX 4090, A100, H100), aunque el soporte ROCm/XPU/CUDA permite cubrir targetas de consumo y profesionales.
- CPU: requiere AVX-512, AVX2 o NEON para los caminos SIMD; sin estas extensiones el rendimiento será inferior.
- Despliegue: distribución como paquete PyPI (`luminamoon`) con Python 3.10 a 3.15t, API lazy-loaded y CLI. No se listan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son servicios de entrenamiento.
- Latencia y throughput: no disponibles.
- Entorno distribuido: FSDP2, DTensor y HSDP sobre PyTorch; pruebas con backends `fake`, `gloo` y `nccl`.

## Comparativa con modelos similares
No es un modelo de lenguaje, por lo que la comparación se hace con optimizadores y librerías de entrenamiento.

| Herramienta | Tipo | Precisión baja / memoria | Backends | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LuminaV Optimizer (Loomy 2) | Optimizador + capas + data engine | bf16/fp16 con rounding estocástico; CLM de buffer único | CPU SIMD, CUDA, ROCm, XPU; Triton/CubeCL | Apache-2.0 | HF `cloverx-id/LuminaV-Optimizer`, PyPI `luminamoon` |
| AdamW (PyTorch) | Optimizador base | Estados fp32 por parámetro | Cualquiera soportado por PyTorch | BSD-3 | PyTorch estándar |
| bitsandbytes 8-bit Adam | Optimizador cuantizado | Estados en 8 bits | CUDA | MIT | PyPI `bitsandbytes` |
| DeepSpeed ZeRO / CPU offload | Distribución de estado | Offload a CPU/NVMe | CUDA, ROCm | Apache-2.0 | GitHub Microsoft |

La comparación detallada de rendimiento entre estas herramientas no está disponible en la información proporcionada.

## Limitaciones y advertencias
- No es un modelo generativo: no puede usarse para generar texto, código ni respuestas; su función es entrenar y preprocesar.
- Ausencia de benchmarks y de datos de convergencia frente a AdamW u otros optimizadores en la información disponible; el rendimiento real no está verificado públicamente.
- El proyecto se etiqueta como `research` y la pre-release figura como `v2.1.4rc1`: la API puede cambiar entre versiones menores.
- La etiqueta de idioma `en` se refiere a documentación y código; la metodología y documentación están en inglés.
- Requiere hardware con AVX-512/AVX2/NEON para el camino SIMD rápido; en CPU antiguas habrá degradación.
- Los kernels AOT son específicos de arquitectura GPU (266 binarios ELF64) y pueden no cubrir todas las combinaciones de target; el fallback es JIT.
- Puede haber riesgo de inestabilidad numérica al usar rounding estocástico y CLM de buffer único en tareas sensibles; se recomienda validar con LSE-Methodology antes de producir.
- Licencia Apache-2.0 permite uso comercial, pero no se ofrece garantía explícita ni soporte de mantenimiento a largo plazo.
- No se documentan sesgos, ya que no hay modelo entrenado; el riesgo recae sobre los datos que procese el Data Engine.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/cloverx-id/LuminaV-Optimizer
- DOI Zenodo: https://doi.org/10.5281/zenodo.23973325
- Paquete PyPI: https://pypi.org/project/luminamoon/
- Repositorio GitHub: https://github.com/cloverx-id/luminamoon
- Releases: https://github.com/cloverx-id/luminamoon/releases
- CI: https://github.com/cloverx-id/luminamoon/actions/workflows/ci.yml
- Documentación: https://cloverx-id.github.io/luminamoon/
- Método de evaluación (PDF): https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/eval/LSE_Methodology.pdf
- FAQ: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/docs/faq/README.md
- Licencia: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/LICENSE
- Guía del optimizador: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/optimizer/README.md
- Guía del Data Engine: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/data/README.md
- Guía de evaluación: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/eval/README.md
- Changelogs: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/changelogs/README.md
- Guía Ra-Family: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/docs/nn/README.md
- API Reference: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/docs/en/03_configuration_api.md
