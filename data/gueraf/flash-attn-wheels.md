# gueraf/flash-attn-wheels

## Resumen

`gueraf/flash-attn-wheels` no es un modelo de lenguaje, sino un repositorio espejo de ruedas de compilación (wheels) precompiladas de la familia FlashAttention y utilidades relacionadas, alojado en Hugging Face por el usuario `gueraf`. Su propósito es servir como CDN alternativo a los assets de release de GitHub, cuyo endpoint de descarga se interrumpe con frecuencia y rompe flujos de instalación reproducibles basados en `uv sync`.

El repositorio contiene artefactos binarios de FlashAttention 2.8.3, FlashAttention 3.0.0b1, `flash_attn_cute` 0.1.0 y `block_sparse_attn` 0.0.2, compilados para CUDA 12 y PyTorch 2.9 en arquitecturas `linux_x86_64` y `linux_aarch64`. Cada fichero es, salvo una excepción documentada, un espejo byte a byte del artefacto original, de modo que los hashes fijados en `uv.lock` contra la URL de GitHub siguen validando tras el cambio de origen.

Es relevante para equipos de infraestructura de entrenamiento e inferencia que necesitan dependencias deterministas: el tamaño del repositorio (9,3 GB) y la preservación de la estructura de rutas por etiqueta de release (`wheels/<upstream-tag>/<filename>`) responden a la necesidad de evitar colisiones entre wheels homónimas publicadas en tags distintos. No incluye pesos, tokenizadores ni pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (repositorio de artefactos binarios; kernels CUDA de atención) |
| Parametros totales | no disponible (no es un modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | no disponible; artefactos en formato wheel (`.whl`) |
| Tamano del repositorio | 9,3 GB |
| Tags declarados | `kernel`, `license:bsd-3-clause`, `region:us` |
| Descargas | 0 |
| Likes | 1 |
| Fecha de creacion | 2026-08-21 |
| Ultima actualizacion | 2026-10-26 |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado ni código fuente propio. Los artefactos alojados son compilaciones de kernels de atención para GPU. Las wheels de FlashAttention 2.8.3 corresponden a la implementación de atención con IO-awareness de Dao-AILab, compiladas contra CUDA 12 y PyTorch 2.9, con variantes de ABI de C++ (`cxx11abiTRUE` y `cxx11abiFALSE`) y para CPython 3.12 (`cp312`) o ABI estable 3.9+ (`cp39-abi3`). Las wheels de FlashAttention 3.0.0b1 corresponden a la reescritura orientada a Hopper con `cp39-abi3`, lo que permite su uso en cualquier intérprete CPython 3.9 o superior.

El repositorio también aloja `flash_attn_cute` 0.1.0 (wheel `py3-none-any`, es decir, independiente de plataforma) y `block_sparse_attn` 0.0.2 para CPython 3.10 en `x86_64` y `aarch64`. La model card documenta explícitamente que no hay reconstrucción ni reempaquetado, con la salvedad de un directorio `wheels-repacked/` mencionado pero no detallado en el contenido disponible. La integridad se garantiza mediante SHA-256 por fichero, salvo una wheel (`dev-6d2aa14`) marcada como «CRC-only», lo que implica una verificación de integridad más débil que el resto.

## Capacidades

- Distribución de wheels precompiladas de FlashAttention 2.8.3 para Linux `x86_64` y `aarch64`, CPython 3.12, CUDA 12 y PyTorch 2.9.
- Distribución de wheels de FlashAttention 3.0.0b1 (beta) con ABI estable CPython 3.9+, en `x86_64` y `aarch64`.
- Distribución de `flash_attn_cute` 0.1.0 como wheel universal `py3-none-any`.
- Distribución de `block_sparse_attn` 0.0.2 para CPython 3.10 en `x86_64` y `aarch64`.
- Instalación por URL directa en `[tool.uv.sources]`, con marcadores de entorno para seleccionar la wheel adecuada según versión de Python, arquitectura y sistema operativo.
- Acceso público sin `HF_TOKEN` en tiempo de instalación.
- Preservación de la estructura de rutas por tag upstream para evitar colisiones entre wheels con el mismo nombre de fichero.
- Verificación de integridad mediante SHA-256 publicado en la model card y anclaje de hashes en `uv.lock`.

## Casos de uso

- Instalación reproducible en CI/CD: fijar la wheel de FlashAttention 2.8.3 por URL de Hugging Face en `uv.lock` permite que los pipelines de integración continua no fallen por timeouts del endpoint de assets de GitHub, manteniendo la validación de hash intacta.
- Entornos de entrenamiento con `uv sync`: el repositorio actúa como origen alternativo para proyectos de entrenamiento que ya consumían estas wheels desde GitHub, sin necesidad de cambiar los hashes fijados.
- Despliegue en clústeres heterogéneos: la disponibilidad de variantes `x86_64` y `aarch64` permite cubrir nodos con CPU Intel/AMD y con ARM (por ejemplo, Grace) desde un único origen.
- Imágenes de contenedor deterministas: al descargar artefactos byte a byte desde un CDN con SHA-256 publicado, se puede construir una imagen Docker con capas verificables y sin dependencia del estado de los releases de GitHub.
- Compatibilidad de ABI en pilas PyTorch personalizadas: las variantes `cxx11abiTRUE` y `cxx11abiFALSE` permiten alinear la wheel con la ABI de C++ con la que se compiló PyTorch en el entorno, evitando errores de enlace en tiempo de carga.
- Evaluación de FlashAttention 3 beta: los artefactos `3.0.0b1` con ABI estable CPython 3.9+ facilitan probar la nueva generación de kernels en entornos con intérpretes distintos de 3.12 sin recompilar.
- Uso de atención de bloques dispersa: `block_sparse_attn` 0.0.2 en `x86_64` y `aarch64` cubre proyectos que experimentan con atención dispersa estructurada sobre CPython 3.10.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de throughput, latencia ni comparativas de rendimiento entre las wheels alojadas.

## Requisitos de hardware

- No aplica VRAM de modelo: el repositorio no contiene pesos. El consumo de memoria vendrá determinado por el modelo que utilice estos kernels.
- Los kernels están compilados para CUDA 12 y PyTorch 2.9; se requiere una GPU NVIDIA compatible con la arquitectura para la que se compiló cada wheel (no se detalla en la información disponible el conjunto exacto de `sm_XX` soportados).
- FlashAttention 2.8.3 está pensado para GPUs Ampere y posteriores; FlashAttention 3.0.0b1 se orienta a arquitecturas Hopper. Esta afirmación se basa en el conocimiento general de la familia FlashAttention, no en datos explícitos de la model card.
- No cabe en GPU de consumo en el sentido de «modelo», pero las wheels son instalables en estaciones con RTX 3090, RTX 4090 o superiores siempre que la compilación de CUDA y PyTorch coincida con la del artefacto.
- Opciones de despliegue: instalación vía `uv` con `[tool.uv.sources]` y URL directa; también es posible usar `pip install` con la URL del fichero. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, aunque estos frameworks consumen FlashAttention como dependencia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Repositorio | Contenido | Licencia | Origen | Verificacion de integridad | Disponibilidad |
|---|---|---|---|---|---|
| `gueraf/flash-attn-wheels` | Wheels de FlashAttention 2.8.3, 3.0.0b1, `flash_attn_cute`, `block_sparse_attn` | BSD-3-Clause | Espejo de releases de GitHub (Dao-AILab y `gueraf/flash-attention`) | SHA-256 por fichero, salvo una wheel «CRC-only» | Publico, sin token |
| Releases de GitHub de Dao-AILab/flash-attention | Wheels oficiales | BSD-3-Clause | Upstream | Checksums en release | Publico, con timeouts documentados |
| PyPI (`flash-attn`) | Distribucion fuente; requiere compilacion local | BSD-3-Clause | Upstream | Hashes de PyPI | Publico |
| Repositorios de wheels de la comunidad (por ejemplo, mirrors no oficiales en HF) | Variables | Variable | Recompilaciones frecuentes | Variable | Variable |

La diferencia principal frente a los releases de GitHub es la disponibilidad del endpoint: el espejo existe precisamente porque las descargas desde GitHub se interrumpen. Frente a PyPI, la ventaja es evitar la compilación local, que en FlashAttention puede tardar decenas de minutos y requiere cadena de compilación CUDA completa.

## Limitaciones y advertencias

- No es un modelo: no debe evaluarse como tal ni incluirse en comparativas de capacidad, contexto o benchmarks de razonamiento.
- Cobertura limitada: solo hay wheels para CUDA 12 y PyTorch 2.9; entornos con otras versiones de PyTorch o CUDA no están cubiertos por los artefactos listados.
- Cobertura de Python limitada: CPython 3.12 para FlashAttention 2.8.3 y CPython 3.10 para `block_sparse_attn`; FlashAttention 3 usa ABI estable 3.9+, pero el resto no.
- Una wheel (`dev-6d2aa14`, `flash_attn_3-3.0.0b1`) solo dispone de verificación CRC, no SHA-256, lo que reduce la garantía de integridad frente al resto.
- El repositorio depende de la continuidad del mantenedor `gueraf`; no hay compromiso de disponibilidad a largo plazo ni SLA.
- La model card menciona un directorio `wheels-repacked/` con una excepción al espejo byte a byte, pero no detalla su contenido en la información disponible; conviene inspeccionarlo antes de confiar en la identidad byte a byte de todos los artefactos.
- Riesgo de cadena de suministro: aunque los hashes están publicados, la confianza última recae en el mantenedor del espejo; se recomienda verificar los SHA-256 contra los releases upstream cuando sea posible.
- Licencia BSD-3-Clause permite uso comercial, pero cada wheel hereda la licencia de su proyecto upstream; conviene revisar las licencias de `block_sparse_attn` y `flash_attn_cute` por separado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica adopción muy baja y poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gueraf/flash-attn-wheels
- FlashAttention upstream (Dao-AILab): https://github.com/Dao-AILab/flash-attention
- Release v2.8.3 de FlashAttention: https://github.com/Dao-AILab/flash-attention/releases/download/v2.8.3/
- Fork de FlashAttention de `gueraf`: https://github.com/gueraf/flash-attention
- Repositorio de wheels de `block_sparse_attn`: https://github.com/gueraf/block_sparse_attn_wheels
- Documentacion de `uv` para fuentes por URL: https://docs.astral.sh/uv/concepts/projects/dependencies/#url
