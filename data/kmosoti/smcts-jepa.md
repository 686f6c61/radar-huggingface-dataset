# kmosoti/smcts-jepa

## Resumen

`kmosoti/smcts-jepa` es un checkpoint experimental de un modelo JEPA (Joint Embedding Predictive Architecture) implementado en Rust con el framework Burn 0.22.1 y CubeCL CUDA, desarrollado por el usuario kmosoti. Forma parte del sistema Stratified Model-Constructing Transition System (`smcts`), un proyecto de investigacion neuro-simbolico orientado a inferencia en el borde (edge inference). El modelo no es un LLM generativo: es un predictor de representaciones latentes con regularizacion SIGReg y calibracion conforme, pensado para entornos de control y planificacion con acciones discretas.

El checkpoint contiene 662.786 parametros con dimension de entrada 49 (incluyendo un parche 5x5 de tiles de Crafter), dimension oculta 512, dimension latente 64 y dimension de accion 17. Se entrena en 35 epocas con AdamW y un regularizador 1D Epps-Pulley SIGReg, y se distribuye como pesos JSON portables con un proyector ortogonal R^64 -> R^24 y un cuantil conforme sellado.

Su relevancia es acotada pero especifica: demuestra un flujo completo de entrenamiento, calibracion y despliegue en GPU de consumo (RTX 3050 Ti de 4 GiB) con consumo de 100 MiB de VRAM, lo que lo convierte en una referencia reproducible para pipelines neuro-simbolicos de bajo coste, no en un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (Joint Embedding Predictive Architecture) con regularizacion SIGReg y proyector ortogonal R^64 -> R^24 |
| Parametros totales | 662.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en JSON portable, sin cuantizacion documentada) |
| Idiomas soportados | no disponibles (modelo no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON portable (`smcts.jepa.ckpt.v1`), 8.082.688 bytes, SHA-256 `8ae5e7f6f19b621d80a852174e2970edb7ae9c6dc6791e88844a252a3d04d9d9` |

## Arquitectura y entrenamiento

La arquitectura es un JEPA: un codificador y un predictor que operan en espacio latente en lugar de reconstruir la entrada. La configuracion concreta usa `input_dim=49` (que incluye un parche 5x5 de tiles del entorno Crafter), `hidden_dim=512`, `latent_dim=64` y `action_dim=17`. El checkpoint incluye ademas un proyector ortogonal de R^64 a R^24, estadisticas de norma SIGReg y un cuantil conforme de particion `D_cal` sellado.

El entrenamiento (run `EXP-2026-12-22-003`) se realizo durante 35 epocas con batch size 256, optimizador AdamW (`lr=1.5e-3`, `wd=1e-4`) y un regularizador 1D Epps-Pulley SIGReg, en una Tesla T4 de Google Colab con un tiempo total de 104,9 segundos. La perdida evoluciono de 0,5474 a 0,1666, con `val_pred_mse = 0.1639` y `val_sigreg = 0.0126`. Las estadisticas SIGReg reportan `mean_norm = 7.764` frente a un objetivo de sqrt(63.5) ~ 7.97, `epps_pulley_stat = 0.00773` y colas radiales pesadas (`p95 = 18.77`, `p99 = 40.27`). El cuantil conforme sellado sobre 12.477 residuos en espacio de celdas es `d_cal_quantile = 0.5823` con delta 0.10 y H=5.

## Capacidades

- Prediccion de representaciones latentes en un sistema de transiciones con acciones discretas (17 acciones).
- Control y planificacion dentro del entorno Crafter mediante el sistema smcts.
- Inferencia en el borde con CUDA (CubeCL) y bajo consumo de memoria (100 MiB de VRAM pico).
- Calibracion de incertidumbre mediante prediccion conforme (cuantil `D_cal`).
- Regularizacion de representaciones con SIGReg (estadistico Epps-Pulley).
- Componente neuro-simbolico con coste simbolico de 0,166 ms por episodio.
- No dispone de generacion de texto, codigo, matematicas, vision general ni capacidades multilingues.
- No dispone de tool calling, function calling ni modo de razonamiento multi-paso documentado.

## Casos de uso

- Investigacion en arquitecturas JEPA: el checkpoint sirve como referencia reproducible para estudiar regularizacion SIGReg en espacio latente con un conjunto de datos y ledger publicos.
- Control de agentes en entornos tipo Crafter: el modelo predice transiciones latentes sobre parches 5x5 de tiles y 17 acciones, adecuado para experimentos de planificacion con presupuesto de evaluacion limitado.
- Inferencia en el borde en GPU de consumo: con 100 MiB de VRAM pico y 15,13 W de consumo medio, cabe en tarjetas como la RTX 3050 Ti de 4 GiB y permite despliegues en equipos modestos.
- Calibracion de incertidumbre en produccion: el cuantil conforme sellado (`d_cal_quantile = 0.5823`) permite construir intervalos de prediccion con garantia estadistica sobre residuos en espacio de celdas.
- Planificacion con reduccion de evaluaciones: los resultados reportados muestran una reduccion del 25,2% al 27,0% en evaluaciones GPU mediante ChronoBT y PhaseSaving, util en bucles de busqueda con coste computacional acotado.
- Deteccion de eventos fuera de distribucion: el sistema reporta una reduccion del 64,0% de eventos OOD, aplicable a monitorizacion de agentes en entornos simulados.
- Reproduccion de pipelines Rust + Burn + CubeCL: el checkpoint y su ledger de experimentos permiten validar flujos de entrenamiento e inferencia en Rust sin salir del ecosistema.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Loss de entrenamiento (35 epocas) | 0,5474 -> 0,1666 |
| `val_pred_mse` | 0,1639 |
| `val_sigreg` | 0,0126 |
| `mean_norm` SIGReg | 7,764 (objetivo ~7,97) |
| `epps_pulley_stat` | 0,00773 |
| Cola radial p95 / p99 | 18,77 / 40,27 |
| `d_cal_quantile` (delta=0,10, H=5) | 0,5823 sobre 12.477 residuos |
| Runtime de inferencia (480 episodios) | 37,43 s (35,20 s CUDA) |
| Coste simbolico por episodio | 0,166 ms (~440x ratio neural/simbolico) |
| VRAM pico | 100 MiB / 4.096 MiB (2,4%) |
| Potencia media / pico | 15,13 W / 15,65 W |
| Temperatura maxima | 56,1 C |
| H1-neural vs CEM plano (B=256) | +68,75 pp |
| H2-neural (ChronoBT + PhaseSaving) | -25,2% a -27,0% evaluaciones GPU |
| H4 (eventos OOD) | -64,0% |
| `D2_ANNEALED` solve rate | 72,92% (SurvivalHazard 67% vs 33% D2 fijo / 0% D1 sin anclar) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 100 MiB pico medidos en el checkpoint Phase 1.
- GPU validadas: RTX 3050 Ti (4 GiB, CUDA sm_86, 1350 MHz bloqueados).
- Cabe en cualquier GPU de consumo con soporte CUDA sm_86 o superior; no se han documentado pruebas en A100, H100 ni RTX 4090.
- Opciones de despliegue: inferencia nativa via Burn 0.22.1 + CubeCL CUDA en Rust; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,166 ms por episodio en el nucleo simbolico; 35,20 s de inferencia CUDA para 480 episodios (76.226 llamadas al predictor y 14.967 codificaciones).
- Consumo: 15,13 W medios y 15,65 W pico, con 0 MiB de VRAM tras la salida.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (JEPA con control neuro-simbolico en Rust) con los que contrastar parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo experimental de investigacion: 0 descargas y 0 likes en el momento de la ficha, sin validacion externa documentada.
- No es un modelo de proposito general: no genera texto, codigo ni responde a instrucciones; su dominio esta restringido al entorno Crafter y al sistema smcts.
- El checkpoint se distribuye como JSON portable (`smcts.jepa.ckpt.v1`), no como safetensors ni GGUF; requiere el runtime Rust/Burn correspondiente para cargarse.
- Las colas radiales de SIGReg son pesadas (`p99 = 40.27` frente a `mean_norm = 7.764`), lo que indica representaciones con valores atipicos que pueden afectar a la calibracion en dominios distintos al de entrenamiento.
- El cuantil conforme (`d_cal_quantile = 0.5823`) solo garantiza cobertura bajo el supuesto de intercambiabilidad con la particion `D_cal`; fuera de esa distribucion la garantia no se sostiene.
- No hay informacion sobre sesgos, alucinacion ni comportamiento multilingue porque el modelo no opera en dominio linguistico.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta soporte, mantenimiento ni compatibilidad hacia atras del esquema de checkpoint.
- Los resultados de rendimiento provienen de un unico entorno hardware (RTX 3050 Ti con frecuencia bloqueada y gobernador de rendimiento fijado); no hay datos de reproducibilidad en otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/kmosoti/smcts-jepa
- Datasets pareados: https://huggingface.co/datasets/kmosoti/smcts-datasets
- Codigo fuente y ledger de experimentos: https://github.com/kmosoti/smcts
- Ledger de experimentos: `docs/experiments/ledger.jsonl` y `docs/experiments/LEDGER.md` en el repositorio anterior
