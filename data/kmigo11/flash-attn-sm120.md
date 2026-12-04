# kmigo11/flash-attn-sm120

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un conjunto de wheels precompilados de la librería flash-attention 2.7.4.post1, publicados por el usuario kmigo11. Flash-attention es una implementación optimizada del mecanismo de atención con IO-awareness desarrollada originalmente por Tri Dao y colaboradores, que reduce el uso de memoria y acelera el entrenamiento e inferencia de transformers frente a la atención estándar de PyTorch. El problema que resuelve este repositorio es de distribución: el proyecto upstream no publica binarios para la combinación de PyTorch 2.9.1+cu128, Python 3.10 y arquitecturas sm_120 (Blackwell consumer, RTX 5090), lo que obliga a compilar desde fuente en cada máquina nueva.

El repositorio incluye dos wheels: uno compilado con `FLASH_ATTN_CUDA_ARCHS=120` para la RTX 5090 y otro en el subdirectorio `sm80/` compilado con `FLASH_ATTN_CUDA_ARCHS=80`, que funciona en GPUs de la familia 8.x como la RTX 3090 (sm_86), la RTX 4090 (sm_89) y la A100. Ambos están construidos sobre el toolkit CUDA 12.8 de la imagen `pytorch/pytorch:2.9.1-cuda12.8-cudnn9-devel` y enlazan contra la ABI de PyTorch 2.9.1+cu128, por lo que otras versiones de torch no están soportadas.

Su relevancia es práctica: permite desplegar modelos que dependen de flash-attention (la mayoría de LLMs modernos con atención estándar o híbrida) en hardware Blackwell consumer sin pasar por una compilación local que puede tardar decenas de minutos y consumir mucha RAM. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (librería CUDA de atención optimizada, no un modelo neuronal) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo que use la librería) |
| Tipos de cuantizacion | No disponible (no aplica a la librería) |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | BSD 3-Clause |
| Formato de pesos | Wheel de Python (`flash_attn-2.7.4.post1-cp310-cp310-linux_x86_64.whl`) |

Especificaciones del wheel:

| Parametro | Valor |
|---|---|
| Version de flash-attention | 2.7.4.post1 |
| Python | 3.10 (CPython, Linux x86_64) |
| PyTorch | 2.9.1+cu128 (ABI fijada) |
| CUDA | 12.8 (toolkit de `pytorch/pytorch:2.9.1-cuda12.8-cudnn9-devel`) |
| Arquitectura raiz | sm_120 (RTX 5090, Blackwell consumer) |
| Arquitectura `sm80/` | sm_80, compatible con sm_86 (RTX 3090), sm_89 (RTX 4090) y A100 |
| Comando de build | `pip wheel --no-build-isolation --no-deps flash-attn==2.7.4.post1`, `MAX_JOBS=8`, `NVCC_THREADS=2` |
| Fecha de build | 2026-11-29 |
| SHA-256 raiz | `768c8e62884de2279d957d47f96bd6ee9af67929675b45a330d91287364ab81c` |
| SHA-256 `sm80/` | `2d81f8b9fea5f570b3e5ad66a748ac66d16af052cecfa30261337de5a9aaa3b7` |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un artefacto de compilación. La librería subyacente, flash-attention, implementa atención exacta con tiling por bloques y recomputación selectiva en el backward pass para minimizar los accesos a memoria HBM; en su versión 2 incorpora kernels para atención causal y no causal, dropout, atención con sesgo alibi y soporte de cabezas de dimensión variable. La compilación se ha restringido a una única arquitectura por wheel (`FLASH_ATTN_CUDA_ARCHS=120` o `=80`) para reducir el tamaño del binario y el tiempo de build, en lugar de generar código PTX/SASS para múltiples arquitecturas.

No hay datos de entrenamiento, dataset, RLHF ni DPO porque no hay modelo. La innovación relevante aquí es de empaquetado: wheels precompilados con `pip wheel --no-build-isolation --no-deps` sobre una imagen oficial de PyTorch, con `MAX_JOBS=8` y `NVCC_THREADS=2` para limitar el consumo de recursos durante la compilación, y publicación de los hashes SHA-256 para verificación en pipelines automatizados. El autor indica explícitamente que el wheel redistribuye un binario compilado del código fuente upstream sin modificar y que no está afiliado a los autores originales.

## Capacidades

- Acelerar la atención en transformers sobre GPUs sm_120 (RTX 5090) y sm_80/8.x (RTX 3090, RTX 4090, A100) sin compilación local.
- Sustituir la atención estándar de PyTorch en modelos que invocan `flash_attn_func`, `flash_attn_qkvpacked_func`, `flash_attn_kvpacked_func` o `flash_attn_varlen_func`.
- Soporte de atención causal y no causal, dropout y atención con longitud variable (varlen), útil para batches con secuencias de distinta longitud.
- Integración directa con PyTorch 2.9.1+cu128 mediante `pip install` de la URL del wheel.
- Verificación de integridad mediante SHA-256 publicado en el propio repositorio y en `SHA256SUMS`.
- No incluye capacidades de generación, tool calling, agentes, multilingüismo ni modos de razonamiento: no es un modelo.

## Casos de uso

- Despliegue de LLMs en RTX 5090: instalar el wheel raíz para evitar compilar flash-attention desde fuente en una GPU Blackwell consumer, donde el soporte upstream de wheels es inexistente en la combinación torch 2.9.1+cu128 y Python 3.10.
- Entornos con RTX 4090 o RTX 3090: usar el wheel de `sm80/`, que cubre sm_86 y sm_89, para servir modelos con atención flash en estaciones de trabajo con una sola GPU.
- Clústeres con A100: el wheel `sm80/` también es válido en A100 (sm_80), lo que simplifica la paridad entre nodos de entrenamiento e inferencia.
- Imágenes Docker reproducibles: fijar la URL del wheel y verificar el SHA-256 en el `Dockerfile` para garantizar builds deterministas sin depender de compilaciones en tiempo de build.
- CI/CD de proyectos que dependen de flash-attention: cachear el wheel en el runner en lugar de recompilar en cada job, reduciendo el tiempo de pipeline.
- Reproducción de experimentos: fijar la versión exacta (2.7.4.post1) y la ABI de torch para que los resultados de entrenamiento sean comparables entre máquinas.
- Pruebas de compatibilidad en hardware nuevo: validar que un modelo concreto funciona en sm_120 antes de invertir en una compilación desde fuente personalizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de throughput, latencia ni comparativas de speedup frente a la atención estándar de PyTorch para estos wheels concretos.

## Requisitos de hardware

- VRAM: no aplica a la librería en sí; el consumo depende del modelo que la use. El wheel ocupa 0,2 GB en disco (repositorio completo).
- GPU soportadas por el wheel raíz: RTX 5090 (sm_120, Blackwell consumer).
- GPU soportadas por el wheel `sm80/`: RTX 3090 (sm_86), RTX 4090 (sm_89) y A100 (sm_80).
- Cabe en GPU consumer: sí, está específicamente orientado a RTX 5090, RTX 4090 y RTX 3090.
- Software obligatorio: Python 3.10 (CPython, Linux x86_64), PyTorch 2.9.1+cu128 y CUDA 12.8 en el sistema. Otras versiones de torch no están soportadas por la ABI del wheel.
- Opciones de despliegue: instalación vía `pip install` de la URL del wheel; compatible con cualquier stack que importe flash-attention (vLLM, TGI, transformers con `attn_implementation="flash_attention_2"`, entre otros), siempre que respeten la combinación de versiones indicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Alternativa | Tipo | Cobertura de arquitecturas | Licencia | Disponibilidad |
|---|---|---|---|---|
| kmigo11/flash-attn-sm120 (este repo) | Wheel precompilado de flash-attention 2.7.4.post1 | sm_120 y sm_80 (8.x) | BSD 3-Clause | Hugging Face, 0 descargas |
| Wheels oficiales de Dao-AILab/flash-attention | Wheels upstream | No cubre torch 2.9.1+cu128 con Python 3.10 para sm_120 | BSD 3-Clause | GitHub Releases |
| Compilación desde fuente | Build local | Cualquier arquitectura configurable | BSD 3-Clause | Requiere toolchain CUDA y tiempo de compilación |
| PyTorch SDPA (`scaled_dot_product_attention`) | Atención nativa de PyTorch | Todas las soportadas por torch | BSD 3-Clause | Incluida en PyTorch |

La ventaja de este repositorio frente a los wheels oficiales es la cobertura de la combinación exacta torch 2.9.1+cu128 / Python 3.10 / sm_120; su desventaja es que solo cubre dos arquitecturas y una única combinación de versiones, y que no está mantenido por los autores upstream.

## Limitaciones y advertencias

- No es un modelo: no genera texto, no razona y no tiene sesgos lingüísticos propios; cualquier evaluación de calidad debe hacerse sobre el modelo que use la librería.
- ABI fijada: el wheel enlaza contra PyTorch 2.9.1+cu128; otras versiones de torch no están soportadas y pueden provocar errores de importación o fallos en tiempo de ejecución.
- Plataforma restringida: solo Linux x86_64 y CPython 3.10; no hay wheels para macOS, Windows ni otras versiones de Python.
- Cobertura de arquitecturas limitada: el wheel raíz solo contiene SASS para sm_120 y el de `sm80/` solo para sm_80; no hay código PTX de respaldo para otras arquitecturas.
- Mantenimiento no oficial: el repositorio no está afiliado ni respaldado por los autores de flash-attention; la actualización a nuevas versiones depende del autor del repositorio.
- Verificación manual: el autor recomienda comprobar el SHA-256 antes de instalar en entornos automatizados; no hay firma criptográfica del wheel.
- Licencia BSD 3-Clause: permite uso comercial y redistribución con atribución, pero exige conservar el aviso de copyright y no usar los nombres de los contribuyentes para promocionar derivados sin permiso.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación por parte de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kmigo11/flash-attn-sm120
- Wheel raíz (sm_120): https://huggingface.co/kmigo11/flash-attn-sm120/resolve/main/flash_attn-2.7.4.post1-cp310-cp310-linux_x86_64.whl
- Wheel sm_80: https://huggingface.co/kmigo11/flash-attn-sm120/resolve/main/sm80/flash_attn-2.7.4.post1-cp310-cp310-linux_x86_64.whl
- Proyecto upstream flash-attention: https://github.com/Dao-AILab/flash-attention
