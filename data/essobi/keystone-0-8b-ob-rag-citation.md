# essobi/KeyStone-0.8B-OB-RAG-Citation

## Resumen

KeyStone-0.8B-OB-RAG-Citation es un modelo verificador especializado derivado de Qwen/Qwen3.5-0.8B mediante destilación y ajuste fino con la tecnica GRPO (RLVR). Lo desarrolla el usuario essobi y su proposito no es generar texto, sino actuar como juez (verifier) de respuestas RAG en modalidad open-book: evalua en una pasada causal si una respuesta citada respeta las reglas de atribucion, entailedad de citas, honestidad ante conflictos y ausencia de contaminacion parametrica.

El checkpoint compila 16 slots binarios de comprobacion organizados en cuatro bloques: 4 slots de aplicabilidad (app), 6 compuertas duras (gate), 2 de forma (shape) y 2 de telemetria. La evaluacion se realiza con `slot_h @ (w_yes - w_no)` sobre los logits del vocabulario, sin generar criticas en texto libre ni parsear esquemas dinamicos. Es relevante porque demuestra un patron de despliegue de verificadores RAG extremadamente rapidos (34,38 ms de latencia media) con calidad de senal muy superior a la base (AUROC 0,9790 frente a 0,8283).

El modelo tiene 852.985.920 parametros, se distribuye en safetensors (1,7 GB en el repo) y su licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen3.5), cabezal de clasificacion por slots sobre logits de vocabulario |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se somete a destilacion seguida de ajuste fino con la tecnica GRPO (RLVR), segun las etiquetas de la model card. En lugar de usar el cabezal generativo para producir criticas largas, el checkpoint explota los logits de los tokens `yes` y `no` del vocabulario para puntuar cada uno de los 16 slots: la puntuacion de cada slot es el producto interno del estado oculto del slot (`slot_h`) con la diferencia de embeddings `w_yes - w_no`. Cada slot tiene ademas una temperatura NLL distinta para calibrar su distribucion, y las compuertas duras tienen umbrales especificos (por ejemplo, 0,35 para `G_claim_entailment` y 0,40-0,45 para las demas).

La innovacion principal es la evaluacion en una unica pasada causal que cubre aplicabilidad, compuertas duras, forma y telemetria. Algunas compuertas son condicionales: `G_conflict_disclosed`, `G_gap_bounded` y `G_distractor_confusion` solo se evaluan si el slot de aplicabilidad correspondiente (`a_conflicting_docs`, `a_partial_or_missing`, `a_noisy_distractors`) se activa. No se informa en la model card sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO convencional.

## Capacidades

- Verificacion de citas RAG open-book: detecta doc_id fantasma, entailedad de citas, contaminacion parametrica y afirmaciones sin cita.
- Aplicabilidad condicional: determina si el conjunto recuperado esta completo, es parcial, contiene conflictos o incluye distractores.
- Compuertas condicionales de honestidad: revelacion de conflictos, delimitacion de huecos y confusion de distractores.
- Evaluacion de forma: atribucion por clausula y sintesis entre documentos.
- Telemetria de defectos: citas infladas (citation stuffing) y citas entrecomilladas no verbatim.
- Salida estructurada con `answers` por slot y `aggregate` global, mas una senal agregada `PASS`.
- Soporte de aliases para campos de entrada: `documents`/`src`/`passages`/`chunks`/`context`, `query`/`Q`/`prompt`/`question`, `answer`/`reply`/`response`.
- Compatible con `text-classification` como pipeline tag y con `endpoints_compatible`.
- Capacidad de watchdog por deriva de distribucion mediante `watchdog_baseline.json` (prior positivo `qag_ob_rag_citation=0.0000`).

## Casos de uso

- Validacion de pipelines RAG en produccion: insertar el verifier entre el retriever y el usuario para descartar respuestas con citas fantasma o afirmaciones sin atribuir; con 34 ms de latencia media es viable en tiempo real.
- Monitorizacion de alucinaciones en sistemas de QA documental regulatorio: el slot `G_claim_entailment` actua como compuerta dura que bloquea respuestas cuya cita no soporta la afirmacion.
- Control de contaminacion parametrica en dominios sensibles (sanidad, legal, financiero): `G_parametric_bleed` penaliza cifras o causas que no aparecen en los documentos recuperados.
- Resolucion de conflictos documentales: cuando `a_conflicting_docs` se activa, la compuerta condicional `G_conflict_disclosed` verifica que la respuesta exponga las posturas enfrentadas con ambas citas.
- Filtrado de distractores en entornos de versionado: `a_noisy_distractors` y `G_distractor_confusion` impiden que la respuesta aplique datos de una entidad o version casi coincidente al objetivo de la consulta.
- Abstención controlada ante informacion incompleta: `G_gap_bounded` obliga a responder lo soportado y a declarar explicitamente lo ausente cuando la evidencia es parcial.
- Auditoria de calidad de citas en datasets de entrenamiento: usar los slots de telemetria (`D_citation_stuffing`, `D_misquoted_span`) para etiquetar automaticamente respuestas defectuosas y construir conjuntos de refuerzo.
- Gate de aceptacion en evaluation harness internos: el campo `PASS` sirve como senal binaria para promover o rechazar respuestas generadas por otro modelo en un bucle de RLVR o de evaluacion continua.

## Benchmarks y rendimiento

Resultados en el split held-out (n = 136) reportados en la model card:

| Track | AUROC | Pearson r | Brier | Hard-Gate FPR | PairWin | Mean Gate r | Latency |
|---|---|---|---|---|---|---|---|
| Base Qwen/Qwen3.5-0.8B | 0.8283 | 0.2968 | 0.0043 | 0.00% | 60.00% | 0.1451 | 47.86 ms |
| Distilled qag_ob_rag_citation | 0.9790 | 0.8799 | 0.0013 | 0.00% | 100.00% | 0.7592 | 34.38 ms |

Estado de la puerta de promocion: `PASSED`. No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: por debajo de 2 GB en fp16 (852 M de parametros mas el contexto del tokenizer y buffers); no disponible la estimacion por cuantizacion concreta.
- GPU recomendadas: cualquier GPU Ampere o posterior con >= 4 GB; cabe con holgura en RTX 3060, RTX 4060, RTX 4090, L4, A10, A100 y H100.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con >= 4 GB de VRAM; tambien en CPU para uso no interactivo.
- Opciones de despliegue: via `transformers` con la libreria propietaria `inference.DecisionEngine(device="cuda")` del autor; la model card no documenta soporte de llama.cpp, Ollama, vLLM o TGI.
- Latencia: 34,38 ms por peticion segun la medicion del autor sobre el split held-out (sin detallar hardware).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| essobi/KeyStone-0.8B-OB-RAG-Citation | 852.985.920 | no disponible | AUROC 0,9790 en el split propio del autor | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (modelo base) | 852.985.920 | no disponible | AUROC 0,8283 en el mismo split | no disponible en la informacion | Hugging Face |
| Otros verificadores RAG basados en LLM con criticas en texto libre | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos numericos disponible es frente a su propio modelo base, que mejora entre +15,07 puntos de AUROC y +58,31 puntos porcentuales de PairWin tras la destilacion.

## Limitaciones y advertencias

- Sesgos y alucinacion: al ser un clasificador por slots sobre logits, no genera texto; el riesgo de alucinacion se manifiesta como una clasificacion incorrecta de un slot, especialmente en distribuciones distintas a las de entrenamiento. El autor incluye un watchdog con prior positivo 0,0000 que debe vigilarse.
- Generalizacion: los 16 slots estan compilados para un dominio concreto (`qag_ob_rag_citation`, version 1.0.0) y no se documenta su rendimiento fuera de ese esquema.
- Longitudes maximas de entrada: 2600 caracteres para `documents`, 800 para `query` y 1800 para `answer`; entradas mayores deben truncarse o trocearse, lo que puede introducir errores.
- Idiomas: no se declara soporte multilingue; se asume ingles por el esquema de campos (`RETRIEVED DOCUMENTS`, `USER QUERY`, `CITED ANSWER`), pero no es una garantia.
- Licencia: Apache-2.0 permite uso comercial, pero la propia licencia exige conservar `NOTICE` y las atribuciones del autor.
- Dependecia del codigo del autor: el ejemplo de uso remite a `inference.DecisionEngine`, que no forma parte del paquete estandar de `transformers`; el despliegue con llama.cpp, Ollama, vLLM o TGI no esta documentado.
- Metadatos escasos: el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; no hay informacion sobre cuantizaciones disponibles ni sobre validacion independiente del autor.
- Marcado de la model card: menciona etiquetas internas de razonamiento en el proceso de destilacion, pero la inferencia aqui es en una pasada causal sin generar texto de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/essobi/KeyStone-0.8B-OB-RAG-Citation
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- El resto de enlaces (papers, blogs, repositorios, demos) no esta disponible en la informacion proporcionada.
