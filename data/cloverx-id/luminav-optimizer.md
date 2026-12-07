# cloverx-id/LuminaV-Optimizer

## Resumen

LuminaV-Optimizer (distribuido bajo el nombre de proyecto "Loomy 2" / paquete `luminamoon`) no es un modelo de lenguaje, sino una librería de optimización numérica de baja precisión, capas de red neuronal de tipo racional y utilidades de preprocesado de texto para entrenamiento, desarrollada por Silver Moon (@cloverxion) y la comunidad de Lumina Moon (@cloverx-id). El repositorio de Hugging Face actúa como punto de distribución de la documentación, binarios y artefactos del paquete, que se publica principalmente vía PyPI como `luminamoon`.

El componente central es el optimizador LuminaV v2.0.0, escrito en Rust y Python, con kernels SIMD de CPU (AVX-512/AVX2/NEON), backend opcional CubeCL para GPU, kernels Triton AOT (182 binarios ELF64) y JIT, y soporte de sincronización FSDP2/DTensor/HSDP. Incluye además la familia de capas "Ra" (RaNorm, RaSwiGLU, RaAttention, RaMoE, entre otras) y un motor de datos con empaquetado de secuencias, filtrado por entropía de Shannon y deduplicación MinHash LSH.

Es relevante para investigadores e ingenieros que entrenan transformers con restricciones de VRAM, ya que propone reducción de memoria mediante redondeo estocástico (MurmurHash3 + Weyl-Kronecker 3D) y variantes de momentum como RPM con rotación de Cayley por pares. No obstante, conviene subrayar que se trata de software de investigación en fase temprana (550 descargas, 2 likes en el momento de la consulta), no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (librería de optimización y capas, no modelo generativo). Componentes: optimizador LuminaV, capas Ra-Family, motor de datos |
| Parametros totales | No disponible (no es un modelo con pesos publicados) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica como modelo; el optimizador opera en bf16/fp16 de baja precisión con redondeo estocástico |
| Idiomas soportados | Inglés (documentación y etiquetas); el código es agnóstico al idioma del corpus |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (repo de 0.0 GB; distribución vía PyPI, no pesos safetensors/GGUF) |

## Arquitectura y entrenamiento

El optimizador LuminaV se implementa en Rust con aceleración SIMD (AVX-512, AVX2, NEON) y expone una API en Python a través de un namespace de carga diferida compatible con builds free-threaded (`abi3t`). Incorpora un backend GPU opcional basado en CubeCL, además de kernels Triton compilados AOT (182 binarios ELF64) y JIT. Entre sus innovaciones destacan la "Triangle Family" (`buffer="T1"`, `"T2"`), los mecanismos CWD y RTV, el modo opcional RPM (`momentum_type="rpm"`) con rotación de Cayley por pares, un `bound_floor` configurable y redondeo estocástico mediante MurmurHash3 combinado con una secuencia de Weyl-Kronecker en 3D. Soporta sincronización distribuida FSDP2/DTensor/HSDP.

La familia de capas Ra (RaNorm, RaBatchNorm2d, DynamicRaTanh, RaSwiGLU, RaAttention, LinearCrossEntropy, RaMoE) se describe como "rational, tanh-free y square-root-free", es decir, evita funciones trigonométricas hiperbólicas y raíces cuadradas en las activaciones para reducir coste computacional. Se complementa con módulos de posición y memoria como QRoPE, LatentKVAttention, ReversibleDKDBlock/Stack, OrthogonalHub, TwoTierMemory y CausalMemoryTap. El motor de datos incluye DataPipeline, TokenBatch, SequencePacker, StringTensor (Arrow PyCapsule + buffers GPU), filtrado por entropía de Shannon, WAL XXH3-128, deduplicación MinHash LSH, enmascarado de PII y checkpointing Ping-Pong `LMDL v2` de 256 bytes. No se proporcionan datos sobre volúmenes de entrenamiento, composición del corpus ni etapas de RLHF/DPO, dado que no es un modelo entrenado.

## Capacidades

- Optimización de entrenamiento de redes neuronales con estados de baja precisión y redondeo estocástico para preservar la precisión numérica.
- Capas racionales sin `tanh` ni raíces cuadradas (RaNorm, RaSwiGLU, RaAttention, RaMoE) para reducir operaciones costosas.
- Atención con memoria latente (LatentKVAttention) y bloques reversibles (ReversibleDKDBlock) orientados a ahorro de VRAM.
- Codificación posicional QRoPE y módulos de memoria en dos niveles (TwoTierMemory) con captura causal (CausalMemoryTap).
- Entrenamiento distribuido con FSDP2, DTensor y HSDP, más backend de paridad en `fake`, `gloo` y `nccl`.
- Preprocesado de datos: empaquetado de secuencias, filtrado por entropía, deduplicación MinHash LSH y enmascarado de PII.
- Soporte de kernels en CPU (AVX-512/AVX2/NEON) y GPU (CubeCL, Triton AOT/JIT) para CUDA, ROCm y XPU.
- Metodología de evaluación LSE que incluye verificación con Z3 SMT, paridad numérica y checks de hashes y kernels.
- No incluye generación de texto, visión, audio, tool calling ni razonamiento de agentes: no es un modelo generativo.

## Casos de uso

- Entrenamiento de transformers con VRAM limitada: el optimizador reduce el estado del optimizador mediante bf16/fp16 y redondeo estocástico, lo que permite ajustar modelos mayores en una GPU concreta sin cambiar el código del modelo.
- Fine-tuning distribuido multi-GPU: la integración con FSDP2/DTensor/HSDP permite escalar el entrenamiento entre nodos manteniendo la sincronización de estados del optimizador.
- Investigación en dinámica de optimizadores: los modos RPM con rotación de Cayley y las variantes Triangle Family (T1/T2) permiten experimentar con geometrías de actualización alternativas frente a AdamW.
- Sustitución de capas en arquitecturas experimentales: RaSwiGLU o RaAttention pueden reemplazar capas estándar para medir el impacto de eliminar `tanh` y raíces cuadradas en el coste por paso.
- Construcción de pipelines de datos para preentrenamiento: DataPipeline, SequencePacker y la deduplicación MinHash LSH sirven para preparar corpus a gran escala con control de entropía y enmascarado de PII.
- Recuperación ante fallos en entrenamientos largos: el checkpointing Ping-Pong `LMDL v2` y el WAL XXH3-128 permiten reanudar jobs tras interrupciones con verificación de integridad.
- Evaluación de reproducibilidad numérica: la metodología LSE con Z3 SMT y paridad numérica es útil para validar que una implementación de kernels (CPU/GPU) produce resultados equivalentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una metodología de evaluación propia (LSE-Methodology v2.0.0) con protocolos empíricos, pero no incluye cifras de rendimiento, throughput ni comparativas numéricas en la información proporcionada.

## Requisitos de hardware

- Al no ser un modelo con pesos, no aplica una estimación de VRAM por cuantización; el consumo depende del modelo que se entrene con el optimizador.
- CPU: requiere soporte AVX-512, AVX2 o NEON para aprovechar los kernels SIMD de Rust.
- GPU: soporte CUDA, ROCm y XPU a través de CubeCL y Triton; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentación disponible.
- Despliegue: instalación vía PyPI (`pip install luminamoon`), con CLI `luminamoon --help`; no se distribuye como servicio de inferencia (vLLM, llama.cpp, Ollama o TGI no aplican).
- Latencia y throughput: no disponible.
- Python: versiones 3.10 hasta 3.15 free-threaded según los badges de la model card.

## Comparativa con modelos similares

| Criterio | LuminaV-Optimizer | AdamW (PyTorch) | bitsandbytes 8-bit | Lion (Lucile) |
|---|---|---|---|---|
| Categoría | Optimizador + capas + motor de datos | Optimizador estándar | Optimizador de baja precisión | Optimizador |
| Precisión de estados | bf16/fp16 con redondeo estocástico | fp32 | 8-bit | fp32 |
| Backend | Rust SIMD + CubeCL + Triton | Python/CUDA | CUDA | Python |
| Licencia | Apache-2.0 | BSD-3 | MIT | Apache-2.0 |
| Madurez | Investigación temprana (550 descargas) | Producción | Producción | Investigación |
| Distribuido | FSDP2/DTensor/HSDP | Nativo PyTorch | Parcial | Nativo PyTorch |

La comparación es orientativa: no se dispone de cifras de rendimiento del optimizador frente a estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Proyecto en fase temprana: 550 descargas y 2 likes indican adopción muy limitada; la API puede cambiar entre versiones (v1.0.0 a v2.0.0 en pocos meses).
- El redondeo estocástico y las variantes RPM/Triangle Family son propuestas de investigación sin validación independiente publicada en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero no hay garantías de estabilidad ni soporte.
- La documentación está en inglés y el proyecto declara únicamente ese idioma.
- Posible riesgo de errores numéricos sutiles al combinar kernels SIMD, Triton AOT y CubeCL; la propia metodología LSE incluye paridad numérica precisamente por este motivo.
- El repositorio pesa 0.0 GB: los artefactos reales se distribuyen vía PyPI y GitHub, no como pesos descargables desde Hugging Face.
- No hay evidencia publicada de entrenamientos a gran escala realizados con este optimizador.

## Enlaces

- Hugging Face: https://huggingface.co/cloverx-id/LuminaV-Optimizer
- PyPI: https://pypi.org/project/luminamoon/
- GitHub: https://github.com/cloverx-id/luminamoon
- Releases: https://github.com/cloverx-id/luminamoon/releases
- CI: https://github.com/cloverx-id/luminamoon/actions/workflows/ci.yml
- Documentación: https://cloverx-id.github.io/luminamoon/
- DOI (Zenodo): https://doi.org/10.5281/zenodo.23973325
- Metodología de evaluación (PDF): https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/eval/LSE_Methodology.pdf
- FAQ: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/docs/faq/README.md
- Guía del optimizador: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/optimizer/README.md
- Guía del motor de datos: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/data/README.md
- Guía de la familia Ra: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/docs/nn/README.md
- Referencia de API: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/docs/en/03_configuration_api.md
- Changelogs: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/changelogs/README.md
- Referencias teóricas: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/references/README.md
- Licencia: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/LICENSE
