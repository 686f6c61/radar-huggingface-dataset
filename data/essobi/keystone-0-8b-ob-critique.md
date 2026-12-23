# essobi/KeyStone-0.8B-OB-Critique

## Resumen

KeyStone-0.8B-OB-Critique es un modelo de verificacion especializado derivado de Qwen/Qwen3.5-0.8B mediante destilacion, publicado por el usuario essobi en Hugging Face. Su proposito no es generar texto libre, sino actuar como juez de rubrica y verificador ("verifier") en un unico paso causal (*single-pass*): evalua si una critica fundamentada y una posible revision de un borrador son fieles a una fuente de referencia ("oracle source"), si detectan contradicciones y omisiones, y si introducen defectos como fugas de conocimiento parametrico o regresiones.

El checkpoint implementa el banco compilado `qag_ob_critique` (v1.0.0), con 16 slots binarios que cubren criterios de aplicabilidad, gates duros y telemetria. Cada slot se evalua mediante una proyeccion sobre el vocabulario (`slot_h @ (w_yes - w_no)`) con calibracion por temperatura de NLL, lo que permite resolver todos los criterios en una sola pasada hacia delante, reduciendo latencia frente a enfoques de critica libre multi-token.

Es relevante ahora porque encaja en pipelines de RLVR/GRPO como juez programatico barato y determinista: el modelo reporta un AUROC de 0,8922 sobre un split held-out de 164 ejemplos frente a 0,3436 del modelo base, con una latencia media de 48,44 ms y un 0% de falsos positivos en el hard gate. Su tamano (852.985.920 parametros, ~1,7 GB en safetensors) permite desplegarlo en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-0.8B (fine-tune/destilado) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible (el autor define limites por campo: oracle_source 1800 caracteres, prompt 900, draft 1400, critique 1600) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se ha destilado hacia una tarea concreta de clasificacion/verificacion por slots. En lugar de emitir una critica en texto, el *DecisionEngine* del autor evalua 16 slots binarios (categorias `app`, `gate`, `shape`, `telemetry` y un slot final `PASS`) en un unico paso causal, calculando una puntuacion por slot como el producto interno del estado oculto del slot con la diferencia de embeddings del vocabulario entre "yes" y "no". Cada slot cuenta con su propia temperatura calibrada (entre 0,9446 y 1,2852) ajustada sobre el split held-out agrupado por buckets de NLL.

Los criterios compilados cubren deteccion de contradicciones (`a_oracle_mismatch`), omisiones (`a_oracle_omission`), fidelidad del borrador (`a_draft_faithful`), presencia de revision (`a_includes_revision`), gates duros de fidelidad (`G_oracle_faithful_critique`), recall de contradicciones y omisiones, defectos de falsa respuesta y de *bleed-in* parametrico, completitud de la revision, forma de la evidencia (`S_evidence_pinpointing`, `S_surgical_scope`, `S_actionable_delta`) y telemetria de regresiones y fugas de la clave oracle. No se ha documentado en la informacion disponible el numero de tokens ni la composicion del dataset de entrenamiento, ni si se empleo RLHF/DPO; la model card menciona un proceso de destilacion y ajuste de temperaturas sobre el split held-out (`n = 164`).

## Capacidades

- Evaluacion de criticas y revisiones fundamentadas contra una fuente oracle en una sola pasada hacia delante.
- Detecta contradicciones, afirmaciones no soportadas y omisiones de hechos clave.
- Verifica la fidelidad de la revision propuesta al oracle y su completitud frente al prompt del usuario.
- Detecta defectos de falso rechazo sobre borradores ya fieles al oracle.
- Detecta "bleed-in" de conocimiento parametrico ajeno al oracle.
- Senala fugas de la clave oracle o del rubrica de evaluacion en respuestas de usuario.
- Puntuacion por slots individuales y agregado global (`aggregate`), util como recompensa programatica en RLVR/GRPO.
- No es un modelo generativo de texto libre; la model card no documenta capacidad conversacional, tool calling, agentes ni razonamiento multi-paso en el sentido habitual.

## Casos de uso

- Juez verifier en pipelines RLVR/GRPO: se usa el `aggregate` o los slots de gate como recompensa programatica para filtrar rollouts antes de actualizar la politica, aprovechando la baja latencia (~48 ms) y el 0% de FPR en hard gate medido en el split held-out.
- Control de calidad de respuestas RAG: dado un contexto recuperado (`oracle_source`), la respuesta generada (`draft`) y una critica/revision, el modelo comprueba fidelidad al contexto y aisla fugas de conocimiento parametrico antes de servir la respuesta al usuario.
- Filtrado de criticas auto-generadas en pipelines de auto-correccion: se descartan criticas que contradicen el oracle o que introducen regresiones de constraint, evitando bucles de refinamiento erroneos.
- Evaluacion offline de conjuntos de datos de revision: se procesan pares (borrador, critica) para etiquetar automaticamente si la critica cumple los criterios de fidelidad y forma, reduciendo coste frente a revisiones humanas.
- Monitorizacion de deriva en produccion: la model card menciona priors de tasa positiva (`qag_ob_critique=0.0488`) para un *watchdog* de distribucion; el modelo sirve como senal de alerta cuando la proporcion de positivos se desvia.
- Auditoria de trazas de agentes: se comprueba que las respuestas finales de un agente no mencionan la clave oracle ni la rubrica de evaluacion, gracias al slot de telemetria `D_meta_oracle_leak`.
- Componente de verificacion en despliegues ligeros: con 852.985.920 parametros y pesos safetensors de ~1,7 GB, puede co-localizarse en GPU de consumo junto al modelo generador para verificacion en linea.

## Benchmarks y rendimiento

Resultados sobre split held-out (`n = 164`) reportados por el autor durante la destilacion y ajuste de temperaturas:

| Track | AUROC | Pearson r | Brier | Hard-Gate FPR | PairWin | Mean Gate r | Latency |
|---|---|---|---|---|---|---|---|
| Base Qwen/Qwen3.5-0.8B | 0.3436 | -0.2189 | 0.0255 | 0.00% | 12.50% | 0.0687 | 92.70 ms |
| Distilled qag_ob_critique | 0.8922 | 0.8062 | 0.0053 | 0.00% | 100.00% | 0.7108 | 48.44 ms |

Estado de la puerta de promocion: `PASSED`. El autor tambien exporta un prior de tasa positiva de validacion (`qag_ob_critique=0.0488`) en `watchdog_baseline.json`. No se han publicado resultados adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 852.985.920 parametros en fp16 el modelo ocupa aproximadamente 1,7 GB de pesos, aunque la model card no facilita cifras oficiales de VRAM.
- GPU recomendadas: la model card muestra `device="cuda"` como valor por defecto en el `DecisionEngine`; no se recomiendan modelos concretos de GPU.
- GPU de consumo: por tamano de pesos (cerca de 1,7 GB en safetensors), el checkpoint deberia caber en GPU de consumo con al menos 4 GB de VRAM, aunque la model card no certifica esta configuracion.
- Opciones de despliegue: soporte nativo via `transformers` y el modulo `inference.DecisionEngine` citado en la model card; no se documentan integraciones oficiales con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia media de 48,44 ms en el split held-out frente a 92,70 ms del modelo base; no se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Foco | Rendimiento reportado |
|---|---|---|---|---|---|
| KeyStone-0.8B-OB-Critique | 852.985.920 | no disponible | apache-2.0 | Verifier QAG por slots en una pasada | AUROC 0,8922, latencia 48,44 ms (n = 164) |
| Qwen/Qwen3.5-0.8B (base) | no disponible | no disponible | no disponible en la informacion | Generacion general | AUROC 0,3436 en la misma tarea de verificacion |
| Otros modelos de verificacion | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye otros modelos comparables de verificacion por rubrica, por lo que no se puede establecer una comparativa mas amplia.

## Limitaciones y advertencias

- Modelo especializado: no genera texto libre ni mantiene conversacion; su uso fuera de la tarea de verificacion de criticas/revisiones no esta documentado.
- Dataset de evaluacion pequeno: las cifras reportadas provienen de un split held-out de 164 ejemplos, por lo que la generalizacion fuera de esa distribucion no esta validada.
- Sesgos: no disponibles; no se han publicado analisis de sesgos ni evaluaciones multilingues.
- Riesgo de alucinacion: aunque el diseno busca reducir fugas de conocimiento parametrico (slot `G_outside_bleed_in_fix`), no se documenta una tasa de error especifica fuera del split held-out.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; la model card remite a un fichero `NOTICE` para atribuciones, que no esta incluido en la informacion disponible.
- Caveats para produccion: los slots con polaridad `fail` (por ejemplo `G_false_flag_on_faithful`, `D_regression_introduced`) se interpretan como defecto si el modelo responde "yes"; el integrador debe respetar esa polaridad. Los priors de watchdog (`0.0488`) se ajustaron sobre un unico split y pueden requerir recalibracion al cambiar de dominio.
- Hiperparametros de inferencia: cada slot tiene su propia temperatura (0,9446-1,2852) y umbral de gate (0,40-0,45); usar temperaturas por defecto puede degradar la calibracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/essobi/KeyStone-0.8B-OB-Critique
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
