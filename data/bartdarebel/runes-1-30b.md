# bartdarebel/runes-1-30b

## Resumen

Runes-1 30B es un ajuste fino (fine-tune) de `meta-models/Muse-Glimmer-30B`, un modelo denso de 29,9 mil millones de parametros con licencia Apache 2.0. Lo desarrolla el usuario bartdarebel y esta especializado en una tarea muy concreta: recibir una peticion en lenguaje natural sobre una interfaz o aplicacion junto con una instantanea compacta del "Application Graph" (unos 600 tokens de JSON) y devolver un JSON de "Atomic Graph Diff" verificado por el runtime de Runes.

La relevancia del modelo radica en su enfoque de salida estructurada con verificacion determinista: cada diff generado pasa por un verificador en TypeScript (`runes.verify()`) que comprueba esquema, integridad referencial, solapamientos de layout, campos de guarda, contraste de tema y reglas de no perdida de datos. El entrenamiento combino SFT con LoRA (rango 16) sobre un dataset sintetico verificado de 3.456 ejemplos y un paso posterior de RLVR/GRPO offline con 200 prompts fuera de distribucion.

El adaptador GRPO se fusiono en los pesos base, por lo que el repositorio contiene pesos BF16 autonomos (13 shards, unos 55,5 GB) que pueden servirse directamente en vLLM o SGLang sin cargar un adaptador separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Muse-Glimmer-30B) |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (max length de entrenamiento: 4096 tokens) |
| Tipos de cuantizacion | BF16 (pesos publicados); FP8 en despliegue vLLM |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (13 shards, ~55,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-models/Muse-Glimmer-30B`, un transformer denso de 29,9B parametros. El ajuste se realizo en dos fases. La primera fue un SFT con LoRA de rango 16, alpha 32 y dropout 0,05 aplicado a 7 modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), con 112.164.864 parametros entrenables (0,3753% del total). Se entreno 1 epoca / 199 pasos con batch efectivo 16, learning rate 6e-5 con decaimiento coseno y 9 pasos de warmup, longitud maxima 4096, sobre una NVIDIA H200 durante 3.968,8 s (66 minutos) con 82,83 GB de pico de memoria GPU y perdida de validacion final 0,0.

El dataset SFT consta de 3.456 ejemplos unicos (3.179 de entrenamiento y 277 de validacion) repartidos en 16 dominios (`energy_grid`, `biotech_lab`, `cold_chain`, `fin_payments`, `robotics_cell`, `maritime_port`, `datacenter_cooling`, `water_treatment`, `rail_telemetry`, `solar_farm`, `semiconductor_fab`, `warehouse_agv`, `hospital_icu`, `telecom_ran`, `mining_haulage`, `aviation_mro`), cubriendo 6 niveles (T1 a T6), 3 topologias de canvas y 8 paletas WCAG AA (4 claras y 4 oscuras). Todas las filas pasaron el verificador real de TypeScript con 0 rechazos.

La segunda fase fue RLVR/GRPO offline con 200 prompts OOD en 8 dominios nuevos (`crm_sales`, `erp_inventory`, `smart_building`, `ev_charging`, `oil_pipeline`, `wind_offshore`, `pharma_coldroom`, `air_cargo`) y 683 comprobaciones declarativas de intencion. Se generaron 800 rollouts (grupo 4, temperatura 0,7, top-p 0,95, max new tokens 1024) puntuados con el verificador TypeScript local. La recompensa combina `json_valid` 0,10, `pure_json` 0,05, `verify_ok` 0,45, ratio de comprobaciones de intencion 0,35 y `parsimony` 0,05. El entrenamiento GRPO duro 12 pasos (2 epocas) con lr 4e-6, `beta_kl` 0,04 y clip epsilon 0,2, en 331,5 s con 77,83 GB de pico de memoria GPU.

## Capacidades

- Generacion de JSON estructurado de "Atomic Graph Diff" con campos `summary` y lista `ops`.
- Salida verificable por un motor determinista externo (`runes.verify()`) que valida esquema, integridad referencial, solapamientos de layout, campos de guarda, contraste de tema y no perdida de datos.
- Razonamiento sobre grafos de aplicacion compactos (~600 tokens de JSON) y peticiones en lenguaje natural.
- Descubrimiento de metricas en vivo (nivel T6), con datos `metrics_live:` exactos de runtime en el 94,44% de las filas del dataset SFT.
- Capacidad de generar diffs con un numero reducido de tokens de salida (media de ~170 tokens frente a ~676 del modelo base).
- Soporte de despliegue en vLLM y SGLang sin adaptador separado.
- Capacidad de vision declarada por los tags del Hub (`image-text-to-text`), aunque la model card no detalla casos de uso multimodales.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Generacion de cambios de interfaz en el runtime Runes: el modelo recibe una peticion en lenguaje natural y una instantanea del Application Graph, y devuelve un diff JSON que el verificador TypeScript valida antes de aplicarse, lo que permite automatizar modificaciones de UI sin revision manual del JSON.
- Creacion de paneles de monitorizacion en dominios industriales: los 16 dominios del dataset SFT (redes electricas, biotecnologia, cadena de frio, puertos, centros de datos, plantas de semiconductores, etc.) cubren casos reales de dashboards operativos con metricas en vivo.
- Descubrimiento de metricas en vivo (nivel T6): el modelo puede emitir bloques KPI que referencian metricas conocidas del grafo, util en escenarios donde las metricas se descubren en tiempo de ejecucion.
- Aplicaciones de operaciones SaaS y flotas autonomas: los dominios OOD usados en GRPO (`saas_ops`, `autonomous_fleet`, `gpu_cluster`, `industrial_plant`) demuestran generalizacion a dominios no vistos en SFT.
- Integracion en pipelines de CI/CD de frontends: al ser un diff JSON pequeno (~170 tokens de media) y verificable, puede insertarse en un flujo automatico que aplique cambios solo si `runes.verify()` pasa.
- Servicio de baja latencia con vLLM y FP8: en la prueba en Modal con una H200 se obtuvieron 1,85 s de latencia p50 y 5,01 s de p95, adecuado para asistentes interactivos de edicion de UI.
- Generacion de paletas y layouts accesibles: el entrenamiento incluye 8 paletas WCAG AA y el verificador comprueba contraste de tema, por lo que el modelo es util en herramientas que generan interfaces conformes a accesibilidad.

## Benchmarks y rendimiento

Resultados sobre 28 escenarios `runes-bench` retenidos (4 dominios no vistos: `industrial_plant`, `gpu_cluster`, `autonomous_fleet`, `saas_ops`):

| Run | JSON valid | Verify pass | Intent pass | Avg completion tokens | p50 latency | p95 latency | Output tok/s |
|---|---|---|---|---|---|---|---|
| Base `Muse-Glimmer-30B` (BF16, HF Jobs) | 100% | 96,43% | 82,14% | 676,4 | 36,9 s | 65,5 s | 18,3 |
| Runes-1 SFT LoRA r=16 (BF16, HF Jobs) | 100% | 96,43% | 89,29% | 170,7 | 7,8 s | 24,7 s | 15,9 |
| Runes-1 SFT + Offline GRPO (BF16, HF Jobs) | 100% | 96,43% | 89,29% | 171,0 | 7,4 s | 24,3 s | 17,2 |
| Runes-1 merged BF16 servido en FP8 (Modal H200, vLLM 0.35.0) | 100% | 96,43% | 89,29% | 169,2 | 1,85 s | 5,01 s | 70,7 |

Resultados por nivel de la ejecucion Modal FP8:

| Tier | Escenarios | Verify pass | Intent pass | Mean reward |
|---|---|---|---|---|
| T1 | 5 | 100% | 60% | 0,93 |
| T2 | 4 | 100% | 100% | 0,97 |
| T3 | 4 | 100% | 100% | 0,97 |
| T4 | 7 | 100% | 100% | 0,97 |
| T5 | 4 | 100% | 100% | 0,97 |
| T6 | 4 | 75% | 75% | 0,79 |

El fallo real en T6 (`saas_t6_discover_rps_and_degraded_kpi`) fue un bloque KPI con `metricKey: "service"`, metrica desconocida en ese grafo, rechazado con `referential_integrity/block_metric_unknown`. Los dos fallos de intencion en T1 fueron discrepancias de nombre de bloque (`alerts_table` frente a `flight_alerts`, y `throughput_chart` frente a `rps_chart`), no errores de layout.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 ocupan unos 55,5 GB, por lo que se necesita al menos ~60 GB de VRAM en BF16. En FP8 el requisito baja aproximadamente a la mitad (~30 GB), aunque no se detalla la cifra exacta en la informacion disponible.
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento y en la prueba de servicio con vLLM 0.35.0), A100 80 GB y H100 80 GB son adecuadas para BF16; para FP8 se requiere hardware con soporte nativo (H100, H200, B200).
- Cabe en GPU consumer: no en tarjetas de 24 GB en BF16; en cuantizaciones de 4 bits (no publicadas oficialmente) podria acercarse a 16-20 GB, pero el autor solo publica BF16.
- Opciones de despliegue: vLLM (probado con `--quantization fp8 --language-model-only --enable-prefix-caching --enable-chunked-prefill`), SGLang (mencionado como compatible), transformers. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: en Modal con una H200 y vLLM FP8, p50 de 1,85 s, p95 de 5,01 s y 70,7 tok/s de salida. En BF16 sobre HF Jobs, p50 de 7,4 s y 17,2 tok/s.
- Memoria GPU en entrenamiento: 82,83 GB de pico en SFT y 77,83 GB en GRPO.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Runes-1 30B | 29,8B denso | no disponible (entrenamiento a 4096) | Diff JSON verificado para runtime Runes | Apache 2.0 | Hugging Face |
| `meta-models/Muse-Glimmer-30B` (base) | 29,9B denso | no disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| Alternativas de "structured output" para UI/JSON | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada. La comparativa mas directa es con el modelo base, sobre el que Runes-1 mejora el intent pass del 82,14% al 89,29% y reduce los tokens de salida de 676,4 a 169,2 (4x menos), con latencia p50 de 1,85 s frente a 36,9 s en FP8 frente a BF16.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el dataset es sintetico y cubre 16 dominios industriales, por lo que el comportamiento fuera de esos dominios y de los 8 dominios OOD de GRPO no esta caracterizado.
- Riesgo de alucinacion: el modelo puede emitir referencias a metricas inexistentes (como el fallo T6 con `metricKey: "service"`), aunque el verificador TypeScript las rechaza; el riesgo es bajo solo si se usa el pipeline con `runes.verify()`.
- Limitaciones de contexto: la longitud maxima de entrenamiento fue 4096 tokens y la instantanea del Application Graph ocupa ~600 tokens, lo que deja margen limitado para peticiones largas; no se especifica la ventana de contexto nativa del modelo base.
- Limitaciones de idioma: solo soporta ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende del runtime Runes y del verificador TypeScript, cuyas condiciones no se detallan en la informacion disponible.
- Caveats de produccion: el modelo esta disenado para una tarea muy especifica (diff JSON de Atomic Graph) y no es un modelo de proposito general; la salida en vLLM puede incluir prefijos como `to=user` que degradan la puntuacion de limpieza JSON (0,05 a 0,02) si no se limpia la salida.
- El repositorio tiene solo 3 descargas y 0 likes en el momento de la consulta, lo que indica un modelo muy reciente y poco validado por la comunidad.
- El modelo base `meta-models/Muse-Glimmer-30B` es de un proveedor no identificado en la informacion disponible; no se detallan sus datos de entrenamiento ni sus sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/bartdarebel/runes-1-30b
- Modelo base: `meta-models/Muse-Glimmer-30B` (no se proporciona URL directa en la informacion disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
