# dappalumbo91/unified-neuron-synapse

## Resumen

`unified-neuron-synapse` (UAN) es un proyecto de arquitectura neurocomputacional en desarrollo activo, mantenido por el usuario dappalumbo91, que implementa una neurona artificial unificada v1 y una sinapsis dinamica v1 inspiradas en mediciones de microcircuitos corticales humanos (L2/3 IT). El repositorio incluye codigo fuente modular, especificaciones matematicas, suites de tests y arneses de benchmark; los artefactos se publican en Hugging Face bajo el identificador `dappalumbo91/unified-neuron-synapse`.

No se trata de un modelo de lenguaje preentrenado con pesos listos para inferencia generativa, sino de un framework de investigacion con implementacion en PyTorch (arquitectura compartimental, conductancia-based y plasticidad sinaptica dinamica). En su version v0.7.0 ha completado una campana congelada de siete capacidades con resultado de 2 Retain, 2 Refine y 3 Reject, y declara explicitamente no reclamar superioridad de rendimiento ni equivalencia biologica antes de mediciones verificadas.

Su relevancia actual es como banco de pruebas reproducible para evaluar si mecanismos neuronales compartimentales (selectividad dendritica, shunting GABA_A, STDP de tres factores) aportan ventajas medibles frente a baselines convencionales (MLPs, redes de punto-neurona, GRUs, CNN 1D), con toda la trazabilidad cientifica publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neurona compartimental conductancia-based (AdEx y variantes K2) con sinapsis dinamica; no es un transformer ni un MoE |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (implementacion PyTorch; no se distribuyen pesos preentrenados) |

## Arquitectura y entrenamiento

La arquitectura se basa en una neurona artificial unificada con compartimentos (soma y dendritas) y mecanismos de conductancia, junto con una sinapsis dinamica que modela depresion/facilitacion a corto plazo (STP) y plasticidad a largo plazo (STDP de tres factores, `ThreeFactorSTDP`). En v0.6.1 se corrigio el timing de STDP con llegada retardada (`t_arrival = t_emit + delay_ms`) y se recalibro el perfil K2 AIS usando exclusivamente los 55 donantes de entrenamiento del cohorte agudo humano L2/3 IT (259 celulas, 67 donantes). Los benchmarks comparan variantes como `P0_AdEx`, `K2_v061_Calibrated` y `UAN_VIP_SST_Pyr_Modulated`.

El entrenamiento y la validacion se estructuran en dos puertas: Gate A (correspondencia biologica con validacion cruzada agrupada por donante y test single-shot sobre 12 donantes no vistos) y Gate B (demostraciones de aprendizaje end-to-end con semillas multiples [101, 202, 303] y senal de ensenanza separada de OP-4a). El ledger cientifico registra 27 resultados estandarizados de 20 campos (19 immutables de v0.6.0 mas 8 anadidos en v0.6.1). El protocolo de la campana v0.7.0 se ejecuto sobre 10 semillas deterministas [101..110] sin enmiendas tras reconciliar la procedencia de semillas de B3.

## Capacidades

- Integracion de senal: reportada como `Retain` en v0.7.0 con `K2_v061_Calibrated` (1.000 frente a 0.493 de `P0_AdEx`) y selectividad de rama de +26.927 mV.
- Procesamiento selectivo: reportada como `Retain` con `UAN_VIP_SST_Pyr_Modulated` (0.927 frente a 0.773 sin modulacion, ganancia de SNR de +10.912 dB).
- Aprendizaje asociativo: reportada como `Refine` con 0.772 a 50 ms y 0.693 a 100 ms.
- Generalizacion OOD: reportada como `Refine` con 0.734 y gap de 0.03.
- Shunting GABA_A especifico de rama dendritica: K2 resuelve +10.051 mV donde `P0_AdEx` no detecta senal (0.000 mV).
- Batching en CPU: con B=256 se obtiene una aceleracion de 67.1x-74.7x frente a `MicrocircuitNetworkV1` escalar.
- Otras capacidades de la campana de siete: 3 resultados `Reject` sin detalle disponible en la informacion proporcionada.
- no disponible: generacion de texto, codigo, matematicas, vision, tool calling, soporte de agentes y capacidades multilingues no estan documentadas para este artefacto.

## Casos de uso

- Investigacion en neurociencia computacional: reproducir mediciones de microcircuitos corticales humanos L2/3 IT y comparar modelos compartimentales frente a baselines mediante los arneses de benchmark incluidos.
- Validacion de mecanismos sinapticos: probar protocolos de STDP de tres factores y STP (u, x) en tareas controladas con timing de llegada retardada, usando la suite de tests de 6 casos de v0.6.1.
- Evaluacion de selectividad dendritica: verificar experimentalmente el efecto de shunting GABA_A por rama con los tests espacialmente segregados y comparar K2 frente a AdEx.
- Diseno de redes plasticas para aprendizaje continuo: usar el protocolo B4 y la auditoria de interferencia (10 semillas, `shared_synapses_fraction = 1.0`) como base para estudiar deadlocks de plasticidad-rigidez.
- Optimizacion de inferencia en CPU: aplicar el batching B=256 (hasta 74.7x de aceleracion) para escalar simulaciones de microcircuitos en entornos sin GPU.
- Reproducibilidad cientifica: integrar los manifiestos SHA-256 y el ledger de 27 registros en pipelines de auditoria de resultados.
- No apto por ahora para aplicaciones de producto (chat, generacion de codigo, agentes): no hay artefactos de inferencia generativa documentados.

## Benchmarks y rendimiento

| Capacidad | Resultado v0.7.0 | Baselines / referencia | Estado |
|---|---|---|---|
| 1. Signal Integration | `K2_v061_Calibrated`: 1.000; selectividad de rama +26.927 mV | `P0_AdEx`: 0.493 | Retain |
| 2. Selective Processing | `UAN_VIP_SST_Pyr_Modulated`: 0.927; SNR +10.912 dB | Sin modulacion: 0.773 | Retain |
| 5. Associative Learning | 0.772 @ 50 ms; 0.693 @ 100 ms | no disponible | Refine |
| 6. Generalization | 0.734 OOD; gap 0.03 | no disponible | Refine |

Resto de capacidades de la campana (3 de 7): estado `Reject`; los valores concretos no estan disponibles en la informacion proporcionada. No se publican resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- Inferencia simulada en CPU: el proyecto reporta batching B=256 con 67.1x-74.7x de aceleracion sobre `MicrocircuitNetworkV1` escalar; no se especifican tiempos absolutos.
- VRAM estimada: no disponible (no hay pesos preentrenados ni precision documentada).
- GPU recomendadas: no disponible; el material citado menciona ejecucion en CPU.
- Encaje en GPU consumer: no disponible.
- Opciones de despliegue: instalacion via `pip install -e ".[dev]"` y ejecucion con `pytest -v`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles salvo el factor de aceleracion relativo por batching.

## Comparativa con modelos similares

| Aspecto | unified-neuron-synapse (v0.7.0) | Modelos neuronales punto-neurona (MLP, GRU, 1D-CNN) | Modelos AdEx estandar (P0_AdEx) |
|---|---|---|---|
| Arquitectura | Compartimental con conductancia y sinapsis dinamica | Capas densas / recurrente / convolucional | Punto-neurona AdEx sin compartimentos |
| Parametros | no disponible | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Rendimiento | 2 Retain, 2 Refine, 3 Reject en protocolo de 7 capacidades | usados como baselines de comparacion | 0.493 en integracion de senal; 0.000 mV en selectividad dendritica |
| Licencia | Apache-2.0 | variable | Apache-2.0 en este proyecto |
| Disponibilidad | Codigo y manifiestos publicos | sin artefacto asociado | como variante dentro del mismo repo |

## Limitaciones y advertencias

- La propia model card declara que la superioridad de rendimiento frente a MLPs, GRUs y CNN 1D es una pregunta experimental abierta, no un resultado confirmado.
- Tres de las siete capacidades de la campana v0.7.0 fueron marcadas como `Reject`; no se documenta aqui su detalle.
- En la auditoria B4 de aprendizaje continuo no se reclama ventaja: `UAN_ThreeFactor_STDP` mostro deadlock de plasticidad-rigidez con `Acc_T2 = 0.295`.
- Gate A tiene pendiente la incorporacion de trazas de voltaje NWB raw (DANDI:002018) y la resolucion de la discrepancia Eyal vs Gooch en `C_m`.
- La procedencia de semillas de B3 requirio una errata (commit `defa4730`) en v0.6.1.
- No se distribuyen grabaciones humanas raw ni datasets restringidos; lo que limita la reproduccion completa sin acceso externo a esos identificadores.
- Riesgo de alucinacion, sesgos linguisticos y comportamiento conversacional: no disponibles, al no existir artefacto de modelo generativo.
- Licencia Apache-2.0: uso comercial y modificacion permitidos siempre manteniendo avisos y condiciones de la licencia; no hay restricciones adicionales documentadas.
- No apto para produccion como modelo de inferencia sin entrenamiento y empaquetado adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/dappalumbo91/unified-neuron-synapse
- Codigo fuente (canonico): https://github.com/dappalumbo91/unified-neuron-synapse
- Referencias biologicas citadas: H01, Dalley 2026, Berg 2021, Peng 2024, Planert 2025, Wilbers 2023
- Dataset de trazas humanas: DANDI:002018 (pendiente de integracion raw)
- Documentos internos citados: `docs/validation/V0_7_0_BENCHMARK_PROTOCOL.md`, `docs/validation/V0_7_0_CAMPAIGN_REPORT.md`, `docs/validation/GATE_A_BIOLOGICAL_CORRESPONDENCE_REPORT.md`, `docs/validation/GATE_B_LEARNING_DEMONSTRATIONS_REPORT.md`, `docs/validation/ERRATUM_v0.6.1_B3_SEED_PROVENANCE.md`, `manifests/SCIENTIFIC_RESULTS_LEDGER.jsonl`
