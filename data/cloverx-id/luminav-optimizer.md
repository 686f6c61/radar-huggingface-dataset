# cloverx-id/LuminaV-Optimizer

## Resumen

LuminaV-Optimizer (nombre de proyecto "Loomy 2", paquete `luminamoon`) no es un modelo de lenguaje con pesos publicados, sino un conjunto de software de codigo abierto para el desarrollo de modelos: un optimizador numerico de baja precision (LuminaV v2.0.0), una familia de capas neuronales racionales (Ra-Family) y un motor de datos de texto. Lo desarrollan Silver Moon y los contribuyentes de Lumina Moon bajo el identificador `cloverx-id` y se distribuye con licencia Apache 2.0 como repositorio de PyTorch en Hugging Face.

El componente central, LuminaV, es un optimizador sincronizado con kernels SIMD en CPU (AVX-512, AVX2, NEON) y backend GPU opcional sobre CubeCL y Triton, con soporte de redondeo estocastico y modos de bajo consumo de memoria. El repositorio incluye ademas utilidades de preprocesado de datos (empaquetado de secuencias, filtrado por entropia, deduplicacion MinHash LSH) y una metodologia de evaluacion formalizada (LSE-Methodology v2.0.0).

Su relevancia ahora es la de una alternativa nicho para entrenamiento e investigacion de bajo consumo de VRAM: combina variantes de optimizacion (CLM de doble buffer y triangulo amortiguado, CWD, RTV, RPM) con primitivas de red racionales libres de `tanh` y de raiz cuadrada. Al ser infraestructura y no un modelo preentrenado, no ofrece pesos, contexto, tokenizador ni benchmarks de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal con pesos; es un optimizador y una biblioteca de capas (Ra-Family) para modelos transformer y MoE |
| Parametros totales | no disponible (el repositorio pesa 0.0 GB; no contiene checkpoints) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No es un modelo cuantizable; el entrenamiento e inferencia asociados trabajan con bf16 y fp16 y redondeo estocastico de baja precision |
| Idiomas soportados | Ingles (etiqueta de idioma del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | No contiene pesos; codigo PyTorch y Rust, con artefactos Triton AOT (266 binarios ELF64 GPU) y kernels JIT |

## Arquitectura y entrenamiento

El componente principal, LuminaV Optimizer v2.1.1 (matematica v2.0.0), implementa optimizacion en baja precision con varios esquemas: CLM de doble buffer, CLM de triangulo amortiguado con un unico buffer (`buffer=1`), la familia Triangle (`buffer="T1"`, `"T2"`), CWD, RTV y un RPM opcional con rotacion de Cayley por pares (`momentum_type="rpm"`), ademas de un `bound_floor` configurable. La aceleracion combina SIMD en CPU (AVX-512, AVX2, NEON) con un backend GPU opcional mediante CubeCL y kernels Triton compilados AOT y JIT. El redondeo estocastico usa una variante de MurmurHash3 junto con una construccion Weyl-Kronecker 3D, y el optimizador incluye sincronizacion FSDP2, DTensor y HSDP.

Complementariamente, la Ra-Family describe capas neuronales racionales sin `tanh` ni raiz cuadrada (`RaNorm`, `RaBatchNorm2d`, `DynamicRaTanh`, `RaSwiGLU`, `RaAttention`, `LinearCrossEntropy`, `RaMoE`) y modulos de memoria y posicion como `QRoPE`, `LatentKVAttention`, `ReversibleDKDBlock`, `OrthogonalHub` y `TwoTierMemory`. El motor de datos (`data/`) aporta `DataPipeline`, `TokenBatch`, `SequencePacker`, normalizacion SIMD, `StringTensor`, filtrado por entropia de Shannon, deduplicacion XXH3-128 y MinHash LSH, enmascarado de PII y recuperacion de checkpoints con `LMDL v2`. La metodologia LSE incluye verificacion con Z3 SMT, paridad numerica y pruebas distribuidas en tres niveles (`fake`, `gloo`, `nccl`). No se informa de datos de entrenamiento, numero de tokens ni procesos de RLHF o DPO, porque no hay un modelo entrenado asociado.

## Capacidades

- Entrenamiento y ajuste fino de transformers y modelos MoE con optimizacion en bf16 y fp16 y redondeo estocastico.
- Reduccion del consumo de memoria de estado del optimizador mediante los modos CLM de uno y dos buffers.
- Aceleracion CPU con SIMD (AVX-512, AVX2, NEON) y GPU con CubeCL y Triton (kernels AOT, 266 binarios ELF64, y JIT).
- Entrenamiento distribuido con FSDP2, DTensor y HSDP.
- Capas racionales alternativas a `tanh`, SiLU basado en SwiGLU (`RaSwiGLU`) y atencion (`RaAttention`, `LatentKVAttention`).
- Modulos de bloques reversibles (`ReversibleDKDBlock`, `ReversibleDKDStack`) y memoria de dos niveles (`TwoTierMemory`, `CausalMemoryTap`).
- Preprocesado de corpus: empaquetado de secuencias, filtrado por entropia de Shannon, deduplicacion MinHash LSH y XXH3-128, enmascarado de PII.
- API en Python 3.10 a 3.15 (free-threaded, ABI `abi3t`) con CLI interactiva (`luminamoon --help`, `lm.help()`).
- Verificacion formal y numerica de la metodologia LSE con Z3 SMT y pruebas distribuidas.
- No es una biblioteca de inferencia general: no implementa tool calling, agentes ni generacion de texto por si misma.

## Casos de uso

- Entrenamiento de LLM en GPU de consumo con VRAM limitada: los modos CLM de uno y dos buffers reducen el estado del optimizador frente a AdamW en fp32, permitiendo entrenar modelos medianos en tarjetas de 24 GB con mezclas de bf16 y fp16.
- Investigacion en cuantizacion y precision reducida: el redondeo estocastico MurmurHash3 y Weyl-Kronecker permite estudiar el impacto del redondeo en la convergencia sin implementarlo desde cero.
- Ajuste fino distribuido con FSDP2 o HSDP: el optimizador se integra con las primitivas de sincronizacion de PyTorch, lo que facilita el escalado a varios nodos con NCCL.
- Experimentacion con arquitecturas alternativas: `RaAttention`, `RaSwiGLU` y `RaMoE` permiten sustituir capas estandar y medir la paridad y el rendimiento con la metodologia LSE.
- Construccion de pipelines de datos a gran escala: `DataPipeline`, `SequencePacker` y la deduplicacion MinHash LSH eliminan duplicados y documentos de baja entropia antes del entrenamiento, con WAL para recuperacion.
- Auditoria de convergencia y reproducibilidad: las pruebas con Z3 SMT y de paridad numerica sirven como bateria de validacion en CI antes de desplegar cambios del optimizador.
- Prototipado de capas con memoria externa: `TwoTierMemory` y `CausalMemoryTap` permiten experimentar con memoria de dos niveles en modelos causales sin escribir el mecanismo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La metodologia LSE-Methodology se describe como marco de evaluacion (paridad numerica, Z3 SMT, pruebas distribuidas) pero no se acompañan cifras comparativas de entrenamiento o inferencia.

## Requisitos de hardware

- No aplica VRAM de modelo, ya que el repositorio no contiene pesos. El consumo depende del modelo que se entrene o ajuste con estas herramientas.
- CPU: aprovecha AVX-512 o AVX2 en x86 y NEON en ARM; sin estas extensiones el rendimiento de los kernels SIMD es menor.
- GPU: backend CUDA y ROCm via CubeCL; tambien XPU (Intel) segun las etiquetas del repositorio. Los kernels Triton AOT se compilan para ELF64.
- Caben en GPU de consumo: las herramientas son agnosticas al modelo, de modo que el limite real lo marca el transformer entrenado y el modo CLM elegido.
- Despliegue: integracion directa en PyTorch (`import luminamoon`), con modulo `experimental` opcional; no es compatible con vLLM, llama.cpp, Ollama ni TGI por no ser un formato de inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Herramienta | Tipo | Estado de memoria del optimizador | Licencia | Disponibilidad |
|---|---|---|---|---|
| LuminaV-Optimizer | Optimizador y capas | CLM de uno o dos buffers; redondeo estocastico | Apache 2.0 | PyPI (`luminamoon`), GitHub y Hugging Face |
| AdamW (PyTorch) | Optimizador | Estados en fp32, dos momentos | BSD-3 | Incluido en PyTorch |
| Adafactor | Optimizador | Factorizado, aprox. dos momentos reducidos | Apache 2.0 | PyTorch y bibliotecas externas |
| bitsandbytes 8-bit Adam | Optimizador | Cuantizacion de estados a 8 bits | Apache 2.0 | PyPI |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no incluye pesos, tokenizador ni ventana de contexto; cualquier evaluacion debe hacerse con el modelo que use estas herramientas.
- El desarrollo esta etiquetado como pre-release en el repositorio de GitHub; la API puede cambiar entre versiones de software (v1.0.0 a v2.1.1) y de la matematica del optimizador (v1.0.0 a v2.0.0).
- No se publican datos de convergencia ni comparativas numericas frente a AdamW o Adafactor, lo que impide verificar las mejoras declaradas.
- Requiere kernels nativos y CODE de Rust y Triton; el rendimiento en CPU depende de AVX-512 o AVX2 y el backend GPU de CubeCL, con matriz de compatibilidad limitada a las plataformas documentadas.
- La documentacion por componentes existe en varios idiomas, pero las etiquetas de idioma del repositorio se limitan al ingles.
- La licencia Apache 2.0 permite uso comercial, pero no hay soporte formal ni garantias de estabilidad asociadas a esta pre-release.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cloverx-id/LuminaV-Optimizer
- DOI (Zenodo): https://doi.org/10.5281/zenodo.23973325
- Paquete PyPI: https://pypi.org/project/luminamoon/
- Repositorio GitHub: https://github.com/cloverx-id/luminamoon
- Releases: https://github.com/cloverx-id/luminamoon/releases
- Documentacion: https://cloverx-id.github.io/luminamoon/
- PDF de metodologia de evaluacion: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/eval/LSE_Methodology.pdf
- FAQ: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/docs/faq/README.md
- Guia del optimizador: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/optimizer/README.md
- Guia del motor de datos: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/data/README.md
- Guia de la Ra-Family: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/docs/nn/README.md
- Referencia de API: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/docs/en/03_configuration_api.md
