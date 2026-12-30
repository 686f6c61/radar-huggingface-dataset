# a-rk-on/omri

## Resumen

`a-rk-on/omri` no es un modelo de lenguaje generativo, sino un artefacto de repositorio en Hugging Face (0,1 GB) asociado a **OMRI (Open LLM MRI) v1.3.2**, un conjunto de herramientas de interpretabilidad mecanística de LLM distribuidas como paquetes de Python (62 módulos) y Rust, con 29 módulos de instrumentación y 28 puertas de CI binarias. El autor es la cuenta `a-rk-on`, sin organización editorial detrás ni información de pipeline disponible.

La propuesta de OMRI es auditar el comportamiento interno de modelos abiertos de terceros (por ejemplo, `Qwen/Qwen2.5-3B-Instruct` en float16) midiendo políticas de caché KV (PyramidKV, AdaKV, expulsión por head y span), decodificación especulativa con split-K, consenso de salidas, forense de pesos, auto-slimming, trasplante, atlas HTML5 y generación de informes SARIF para gates de CI, además de una suite MCP con 7 herramientas.

Su relevancia actual es acotada: el proyecto publica 26 preprints auto-depositados en Zenodo con DOI versionados, pero el propio autor declara que no han pasado revisión por pares de revista ni conferencia. No hay pesos del modelo en el repo, ni tarjeta de modelo con parámetros, contexto o benchmarks, lo que impide usarlo como modelo base; su interés es como software de análisis y como objeto de escrutinio metodológico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje: es un conjunto de herramientas de interpretabilidad y auditoría (preprint #26: split-K de contexto largo/PyramidKV, 29 módulos de instrumentación) que se ejecuta sobre modelos ajenos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el instrumento `longctx_splitk_mri` barre K ∈ {512, 1024, 2048, 4096} sobre los modelos analizados) |
| Tipos de cuantizacion | no disponible (el paquete incluye módulos `OMRI-QUANT` v1.1.1 y `OMRI-QUANT v2` v1.1.4 para análisis de cuantización, no para cuantizar un modelo propio) |
| Idiomas soportados | no disponible (la ficha de HF no declara idiomas; existe un preprint `OMRI-MULTILINGUAL` v1.2.4/v2 sobre el instrumento) |
| Licencia | Apache-2.0 (software); preprints y datasets bajo CC-BY-4.0 según la model card |
| Formato de pesos | no disponible (repo de 0,1 GB con código y artefactos; no hay safetensors ni GGUF publicados) |

## Arquitectura y entrenamiento

OMRI no entrena un modelo: instrumenta modelos existentes. El paquete `omri` (v1.3.2, instalable con `pip install "omri[scan]==1.3.2"` y `cargo install omri --version "=1.3.2"`) expone 62 módulos Python, de los cuales 29 son módulos de instrumentación, con CLI (`omri --model ... --dtype float16 --longctx-splitk-mri --out mri.json --out-html atlas.html`).

El instrumento central de la versión actual es `OMRI-LONGCTX-SPLITK-LAM75-CROSSOVER`: un barrido 2D de split-K en contexto largo (K ∈ {512, 1024, 2048, 4096} × S ∈ {1, 2, 4, 8, 16}), endurecimiento `den_safe` para splits vacíos (K=500, S=16), semillas de permutación independientes por modelo, intervalos de confianza bootstrap 95 % por bloques emparejados, perfilado con `torch.profiler` y kernels Triton propios, enlace de decodificación E2E K=502 frente a K=1024, rollout profesor-forzado de 32 pasos con `KL_roll32` y supervivencia Kaplan-Meier censurada a derecha (τ/32), auditoría de shingles 13-gram por palabra y token, y estrato de sensibilidad con colapso del banco de tokenizadores (G=14).

Los experimentos reportados se ejecutan sobre 22 modelos en Colab con una única Tesla T4 (sm_75) sin offload, con un `pip_freeze_sha256` compartido y 22/22 perfilados in situ, además de una preinscripción externa registrada en Zenodo antes de cualquier pase forward en GPU (`prereg_timestamp_violations = 0`). No se documenta ningún conjunto de entrenamiento ni ajuste por RLHF/DPO, ya que no hay modelo entrenado.

## Capacidades

- Extracción e informe de métricas de interpretabilidad mecanística sobre LLM abiertos de terceros, con salida JSON y atlas HTML5.
- Auditoría de políticas de caché KV: PyramidKV, AdaKV, sincronización por cabezas, expulsión por head y span, registro de retención y fractura de la caché.
- Análisis de decodificación split-K y comparación de kernels Triton frente a rutas de referencia, con E2E de decodificación y perfilado independiente.
- Rollouts profesor-forzados con divergencia KL y análisis de supervivencia Kaplan-Meier para medir degradación a lo largo del contexto.
- Generación de informes SARIF y gates binarios de CI (28 en v1.3.2) para bloquear integrantes que superen umbrales de deriva (`LONGCTX_SPLITK_DRIFT`, `max_longctx_roll32_cons075_vs_adakv_dkl_nats`).
- Servidor MCP con 7 herramientas y acceso a 29 instrumentos, para integrar el análisis en agentes o entornos de desarrollo.
- Módulos de abstention, multiturn, agente, CoT y forense/auto-slim/trasplante documentados en preprints previos (#1–#25).
- No hay capacidades de generación, visión, audio ni tool calling propio del artefacto: esas etiquetas no aparecen en la información disponible.

## Casos de uso

- Auditoría de políticas de caché KV en producción: ejecutar `omri` sobre el modelo que ya se sirve (por ejemplo, Qwen2.5-3B-Instruct) para comparar PyramidKV y AdaKV en K ∈ {512, 1024, 2048, 4096} y decidir qué política expulsión configura antes de desplegar.
- Gate de integración continua para cambios de kernel o de atención: emitir informes SARIF y usar las 28 puertas binarias para bloquear fusiones cuando la deriva de split-K supere los umbrales configurados.
- Validación de cuantización antes de publicar un checkpoint: medir el impacto en la caché KV y en la decodificación entre variantes cuantizadas mediante los instrumentos `OMRI-QUANT`, con salida JSON comparable entre builds.
- Estudio académico reproducido y preinscrito: seguir el protocolo de preinscripción en Zenodo y el pipeline de 22 modelos en T4 para obtener resultados auditables con bootstrap y Kaplan-Meier.
- Integración en agentes de desarrollo vía MCP: exponer las 7 herramientas MCP para que un asistente lance análisis de interpretabilidad y devuelva resultados resumidos sin salir del editor.
- Detección de deriva de contexto largo en escenarios de chat multiturno: el enlace E2E K=502 frente a K=1024 y el rollout de 32 pasos permiten cuantificar cuándo la calidad cae al crecer el histórico.
- Análisis forense y auto-slimming de checkpoints de terceros: los módulos de forense, trasplante y atlas HTML5 sirven para inspeccionar cabezas y componentes antes de recortar o redistribuir capas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna tabla comparativa de rendimiento; el contenido técnico se limita a métricas del propio instrumento (por ejemplo, `KL_roll32`, supervivencia Kaplan-Meier τ/32 y recuento de puertas de CI), no a evaluaciones de capacidades del modelo.

## Requisitos de hardware

- VRAM estimada: no disponible para un "modelo" propio (no hay pesos). El coste depende del modelo auditado; los experimentos reportados se ejecutan con `--dtype float16` sobre modelos de hasta 7B en una única Tesla T4 (sm_75, 16 GB) sin offload y con `pip_freeze_sha256` compartido.
- GPU recomendadas: Tesla T4 (entorno documentado); no se especifican A100, H100 ni RTX 4090 en la información disponible. Los kernels Triton del módulo split-K requieren SM compatible con Triton y PyTorch.
- GPU de consumo: sí, T4 es una GPU de consumo/datacenter de gama de entrada; no se documenta compatibilidad con GPUs de consumo de escritorio concretas.
- Despliegue: no es un servidor de inferencia; se invoca por CLI (`omri`), como librería Python (`omri[scan]`), binario Rust (`cargo install omri`) y servidor MCP (7 herramientas). No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo consta que 22 modelos fueron perfilados in situ en una T4 y que el muestreo de longitudes incluye K ∈ {512, 1024, 2048, 4096} y S ∈ {1, 2, 4, 8, 16}, sin cifras de tiempo por paso.

## Comparativa con modelos similares

No hay modelos comparables en el sentido habitual, porque OMRI es software de interpretabilidad, no un modelo con parámetros. Comparativa con alternativas del mismo tipo de herramienta (auditoría de caché KV e interpretabilidad):

| Herramienta | Tipo | Qué analiza | Licencia | Mantenimiento |
|---|---|---|---|---|
| OMRI v1.3.2 (`a-rk-on/omri`) | Suite CLI/Python/Rust + MCP, 29 instrumentos, 28 gates CI | Caché KV (PyramidKV, AdaKV), split-K, rollouts KL, forense, atlas, SARIF | Apache-2.0 (software), CC-BY-4.0 (preprints) | Repo de 0,1 GB, 0 descargas y 0 likes en HF; actualizado el 2026-12-30, sin revisión por pares |
| Instrumentación de vLLM / FlashAttention | Biblioteca de kernel | Atención y split-K a nivel de kernel | Apache-2.0 / BSD | Mantenida por proyectos amplios |
| `transformer_lens` / `nnsight` | Biblioteca de interpretabilidad | Circuitos y activaciones por capa | MIT / Apache-2.0 | Comunidad amplia |

Los datos de rendimiento frente a estas alternativas no están disponibles.

## Limitaciones y advertencias

- No es un modelo utilizable: no hay pesos, ni tokenizador, ni pipeline declarado; no puede usarse para generar texto, código o responder preguntas.
- Los 26 preprints son auto-depositados en Zenodo y, según el propio autor, no han pasado revisión externa de revista ni conferencia; las afirmaciones metodológicas deben tratarse como no refutadas, no como validadas.
- Evidencia experimental limitada a una T4 (sm_75) en Colab y a 22 modelos; el hardware no refleja H100/A100 ni contextos extremos, de modo que los resultados de split-K podrían no generalizar.
- El repo de Hugging Face tiene 0 descargas y 0 likes, sin ID de pipeline, sin idiomas declarados y sin README de modelo con especificaciones: la reproducibilidad de terceros no está constatada.
- La model card mezcla introducción de instalación, tablas de DOI y afirmaciones de "28 gates binarios" sin un benchmark de calidad externo; no se aportan números de rendimiento de los modelos auditados.
- La larga serie de preprints (#1–#26) con múltiples revisiones de versión (v1.1.1 a v1.3.2) indica un ritmo de cambios elevado; las interfaces CLI y las métricas pueden cambiar entre versiones, por lo que conviene fijar la versión exacta (`=1.3.2`).
- Licencia Apache-2.0 para el software es permisiva para uso comercial, pero los preprints y datasets se publican como CC-BY-4.0, con obligación de atribución si se reutilizan.
- La auditoría de sesgos, alucinación y capacidad multilingüe del propio paquete no está documentada; las menciones a `OMRI-MULTILINGUAL` son un preprint del instrumento, no una evaluación del modelo.

## Enlaces

- Repo de Hugging Face: https://huggingface.co/a-rk-on/omri
- Sitio del proyecto: https://a-rk-on.github.io/#section-omri
- Repositorio de código y CI: https://github.com/a-rk-on/omri (badge de GitHub Actions)
- PyPI: https://pypi.org/project/omri/1.3.2/
- crates.io: https://crates.io/crates/omri
- DOI de concepto (última versión): https://doi.org/10.5281/zenodo.25320884
- DOI fijado v1.3.2: https://doi.org/10.5281/zenodo.25680366
- Preinscripción externa del preprint #26: https://doi.org/10.5281/zenodo.25675222
- Preprint #26: https://doi.org/10.5281/zenodo.25680401 (concepto: https://doi.org/10.5281/zenodo.25680400)
- Preprints #25 a #17: https://doi.org/10.5281/zenodo.25673298, https://doi.org/10.5281/zenodo.25665814, https://doi.org/10.5281/zenodo.25657351, https://doi.org/10.5281/zenodo.25650166, https://doi.org/10.5281/zenodo.25635691, https://doi.org/10.5281/zenodo.25626007, https://doi.org/10.5281/zenodo.25618457, https://doi.org/10.5281/zenodo.25613791, https://doi.org/10.5281/zenodo.25584636
- Preprints #16 a #7: https://doi.org/10.5281/zenodo.25575563, https://doi.org/10.5281/zenodo.25577490, https://doi.org/10.5281/zenodo.25577345, https://doi.org/10.5281/zenodo.25577109, https://doi.org/10.5281/zenodo.25576978, https://doi.org/10.5281/zenodo.25576755, https://doi.org/10.5281/zenodo.25576734, https://doi.org/10.5281/zenodo.25576668, https://doi.org/10.5281/zenodo.25576484, https://doi.org/10.5281/zenodo.25576418
- Nota: el preprint #6 aparece en la model card con un DOI truncado en la información proporcionada; no se dispone del identificador completo.
