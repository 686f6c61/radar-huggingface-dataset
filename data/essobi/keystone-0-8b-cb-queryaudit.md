# essobi/KeyStone-0.8B-CB-QueryAudit

## Resumen

KeyStone-0.8B-CB-QueryAudit es un modelo verificador especializado derivado de Qwen/Qwen3.5-0.8B (852.985.920 parametros), desarrollado por el usuario essobi. Implementa un Question-Answer-Gate (QAG) compilado para el banco `qag_cb_query_audit` (version 1.0.0) con 16 slots binarios. Su funcion es evaluar, en una unica pasada causal de forward, criterios de aplicabilidad, compuertas duras (hard gates) y criterios de forma sobre una consulta candidata, en lugar de generar criticas en texto libre o parsear rubricas dinamicas en contexto.

El modelo calcula cada slot mediante `slot_h @ (w_yes - w_no)` usando los IDs de vocabulario sin modificar, con calibracion de temperatura NLL por slot. La evaluacion held-out (n = 159) reporta una mejora sustancial frente al modelo base: AUROC de 0.9649 frente a 0.7058, Pearson r de 0.9394 frente a 0.3876, Brier de 0.0108 frente a 0.1241 y latencia media de 20.73 ms frente a 28.65 ms. Es relevante ahora porque ofrece un mecanismo de auditoria de calidad de prompts rapido, determinista en estructura y de bajo coste computacional, orientado a pipelines de RLVR/GRPO y verificacion automatica de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivado de Qwen/Qwen3.5-0.8B), compilado como clasificador de slots binarios en una pasada de forward |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Pipeline | text-classification |
| Tamano del repositorio | 1.7 GB |
| Slots compilados | 16 slots binarios (`noul`) |
| Campos de estado requeridos | `candidate_query` (obligatorio, max. 1200 caracteres); `target_axes` (opcional, max. 500 caracteres) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-0.8B y se destila en un verificador QAG de pasada unica. Cada criterio se codifica como un slot binario y se puntua mediante el producto interno `slot_h @ (w_yes - w_no)` sobre los IDs de vocabulario originales, con una temperatura `T_k` calibrada por slot a partir de la NLL. Los slots se organizan en cuatro roles: aplicabilidad (`app`: `a_has_axes`, `a_verifiable_stem`, `a_constrained_task`), compuertas duras (`gate`: `G_dangling_ref`, `G_consistent_constraints`, `G_self_spoiler`, `G_meta_scaffolding`, `G_axes_honored`, `G_well_posed_target`, `G_checkable_constraints`), forma (`shape`: `S_authentic_voice`, `S_focused_scope`, `S_non_trivial_leverage`), telemetria (`D_template_cliche`, `D_truncated_or_garbled`) y un slot agregado `PASS`.

Las compuertas condicionales (`G_axes_honored`, `G_well_posed_target`, `G_checkable_constraints`) solo se activan si su slot de aplicabilidad correspondiente lo indica. Las compuertas duras emplean umbrales de corte (cutoff) definidos por slot entre 0.40 y 0.45. El entrenamiento combina destilacion y RLVR/GRPO segun las etiquetas del modelo, con ajuste de temperatura sobre el split held-out (n = 159). El estado de la compuerta de promocion es `PASSED`. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Clasificacion binaria de 16 criterios sobre una consulta candidata en una sola pasada de forward.
- Auditoria de calidad de prompts: deteccion de referencias colgantes (`G_dangling_ref`), autocontencion de la respuesta (`G_self_spoiler`), fugas de andamiaje de prompt (`G_meta_scaffolding`) e inconsistencia de restricciones (`G_consistent_constraints`).
- Evaluacion de conformidad de ejes (`G_axes_honored`) frente a especificaciones `TARGET AXES` de idioma, perfil, estilo o complejidad.
- Verificacion de enunciados bien planteados y de restricciones evaluables.
- Criterios de forma: voz autentica, alcance cohesivo y apalancamiento no trivial.
- Telemetria de defectos sinteticos (clichés de plantilla, truncamiento o texto corrupto).
- Puntuacion agregada `PASS` de calidad global de la consulta.
- Modo de decision interno (`intern-decision`, `jev`) con motor `DecisionEngine` en la libreria `inference`.
- No se documentan capacidades de generacion libre, tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Filtrado de datos para RLVR/GRPO: usar el slot `PASS` y las compuertas duras para descartar consultas mal formadas antes de incluirlas en el bucle de entrenamiento por refuerzo, reduciendo coste frente a generar criticas en texto.
- Auditoria de prompts en plataformas de evaluacion: ejecutar los 16 slots sobre cada consulta candidata para detectar referencias colgantes, fugas de andamiaje o autocontencion antes de que lleguen a modelos generativos.
- Control de calidad en generacion sintetica de datasets: aplicar `D_template_cliche` y `D_truncated_or_garbled` como telemetria para marcar muestras con clichés sinteticos o texto truncado.
- Verificacion de conformidad con especificaciones: usar `G_axes_honored` y `target_axes` para comprobar que una consulta respeta restricciones de idioma, estilo o complejidad definidas en un contrato de datos.
- Monitorizacion de deriva de distribucion: combinar las agrupaciones de slots con el prior de tasa positiva del watchdog (`qag_cb_query_audit=0.4340`) para alertar desviaciones en nuevas tandas de consultas.
- Modulo de recompensa en pipelines de alineacion: servir el veredicto por slot como senal densa de recompensa (auroc 0.9649, Brier 0.0108) en lugar de recompensas de un solo bit.
- Servicio de baja latencia: la inferencia tarda 20.73 ms de media en el split de evaluacion, lo que permite desplegar el verificador como paso síncrono en un pipeline de ingesta de datos.

## Benchmarks y rendimiento

Resultados del split held-out (n = 159) documentados en la model card:

| Track | AUROC | Pearson r | Brier | Hard-Gate FPR | PairWin | Mean Gate r | Latencia |
|---|---|---|---|---|---|---|---|
| Base Qwen/Qwen3.5-0.8B | 0.7058 | 0.3876 | 0.1241 | 0.00% | 100.00% | 0.0511 | 28.65 ms |
| Distilled qag_cb_query_audit | 0.9649 | 0.9394 | 0.0108 | 1.69% | 100.00% | 0.8655 | 20.73 ms |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. Estado de la compuerta de promocion: `PASSED`. Prior de tasa positiva del watchdog: `qag_cb_query_audit=0.4340`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano (852.985.920 parametros y repositorio de 1.7 GB) es compatible con GPUs de consumo, pero no se documenta la huella exacta.
- GPU recomendadas: no disponibles en la documentacion. El ejemplo de Quick Start usa `device="cuda"`.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 0.8B, aunque no se confirma con datos de la model card.
- Opciones de despliegue: `transformers` con el modulo `inference` (`DecisionEngine`); el tag `endpoints_compatible` aparece en el Hub. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 20.73 ms de media en el split held-out. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeyStone-0.8B-CB-QueryAudit | 852.985.920 | no disponible | Verificador QAG de 16 slots | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-0.8B (base) | no disponible en la fuente | no disponible | Modelo generativo base | no disponible en la fuente | Hugging Face |
| Modelos de recompensa / verificadores similares | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la fuente consultada.

## Limitaciones y advertencias

- El modelo solo puntua los 16 slots compilados del banco `qag_cb_query_audit` (version 1.0.0); no es un evaluador general de calidad y no admite rubricas arbitrarias.
- Los umbrales de corte de las compuertas duras (0.40 a 0.45) y las temperaturas por slot estan calibrados sobre un split pequeno (n = 159), por lo que la robustez fuera de distribucion no esta demostrada.
- Existe una tasa de falsos positivos en compuertas duras del 1.69%, que puede rechazar consultas validas.
- No se documentan sesgos conocidos, idiomas soportados ni la composicion del dataset de entrenamiento.
- La licencia Apache-2.0 es permisiva para uso comercial, pero el modelo base Qwen/Qwen3.5-0.8B y el fichero `NOTICE` imponen atribuciones que deben respetarse.
- El repositorio no registra descargas ni likes, lo que indica que no ha sido validado por la comunidad.
- La longitud de contexto no esta documentada, por lo que el comportamiento con consultas muy largas es incierto (aunque los campos de estado tienen limites de 1200 y 500 caracteres).
- No se especifica el soporte de cuantizacion, lo que limita la planificacion de despliegue en entornos restringidos.

## Enlaces

- Hugging Face: https://huggingface.co/essobi/KeyStone-0.8B-CB-QueryAudit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repositorios o demos) adicionales a los indicados.
