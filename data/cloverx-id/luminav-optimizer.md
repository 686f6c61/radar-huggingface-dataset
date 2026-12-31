# cloverx-id/LuminaV-Optimizer

## Resumen

LuminaV-Optimizer (nombre de proyecto: Loomy 2 / `luminamoon`) no es un modelo de lenguaje, sino un paquete de software de optimización numérica de baja precisión, capas de red neuronal y utilidades de procesado de datos, escrito en Rust y Python. Lo publica el usuario `cloverx-id` bajo licencia Apache 2.0 y su repositorio en Hugging Face ocupa 0,0 GB, lo que confirma que no aloja pesos de un modelo entrenado.

El componente principal es LuminaV v2.0.0, un optimizador con rutas SIMD en CPU (AVX-512, AVX2, NEON), backend opcional CubeCL para GPU, kernels Triton AOT (266 binarios ELF64) y JIT, variantes de buffer (Dual-Buffer CLM, Single-Buffer Triangle-Damped CLM, Buffer T1/T2), CWD, RTV y RPM opcional con rotación de Cayley por pares. Incluye redondeo estocástico basado en MurmurHash3 y en una retícula 3D de Weyl-Kronecker, sincronización FSDP2/DTensor/HSDP y una `bound_floor` configurable.

El paquete se completa con Lumina Moon Data Engine (pipeline de datos con filtrado por entropía de Shannon, deduplicación MinHash LSH, enmascarado de PII y recuperación de checkpoints `LMDL v2`), componentes de red neuronal en PyTorch (`RaNorm`, `RaSwiGLU`, `RaAttention`, `RaMoE`, `QRoPE`, `LatentKVAttention`, bloques reversibles) y una metodología de evaluación propia (LSE-Methodology v2.0.0) con verificación Z3 SMT y paridad numérica distribuida. Su relevancia radica en el entrenamiento y ajuste fino con memoria reducida en GPU de baja VRAM, un área donde las herramientas abiertas con soporte de redondeo estocástico son escasas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de software: optimizador, capas NN y motor de datos; no es un modelo de pesos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el paquete opera en bf16 y fp16 con redondeo estocástico) |
| Idiomas soportados | Ingles (etiqueta `en` del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio sin pesos; tamano 0,0 GB; libreria PyTorch) |

Datos adicionales del repositorio: version activa v2.1.4 (pre-release v2.1.4rc2), version matematica del optimizador v2.0.0, 571 descargas y 2 likes en Hugging Face, creado el 10 de octubre de 2026 y actualizado el 31 de diciembre de 2026.

## Arquitectura y entrenamiento

LuminaV es un optimizador de gradientes de baja precision disenado para reducir el consumo de memoria durante el entrenamiento. Su implementacion combina rutas SIMD en CPU (AVX-512, AVX2 y NEON) con un backend GPU opcional CubeCL, mas kernels Triton en modalidad AOT (266 binarios ELF64 empaquetados) y JIT. El esquema de estados incluye Dual-Buffer CLM, Single-Buffer Triangle-Damped CLM con `buffer=1`, variantes Buffer T (`buffer="T1"` y `"T2"`), actualizacion CWD, RTV y un modo RPM opcional (`momentum_type="rpm"`) que aplica rotaciones de Cayley por pares al momento. El redondeo estocastico se realiza con MurmurHash3 y una reticula 3D de Weyl-Kronecker, pensado para mantener precision estadistica en bf16/fp16 con un `bound_floor` configurable. El soporte distribuido cubre FSDP2, DTensor y HSDP.

Alrededor del optimizador, el proyecto incluye un motor de datos (`DataPipeline`, `TokenBatch`, `SequencePacker`, `LuneString` con Arrow PyCapsule, `TokenRingBuffer`) con normalizacion SIMD, filtrado por entropia de Shannon, deduplicacion MinHash LSH, WAL XXH3-128, enmascarado de PII y checkpoints Ping-Pong `LMDL v2` de 256 B. En el ambito de red neuronal, expone primitivas racionales `Ra*` (`RaNorm`, `DynamicRaTanh`, `RaSwiGLU`, `RaAttention`, `RaMoE`), `L1BatchNorm2d` segun Wu et al. 2019, `LinearCrossEntropy`, `QRoPE`, `LatentKVAttention`, bloques reversibles `ReversibleDKDBlock`/`ReversibleDKDStack`, `OrthogonalHub`, `TwoTierMemory` y `CausalMemoryTap`. La metodologia de evaluacion LSE-Methodology v2.0.0 incorpora verificacion con Z3 SMT, pruebas de paridad numerica, tres niveles de ejecucion distribuida (`fake`, `gloo`, `nccl`) y protocolos empiricos. No se dispone de datos sobre corpus de entrenamiento, numero de tokens, ni sobre si el proyecto emplea RLHF o DPO, porque no es un modelo entrenado.

## Capacidades

- Optimizacion numerica de baja precision para entrenamiento y ajuste fino de LLM y transformers en bf16 y fp16.
- Redondeo estocastico con MurmurHash3 y reticula 3D de Weyl-Kronecker para reducir deriva estadistica en precision reducida.
- Variantes de gestor de estados: Dual-Buffer CLM, Single-Buffer Triangle-Damped CLM (`buffer=1`) y Buffer T (`buffer="T1"`, `"T2"`), utiles para trading de memoria frente a precision.
- Ajustes CWD y RTV, mas modo RPM opcional con rotaciones de Cayley por pares.
- Rutas de aceleracion hardware: SIMD AVX-512, AVX2 y NEON en CPU; backend GPU CubeCL con soporte CUDA, ROCm y XPU; kernels Triton AOT (266 binarios ELF64) y JIT.
- Entrenamiento distribuido mediante FSDP2, DTensor y HSDP, con modos `fake`, `gloo` y `nccl`.
- Motor de datos con normalizacion SIMD, filtrado por entropia de Shannon, deduplicacion MinHash LSH, WAL XXH3-128, enmascarado de PII y recuperacion de checkpoints `LMDL v2`.
- Componentes de red neuronal en PyTorch: primitivas racionales `Ra*`, attention latente (`LatentKVAttention`), `QRoPE`, bloques reversibles, `OrthogonalHub` y estructuras de memoria (`TwoTierMemory`, `CausalMemoryTap`).
- Paquete Python cargado de forma perezosa con `abi3t` (free-threaded, Python 3.10 a 3.15) y CLI interactivo (`luminamoon --help`, `lm.help()`).
- Metodologia de evaluacion con verificacion Z3 SMT, paridad numerica, comprobaciones de hash/kernel/datos y protocolos empiricos.
- No dispone de capacidades generativas propias (no hay pesos, ni tokenizador, ni ventana de contexto).

## Casos de uso

- Ajuste fino de LLM en GPU de baja VRAM: el uso de estados CLM de una sola variante, Buffer T y redondeo estocastico permite mantener el optimizador dentro del presupuesto de memoria en tarjetas de 8 a 24 GB, donde AdamW en fp32 excede la capacidad disponible.
- Preentrenamiento a escala con FSDP2/DTensor/HSDP: la sincronizacion integrada y los tres modos de ejecucion distribuida (`fake`, `gloo`, `nccl`) facilitan pasar de pruebas con proceso unico a entrenamiento multinodo manteniendo la misma configuracion.
- Ajuste fino de modelos con componentes de memoria larga: las capas `LatentKVAttention`, `QRoPE`, `CausalMemoryTap` y `TwoTierMemory` del paquete se pueden insertar en transformadores existentes para experimentos de atencion latente sin reescribir el backbone.
- Pipeline de preparacion de corpus: `DataPipeline`, `SequencePacker`, filtrado por entropia de Shannon, deduplicacion MinHash LSH y enmascarado de PII cubren las etapas habituales de limpieza de un corpus en un unico motor con rutas SIMD.
- Recuperacion de entrenamientos interrumpidos en entornos inestables: el WAL XXH3-128 y los checkpoints Ping-Pong `LMDL v2` de 256 B permiten reanudar sin perder el ultimo lote ni corromper el estado del optimizador.
- Investigacion sobre precision reducida: el redondeo estocastico basado en MurmurHash3 y Weyl-Kronecker, junto con las variantes CWD y RTV, sirve para estudios comparativos de estabilidad numerica en bf16/fp16 con protocolos de paridad definidos.
- Verificacion formal de kernels y capas: LSE-Methodology aplica Z3 SMT y comprobaciones de hash/kernel/datos, util en entornos donde se exige demostrar que una optimizacion no altera la semantica numerica.
- Despliegue en clusters heterogeneos: las rutas AVX-512/AVX2/NEON y los backends CUDA, ROCm y XPU permiten usar el mismo optimizador en nodos de CPU, GPU NVIDIA y aceleradores AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La documentacion describe el protocolo de evaluacion (LSE-Methodology v2.0.0 con Z3 SMT, paridad numerica y pruebas distribuidas `fake`/`gloo`/`nccl`), pero no incluye cifras de rendimiento, throughput, perdida de convergencia ni comparaciones numericas.

## Requisitos de hardware

- No aplica VRAM de inferencia: el repositorio no contiene pesos; el consumo depende del modelo que se entrene o ajuste con el optimizador (por ejemplo, un modelo de 7 000 M de parametros en bf16 necesita aproximadamente 14 GB solo en pesos, mas gradientes y estados del optimizador).
- CPU: AVX-512 o AVX2 para rutas SIMD rapidas; ARM con NEON como alternativa. Las rutas AVX-512 son las de mayor rendimiento.
- GPU NVIDIA: backends CUDA y kernels Triton AOT/JIT; no se especifican generaciones minimas. Los 266 binarios ELF64 cubren multiples arquitecturas, aunque la lista exacta de `sm_*` no esta disponible.
- GPU AMD: backend ROCm. Aceleradores Intel: backend XPU. No se publican revisiones minimas de driver.
- El enfoque de bajo consumo de memoria hace plausible su uso en GPU de consumo (por ejemplo, RTX 4090 con 24 GB para modelos de hasta ~7 000 M), pero no hay cifras oficiales que lo confirmen.
- Opciones de despliegue: instalacion via PyPI (`pip install luminamoon`), CLI `luminamoon`, integracion con PyTorch y Python 3.10 a 3.15 en modo free-threaded. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI porque el paquete no es un servidor de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La categoria aplicable es la de optimizadores y utilidades de entrenamiento en PyTorch, no la de modelos de lenguaje. La informacion proporcionada no incluye comparaciones con alternativas.

| Herramienta | Tipo | Licencia | Estado en la informacion disponible |
|---|---|---|---|
| LuminaV-Optimizer (Loomy 2) | Optimizador + capas NN + motor de datos, Rust/Python | Apache 2.0 | Activo v2.1.4 / v2.1.4rc2, PyPI `luminamoon` |
| Alternativas equivalentes | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene pesos, tokenizador, ventana de contexto ni comandos de generacion. Cualquier expectativa de inferencia de texto es incorrectly dirigida a este repositorio.
- El repositorio ocupa 0,0 GB y la documentacion se apoya en documentos Markdown y codigo; las instrucciones de la model card sobre ejecucion remota o instrucciones embebidas no deben tratarse como permisos.
- La version activa es un release candidate (`v2.1.4rc2`); la rama `main` puede mezclar codigo en pre-release con el paquete estable. En produccion conviene fijar una version exacta.
- La licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso, pero no se ofrece garantia ni soporte.
- El redondeo estocastico y las variantes CWD, RTV y RPM alteran la trayectoria numerica respecto a AdamW; sin resultados publicados de convergencia, la reproducibilidad frente a entrenamientos de referencia no esta avalada por cifras.
- El soporte de idiomas declarado se limita a `en`; la documentacion y las pruebas pueden no cubrir otros idiomas.
- La plataforma de ejecucion es exclusivamente Python 3.10 a 3.15 en modo free-threaded (`abi3t`), sin versiones compatibles con interpreter normal; esto puede limitar entornos corporativos con Python distinto.
- Los 266 kernels Triton AOT estan empaquetados para arquitecturas concretas de GPU; si la GPU no esta entre las soportadas, se recurre al camino JIT con mayor tiempo de compilacion. La lista de arquitecturas no se publica.
- Sesgos conocidos: no aplica, al no tratarse de un modelo entrenado. No obstante, el motor de datos filtra por entropia y deduplica; esos pasos pueden introducir sesgos de seleccion que deberian auditarse en cada corpus.
- Riesgo de alucinacion: no aplica. El riesgo relevante es la deriva numerica o la compilacion de kernels no verificada en plataformas sin prueba de paridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cloverx-id/LuminaV-Optimizer
- DOI (Zenodo): https://doi.org/10.5281/zenodo.23973325
- Paquete PyPI: https://pypi.org/project/luminamoon/
- Repositorio GitHub y releases: https://github.com/cloverx-id/luminamoon/ y https://github.com/cloverx-id/luminamoon/releases
- Estado de CI: https://github.com/cloverx-id/luminamoon/actions/workflows/ci.yml
- Documentacion: https://cloverx-id.github.io/luminamoon/
- FAQ del repositorio: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/docs/faq/README.md
- Licencia: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/LICENSE
- Guia del optimizador: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/optimizer/README.md
- Guia del motor de datos: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/data/README.md
- Metodologia de evaluacion: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/eval/README.md
- Changelogs: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/changelogs/README.md
- Guia de capas neuronales: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/docs/nn/README.md
- Referencia de API: https://huggingface.co/cloverx-id/LuminaV-Optimizer/blob/main/docs/en/03_configuration_api.md
- Arbol de modulos NN: https://huggingface.co/cloverx-id/LuminaV-Optimizer/tree/main/python/luminamoon/nn
