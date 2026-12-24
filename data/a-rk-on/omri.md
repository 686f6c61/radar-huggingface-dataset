# a-rk-on/omri

## Resumen

`a-rk-on/omri` (OMRI, *Open LLM MRI*) v1.2.1 es una suite de software de interpretabilidad mecanicista de modelos de lenguaje, no un modelo neuronal con pesos entrenados. La desarrolla Mike Mantush (Arkon Research) y se distribuye bajo licencia Apache-2.0 a través de PyPI (`omri==1.2.1`), crates.io y un repositorio de GitHub con CI. El repositorio de Hugging Face ocupa 0,0 GB y no contiene artefactos de pesos, formatos GGUF ni safetensors.

El paquete resuelve la auditoría interna de modelos de lenguaje: análisis de la caché KV, cuantización de la caché en INT4 empaquetado a nivel de bits con `uint8` (dos nibbles de 4 bits por byte), políticas de expulsión (*eviction*) con registro de retención, cuantización (`QUANT v2`), forense de activaciones, auto-slim, trasplante de capas, detección de abstención, evaluación multiturno y generación de informes SARIF como puerta de CI, con integración MCP. Incluye 52 módulos Python con núcleo en NumPy puro, kernels Triton opcionales y una CLI (`omri`) que se aplica sobre modelos externos, por ejemplo `Qwen/Qwen2.5-7B-Instruct`.

Su relevancia radica en que ofrece instrumentación reproducible para caracterizar el comportamiento de la caché KV y la cuantización en GPUs de consumo y de datacenter, con 16 preprints auto-depositados en Zenodo (CC-BY-4.0) y 24 pruebas canónicas. No es un modelo generativo: debe emplearse como herramienta de análisis sobre un modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Suite de software de interpretabilidad (no es un modelo; núcleo NumPy puro con kernels Triton opcionales y CLI) |
| Parametros totales | No aplica (paquete de software sin pesos publicados; repo de 0,0 GB) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo objetivo sobre el que se ejecuta; el preprint #13 trata `KVCACHE-COMPETENT-2K`) |
| Tipos de cuantizacion | INT4 empaquetado en `uint8` (2 nibbles/byte), cuantización simulada `fake_qdq_from_pack_params`, `QUANT v2` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (preprints y datasets asociados en CC-BY-4.0) |
| Formato de pesos | No disponible (no se publican pesos; distribución vía PyPI y crates.io) |

## Arquitectura y entrenamiento

OMRI v1.2.1 no tiene entrenamiento asociado: es una caja de herramientas que instrumenta modelos de terceros. Consta de 52 módulos Python con núcleo NumPy puro, más kernels opcionales en Triton. Destaca `omri.instruments.kv_packed_int4_mri` (preprint #16, `OMRI-KVCACHE-PACKED-INT4`), con `PackedInt4LayerState`, `pack_tensor_int4_uint8`, `unpack_tensor_int4_eager`, la función Triton fused `unpack_tensor_int4_triton` y una cola residual sin cuantizar en flotante (`r_keep`). Incluye contabilidad física exacta de la memoria GPU mediante `deduplicated_storage_nbytes` (vía `untyped_storage().data_ptr()`) y `compute_packed_int4_analytical_bytes`, con soporte para `head_dim=80` no divisible, validado con 65/65 celdas de coincidencia exacta de bytes.

El benchmark asociado se ejecutó en una Tesla T4 (`sm_75`) con FP16 y SDPA, cubriendo 17 modelos (13 primarios `G_elig`, 3 de ventana deslizante y 1 con KV nula). El análisis estadístico aplica `Holm(3)` y `Bonferroni(3)`, test exacto de sign-flip de 2^G, intervalos bootstrap BCa de 10.000 remuestreos ordenados por `family_id` y auto-degradación cuando G < 8. La suite de pruebas canónicas tiene 24/24 aciertos, incluida `test_24_paper16_packed_int4_bit_exact_and_holm3` y el upcaster `upcast_report_to_v121` con alias heredados de v1.0.6 a v1.2.0.

## Capacidades

- Análisis de la caché KV: cuantización INT4 bit-packed en memoria, empaquetado/desempaquetado eager y fused con Triton.
- Políticas de expulsión de la caché con registro de retención (`EVICT-RETENTION-LOG`, `KVCACHE-CONFIRM-7B`, `KVCACHE-COMPETENT-2K`, `KVCACHE-FRACTURE`).
- Cálculo exacto de bytes analíticos y de almacenamiento deduplicado en la GPU.
- Cuantización (`QUANT v2`) y verificación de calidad frente a la línea base sin cuantizar.
- Capacidad de abstención y evaluación multiturno.
- Forense de modelos, auto-slim y trasplante de capas (*transplant*).
- Generación de informes en SARIF para actuar como puerta de CI con políticas JSON configurables.
- Integración mediante MCP y ejecución desde línea de comandos (`omri`).
- Publicación de 16 preprints reproducibles con DOI en Zenodo.

## Casos de uso

- Auditoría de producción con puerta de CI: el comando `omri --mode check --after-json mri.json --policy examples/ci_policy_example.json --format sarif` genera un SARIF que bloquea despliegues si las métricas de la caché KV se degradan, integrándose directamente en GitHub Actions.
- Caracterización del comportamiento de la caché KV en modelos de 7B: `omri --model Qwen/Qwen2.5-7B-Instruct --dtype float16 --evict-retention-mri` produce un informe de retención de expulsión que permite decidir políticas de expulsión por capa y cabeza.
- Evaluación de cuantización INT4 para memoria GPU: reduce la caché KV a 4 bits usando `uint8` y mide la calidad resultante frente a FP16 con 17 modelos en una Tesla T4, útil para decidir si un despliegue en GPUs de consumo es viable.
- Investigación de interpretabilidad mecanicista: los módulos de activaciones, capas y trasplante permiten reproducir hipótesis sobre el papel de componentes concretos en la generación.
- Análisis de abstención y alucinación en asistentes multifase: la evaluación de `ABSTENTION` y `MULTITURN` permite cuantificar si un modelo se retracta correctamente ante preguntas sin respuesta.
- Integración en agentes vía MCP: la suite MCP expone las métricas de la caché KV como herramientas para un agente de orquestación que decide cambios de cuantización o de política de expulsión dinámicamente.
- Replicación científica: el notebook `OMRI_v1_2_1_1Click_Suite_Replication.ipynb` permite reproducir integralmente los resultados de los preprints con los JSON empíricos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos en la información disponible. La model card reporta resultados de la propia suite: 65/65 celdas de coincidencia exacta de bytes en la contabilidad de la caché INT4, 24/24 pruebas canónicas aprobadas, y el benchmark de 17 modelos (13 primarios, 3 de ventana deslizante, 1 con KV nula) en Tesla T4 con corrección `Holm(3)`. Los JSON empíricos están en `benchmarks/results/omri_paper16_packed_int4_empirical.json`.

## Requisitos de hardware

- VRAM: no disponible (varía con el modelo objetivo interpretado; el benchmark se validó en una Tesla T4 con 16 GB y permite modelos de hasta 7B en FP16).
- GPU recomendadas: Tesla T4 (`sm_75`) validada; el resto de arquitecturas compatibles con Triton deberían funcionar, no disponible su validación específica.
- GPU de consumo: no disponible confirmación explícita, aunque el uso de INT4 empaquetado en caché KV apunta a reducir el consumo de memoria en GPUs de consumo.
- Despliegue: instalación como paquete Python (`pip install "omri[scan]==1.2.1"`), binario Rust (`cargo install omri --version "=1.2.1"`), GitHub Action, servidor MCP.
- Latencia y throughput: no disponible; el preprint #16 mide memoria y calidad, no tiempos explícitos en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada alternativas comparables publicadas de interpretabilidad mecanicista con cuantización INT4 empaquetada de la caché KV, ni se dispone de cifras de terceros para comparar.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para generar texto, código o visión; es una suite de análisis que necesita un modelo base externo.
- Los 16 preprints son auto-depositados y auditados únicamente por rondas adversariales de LLM Consilium y CI reproducible, sin revisión por pares externa, según admite la propia model card.
- El repositorio de Hugging Face no contiene pesos, por lo que no hay verificación de integridad de artefactos binarios en esa plataforma.
- La suite se ha validado principalmente en Tesla T4 (`sm_75`) y con `NaN`/FP16; su comportamiento en otras arquitecturas GPU (Hopper, Blackwell) no está confirmado en la información disponible.
- Licencia Apache-2.0 para el software; los preprints y datasets se liberan en CC-BY-4.0, lo que introduce obligaciones de atribución si se reutilizan.
- Las métricas de calidad INT4 proceden de 17 modelos y 13 primarios; con G < 8 la propia suite se auto-degrada, por lo que la generalización a otros modelos o dominios requiere revalidación.
- El número de descargas y likes del repositorio es 0, sin historial de adopción pública.

## Enlaces

- Hugging Face: https://huggingface.co/a-rk-on/omri
- Sitio del proyecto: https://a-rk-on.github.io/#section-omri
- Repositorio GitHub: https://github.com/a-rk-on/omri
- PyPI: https://pypi.org/project/omri/1.2.1/
- crates.io: https://crates.io/crates/omri
- DOI conceptual: https://doi.org/10.5281/zenodo.25320884
- DOI de la versión v1.2.1: https://doi.org/10.5281/zenodo.25572410
- DOI v1.2.0: https://doi.org/10.5281/zenodo.25550992
- DOI v1.1.0 (preprints #14): https://doi.org/10.5281/zenodo.25509404
- DOI v1.0.x (preprints #9–#13): https://doi.org/10.5281/zenodo.25433861 y https://doi.org/10.5281/zenodo.25487056
- ORCID del autor: https://orcid.org/0009-0004-8539-6661
