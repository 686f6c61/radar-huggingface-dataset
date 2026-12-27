# a-rk-on/omri

## Resumen

OMRI (Open LLM MRI) v1.3.0 es una herramienta de software para interpretabilidad mecanica de modelos de lenguaje, no un modelo de pesos. La desarrolla el autor a-rk-on y se distribuye como paquete de Python (PyPI) y de Rust (crates.io), con licencia Apache-2.0. Su funcion es analizar modelos externos (por ejemplo, Qwen2.5-3B-Instruct) mediante sondas de cache KV, politicas de expulsion (eviction), atencion GQA y tecnicas de PyramidKV y AdaKV, produciendo informes y un atlas HTML5 de comportamiento interno.

La version 1.3.0 integra 60 modulos Python, de los cuales 27 son modulos de instrumentacion, y 26 gates binarios de CI. La novedad principal es el modulo PackedRaggedKVCache con un kernel Triton ragged GQA de decodificacion, orientado a compactar caches KV de forma contigua y auditar metadatos de offsets; se documenta como seguro en arquitecturas Turing sm_75 y probado sobre 22 modelos en GPU Tesla T4.

Es relevante para desarrolladores e investigadores que quieran inspeccionar el comportamiento interno de LLM abiertos con un flujo reproducible: informe JSON, atlas HTML, puertas CI con salida SARIF y servidor MCP con 7 herramientas. El repositorio de Hugging Face asociado tiene 0 descargas, 0 likes y un tamano de 0.0 GB, por lo que no contiene pesos del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (herramienta de interpretabilidad, no un modelo de pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | analisis de cache KV en FP16 e int4 (preprints #16 KVCACHE-PACKED-INT4 y #9 QUANT v2) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (paquete Python `omri==1.3.0`, crate Rust `omri==1.3.0`) |

## Arquitectura y entrenamiento

No es un modelo entrenado, sino una suite de herramientas de analisis. La documentacion describe 27 modulos de instrumentacion que cubren distintos fenomenos: cache KV, atencion GQA, politicas de expulsion tipo SnapKV, PyramidKV, AdaKV, consenso entre cabezas, sincronizacion de cabezas, cuantizacion de cache (int4), comportamiento multilingue, multiturno, cadenas de razonamiento (CoT) y agentes. El modulo principal de la version 1.3.0, `omri.instruments.packed_ragged_pyrrev_mri`, implementa una cache KV ragged contigua con un kernel `@triton.jit` de decodificacion GQA con `L=1`, y una diseccion causal de PyramidKV en cuatro variantes que conserva la suma exacta (`sum_l K_l == 502 * L`).

La metodologia declarada incluye auditorias SHA-256 de bancos de prompts, pruebas estadisticas Holm(3) con 22 modelos en Tesla T4 sin offload, perfilado con `torch.profiler` en sitio y una bateria de 26 gates binarios de CI. Los resultados se exportan a un atlas HTML5 y a un formato diff v2 con deteccion de deriva (`PACKED_RAGGED_PYRREV_DRIFT`). No se describen datos de entrenamiento ni pesos, ya que la herramienta se aplica sobre modelos de terceros.

## Capacidades

- Analisis de cache KV: compactacion ragged, medicion de bytes de payload FP16, auditoria de slack de append y metadatos de offsets int32.
- Diseccion de politicas de atencion y expulsion: PyramidKV, AdaKV, SnapKV y variantes proporcionales y fijas.
- Deteccion de consenso entre cabezas y sincronizacion de cabezas en modelos con GQA.
- Analisis de cuantizacion de cache KV en int4 y de retencion de informacion en ventanas de contexto.
- Estudios de comportamiento multilingue, multiturno, CoT, agentes y abstencion.
- Generacion de informes JSON, atlas HTML5 y diffs con deteccion de deriva entre versiones.
- Integracion en CI mediante 26 gates binarios con salida SARIF.
- Servidor MCP con 7 herramientas que exponen los 27 instrumentos.
- Interfaz de linea de comandos `omri` con flags como `--packed-ragged-pyrrev-mri`, `--packed-ragged-pyrrev-jsonl`, `--out` y `--out-html`.

## Casos de uso

- Auditoria de regresiones en modelos: ejecutar `omri` sobre una version nueva de un LLM y comparar el informe con el anterior mediante Diff v2 para detectar deriva en el comportamiento de la cache KV.
- Integracion en pipelines de CI: los 26 gates binarios y la salida SARIF permiten bloquear merges cuando un cambio en el modelo o en el codigo de inferencia altera metricas de cache o de atencion.
- Investigacion de compresion de cache KV: comparar PyramidKV, AdaKV y politicas de expulsion sobre un modelo concreto para decidir que politica reduce memoria sin degradar la calidad medida.
- Optimizacion de despliegue en GPU consumer: el modulo de cache ragged esta disenado para arquitecturas Turing sm_75 como la Tesla T4, lo que permite medir el impacto de la compactacion en hardware de gama media.
- Analisis de cuantizacion: evaluar el efecto de la cache KV en int4 frente a FP16 en retencion de informacion y calidad de respuesta.
- Agentes de analisis automatizado: exponer los instrumentos a traves del servidor MCP para que un asistente ejecute sondas de interpretabilidad bajo demanda.
- Evaluacion multilingue y multiturno: reproducir experimentos de comportamiento en conversaciones largas y en varios idiomas sobre modelos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM de inferencia propia: la herramienta se ejecuta sobre modelos externos, cuyo consumo depende del modelo analizado.
- Los experimentos citados en la model card se realizaron sobre 22 modelos en GPU Tesla T4 (sm_75) sin offload, incluido perfilado con `torch.profiler`.
- El kernel Triton de decode ragged GQA esta marcado como seguro para sm_75, lo que apunta a GPUs Turing o superiores.
- Instalacion mediante `pip install "omri[scan]==1.3.0"` o `cargo install omri --version "=1.3.0"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| OMRI v1.3.0 | Suite de interpretabilidad y analisis de cache KV | 27 instrumentos, gates CI, atlas HTML, MCP | Apache-2.0 | PyPI y crates.io |
| no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni dispone de pesos, por lo que no puede usarse en tareas de inferencia generativa.
- Los 24 preprints asociados son autodepositados en Zenodo y no han pasado revision por pares de revista o conferencia, segun declara el propio autor.
- El repositorio de Hugging Face tiene 0 descargas, 0 likes y 0.0 GB de tamano; no hay evidencia de adopcion externa.
- Los resultados de los experimentos estan ligados a los modelos, prompts y hardware concretos (Tesla T4, sm_75) descritos en la model card; extrapolar a otros modelos requiere reejecutar las sondas.
- La licencia Apache-2.0 permite uso comercial de la herramienta, pero los modelos analizados pueden tener licencias propias que deben revisarse por separado.
- El uso de kernels Triton implica dependencia de la version de Triton y del soporte de la GPU; no se documentan garantias para arquitecturas anteriores a sm_75.
- Riesgo de alucinacion: no aplica a la herramienta, pero los informes son mediciones y no deben interpretarse como garantia de calidad del modelo analizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/a-rk-on/omri
- Sitio web: https://a-rk-on.github.io/#section-omri
- Repositorio GitHub: https://github.com/a-rk-on/omri
- Workflow CI: https://github.com/a-rk-on/omri/actions/workflows/ci.yml
- PyPI: https://pypi.org/project/omri/1.3.0/
- crates.io: https://crates.io/crates/omri
- DOI concepto: https://doi.org/10.5281/zenodo.25320884
- DOI version v1.3.0: https://doi.org/10.5281/zenodo.25665785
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
