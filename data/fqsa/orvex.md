# FQsa/orvex

## Resumen

Orvex no es un modelo de lenguaje en el sentido habitual, sino un compilador de tensores y motor de entrenamiento en C++20/C11 desarrollado por el usuario FQsa y publicado en Hugging Face bajo el identificador `FQsa/orvex`. Su propuesta es actuar como una alternativa ligera y agnóstica de proveedor a PyTorch, Triton y las pilas propietarias de CUDA, ofreciendo un runtime multi-backend (Metal, CUDA, ROCm HIP y WebGPU) con generación de kernels fusionados a partir de una única representación intermedia.

El repositorio incluye un motor de entrenamiento para transformadores causales con FlashAttention nativo, cross-entropy fusionada, un optimizador propio denominado Orvex-SCNO y un kernel GEMM INT4 con descompresión en registro que permite entrenar modelos de hasta 4.000 millones de parámetros en memoria unificada reducida. El autor publica benchmarks verificados en un Apple M4 con 16 GB de memoria unificada, con mejoras de entre el 44 % y el 82 % en consumo de RAM frente a PyTorch 2.13 MPS.

Es relevante ahora porque propone una vía de entrenamiento y ajuste fino de bajo consumo en hardware de consumo, un área donde las pilas convencionales tienen dificultades para evitar el desbordamiento de memoria. La ficha describe el proyecto tal como aparece en su model card; el repositorio no contiene pesos de modelo descargables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal: compilador de tensores y runtime de computo en C++20/C11 con motor de entrenamiento para transformers causales |
| Parametros totales | No disponible (el proyecto no publica pesos; los benchmarks mencionan configuraciones de 503M y 4.01B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (los benchmarks usan secuencias de 256, 512 y 1024 tokens) |
| Tipos de cuantizacion | INT4 con grupos de 64 y descompresion en registro (4,25 bits por peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (el entrenamiento guarda adaptadores en formato `.orvex`) |

## Arquitectura y entrenamiento

Orvex se organiza en torno a una representación intermedia de grafo algebraico con e-graphs (`include/orvex/graph.hpp`, `src/graph.cpp`), un DAG con hash-consing y reescritura vertical que fusiona operaciones elementwise en microsegundos sin sobrecarga de Python. Desde esa única IR se emiten kernels fusionados para Metal Shading Language con JIT en vivo, NVIDIA CUDA, AMD ROCm HIP y WebGPU WGSL.

El motor de entrenamiento incorpora FlashAttention causal nativo con softmax en línea (pasada forward y backward de `dQ/dK/dV`), cross-entropy fusionada numéricamente estable tanto en GPU Metal 4 como en CPU ARM64, y una arena de memoria unificada sin copias con asignador de slabs alineados a páginas de 16 KB, restauración de checkpoints en O(1) y cero asignaciones de heap dentro de los bucles de entrenamiento. El optimizador Orvex-SCNO combina doble momentum EMA a dos escalas temporales, ortogonalización de Newton-Schulz quíntica en 5 pasos sobre matrices 2D y compuerta direccional cautelosa. El kernel GEMM INT4 con grupos de 64 y descompresión en registro permite QLoRA y RL sobre modelos de 4.000 millones de parámetros en aproximadamente 2,2 GB de memoria unificada.

La model card no detalla volúmenes de datos de entrenamiento, composición de datasets ni si el motor aplica RLHF o DPO; únicamente menciona un modo de entrenamiento RL/GRPO en los benchmarks.

## Capacidades

- Entrenamiento de transformadores causales: preentrenamiento continuado, ajuste fino con LoRA y RL con GRPO.
- Generación de kernels fusionados para Metal, CUDA, ROCm HIP y WebGPU WGSL desde una única IR.
- Reescritura de grafos con e-graphs y fusión vertical de operaciones elementwise.
- FlashAttention causal con backward completo (`dQ/dK/dV`) y cross-entropy fusionada.
- Cuantización INT4 con grupos de 64 y descompresión en registro para reducir la huella de memoria.
- Optimizador Orvex-SCNO con ortogonalización de Newton-Schulz y doble EMA.
- Arena de memoria sin copias con restauración de checkpoints en O(1).
- SDK de Python instalable mediante `pip install -e .` con utilidades como `orvex.device_name()`.
- No se documentan capacidades de generación de texto, visión, audio, tool calling ni agentes, porque el proyecto no distribuye un modelo entrenado.

## Casos de uso

- Ajuste fino con LoRA en portátiles de consumo: el kernel INT4 con grupos de 64 permite entrenar adaptadores sobre modelos de 4.000 millones de parámetros en unos 2,2 GB de memoria unificada, lo que hace viable el ajuste fino en un portátil de 16 GB donde PyTorch MPS agota la memoria.
- Preentrenamiento continuado de modelos de ~500M: los benchmarks del autor muestran 623 ms por paso con 3,31 GB frente a 629 ms y 5,86 GB de PyTorch 2.13 MPS, útil para experimentos de investigación con presupuesto de memoria limitado.
- Entrenamiento por refuerzo con GRPO: el modo RL del motor registra 645 ms por paso y 1,98 GB para un modelo de 503M, adecuado para prototipos de ajuste por preferencias en hardware de consumo.
- Desarrollo de kernels portables: al emitir desde una única IR a Metal, CUDA, ROCm y WGSL, un equipo puede mantener un solo código de operador y desplegarlo en Apple Silicon, NVIDIA, AMD y navegador sin reescribir kernels por backend.
- Investigación en optimizadores: Orvex-SCNO se compara con AdamW en la model card (perplejidad 4,1 frente a 19,7 tras 20 pasos en un LM causal), lo que lo convierte en una plataforma para probar optimizadores alternativos con ortogonalización de Newton-Schulz.
- Integración en pipelines de entrenamiento existentes: el SDK de Python y la compilación con CMake permiten invocar el motor desde scripts de Python y sustituir selectivamente partes de una pila PyTorch en entornos con restricciones de memoria.
- Educación y prototipado de compiladores de tensores: el código fuente en C++20/C11 con e-graphs y codegen multi-backend sirve como material de estudio para quienes quieran entender cómo se implementa un compilador de tensores sin dependencias propietarias.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a un Apple M4 con 16 GB de memoria unificada y comparan Orvex con PyTorch 2.13 MPS:

| Carga de trabajo | Orvex | PyTorch 2.13 MPS | Mejora |
|---|---|---|---|
| Preentrenamiento continuado 503M (512 tok) | 623 ms/paso (3,31 GB) | 629 ms/paso (5,86 GB) | -44 % RAM |
| RL / GRPO 503M (512 tok) | 645 ms/paso (1,98 GB) | 670 ms/paso (4,28 GB) | -54 % RAM |
| LoRA fine-tuning 503M (1024 tok) | 930 ms/paso (1,99 GB) | 953 ms/paso (4,29 GB) | -54 % RAM |
| QLoRA INT4 4,01B (portátil 16 GB) | 2,22 GB RAM | OOM / Swap (>14 GB) | -82 % RAM |
| Megakernel fusionado de 8 operaciones (16,8M elems) | 3,15 ms | 15,55 ms (28,9 ms CPU) | 4,9x-9,2x más rápido |
| Pérdida LM causal en 20 pasos (Orvex-SCNO vs AdamW) | 1,41 (PPL 4,1) | 2,98 (PPL 19,7) | 4,8x menor PPL |

No se han publicado resultados de benchmarks estándar de modelos de lenguaje (MMLU, HumanEval, GSM8K) porque el proyecto no distribuye un modelo entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, ya que el repositorio no contiene pesos de modelo; para entrenamiento, los benchmarks reportan 1,98 GB a 3,31 GB en modelos de 503M y 2,22 GB en QLoRA INT4 de 4,01B.
- GPU recomendadas: Apple Silicon con Metal 4 (los benchmarks se verificaron en un Apple M4 con 16 GB de memoria unificada); el codegen cubre también NVIDIA CUDA, AMD ROCm HIP y WebGPU WGSL, aunque no se publican cifras para esas plataformas.
- Cabe en GPU de consumo: sí, según los datos del autor, en un portátil Apple de 16 GB; no hay datos publicados para tarjetas NVIDIA o AMD de consumo.
- Opciones de despliegue: compilación nativa con CMake (`cmake -B build -DCMAKE_BUILD_TYPE=Release`) y SDK de Python mediante `pip install -e .`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los benchmarks reportan tiempos por paso (623-930 ms según carga) y 3,15 ms para un megakernel fusionado de 8 operaciones sobre 16,8 millones de elementos; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Proyecto | Tipo | Licencia | Enfoque | Disponibilidad de pesos |
|---|---|---|---|---|
| Orvex | Compilador de tensores y motor de entrenamiento en C++ | Apache-2.0 | Multi-backend (Metal, CUDA, ROCm, WebGPU), INT4, optimizador SCNO | No distribuye pesos |
| PyTorch | Framework de aprendizaje profundo | BSD-3-Clause | Ecosistema amplio, backend MPS/CUDA | No aplica |
| Triton | Lenguaje y compilador de kernels | MIT | Codegen de kernels GPU con DSL en Python | No aplica |
| JAX | Framework de computación numérica | Apache-2.0 | Transformaciones composables, XLA | No aplica |

La comparación se limita a categorías de herramienta, ya que Orvex no es un modelo de lenguaje y no existen pesos con los que medir perplejidad o exactitud en tareas estándar. Las cifras del autor sitúan a Orvex por delante de PyTorch MPS en consumo de memoria en las cargas probadas, pero no hay comparaciones publicadas frente a Triton ni JAX.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: no puede usarse para inferencia de lenguaje sin entrenar previamente un modelo con el motor.
- Todos los benchmarks proceden de un único entorno (Apple M4, 16 GB) y de un solo autor; no hay verificación independiente ni resultados en CUDA, ROCm o WebGPU.
- La model card no documenta composición de datasets, número de tokens de entrenamiento ni procedimientos de alineación (RLHF/DPO), por lo que no pueden evaluarse sesgos del motor ni de los modelos que produzca.
- No se especifican requisitos mínimos de versión de Metal, CUDA, ROCm ni WebGPU, lo que dificulta planificar despliegues en producción.
- El proyecto tiene 0 descargas y 1 like en Hugging Face, con un tamaño de repositorio de 0,0 GB, lo que indica ausencia de adopción pública y de soporte comunitario verificable.
- La licencia Apache-2.0 permite uso comercial, pero al no haber pesos ni documentación de modelos entrenados, no hay garantías sobre el comportamiento de los modelos resultantes.
- La fecha de creación del repositorio (diciembre de 2026) y la ausencia de referencias externas impiden confirmar la madurez del código.
- No se documentan limitaciones de contexto o idioma porque el proyecto no es un modelo lingüístico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FQsa/orvex
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información disponible.
