# lollipopkit/qwen4-decision-lora

## Resumen

`qwen4-decision-lora` es un adaptador LoRA de tipo decision model desarrollado por el usuario lollipopkit sobre el modelo base `Qwen/Qwen4-35B-A3B-FP8`. A diferencia de un LLM generativo convencional, este adaptador no produce texto autoregresivo: dado un estado (texto, JSON o imagen) y un conjunto de opciones definidas por la peticion, devuelve respuestas tipadas (`choice`, `noul` si/no, `score` ordinal) con probabilidades calibradas extraidas directamente de los logits de la primera posicion de cada opcion. El adaptador es muy pequeno (28,5 millones de parametros entrenables, r=32, alpha=64) y se distribuye como pesos PEFT en safetensors.

La propuesta resulta relevante porque convierte un modelo multimodal de gran escala en un clasificador de decision de un solo pase, con hasta 52 opciones dinamicas por pregunta y cero tokens generados. Esto reduce la latencia (del orden de 13 a 146 ms segun el benchmark) y permite obtener probabilidades calibradas mediante una perdida combinada de entropia cruzada y Brier, con temperaturas por tipo en `calibration.json`. El adaptador esta pensado para tareas de enrutamiento, triaje, control de acceso, abstención y auditoria en pipelines de agentes.

El modelo hereda la arquitectura hibrida y MoE del base Qwen4-35B-A3B, con 40 capas y 256 expertos, y soporta entradas de vision (capturas de UI y dialogos). La licencia es Apache-2.0, igual que el modelo base, y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer hibrido MoE con atencion lineal Gated DeltaNet y Qwen Sparse Attention |
| Parametros totales | 28,5 M entrenables en el adaptador (0,0509% del total del modelo base); el base no se especifica en numero absoluto, solo su nombre (35B-A3B) |
| Parametros activos | 8 expertos enrutados + 1 compartido sobre 256 expertos (por el modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el base se distribuye en FP8) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen4-35B-A3B-FP8`, un modelo base con 40 capas organizadas como 10 bloques de (3 x Gated DeltaNet + 1 x Qwen Sparse Attention), 256 expertos MoE con 8 enrutados y 1 compartido, y una tabla de embeddings n-gram de capa 2 congelada de 20B. Los modulos LoRA objetivo son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z` y `out_proj`, con r=32 y alpha=64.

El entrenamiento uso aproximadamente 18.164 registros multidominio descontaminados en 19 categorias, provenientes de `shenjunhao/OpenJevData-140k` (con descontaminacion estricta por grupo padre frente a `shenjunhao/mmdm`), escenarios practicos bilingues EN/ZH (guardrails de seguridad, activacion de eventos, enrutamiento y abstencion de herramientas, triaje de soporte, grounding RAG, gating de revision de codigo, auditoria de cumplimiento/PII) y alineacion multimodal de dialogos de UI. La perdida combina entropia cruzada y Brier (peso 1.0) sobre distribuciones duras y suaves, con temperaturas por tipo de pregunta en `calibration.json`. El barajado de opciones solo se aplica a tareas `choice` no ordenadas, preservando el orden natural en `score` y `noul`. El adaptador incluye un servidor compatible con OpenJev (`serving/serve_local_decision.py`) con inferencia por lotes multi-pregunta, Read Twice y escalado opcional AutoThink para baja confianza.

## Capacidades

- Decisiones tipadas de un solo pase: `choice` (hasta 52 opciones dinamicas), `noul` (si/no) y `score` (rubrica ordinal).
- Probabilidades calibradas directamente desde logits de la primera posicion, sin generacion de texto.
- Soporte multimodal nativo para imagenes (capturas de UI, dialogos) mediante `apply_chat_template(..., tokenize=True)` con tokenizacion anti-inyeccion.
- Enrutamiento de herramientas y abstencion (tool routing & abstention).
- Gating de seguridad y guardrails (security guardrails, event wake gating).
- Triaje de soporte y enrutamiento a equipos.
- Grounding RAG y gating de revision de codigo.
- Auditoria de cumplimiento y deteccion de PII.
- Capacidades multilingues limitadas a ingles y chino.
- Servicio HTTP con endpoint `POST /v1/systemone` para inferencia por lotes.

## Casos de uso

- Triaje de soporte al cliente: el modelo recibe el mensaje del cliente como `state` y devuelve un `choice` con el equipo adecuado (facturacion, envio, tecnico) y un `score` de urgencia, sin generar texto y con latencia de decenas de milisegundos.
- Enrutamiento de herramientas en agentes: dada la peticion del usuario y el catalogo de herramientas, el adaptador decide que herramienta invocar o si debe abstenerse (`noul`), integrandose en el bucle de decision de un agente.
- Guardrails de seguridad: clasificacion binaria o multietiqueta de contenido potencialmente peligroso antes de ejecutar una accion, con probabilidades calibradas para fijar umbrales.
- Gating de RAG: decidir si la recuperacion es suficiente para responder (`noul`) o si conviene escalar, reduciendo alucinaciones en pipelines de generacion aumentada.
- Auditoria de cumplimiento y PII: deteccion y clasificacion de datos personales en textos o capturas de UI para bloquear o marcar flujos.
- Activacion de eventos: decidir si un evento entrante debe despertar un flujo o ignorarse, con un `score` de prioridad.
- Revision de codigo automatizada: gating que decide si un cambio requiere revision humana o cumple los criterios, a partir del diff como `state`.
- Clasificacion zero-shot multimodal: analisis de capturas de pantalla de UI para decidir la siguiente accion en un flujo de automatizacion.

## Benchmarks y rendimiento

| Benchmark | Split / setup | Accuracy | Decision Index | Brier | ECE | Latencia P50 |
|---|---|---:|---:|---:|---:|---:|
| `JevBench/jevbench` (jevbench-mini) | 240 casos / 2.240 preguntas (1.938 gold, batch=8) | 89,53% | 90,95 | 0,1435 (0,1525) | 0,0563 | 21,2 ms |
| `shenjunhao/mmdm` (16 categorias, estratificado) | 320 items (160 held-out calibrados) | 58,75% | 68,20 | 0,4753 | 0,1364 | 96,3 ms (1x) |
| `typesafeAI/evalsafe-onet` (agreed) | 600 items (choice/noul/score x 200, batch=8) | 68,00% | 73,24 (cal) / 72,49 (raw) | 0,4750 | 0,1088 | 146,0 ms |
| `OmniDecision` (8 dominios disjuntos, EN/ZH + UI) | 450 items (420 texto batch=8 + 30 UI) | 96,44% | 97,34 | 0,0355 | 0,0258 | 13,3 ms |

Comparativa oficial en JevBench-mini (50 relaciones metamorficas):

| Modelo | Coherencia global | REP | BAT | MEA | LOG | CHO | Gold Acc (1.938) | Brier | NLL | Sel@80% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `open-jev-9b` (lider) | 83,85 | 81,94 | 100,0 | 50,25 | 87,08 | 100,0 | 88,44% | 0,1536 | — | — |
| `qwen4-decision-lora` | 82,87 [80,4-85,3] | 85,83 | 100,0 | 63,24 | 95,83 | 69,44 | 89,53% | 0,1435 (0,1525) | 0,3320 | 98,90% |
| `Qwen4-35B-A3B-FP8` (baseline) | 82,18 [79,8-84,5] | 85,56 | 100,0 | 62,01 | 92,50 | 70,83 | 89,11% | 0,1766 (0,1844) | 0,6830 | 96,71% |
| `jevany-gemma-4b` | 81,20 | 81,39 | 100,0 | 51,96 | 83,75 | 88,89 | 87,62% | 0,1565 | — | — |
| `jevany-qwen-4b` | 79,39 | 81,67 | 100,0 | 52,21 | 78,33 | 84,72 | 88,80% | 0,1499 | — | — |

Por tipo de pregunta en jevbench-mini: `noul` (1.152) 97,92% Acc / 0,0552 NLL; `choice` (548) 91,61% Acc / 0,1369 Brier; `score` (238) 44,12% Acc / 0,7790 Brier. Respecto al baseline, la coherencia graduada sube de 92,45 a 94,93, el NLL cae un 51,4% (0,6830 a 0,3320) y el ECE cae un 32,6% (0,0835 a 0,0563).

## Requisitos de hardware

- El adaptador pesa 0,1 GB, pero requiere cargar el modelo base `Qwen4-35B-A3B-FP8` completo en memoria, por lo que la VRAM viene determinada por el base (FP8) y no por el LoRA.
- GPU recomendadas: A100 80 GB, H100 80 GB o similares para el base en FP8; no se especifica el consumo exacto de VRAM del base en la informacion disponible.
- No se confirma que quepa en GPU de consumo (RTX 4090 24 GB) con el base completo; no disponible.
- Despliegue: el repositorio incluye `serving/serve_local_decision.py` (FastAPI/uvicorn) con endpoint `/v1/systemone`; requiere `transformers>=5.26.0`, `peft>=0.22.0`, `flash-linear-attention>=0.6.1`, `xgrammar`, `tiktoken` y `pillow`.
- Latencia reportada: 13,3 ms (OmniDecision), 21,2 ms (jevbench-mini), 96,3 ms (mmdm) y 146,0 ms (evalsafe-onet) en P50, con batch=8 en algunos casos.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Gold Acc (JevBench-mini) | Brier | Licencia |
|---|---|---|---:|---:|---:|---|
| `qwen4-decision-lora` | LoRA decision model sobre Qwen4-35B-A3B | 28,5 M adaptador | no disponible | 89,53% | 0,1435 | apache-2.0 |
| `open-jev-9b` | decision model (lider del leaderboard) | no disponible (9B nominal) | no disponible | 88,44% | 0,1536 | no disponible |
| `jevany-gemma-4b` | decision model | 4B nominal | no disponible | 87,62% | 0,1565 | no disponible |
| `Qwen4-35B-A3B-FP8` (baseline) | LLM generativo multimodal | 35B-A3B | no disponible | 89,11% | 0,1766 | apache-2.0 |

## Limitaciones y advertencias

- El rendimiento en preguntas de tipo `score` es bajo (44,12% de accuracy y Brier 0,7790), muy por debajo de `choice` y `noul`.
- El resultado en `shenjunhao/mmdm` es modesto (58,75% de accuracy), lo que sugiere dificultad en dominios fuera de la distribucion de entrenamiento.
- Solo soporta ingles y chino; no se declaran otros idiomas.
- Requiere el modelo base completo para funcionar, con el coste de VRAM y despliegue asociado.
- No se han publicado datos de sesgos, tasas de alucinacion en generacion (no genera texto) ni evaluaciones de robustez adversarial mas alla de las relaciones metamorficas de JevBench.
- El adaptador esta entrenado para tareas de decision acotadas; no debe usarse como modelo conversacional general.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/lollipopkit/qwen4-decision-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Dataset de entrenamiento: https://huggingface.co/datasets/shenjunhao/OpenJevData-140k
- Dataset de descontaminacion: https://huggingface.co/datasets/shenjunhao/mmdm
- Benchmark JevBench: https://huggingface.co/datasets/JevBench/jevbench
- Benchmark evalsafe-onet: https://huggingface.co/datasets/typesafeAI/evalsafe-onet
