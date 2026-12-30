# a-rk-0n/omri

## Resumen

`a-rk-0n/omri` es un repositorio de Hugging Face asociado al proyecto OMRI (Open LLM MRI) v1.3.2, una suite de código abierto publicada por el autor a-rk-0n para interpretabilidad mecanística de modelos de lenguaje. No se trata de un modelo con pesos entrenados, sino de un paquete de instrumentación que analiza modelos de terceros (el quickstart apunta a `Qwen/Qwen2.5-3B-Instruct` en `float16`) mediante 29 módulos de instrumentación, 62 módulos de Python, 28 puertas de CI binarias y 35 pruebas canónicas.

El proyecto se distribuye como librería instalable desde PyPI y crates.io (`omri==1.3.2`) y se acompaña de 26 preprints autodepositados en CERN Zenodo con licencia CC-BY-4.0, sin revisión por pares externa según la propia divulgación del autor. Su foco técnico está en el análisis del KV-cache (PyramidKV, AdaKV), decodificación especulativa con Flash-Decoding, kernels de Triton, consenso, pre-registro externo de hipótesis, análisis de supervivencia Kaplan-Meier, informes SARIF para integración en CI y herramientas MCP.

La relevancia reciente viene del lanzamiento v1.3.2 (preprint #26, `OMRI-LONGCTX-SPLITK-LAM75-CROSSOVER`), que estudia el cruce de rendimiento de Split-K en contexto largo sobre 22 modelos en Tesla T4 sin offload, con pre-registro externo publicado antes de ejecutar los forwards, intervalos de confianza bootstrap al 95 % y auditoría de shingles de 13-gramas. El repositorio de Hugging Face ocupa 0,1 GB, tiene 0 descargas y 0 likes en la fecha de consulta (2026-12-29), y no declara pipeline ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de red neuronal; es una suite de instrumentación para analizar modelos de terceros) |
| Parametros totales | no disponible (el repositorio de 0,1 GB no contiene pesos de modelo declarados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la instrumentación evalúa contextos de K ∈ {512, 1024, 2048, 4096} sobre modelos analizados) |
| Tipos de cuantizacion | no disponible (la suite incluye módulos de análisis de KV-cache cuantizado en INT4 y de cuantización v2 según los preprints #9 y #16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (software); manuscritos y datasets de los preprints bajo CC-BY-4.0 |
| Formato de pesos | no disponible (no se declaran pesos; la distribución es código Python/Cargo y paquetes PyPI/crates.io) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: el repositorio no describe un modelo entrenado con una arquitectura de red concreta ni un corpus de entrenamiento, sino una herramienta de interpretabilidad y evaluación. Su "arquitectura" es de software: 62 módulos Python y 29 módulos de instrumentación organizados en torno al análisis del KV-cache (PyramidKV, AdaKV, eviction policies, retención por cabeza), kernels personalizados de Triton para Flash-Decoding y Split-K, y utilidades de medición con `torch.profiler` en pasadas separadas.

El componente destacado de la versión 1.3.2 es `OMRI-LONGCTX-SPLITK-LAM75-CROSSOVER` (`omri.instruments.longctx_splitk_mri`), que barre una rejilla 2D de `K ∈ {512, 1024, 2048, 4096}` por `S ∈ {1, 2, 4, 8, 16}` para caracterizar el cruce de rendimiento de Split-K en contexto largo. Incluye endurecimiento de splits vacíos (`den_safe` en `K=500, S=16`), semillas de permutación independientes por modelo, bootstrap de bloques emparejados con IC al 95 %, un enlace de decodificación E2E `K=502` frente a `K=1024`, rollout con teacher forcing de 32 pasos con KL y supervivencia Kaplan-Meier censurada a derecha (`τ/32`), auditoría dual de shingles de 13-gramas en palabras y tokens, y un estrato de sensibilidad con banco de tokenizadores colapsado (`G=14`). Todo ello se ejecuta sobre 22 modelos en Colab con Tesla T4 (`sm_75`) sin offload, con un `pip_freeze_sha256` compartido y 22/22 modelos perfilados in situ. El pre-registro externo (DOI `10.5281/zenodo.25675222`) se publicó estrictamente antes de ejecutar los forwards (`prereg_timestamp_violations = 0`).

La integración en la suite incluye 28 puertas binarias de CI (`longctx_splitk_conservation_pass`), `Diff v2` (`LONGCTX_SPLITK_DRIFT`), un atlas HTML5 con secciones #9–#26, una puerta `OMRI-CI` sobre la métrica `max_longctx_roll32_cons075_vs_adakv_dkl_nats`, y un servidor MCP con 7 herramientas y 29 instrumentos. No se documenta ningún proceso de entrenamiento con RLHF, DPO ni preentrenamiento sobre tokens.

## Capacidades

- Instrumentación de interpretabilidad mecanística sobre modelos LLM de terceros (el ejemplo canónico es `Qwen/Qwen2.5-3B-Instruct` en `float16`).
- Análisis del KV-cache: comparación de políticas PyramidKV y AdaKV, auditoría de retención y de políticas de evicción, y perfilado de memoria física.
- Perfilado de rendimiento con kernels Triton personalizados, Flash-Decoding y barrido de Split-K en contexto largo.
- Análisis estadístico: bootstrap de bloques emparejados con IC al 95 %, análisis de supervivencia Kaplan-Meier y Kaplan-Meier a derecha censurada.
- Auditoría de fidelidad de texto con shingles de 13-gramas en granularidad de palabra y de token.
- Integración en CI mediante informes SARIF y 28 puertas binarias de validación.
- Servidor MCP con 7 herramientas para exponer los 29 instrumentos a agentes.
- Atlas HTML5 — HTML5 Atlas — de resultados con secciones #9–#26 y comparativa de deriva (`Diff v2`).
- Suite de consenso, pre-registro externo y verificación de violaciones temporales del pre-registro.
- Exportación e importación de informes con `upcast_report_to_v132`.

## Casos de uso

- Evaluación de políticas de compresión del KV-cache en producción: la suite compara PyramidKV y AdaKV sobre el mismo modelo y condiciones (`K`, `S`), con bootstrap al 95 %, para decidir qué política de evicción usar en un despliegue de contexto largo.
- Integración de tests de regresión de interpretabilidad en CI: mediante las 28 puertas binarias y la publicación de resultados en SARIF, un equipo puede bloquear un merge cuando la deriva `LONGCTX_SPLITK_DRIFT` supera un umbral definido, integrándose en el mismo flujo que los análisis estáticos de código.
- Auditoría de rendimiento de kernels personalizados en GPU: el barrido 2D `K × S` caracteriza el punto de cruce de Split-K en Tesla T4 y permite reproducir el perfilado con `torch.profiler` en pasadas separadas.
- Verificación de fidelidad textual en tareas de contexto largo: la auditoría dual de shingles de 13-gramas en palabras y tokens permite detectar deriva o repetición no evidente en rollouts largos.
- Exposición de la instrumentación a agentes mediante MCP: un agente con acceso a las 7 herramientas del servidor MCP puede lanzar análisis de KV-cache, consultar el atlas y leer informes SARIF sin scripting manual.
- Reproducibilidad de investigación: los preprints con DOI en Zenodo y el pre-registro externo permiten verificar hipótesis publicadas antes de ejecutar los experimentos, algo poco habitual en estudios de interpretabilidad.
- Análisis de abstención y de multi-turno en modelos de terceros, según los experimentos previos documentados en los preprints #10 y #11.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El material proporcionado no incluye cifras comparativas de MMLU, HumanEval, GSM8K ni de rendimiento (throughput o latencia) de modelos; los datos disponibles son métricas internas de la instrumentación (por ejemplo `max_longctx_roll32_cons075_vs_adakv_dkl_nats`, KL de rollout a 32 pasos y τ de Kaplan-Meier) sin valores concretos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el propio repositorio, porque no contiene pesos de modelo. La suite analiza modelos de terceros en `float16` (el ejemplo es Qwen2.5-3B, que en `float16` requiere del orden de 6-7 GB de VRAM más overhead del KV-cache).
- GPU recomendadas: los experimentos de la versión 1.3.2 se ejecutaron en Tesla T4 (`sm_75`) sin offload, en entorno Colab.
- Compatibilidad con GPU de consumo: sí, los experimentos referenciados se realizaron en una GPU de consumo/prosumer de gama profesional-antigua (T4, 16 GB) y no en A100/H100.
- Opciones de despliegue: instalación vía `pip install "omri[scan]==1.3.2"` o `cargo install omri --version "=1.3.2"`, uso desde CLI (`omri --model ... --dtype float16 --longctx-splitk-mri`), servidor MCP y pipeline de CI. No se documenta despliegue de un modelo servido con vLLM, Ollama o TGI, porque el repositorio no es un modelo.
- Latencia y throughput estimados: no disponible. No se publican tiempos por token ni throughputs numéricos.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje sino una suite de instrumentación de interpretabilidad; no se han proporcionado alternativas comparables en la información de la búsqueda. Como referencia funcional podrían citarse frameworks de interpretabilidad y perfiling de LLM, pero no se dispone de datos comparativos de parámetros, contexto, rendimiento ni disponibilidad para construir una tabla rigurosa.

| Aspecto | `a-rk-0n/omri` | Alternativa comparable |
|---|---|---|
| Categoría | Suite de interpretabilidad y perfilado (no es un modelo) | no disponible |
| Parámetros | no aplica | no disponible |
| Longitud de contexto | no aplica (evalúa K ∈ {512, 1024, 2048, 4096}) | no disponible |
| Licencia | Apache-2.0 (software), CC-BY-4.0 (preprints) | no disponible |
| Disponibilidad | Hugging Face, PyPI, crates.io, Zenodo | no disponible |

## Limitaciones y advertencias

- El contenido de los 26 preprints asociados es autodepositado en CERN Zenodo; según la propia divulgación del autor, no ha pasado revisión por pares académica ni de conferencia. Cualquier cita debe tratarse como preprint, no como resultado validado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no declara pipeline ni idiomas soportados; no hay evidencia de adopción por parte de la comunidad.
- Los resultados de la versión 1.3.2 se obtuvieron exclusivamente en Tesla T4 (`sm_75`) en Colab; los cruces de rendimiento de Split-K pueden no transferirse a arquitecturas como A100, H100 o RTX 4090, que no se probaron.
- Los experiments son sensibles a las semillas de permutación por modelo, al estado del banco de tokenizadores (`G=14`) y al `pip_freeze_sha256` compartido; cambios en el entorno pueden alterar la reproducibilidad.
- El propio autor documenta un fallo y un endurecimiento (`den_safe`) para splits vacíos en `K=500, S=16`, lo que indica que la instrumentación ha tenido casos límite corregidos recientemente y puede tener otros pendientes.
- La licencia del software es Apache-2.0 (permite uso comercial con atribución y aviso de cambios), pero los manuscritos y datasets de los preprints usan CC-BY-4.0; conviene revisar las condiciones de atribución conjuntas antes de reutilizar resultados en producción o en publicaciones.
- Al ser una herramienta de medición y no un modelo, no ofrece capacidades generativas propias; el rendimiento de la suite depende enteramente del modelo analizado y del entorno de ejecución.
- No hay datos de benchmarks ni de latencia publicados en la información disponible, por lo que no es posible estimar coste de integración en un pipeline real sin ejecutar la propia suite.

## Enlaces

- Hugging Face: https://huggingface.co/a-rk-0n/omri
- Sitio del proyecto: https://a-rk-on.github.io/#section-omri
- Repositorio GitHub (referenciado en el badge de CI): https://github.com/a-rk-on/omri/actions/workflows/ci.yml
- PyPI: https://pypi.org/project/omri/1.3.2/
- crates.io: https://crates.io/crates/omri
- Concept DOI (última versión): https://doi.org/10.5281/zenodo.25320884
- DOI fijado a la versión v1.3.2: https://doi.org/10.5281/zenodo.25680366
- Pre-registro externo del preprint #26: https://doi.org/10.5281/zenodo.25675222
- Preprint #26: https://doi.org/10.5281/zenodo.25680401 (concepto: https://doi.org/10.5281/zenodo.25680400)
- Preprint #25: https://doi.org/10.5281/zenodo.25673298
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
- Preprint #6: https://doi.org/10.5281/zenodo.2557 (enlace incompleto en la model card; resto del identificador no disponible)
