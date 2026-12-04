# cloverx-id/LuminaV-Optimizer

## Resumen

LuminaV-Optimizer (publicado bajo el nombre de proyecto "Loomy" / `luminamoon`) no es un modelo de lenguaje, sino un paquete de software de optimización numérica de baja precisión, capas neuronales racionales y utilidades de preprocesamiento de datos, desarrollado por Silver Moon (@cloverxion) y los contribuidores de Lumina Moon (@cloverx-id). El repositorio de Hugging Face actúa como punto de distribución del proyecto, que se publica principalmente como paquete de Python en PyPI y como código fuente en GitHub.

El componente central es LuminaV Optimizer v2.0.0 (release candidate rc3), un optimizador para entrenamiento de redes neuronales con backend SIMD en CPU (AVX-512, AVX2, NEON), backend opcional GPU mediante CubeCL y kernels Triton (182 binarios ELF64 compilados AOT más JIT). Incluye innovaciones como la "Triangle Family" (`buffer="T1"` y `"T2"`), CWD, RTV, un modo opt-in RPM con rotación de Cayley por pares, `bound_floor` configurable, sincronización FSDP2/DTensor/HSDP y redondeo estocástico basado en MurmurHash3 y Weyl-Kronecker 3D.

El paquete se completa con la familia de capas Ra (RaNorm, RaBatchNorm2d, DynamicRaTanh, RaSwiGLU, RaAttention, LinearCrossEntropy, RaMoE), un motor de datos con filtrado por entropía de Shannon, deduplicación MinHash LSH y enmascarado de PII, y una metodología de evaluación (LSE) que emplea Z3 SMT y comprobaciones de paridad numérica. Es relevante para investigadores que entrenan transformers con restricciones de VRAM y necesitan optimizadores eficientes en memoria con precisión reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (optimizador y librería de capas neuronales, no un modelo de lenguaje) |
| Parametros totales | No disponible (no es un modelo con pesos publicados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica; el paquete opera en bf16, fp16 y baja precisión con redondeo estocástico |
| Idiomas soportados | Inglés (documentación y etiquetas del repo) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (el repo no contiene pesos de modelo; tamaño del repo 0.0 GB) |

## Arquitectura y entrenamiento

El componente principal, LuminaV Optimizer, es un algoritmo de optimización para entrenamiento de redes neuronales profundas. Su implementación combina Rust y Python: el núcleo numérico usa SIMD en CPU (AVX-512, AVX2 y NEON), con un backend GPU opcional basado en CubeCL y kernels Triton que se distribuyen como 182 binarios ELF64 compilados AOT junto con variantes JIT. Incorpora la Triangle Family (`buffer="T1"`, `"T2"`), CWD, RTV, un modo RPM opt-in (`momentum_type="rpm"`) que aplica rotación de Cayley por pares, un `bound_floor` configurable y sincronización distribuida mediante FSDP2, DTensor y HSDP.

El redondeo estocástico se implementa con MurmurHash3 combinado con una construcción Weyl-Kronecker 3D, orientado a mantener estabilidad numérica en bf16/fp16 y reducir el consumo de VRAM. La familia de capas Ra (en `python/luminamoon/nn/`) ofrece alternativas racionales libres de `tanh` y de raíz cuadrada: RaNorm, RaBatchNorm2d, DynamicRaTanh, RaSwiGLU, RaAttention, LinearCrossEntropy y RaMoE, además de módulos de posición y memoria como QRoPE, LatentKVAttention, ReversibleDKDBlock, ReversibleDKDStack, OrthogonalHub, TwoTierMemory y CausalMemoryTap. El motor de datos incluye `DataPipeline`, `TokenBatch`, `SequencePacker`, normalización SIMD, `StringTensor` con Arrow PyCapsule y buffers GPU, filtrado por entropía de Shannon, deduplicación XXH3-128 WAL y MinHash LSH, enmascarado de PII, `TokenRingBuffer` y recuperación de checkpoints Ping-Pong de 256 B en formato LMDL v2. No se especifican en la información disponible el volumen de tokens ni la composición de datasets de entrenamiento, ya que el paquete no es un modelo preentrenado.

## Capacidades

- Optimización de entrenamiento de transformers y otras redes con bajo consumo de VRAM mediante precisión reducida y redondeo estocástico.
- Backend SIMD en CPU con soporte AVX-512, AVX2 y NEON, y backend GPU opcional vía CubeCL.
- Kernels Triton AOT (182 binarios ELF64) y JIT para aceleración en GPU.
- Entrenamiento distribuido con FSDP2, DTensor y HSDP.
- Capas neuronales racionales sin `tanh` ni raíz cuadrada (RaNorm, RaSwiGLU, RaAttention, RaMoE, entre otras).
- Módulos de atención y memoria: QRoPE, LatentKVAttention, bloques reversibles y memoria de dos niveles.
- Motor de datos con filtrado por entropía de Shannon, deduplicación MinHash LSH y enmascarado de PII.
- Recuperación de checkpoints tolerante a fallos (Ping-Pong LMDL v2).
- Metodología de evaluación LSE con verificación formal Z3 SMT y comprobaciones de paridad numérica.
- CLI interactiva (`luminamoon --help`, `lm.help()`) y API de Python namespace con carga diferida.
- No soporta tool calling, agentes ni generación de texto: no es un modelo generativo.

## Casos de uso

- Entrenamiento de LLM con VRAM limitada: el optimizador en bf16/fp16 con redondeo estocástico permite reducir el estado del optimizador y entrenar modelos mayores en la misma GPU, usando el backend SIMD en CPU o los kernels Triton en GPU.
- Ajuste fino distribuido multi-GPU: la integración con FSDP2, DTensor y HSDP permite escalar el entrenamiento en clústeres sin reescribir el bucle de optimización.
- Preprocesamiento de corpus para preentrenamiento: el motor de datos aplica filtrado por entropía de Shannon, deduplicación MinHash LSH y enmascarado de PII antes de tokenizar, lo que reduce ruido y riesgo legal en el dataset.
- Empaquetado eficiente de secuencias: `SequencePacker` y `TokenBatch` permiten construir lotes sin relleno, mejorando la utilización de la GPU en entrenamientos con contexto variable.
- Investigación en arquitecturas alternativas: las capas Ra (RaAttention, RaMoE, RaSwiGLU) permiten experimentar con bloques sin `tanh` ni raíz cuadrada en lugar de las variantes estándar.
- Recuperación ante fallos en entrenamientos largos: el checkpoint Ping-Pong LMDL v2 de 256 B permite reanudar jobs interrumpidos con bajo coste de almacenamiento.
- Validación de implementaciones numéricas: la metodología LSE con Z3 SMT y comprobaciones de paridad permite verificar que los kernels CPU/GPU producen resultados equivalentes antes de desplegar en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no es un modelo de inferencia). Para entrenamiento, el consumo depende del modelo y del lote; el optimizador está diseñado para reducir el estado en memoria mediante bf16/fp16 y redondeo estocástico.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el paquete declara soporte para CUDA, ROCm y XPU.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el modo de bajo VRAM sugiere que está pensado para entornos con memoria limitada, pero no se detallan modelos concretos.
- Opciones de despliegue: paquete de Python (`pip install luminamoon`), CLI `luminamoon`, backend CubeCL y kernels Triton. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de inferencia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Herramienta | Tipo | Precisión baja | Backend GPU | Licencia | Distribución |
|---|---|---|---|---|---|
| LuminaV Optimizer (Loomy) | Optimizador + capas + datos | bf16/fp16 con redondeo estocástico | CubeCL, Triton | Apache-2.0 | PyPI, GitHub, Hugging Face |
| PyTorch AdamW | Optimizador estándar | fp32/bf16 | Nativo | BSD-3 | PyTorch |
| bitsandbytes 8-bit | Optimizador cuantizado | 8-bit | CUDA | MIT | PyPI |
| DeepSpeed ZeRO | Optimizador distribuido | fp16/bf16 | CUDA | Apache-2.0 | PyPI |

La comparación con AdamW, bitsandbytes y DeepSpeed se ofrece como referencia de categoría; no se dispone de datos de rendimiento comparativo publicados en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Versión en release candidate (v2.0.0rc3): la API puede cambiar antes de la versión estable.
- Documentación y etiquetas únicamente en inglés.
- El repositorio de Hugging Face no contiene pesos (tamaño 0.0 GB); el paquete se obtiene vía PyPI o GitHub.
- El soporte de GPU depende de CubeCL y Triton; no se detallan versiones mínimas de CUDA, ROCm ni XPU en la información disponible.
- El modo RPM y otros componentes opt-in añaden complejidad matemática y deben validarse con la metodología LSE antes de usarse en producción.
- Riesgo de regresiones numéricas al combinar redondeo estocástico con precisión reducida; se recomienda verificar paridad con las herramientas de evaluación incluidas.
- Licencia Apache-2.0: permite uso comercial, pero requiere conservar avisos de copyright y atribución.

## Enlaces

- Hugging Face: https://huggingface.co/cloverx-id/LuminaV-Optimizer
- PyPI: https://pypi.org/project/luminamoon/
- GitHub: https://github.com/cloverx-id/luminamoon
- Releases: https://github.com/cloverx-id/luminamoon/releases
- Documentación: https://cloverx-id.github.io/luminamoon/
- DOI (Zenodo): https://doi.org/10.5281/zenodo.23973325
- Guía del optimizador: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/optimizer/README.md
- Guía del motor de datos: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/data/README.md
- Metodología LSE: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/eval/README.md
- Guía de la familia Ra: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/docs/nn/README.md
- Referencias teóricas: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/references/README.md
- Changelogs: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/changelogs/README.md
- FAQ: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/docs/faq/README.md
