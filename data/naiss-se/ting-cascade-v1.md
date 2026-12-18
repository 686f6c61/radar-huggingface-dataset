# naiss-se/ting-cascade-v1

## Resumen

`naiss-se/ting-cascade-v1` es un sistema de decision en cascada de tres niveles con calibracion conformal, desarrollado por NAISS y Renaissance Labs para la revision de casos del sector publico sueco, auditoria de calidad y modelado de recompensas RLVR. No es un modelo unico, sino un repositorio de orquestacion que combina tres modelos de distinta capacidad (`ting-saga-0.4b-v1`, `ting-qwen35-4b-v1` y `ting-gemma4-31b-v1`) mediante un router conformal (`cascade_router.py`) que escala los casos inciertos al siguiente nivel.

El sistema resuelve el problema del coste computacional en clasificacion y revision de documentos legales o administrativos en sueco: el nivel 0 (un encoder de 0,4B) resuelve el 50,7% de los casos en milisegundos con una precision selectiva del 93,53%, y solo los casos con baja confianza se escalan al nivel 1 (Qwen3.5-4B) o al nivel 2 (Gemma-4-31B). El nivel 1 ocupa el primer puesto en SwedishDecisionBench v1 con 94,30 de puntuacion SDB y 95,16% de exactitud.

Es relevante ahora porque propone un patron de despliegue eficiente (cascada con absteccion calibrada) para tareas de clasificacion de alta responsabilidad en un idioma de recursos medios como el sueco, con datos de calibracion abiertos (CC0/PSI) y sin usar sentencias judiciales ni decisiones del Defensor del Pueblo sueco en el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada de tres niveles: encoder (0,4B) + LLM 4B + LLM 31B, con router conformal |
| Parametros totales | No disponible (compuesto: 0,4B + 4B + 31B aproximadamente) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sueco (sv) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (el repositorio contiene configuracion JSON, codigo Python y PDF; no incluye pesos propios) |

## Arquitectura y entrenamiento

El sistema implementa una cascada de decision de tres niveles con enrutamiento por absteccion conformal. El nivel 0 (`ting-saga-0.4b-v1`) es un encoder sueco de 0,4B con escalado de temperatura que actua como juez rapido; el nivel 1 (`ting-qwen35-4b-v1`) se basa en Qwen3.5-4B (Apache-2.0) y el nivel 2 (`ting-gemma4-31b-v1`) en Gemma-4-31B-it. El router (`cascade_router.py`) aplica umbrales conformales definidos en `cascade_config.json` para decidir si un caso se resuelve en el nivel actual o se escala al siguiente.

Los datos de calibracion y entrenamiento de verificadores son de licencia abierta o de dominio publico sueco (CC0 / PSI). Se excluyen explicitamente libros con derechos de autor, sentencias judiciales suecas (`COURTS`), decisiones del Defensor del Pueblo (`jo_tillsyn`) y todos los benchmarks de evaluacion. El dataset `naiss-se/svenska-rl` (CC0-1.0 / Apache-2.0) proporciona pares de verificacion suecos reservados para el control de ECE ≤ 0,05. El sistema se entreno en el supercomputador Berzelius de la Universidad de Linkoping, financiado por la Fundacion Knut y Alice Wallenberg (KAW) y operado por NAISS.

## Capacidades

- Clasificacion y revision de casos administrativos en sueco con niveles de confianza calibrados.
- Enrutamiento conformal con absteccion: el sistema indica cuando no puede decidir con la confianza requerida.
- Generacion de motivaciones legales estructuradas en sueco (nivel 2, Gemma-4-31B).
- Modelado de recompensas RLVR mediante `CascadeRLJudge`, utilizado en el entrenamiento GRPO de la familia Hemma.
- Auditoria de calidad con metricas de calibracion (ECE, precision selectiva a cobertura del 90%).
- Procesamiento eficiente en tres regimenes de coste: milisegundos (nivel 0), segundos (nivel 1) y mayor capacidad (nivel 2).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo sueco (sv).
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Revision de expedientes administrativos en ayuntamientos y agencias suecas: el nivel 0 resuelve aproximadamente la mitad de los casos en milisegundos con 93,53% de precision selectiva, y el router escala solo los inciertos, reduciendo coste computacional sin sacrificar exactitud.
- Auditoria de calidad de decisiones automatizadas: el sistema puede marcar casos con baja confianza conformal para revision humana, usando los umbrales calibrados (`tau_95 = 0,84` en nivel 0) como criterio de absteccion.
- Generacion de motivaciones legales en sueco: el nivel 2 (Gemma-4-31B) produce motivaciones estructuradas para los casos mas dificiles escalados desde niveles inferiores.
- Modelado de recompensas en entrenamiento RLVR: `rl_judge.py` implementa un `CascadeRLJudge` con compuerta conformal utilizable en pipelines GRPO para modelos de la familia Hemma.
- Clasificacion de documentos publicos con requisitos de calibracion: el sistema reporta ECE (0,0287 en nivel 0; 0,0104 en nivel 1; 0,0174 en nivel 2), adecuado para entornos donde la probabilidad de confianza debe ser interpretable.
- Evaluacion comparativa en SwedishDecisionBench v1: el repositorio incluye el leaderboard completo (`sdb_v1_full_leaderboard.md`) y los informes de evaluacion (`cascade_3tier_report.json`) para reproducir resultados.
- Despliegue en entornos con restricciones de coste: al resolver el 50,7% de casos en el nivel 0, el sistema reduce el uso de GPU de mayor capacidad (nivel 2) a los casos realmente dificiles.

## Benchmarks y rendimiento

Resultados en SwedishDecisionBench v1 (top 10):

| Rank | Modelo | SDB Score | Acc (%) | Macro-F1 (%) | ECE ↓ | Sel@90% |
|:---:|---|---:|---:|---:|---:|---:|
| #1 | `naiss-se/ting-qwen35-4b-v1` (nivel 1) | 94,30 | 95,16 | 85,66 | 0,0104 | 98,60 |
| #2 | `naiss-se/ting-gemma4-31b-v1` (nivel 2) | 93,21 | 93,55 | 85,88 | 0,0174 | 97,29 |
| #3 | `kev_myndighet_4b_v1` | 92,52 | 93,46 | 85,63 | 0,0297 | 96,90 |
| #4 | `kev_27b` | 83,58 | 81,21 | 74,86 | 0,0247 | 85,02 |
| #5 | `openjev_27b` | 80,53 | 78,25 | 72,35 | 0,0568 | 81,62 |
| #6 | `naiss-se/ting-saga-0.4b-v1` (nivel 0) | 78,50 | 79,41 | 57,52 | 0,0225 | 83,47 |
| #7 | `typesafe_jev_latest` | 77,68 | 74,63 | 66,09 | 0,0370 | 77,70 |
| #8 | `sven_myndighet_06b_v1` | 76,64 | 77,98 | 63,26 | 0,1160 | 82,42 |
| #9 | `kev_9b` | 76,11 | 74,40 | 62,98 | 0,0467 | 78,63 |
| #10 | `kev_4b` | 71,27 | 68,80 | 57,41 | 0,0823 | 73,46 |

Metricas adicionales del nivel 0: `tau_95 = 0,84`, `ECE = 0,0287`, resuelve el 50,7% de casos con 93,53% de precision selectiva.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, los componentes individuales son un encoder de 0,4B, un LLM de 4B y un LLM de 31B; el nivel 0 cabe en CPU o GPU consumer, el nivel 1 en GPU consumer de gama alta y el nivel 2 requiere GPU de datacenter.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: el nivel 0 (0,4B) y probablemente el nivel 1 (4B) si; el nivel 2 (31B) requiere cuantizacion o GPU de mayor capacidad.
- Opciones de despliegue: el repositorio usa la libreria `transformers` y proporciona `cascade_router.py` como router Python; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: el nivel 0 resuelve casos "en milisegundos" segun la model card; no se proporcionan cifras de latencia ni throughput para los niveles 1 y 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SDB Score | Acc (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `naiss-se/ting-cascade-v1` (cascada) | 0,4B + 4B + 31B | No disponible | Nivel 1: 94,30 | Nivel 1: 95,16 | Apache-2.0 | Hugging Face |
| `kev_myndighet_4b_v1` | 4B | No disponible | 92,52 | 93,46 | No disponible | No disponible |
| `kev_27b` | 27B | No disponible | 83,58 | 81,21 | No disponible | No disponible |
| `openjev_27b` | 27B | No disponible | 80,53 | 78,25 | No disponible | No disponible |
| `typesafe_jev_latest` | No disponible | No disponible | 77,68 | 74,63 | No disponible | No disponible |
| `sven_myndighet_06b_v1` | 0,6B | No disponible | 76,64 | 77,98 | No disponible | No disponible |

La cascada combina tres modelos de distinto tamano; su nivel 1 (4B) supera a todos los modelos comparables del leaderboard en SDB Score y exactitud, mientras que el nivel 0 (0,4B) queda en sexta posicion con un coste computacional mucho menor.

## Limitaciones y advertencias

- Solo soporta sueco (sv); no esta entrenado ni evaluado para otros idiomas.
- El repositorio no contiene pesos propios: es un sistema de orquestacion que depende de los tres modelos referenciados (`ting-saga-0.4b-v1`, `ting-qwen35-4b-v1`, `ting-gemma4-31b-v1`), por lo que su licencia Apache-2.0 no cubre necesariamente los pesos de los modelos subyacentes (Gemma-4-31B-it tiene sus propios terminos).
- Los datos de entrenamiento excluyen sentencias judiciales suecas (`COURTS`) y decisiones del Defensor del Pueblo (`jo_tillsyn`), lo que puede limitar el rendimiento en dominios legales que dependan de esas fuentes.
- Riesgo de alucinacion en la generacion de motivaciones legales del nivel 2 (Gemma-4-31B): no se documentan mecanismos de verificacion de hechos en la model card.
- La calibracion (ECE ≤ 0,05) esta validada en SwedishDecisionBench v1; su transferencia a otros dominios o distribuciones no esta documentada.
- No se proporcionan cifras de latencia ni throughput para los niveles 1 y 2, lo que dificulta dimensionar despliegues en produccion.
- El uso comercial esta permitido por Apache-2.0 para el codigo y la configuracion, pero deben revisarse las licencias de los modelos subyacentes y del dataset `naiss-se/svenska-rl`.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/ting-cascade-v1
- Nivel 0: https://huggingface.co/naiss-se/ting-saga-0.4b-v1
- Nivel 1: https://huggingface.co/naiss-se/ting-qwen35-4b-v1
- Nivel 2: https://huggingface.co/naiss-se/ting-gemma4-31b-v1
- Dataset de calibracion: https://huggingface.co/datasets/naiss-se/svenska-rl
- Embeddings Saga: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Hemma Qwen 35B-A3B: https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.5
- Hemma Gemma 12B: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.5
- Hemma Prelude 9B: https://huggingface.co/naiss-se/hemma-prelude-9b-v0.4
- Paper tecnico (PDF, en el repo): `./paper/ting_decision_cascade.pdf`
- Leaderboard completo (en el repo): `./sdb_v1_full_leaderboard.md`
- Informe de evaluacion (en el repo): `./cascade_3tier_report.json`
