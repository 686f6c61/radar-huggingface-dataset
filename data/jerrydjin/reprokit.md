# jerrydjin/reprokit

## Resumen

`reprokit` no es un modelo de lenguaje, sino un artefacto de software publicado en Hugging Face bajo el identificador `jerrydjin/reprokit`. Se trata de un kit de reproducibilidad y de un arnés compartido de evaluacion (evaluation harness) para la reproduccion del trabajo de Grant y Wang (arXiv 2610.17117), enmarcado en el hackathon NeurIPS 2026 ML Intern Repro. Su funcion principal es la de reproducir en CPU, a partir de ficheros JSON de resumen almacenados, los resultados de intervalo de confianza pareado `B3_full - M` al 95 % de cuatro modos experimentales (`v2`, `table2`, `pretrained` y `random_weights`).

El paquete incluye primitivas de arnes reutilizables: evaluacion de reglas pre-registradas a partir de configuracion YAML, bootstrap vectorizado y test exacto de McNemar (con una extension opcional en Rust via PyO3), cache de activaciones direccionable por contenido, estimador de coste GPU para Modal con libro de limites de gasto, trazado estructurado en JSONL, manifiestos y un wrapper de perfilado con `py-spy`. Esta pensado para investigadores que necesitan auditar o reejecutar experimentos de borrado de conceptos (concept erasure) sin depender de GPU.

Es relevante ahora porque expone de forma explicita y auditable el veredicto `falsified` sobre la comparacion principal de la Tabla 2 del paper original, atribuyendolo a un fallo de codigo oficial (LEACE con mapa identidad) y a una linea base debil. El repositorio esta etiquetado con licencia MIT y no contiene pesos de modelo ni pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es un arnes de evaluacion y reproducibilidad en Python) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio incluye ficheros JSON de resumen en `runtime/`, no pesos) |

## Arquitectura y entrenamiento

El artefacto es un paquete Python 3.11+ gestionado con `uv`, con un nucleo modular: `reprokit.config` y `reprokit.verdict` para configuracion YAML y evaluacion de reglas pre-registradas; `reprokit.stats` para bootstrap vectorizado y McNemar exacto, con aceleracion opcional mediante un crate Rust (`reprokit_hot/`) y retroceso a NumPy cuando no se compila; `reprokit.cache.activations` para cache direccionable por contenido; `reprokit.backends.cost` y `reprokit.backends.modal_backend` para estimacion de coste y control de gasto en Modal; y `reprokit.trace`, `reprokit.manifest` y `reprokit.profile_cli` para trazado JSONL, manifiestos y perfilado.

No hay entrenamiento de ningun tipo: el modo de replay en CPU carga resumenes JSON precalculados y los imprime. Los modos `v2` cubren cuatro modelos (GPT-2, GPT-2 Medium, Pythia-160M y Pythia-410M) y el modo `table2` cubre los ocho modelos de la Tabla 2 del paper, combinando `runtime/v2/summary.json`, `runtime/v3_table2/summary.json` y `runtime/v3b_gated/summary.json`. Los modos `pretrained` y `random_weights` reproducen el resultado v1 de GPT-2 con cinco semillas y el control de inicializacion aleatoria, respectivamente. El repositorio incluye ademas resumenes de trabajo v4 con LEACE funcional y de linea base PC, junto con `VERDICT.md`.

La innovacion tecnica destacable es la separacion estricta entre replay y ejecucion real: `--live` es un marcador de posicion que termina con codigo distinto de cero en lugar de fabricar metricas, y los diagnosticos ausentes (LEACE de precision y auditoria de fuga) se mantienen explicitamente como no ejecutados o sin definir en lugar de rellenarse.

## Capacidades

- Replay en CPU de resumenes de resultados almacenados para los modos `v2`, `table2`, `pretrained` y `random_weights`, imprimiendo intervalos de confianza pareados `B3_full - M` al 95 %.
- Evaluacion de reglas pre-registradas a partir de configuracion YAML, con veredicto estructurado.
- Estadistica reproducible: bootstrap vectorizado y test exacto de McNemar, con extension opcional en Rust y retroceso a NumPy.
- Cache de activaciones direccionable por contenido para reutilizar calculos intermedios.
- Estimacion offline de coste GPU en Modal y libro de limites de gasto (`reprokit estimate`), sin lanzar trabajos.
- Trazado estructurado de ejecuciones en JSONL, generacion de manifiestos con hashes SHA-256 y perfilado mediante `py-spy`.
- Ejecucion de una bateria de tests en CPU (`test_bootstrap`, `test_cache`, `test_modal_cost`, `test_sheaf_adapters`, `test_verdict`).
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues: no es un modelo generativo.

## Casos de uso

- Auditoria de reproducibilidad de un paper: un revisor ejecuta `reprokit run sheaf --backend cpu --mode table2` para verificar los intervalos de confianza almacenados de los ocho modelos de la Tabla 2 sin necesidad de GPU ni de reentrenar.
- Verificacion de controles experimentales: el modo `random_weights` permite comprobar que el control de inicializacion aleatoria del experimento v1 se mantiene consistente frente al resultado con pesos preentrenados.
- Integracion en CI/CD de investigacion: los tests en CPU (`pytest -q --benchmark-disable ...`) se pueden ejecutar en cada commit para detectar regresiones en el arnes estadistico o en los adaptadores de resumen.
- Estimacion de presupuesto de computo: `reprokit estimate --minutes-per-seed 12 --n-seeds 5 --spend-cap 60` calcula el coste de una ejecucion en Modal y aplica un limite de gasto antes de lanzar nada.
- Trazabilidad de experimentos: el trazado JSONL y los manifiestos con SHA-256 permiten reconstruir que ficheros y configuraciones produjeron cada resultado, util para informes de revision por pares.
- Reutilizacion de primitivas estadisticas: un equipo que evalua borrado de conceptos puede importar `reprokit.stats` para bootstrap y McNemar exacto en sus propios experimentos, con aceleracion Rust opcional.
- Perfilado de cuellos de botella: el wrapper de `py-spy` permite identificar puntos calientes en el replay y en las rutinas estadisticas antes de escalar a GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artefacto no reporta metricas de modelos (MMLU, HumanEval, GSM8K u otras); su salida son intervalos de confianza pareados `B3_full - M` al 95 % almacenados en los ficheros de resumen, cuyo valor numerico no se detalla en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modo de replay es exclusivamente CPU y no ejecuta pasadas forward de transformer.
- GPU recomendadas: no aplica para el replay. Las ejecuciones GPU completas viven en `scripts/` y `modal_v3/` del repositorio principal y requieren Modal; el cableado en vivo via `gluing-lc` esta marcado como TODO en `reprokit/experiment.py`.
- Cabe en cualquier maquina consumer: solo requiere Python 3.11+ y las dependencias de `uv sync --all-extras --dev`.
- Opciones de despliegue: ejecucion local con `uv run reprokit ...` o `uv run python -m experiments.sheaf.run --mode table2`; tests con `pytest`. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La compilacion opcional del crate Rust (`maturin develop --release -m reprokit_hot/Cargo.toml`) acelera las rutinas estadisticas, pero no se publican cifras.

## Comparativa con modelos similares

| Herramienta | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| reprokit | Arnes de reproducibilidad y evaluacion | Replay en CPU de resumenes, reglas pre-registradas, estadistica bootstrap/McNemar | MIT | Hugging Face y GitHub (`jerrydjin/sheaf-repro`) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre herramientas comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta codigo, vision, audio, tool calling ni agentes. Cualquier uso en esos terminos es un error de categoria.
- El replay en CPU no reajusta modelos ni ejecuta pasadas forward de transformer; solo imprime intervalos almacenados.
- `--live` no lanza trabajos en Modal ni en GPU: es un marcador de posicion que termina con codigo distinto de cero en lugar de fabricar metricas.
- No recalcula los intervalos de confianza bootstrap a partir de arrays por item; imprime los intervalos del resumen almacenado.
- Los ficheros v1 y v2 no almacenan una precision LEACE, por lo que el diagnostico queda como `LEACE_preserved_diagnostic_not_run`; tampoco almacenan registro de auditoria de fuga, por lo que `leakage_audit_passed` queda sin definir.
- Los resumenes v2/v3/v3b registran resultados historicos de la regla P2 pre-registrada de ZCA de estado completo; el veredicto `falsified` esta acotado estrictamente a la comparacion principal de la Tabla 2 del paper y se apoya en un fallo de codigo oficial (LEACE con mapa identidad) y en una linea base debil.
- Los ficheros JSON por semilla de gran tamano (cientos de MB) no estan incluidos en el repositorio de Hugging Face y residen en el repositorio principal de GitHub.
- El cableado de pasadas forward en GPU via `gluing-lc` esta marcado como TODO; algunas pruebas cientificas (`test_v2_stats.py`, `test_v3_aggregate.py`, `test_leace_v2.py`) requieren `transformers` y `concept-erasure` y solo existen en el repositorio principal.
- Licencia MIT: permite uso comercial, pero el artefacto carece de garantias y su valor depende de la correcta interpretacion del veredicto acotado.

## Enlaces

- Hugging Face: https://huggingface.co/jerrydjin/reprokit
- Repositorio principal: https://github.com/jerrydjin/sheaf-repro
- Paper reproducido (Grant y Wang): https://arxiv.org/abs/2610.17117
- Documentacion del arnes: `REPROKIT.md` (copia de `docs/REPROKIT.md`) y `MANIFEST.json` en el repositorio
- Veredicto: `VERDICT.md` (`docs/VERDICT.md` en el repositorio principal)
