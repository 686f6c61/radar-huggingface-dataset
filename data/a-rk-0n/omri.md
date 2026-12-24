# a-rk-0n/omri

## Resumen

OMRI (Open LLM MRI) v1.2.1 no es un modelo de lenguaje entrenado, sino un toolkit de instrumentacion e interpretabilidad mecanicista para LLMs en produccion. Lo desarrolla el autor a-rk-0n (Mike Mantush, Arkon Research) y se publica bajo licencia Apache-2.0 con 52 modulos en Python sobre un nucleo NumPy puro.

Su proposito es diagnosticar el comportamiento interno de modelos existentes (como Qwen2.5-7B-Instruct) durante la inferencia: mide politicas de evacuacion de KV-cache, cuantizacion INT4 empaquetada en nibbles `uint8`, retencion de contexto, abstencion y razonamiento multi-turno. Incluye ademas un modo de comprobacion CI que genera informes SARIF, y un servidor MCP para integrarse en pipelines de agentes.

Es relevante en el estado actual (diciembre de 2026) porque la gestion del KV-cache se ha convertido en el cuello de botella de coste en despliegues de inferencia con contexto largo, y OMRI ofrece mediciones reproducibles y contabilidad fisica exacta de bytes en GPU (verificadas 65/65 celdas) junto con pruebas estadisticas corregidas por multiplicidad (Holm(3), Bonferroni(3), exact 2^G sign-flip y 10k BCa).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: toolkit de instrumentacion e interpretabilidad para LLMs (nucleo NumPy + kernels Triton); no incluye pesos de modelo |
| Parametros totales | No disponible (el repositorio tiene 0.0 GB y no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible; la libreria analiza modelos con ventanas de hasta 2K y politicas SWA, segun la documentacion de sus preprints |
| Tipos de cuantizacion | INT4 empaquetado (2 nibbles por byte `uint8`, con `head_dim=80` no divisible), FP16, SDPA; soporte de tail residual sin cuantizar (`r_keep`) |
| Idiomas soportados | No disponibles (no es un modelo generativo) |
| Licencia | Apache-2.0 (software); manuscritos y datasets de los preprints bajo CC-BY-4.0 |
| Formato de pesos | No aplica; distribucion via PyPI (`omri==1.2.1`), crates.io y GitHub Action |

## Arquitectura y entrenamiento

OMRI no se entrena. Implementa instrumentos de medicion mecanica sobre modelos de terceros: `omri.instruments.kv_packed_int4_mri` construye un motor real de KV-cache INT4 bit-paqueteado en `uint8` con funciones de empaquetado (`pack_tensor_int4_uint8`), desempaquetado eager (`unpack_tensor_int4_eager`), kernel Triton fusionado lazy (`unpack_tensor_int4_triton`) y simulacion fake-QDQ derivada de parametros de packing. Ademas contabiliza el almacenamiento fisico exacto en GPU mediante `untyped_storage().data_ptr()` y calcula bytes analiticos para `head_dim` no divisibles por dos.

La campana de sistemas y calidad se ejecuta de forma nativa en Tesla T4 (sm_75) con FP16 y SDPA sobre 17 modelos (`G_elig=13` primarios, 3 con SWA y 1 sin KV-cache), aplicando correcciones estadisticas Holm(3) y Bonferroni(3) con pruebas de sign-flip exactas de 2^G y bootstrap BCa de 10.000 muestras, ordenado por `family_id`. No hay datos de entrenamiento ni de RLHF/DPO porque no hay entrenamiento involucrado.

## Capacidades

- Medicion de politicas de evacuacion de KV-cache y retencion en modelos de 7B (7B confirm `G=17`).
- Cuantizacion INT4 real bit-paqueteada de KV-cache con verificacion byte a byte.
- Contabilidad fisica exacta de almacenamiento y allocator en GPU (deduplicacion por `untyped_storage().data_ptr()`).
- Instrumentos de interpretabilidad: forenses de modelo, auto-slimming, transplant y atlas honesto de comportamiento.
- Modo de auditoria y comprobacion en CI con salida SARIF y policy files JSON (`omri --mode check --after-json ... --format sarif`).
- Servidor MCP para integracion en flujos de agentes.
- Soporte multi-turno, medicion de abstencion, analisis de contexto 2K y fractura de KV-cache.
- Ejecucion en Python (`pip install "omri[scan]==1.2.1"`) y en Rust (`cargo install omri --version "=1.2.1"`).
- Suite de tests canonica de 24 pruebas (24/24 OK).

## Casos de uso

- Auditoria de politicas de eviction en produccion: usar `omri --model Qwen/Qwen2.5-7B-Instruct --dtype float16 --evict-retention-mri --out mri.json` para generar un informe reproducible que documente como la politica de eviction degrada la retencion de atenciones a partir de una ventana dada (2K, SWA). Adecuado porque cuantifica el efecto con pruebas estadisticas corregidas por Holm(3).
- Gate de regresion en CI: integrar `omri --mode check --policy examples/ci_policy_example.json --format sarif` en un workflow de GitHub Action para bloquear despliegues cuando un cambio de cuantizacion rompe la fidelidad del KV-cache. Adecuado porque produce SARIF directamente consumible por plataformas de seguridad y calidad.
- Validacion de compresion INT4 en KV-cache: comprobar que la contabilidad de bytes coincida con las predicciones analiticas (65/65 celdas exactas) antes de activar INT4 en un despliegue propio, reduciendo el riesgo de overhead oculto de allocator.
- Investigacion academica reproducible: reproducir los 16 preprints registrados en Zenodo usando el notebook `OMRI_v1_2_1_1Click_Suite_Replication.ipynb` y los JSON empiricos, util para equipos que necesitan resultados auditables sin depender de un run de entrenamiento.
- Diagnostico de fractura de KV-cache (`KVCACHE-FRACTURE`) en aplicaciones multi-turno: identificar a partir de que turno el modelo olvida informacion clave y ajustar la estrategia de prompts o dividir la conversacion.
- Instrumentacion dentro de un agente via MCP: exponer las metricas de interpretabilidad como tools del servidor MCP para que un agente de monitorizacion decida cuando es necesario compactar contexto.
- Comparacion de familias de modelos en T4 (17 modelos, 13 primarios): ejecutar la campana completa en GPU consumer para elegir el modelo con mejor relacion calidad/bytes de KV-cache antes de escalar a A100/H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU o HumanEval porque OMRI no es un modelo generativo. La documentacion reporta resultados experimentales de sus propios instrumentos:

| Elemento | Resultado |
|---|---|
| Contabilidad de bytes INT4 empaquetado | 65/65 celdas con coincidencia exacta |
| Campana Tesla T4 (sm_75) FP16 + SDPA | 17 modelos: 13 primarios, 3 SWA, 1 sin KV-cache |
| Correcciones estadisticas | Holm(3), Bonferroni(3), sign-flip exacto 2^G, BCa con 10k muestras |
| Suite canonica de tests | 24/24 OK |
| Preprint analizado | #16 `OMRI-KVCACHE-PACKED-INT4` |

## Requisitos de hardware

- GPU verificada: Tesla T4 (sm_75) con FP16 y SDPA; la campana de 17 modelos se ha ejecutado integramente en esta tarjeta.
- No se especifican requisitos de VRAM para otros tamaños; dado que se instrumentan modelos de 7B en FP16 y con KV-cache INT4, el pico depende del modelo objetivo (aproximadamente 14-16 GB de pesos FP16 por modelo de 7B mas el cache resultante).
- Cabe en GPU consumer: si, cualquier tarjeta con capacidad sm_75 o superior (T4, RTX 20xx/30xx/40xx). Los kernels Triton lazy requieren un backend Triton compatible; el modo eager solo necesita NumPy.
- Despliegue: instalacion via PyPI (`omri[scan]==1.2.1`), crates.io (`omri==1.2.1`) o GitHub Action; integracion MCP para agentes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Criterio | OMRI v1.2.1 | No disponible | No disponible |
|---|---|---|---|
| Categoria | Toolkit de interpretabilidad KV-cache | — | — |
| Licencia | Apache-2.0 | — | — |
| Modelos de 7B evaluables | Si (Qwen2.5-7B-Instruct y 16 mas) | — | — |
| Generacion de texto | No (depende del LLM objetivo) | — | — |

No se dispone de informacion sobre herramientas equivalentes de interpretabilidad dentro del material proporcionado para construir una comparativa numerica fiable.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto por si mismo y requiere un LLM objetivo (se cita Qwen2.5-7B-Instruct como ejemplo).
- Todos los preprints (`#1`–`#16`) son autodepositados y NO han pasado revision por pares de revista o conferencia, segun la propia declaracion del autor.
- Riesgo de alucinacion del modelo objetivo: OMRI mide comportamiento pero no corrige alucinaciones del LLM subyacente.
- No hay datos de idiomas ni de sesgos: la herramienta no documenta evaluaciones multilingues.
- Los resultados publicados se limitan a una GPU concreta (Tesla T4 sm_75); el comportamiento en H100/B200 o con `head_dim` atipicos no esta documentado en la informacion disponible.
- Carece de soporte documentado para cuantizaciones distintas de INT4, FP16 y SDPA.
- Repositorio Hugging Face con 0.0 GB y 0 descargas: el contenido de pesos/modelo no existe alli; la distribucion real es via PyPI, crates.io y GitHub.
- Dependencia de kernels Triton para el desempaquetado fusionado: puede requerir compilacion JIT y versiones compatibles de Triton con la GPU destino.
- La licencia Apache-2.0 es permisiva para uso comercial, pero los manuscritos/datasets CC-BY-4.0 exigen atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/a-rk-0n/omri
- Website del proyecto: https://a-rk-on.github.io/#section-omri
- Repositorio GitHub: https://github.com/a-rk-on/omri
- CI workflow: https://github.com/a-rk-on/omri/actions/workflows/ci.yml
- PyPI: https://pypi.org/project/omri/1.2.1/
- crates.io: https://crates.io/crates/omri
- Concept DOI (latest): https://doi.org/10.5281/zenodo.25320884
- Version DOI v1.2.1: https://doi.org/10.5281/zenodo.25572410
- Version DOI v1.2.0: https://doi.org/10.5281/zenodo.25550992
- ORCID del autor: https://orcid.org/0009-0004-8539-6661
