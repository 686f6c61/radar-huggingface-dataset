# a-rk-0n/omri

## Resumen

OMRI (Open LLM MRI) v1.3.0 es un conjunto de herramientas de interpretabilidad mecanística y auditoría de la caché KV para modelos de lenguaje, publicado por el autor a-rk-0n bajo licencia Apache-2.0. No es un modelo de pesos: el repositorio de Hugging Face tiene un tamaño de 0.0 GB y no contiene artefactos de modelo, sino la documentación y los enlaces al paquete distribuido como `omri==1.3.0` en PyPI y crates.io. Su propósito es instrumentar modelos existentes (por ejemplo, Qwen2.5-3B-Instruct) para medir, comparar y validar políticas de compresión y desalojo de la caché KV.

La versión 1.3.0 comprende 60 módulos Python, 27 módulos de instrumentación, 26 puertas binarias de integración continua y 33 pruebas canónicas. La innovación principal, OMRI-PACKED-RAGGED-PYRREV-POWER (preprint #24), implementa una compactación continua de caché KV ragged mediante un kernel Triton de decodificación GQA con L=1 compatible con Turing sm_75, con auditoría de metadatos y disección causal de PyramidKV conservando la suma exacta. Se distribuye además una suite de herramientas MCP con 7 utilidades, un atlas HTML5, diagnóstico forense, auto-slim, transplante de módulos y una puerta SARIF para CI.

Es relevante ahora porque aborda un cuello de botella práctico en el despliegue de LLM (el consumo de memoria de la caché KV en contextos largos) con instrumentación reproducible, comparaciones controladas entre políticas como PyramidKV, SnapKV, AdaKV y eviction, y publicación abierta de los 24 preprints asociados con DOI de Zenodo. La ausencia de pesos y de idiomas declarados implica que su adopción depende de instalar el paquete y aplicarlo sobre modelos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; es una suite de instrumentación y análisis de caché KV (kernel Triton para GQA, políticas PyramidKV, SnapKV, AdaKV y eviction) aplicable a transformers con GQA |
| Parametros totales | no disponible (repositorio de 0.0 GB, sin pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo instrumentado; los experimentos citan ventanas de 502 tokens y 2K) |
| Tipos de cuantizacion | no disponible como modelo; soporta análisis de caché KV en FP16 e INT4 (OMRI-KVCACHE-PACKED-INT4) |
| Idiomas soportados | no disponibles (incluye un módulo OMRI-MULTILINGUAL, v1.2.4/v2) |
| Licencia | Apache-2.0 (software); preprints y datasets bajo CC-BY-4.0 |
| Formato de pesos | no disponible (no hay pesos; distribución vía PyPI y crates.io) |

## Arquitectura y entrenamiento

No existe un proceso de entrenamiento asociado: OMRI es software de análisis. Su arquitectura interna se organiza en 60 módulos Python con 27 módulos de instrumentación, y su componente técnico central es `PackedRaggedKVCache`, un almacenamiento plano y contiguo de caché KV ragged con un kernel `@triton.jit` de decodificación GQA con L=1 seguro en Turing sm_75. Este diseño mantiene exactamente 1.000× el payload vivo de bytes K/V en FP16, añade un margen de append de +16 tokens con NaN como veneno y audita los desplazamientos int32 mediante `untyped_storage().nbytes()` con deduplicación de alias, evitando por completo `torch.cat`.

La instrumentación incluye una disección causal de PyramidKV con cuatro variantes que conserva la suma exacta (`sum_l K_l == 502 * L`), contraposición entre `inv_pyramid_kv_shared_502` y `pyramid_kv_shared_propR_502` con triangulación `fixA`, auditoría de banco de prompts con SHA-256 frente a los preprints #22 y #23, y validación estadística con `Holm(3)` sin oráculos (`G_min=14`) sobre 22 modelos en Tesla T4 (sm_75) sin offload, con `pip_freeze_sha256` archivado y `torch.profiler` in situ en los 22 casos. La suite se integra con 26 puertas binarias de CI, Diff v2 con detección de `PACKED_RAGGED_PYRREV_DRIFT`, atlas HTML5 y la herramienta MCP con 7 utilidades y 27 instrumentos.

## Capacidades

- Análisis de interpretabilidad mecanística de LLM sobre modelos de terceros con arquitecturas GQA.
- Medición y comparación de políticas de compresión y desalojo de caché KV: PyramidKV, SnapKV, AdaKV y eviction por política.
- Compactación ragged continua de caché KV con kernel Triton para sm_75 y decodificación GQA L=1.
- Auditoría de conservación exacta de sumas y de bytes de almacenamiento, con metadatos int32.
- Estadística controlada con corrección de Holm y validación sin oráculos.
- Perfilado con `torch.profiler` y generación de atlas HTML5 de resultados.
- Análisis forense, auto-slim y transplante de módulos entre modelos.
- Integración continua con puertas binarias, diffs de drift y salida SARIF.
- Servidor MCP con 7 herramientas y 27 instrumentos para consumo desde agentes.
- Módulo específico multilingüe (OMRI-MULTILINGUAL v1.2.4/v2) y trabajo sobre cadenas de razonamiento (OMRI-COT) y agentes (OMRI-AGENT).
- No se declaran capacidades de generación de texto, visión, audio ni tool calling propias, al no tratarse de un modelo de pesos.

## Casos de uso

- Auditoría de compresión de caché KV en producción: ejecutar `omri --packed-ragged-pyrrev-mri` sobre un modelo como Qwen2.5-3B-Instruct para verificar que la política PyramidKV o SnapKV conserva la suma exacta de claves y no introduce deriva de bytes, antes de desplegarla en un servicio de contexto largo.
- Validación estadística de experimentos de interpretabilidad: emplear la corrección `Holm(3)` sin oráculos y el banco de prompts con auditoría SHA-256 para evitar colisiones de prompt entre experimentos y comparar contra los preprints #22 y #23.
- Integración en pipelines de CI: usar las 26 puertas binarias y la salida SARIF junto con Diff v2 para bloquear regresiones de memoria de caché KV o de deriva de métricas (`PACKED_RAGGED_PYRREV_DRIFT`) en cada commit.
- Investigación sobre desalojo de tokens en contexto largo: comparar políticas `inv_pyramid_kv_shared_502`, `pyramid_kv_shared_propR_502` y `fixA` sobre ventanas de 502 tokens y extrapolar a contextos de 2K, con 22 modelos en T4 sin offload.
- Perfilado en hardware consumer: ejecutar la decodificación GQA L=1 con el kernel Triton sm_75 y `torch.profiler` en Tesla T4 para obtener curvas de latencia y memoria antes de elegir una GPU mayor.
- Automatización con agentes mediante MCP: exponer las 7 herramientas MCP y los 27 instrumentos a un orquestador para que lance análisis forenses, auto-slim o transplante de módulos de forma programática.
- Análisis multilingüe de retención de caché: aplicar OMRI-MULTILINGUAL v1.2.4/v2 para medir si la eviction degrada de forma distinta según el script del prompt, dato relevante para despliegues plurilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta métricas de la propia suite (33/33 pruebas canónicas, 22/22 modelos perfilados in situ, 26 puertas binarias, conservación exacta `sum_l K_l == 502 * L` y `1.000×` de payload FP16), no comparativas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no contiene pesos. La suite se validó ejecutando modelos de terceros de hasta aproximadamente 3B en FP16 sobre Tesla T4 sin offload.
- GPU recomendadas: Tesla T4 (sm_75) como plataforma de referencia de los experimentos; el kernel Triton es seguro en sm_75, por lo que otras GPU Turing o superiores son compatibles.
- Comportamiento en GPU consumer: cabe en modelos de 3B en FP16 sobre T4 (16 GB) o superior; para modelos mayores el requisito depende del modelo instrumentado y de la política de caché KV analizada.
- Opciones de despliegue: instalación como paquete con `pip install "omri[scan]==1.3.0"` o `cargo install omri --version "=1.3.0"`; desde ahí se instrumenta cualquier modelo ejecutado con PyTorch. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se documenta el uso de `torch.profiler` para medirlos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Herramienta | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OMRI v1.3.0 | Suite de interpretabilidad y análisis de caché KV | No aplica (sin pesos) | Depende del modelo instrumentado | Apache-2.0 | PyPI, crates.io, Hugging Face |
| Alternativas de análisis de caché KV | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la información proporcionada herramientas comparables de la misma categoría; la model card no incluye comparativas con proyectos de terceros.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni puede usarse como tal; su repositorio de Hugging Face no contiene pesos.
- Los 24 preprints asociados son autodepositados en Zenodo y, según el propio autor, no han pasado revisión por pares de revista o conferencia.
- Las cifras de rendimiento de la suite se limitan a los experimentos descritos (T4 sm_75, ventanas de 502 tokens); no hay evidencia publicada de comportamiento en contextos mucho más largos ni en GPUs Hopper o Blackwell.
- La validación sobre 22 modelos concretos no garantiza validez para arquitecturas distintas de GQA o para modelos con atención lineal o híbrida.
- No se declaran idiomas soportados ni evaluación de sesgos o alucinación del modelo instrumentado.
- Licencia Apache-2.0 permisiva: el uso comercial es posible, pero los preprints y datasets están bajo CC-BY-4.0 y requieren atribución.
- El proyecto es muy reciente (creado el 2026-12-16) y tiene 0 descargas y 0 likes en Hugging Face, por lo que la comunidad de usuarios y el soporte a largo plazo son inciertos.

## Enlaces

- Hugging Face: https://huggingface.co/a-rk-0n/omri
- Web del proyecto: https://a-rk-on.github.io/#section-omri
- Repositorio y CI: https://github.com/a-rk-on/omri
- PyPI: https://pypi.org/project/omri/1.3.0/
- crates.io: https://crates.io/crates/omri
- DOI de concepto: https://doi.org/10.5281/zenodo.25320884
- DOI de versión fijada v1.3.0: https://doi.org/10.5281/zenodo.25665785
- Preprint #24: https://doi.org/10.5281/zenodo.25665814
- Preprint #23: https://doi.org/10.5281/zenodo.25657351
- Preprint #22: https://doi.org/10.5281/zenodo.25650166
- Preprint #21: https://doi.org/10.5281/zenodo.25635691
- Preprint #20: https://doi.org/10.5281/zenodo.25626007
- Preprint #19: https://doi.org/10.5281/zenodo.25618457
- Preprint #18: https://doi.org/10.5281/zenodo.25613791
- Preprint #17: https://doi.org/10.5281/zenodo.25584636
- Preprint #16: https://doi.org/10.5281/zenodo.25575563
- Preprint #15: https://doi.org/10.5281/zenodo.25577490
- Preprint #14: https://doi.org/10.5281/zenodo.25577345
- Preprint #13: https://doi.org/10.5281/zenodo.25577109
- Preprint #12: https://doi.org/10.5281/zenodo.25576978
- Preprint #11: https://doi.org/10.5281/zenodo.25576755
- Preprint #10: https://doi.org/10.5281/zenodo.25576734
- Preprint #9: https://doi.org/10.5281/zenodo.25576668
- Preprint #8: https://doi.org/10.5281/zenodo.25576484
- Preprint #7: https://doi.org/10.5281/zenodo.25576418
- Preprint #6: https://doi.org/10.5281/zenodo.25576324
- Preprint #5: https://doi.org/10.5281/zenodo.25576230
- Preprint #4: https://doi.org/10.5281/zenodo.25576121
- Preprint #3: https://doi.org/10.5281/zenodo.25575934
