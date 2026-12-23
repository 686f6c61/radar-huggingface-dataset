# essobi/KeyStone-0.8B-OB-SeedQuery

## Resumen

KeyStone-0.8B-OB-SeedQuery es un checkpoint especializado derivado de Qwen/Qwen3.5-0.8B por el usuario essobi. No es un generador de texto convencional: es un verificador "Question-Answer-Gate" (QAG) de un solo paso que evalua 16 criterios binarios compilados en una unica pasada causal hacia adelante. Su funcion es juzgar si una consulta generada sinteticamente es valida respecto a un pasaje semilla, sin necesidad de producir criticas libres ni de interpretar esquemas de rubrica en contexto.

El modelo resuelve un problema concreto de los pipelines RLVR/GRPO: la evaluacion de consultas sinteticas abiertas suele requerir juicios largos y costosos por consulta. KeyStone sustituye esa generacion por una clasificacion de 16 slots binarios mediante el producto escalar de la representacion del slot con la diferencia de logits de los tokens "yes" y "no", con temperatura NLL calibrada por slot. Segun la evaluacion held-out del autor (n = 143), el checkpoint mejora el AUROC de 0,6760 a 0,9248 y el Pearson r de 0,2368 a 0,8489 respecto al modelo base, con 28 ms de latencia media.

El modelo tiene 852.985.920 parametros, se distribuye en safetensors bajo licencia Apache-2.0 y su pipeline declarado en el Hub es text-classification. Es relevante ahora porque demuestra un patron de despliegue frugal para verifiers: un modelo de menos de 1.000 millones de parametros, sin llamadas de generacion adicionales, ejecutable en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen/Qwen3.5-0.8B (familia qwen3_5); verificador QAG de 16 slots binarios evaluados en una unica pasada forward |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos safetensors sin cuantizar en el repo) |
| Idiomas soportados | No disponible en metadatos del Hub; el slot G_lang_and_type evalua correspondencia con un target_language externo |
| Licencia | Apache-2.0 (con fichero NOTICE de atribuciones) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-0.8B, un transformer causal de aproximadamente 853 millones de parametros. La innovacion no esta en el backbone sino en la cabeza de decision: el modelo no genera texto sino que puntua 16 slots definidos en una rubrica compilada ("qag_ob_seed_query", v1.0.0). Cada slot se evalua con la operacion `slot_h @ (w_yes - w_no)` sobre los IDs de vocabulario originales del modelo base, y cada uno lleva su propia temperatura NLL para calibrar la probabilidad (valores entre 0,9434 y 1,3458 en la tabla del autor).

Los slots se agrupan por rol: 4 de aplicabilidad (`app`) que seleccionan la rama (positiva, gap, ambigua, absurda), 7 gates (`gate`) que comprueban si la consulta es respondible, decontextualizada, del idioma y tipo pedidos, libre de copia literal y sin fuga de metadatos, 2 de shaping (`shape`) que miden ajuste de estilo y complejidad, y 2 de telemetria. El slot `PASS` resume la validez global. Hay cortes de gate a 0,45 y 0,50. El autor indica que hubo un proceso de destilacion y ajuste de temperaturas sobre la particion held-out, con estado de "Promotion Gate Status: PASSED". No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Clasificacion binaria multi-slot de consultas generadas frente a un pasaje semilla (16 judgements en una pasada).
- Evaluacion de aplicabilidad de rama: positiva, gap (dato ausente sin distractor), ambigua (distractor del mismo tipo) y absurda (premisa refutable por el pasaje).
- Gates duros de validez: answerabilidad, ausencia de deixis colgante, coincidencia de idioma y tipo, deteccion de copia literal y de fuga de metadatos o etiquetas XML.
- Shaping de estilo y complejidad frente a un perfil y unos ejes declarados.
- Telemetria de defectos como el auto-spoiler de la respuesta objetivo.
- Consumo de estado estructurado con tres campos obligatorios: seed_doc (max. 2200 caracteres), axis_spec (max. 600) y query (max. 1000).
- Actua como verifier en lazos RLVR/GRPO: decide si una consulta sintetica pasa el filtro de validez.
- API de inferencia propia (modulo `inference.DecisionEngine`) con metodos `.predict()` y salida con campos `answers` y `aggregate`.
- No se documentan capacidades de generacion libre, tool calling, uso de agentes ni vision, pese a que el tag del Hub incluye "image-text-to-text".

## Casos de uso

- Filtrado de preguntas sinteticas en pipelines RLVR: colocar el modelo como verificador entre el generador de consultas y el bucle de recompensa para descartar consultas inrespondibles o con premisas falsas antes de consumir GPU en la respuesta. El checkpoint lleva el AUROC del 0,6760 al 0,9248 en la particion held-out del autor, con 28 ms por juicio.
- Generacion de bancos de evaluación controlados: la rama `a_branch_*` permite etiquetar cada consulta como positiva, gap, ambigua o absurda, lo que sirve para construir datasets de QA de contexto largo con dificultad estratificada.
- Deteccion de preguntas que copian texto del pasaje: el gate `G_verbatim_lift` (polaridad fail a 0,45) bloquea consultas que reproducen una frase o clausula larga del documento semilla, un defecto frecuente en generacion sintetica.
- Control de calidad editorial de preguntas generadas por LLM en una base de FAQs: el modelo comprueba decontextualizacion (sin "the passage" ni deixis colgante), idioma y tipo de consulta, y ajuste de estilo al perfil del usuario en una sola pasada.
- Vigilancia de fuga de metadatos en pipelines internos: el gate `D_rubric_leak` (corte 0,50) detecta consultas que exponen nombres de ejes, etiquetas XML o instrucciones de generacion, protegido por un watchdog con prior de tasa positiva 0,4286.
- Servicio de verificacion de baja latencia en produccion: con 28 ms medios por decision y una API de carga unica, es adecuado para endpoint sincrono detras de un generador de consultas o para servir como microservicio de gateo en vLLM.
- Auditoria retrospectiva de datasets QA: ejecutar el modelo sobre un corpus existente para estimar la tasa de consultas ambiguas, absurdas o contaminadas por copia literal, usando la salida por slot como telemetria agregada.
- Investigacion sobre distillation de verifiers: el checkpoint documenta temperaturas por slot y una comparacion base frente a destilado, lo que lo convierte en referencia reproducible para quien quiera aplicar la misma receta a outros bancos (`qag_*`).

## Benchmarks y rendimiento

Evaluacion held-out del autor sobre n = 143 casos durante la destilacion y el ajuste de temperaturas:

| Track | AUROC | Pearson r | Brier | Hard-Gate FPR | PairWin | Mean Gate r | Latencia |
|---|---|---|---|---|---|---|---|
| Base Qwen/Qwen3.5-0.8B | 0,6760 | 0,2368 | 0,0187 | 0,00 % | 60,00 % | 0,1742 | 37,16 ms |
| Distilled qag_ob_seed_query | 0,9248 | 0,8489 | 0,0045 | 0,00 % | 100,00 % | 0,8512 | 28,00 ms |

Estado del gate de promocion declarado: PASSED. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks publicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en bf16/fp16 (852.985.920 parametros x 2 bytes mas overhead de activaciones por contexto, no disponible con precision). En cuantizacion de 8 bits rondaria 0,9 GB y en 4 bits aproximadamente 0,5 GB; el repo no distribuye pesos cuantizados.
- GPU recomendadas: cualquiera con al menos 3-4 GB libres para bf16, por ejemplo RTX 3060 12 GB, RTX 4060, RTX 4090, L4, A10, A100 y H100. El cuello de botella no es memoria sino la latencia por decision.
- Cabe en GPU de consumo: si, incluidas RTX de gama media y tarjetas integradas con 8 GB o mas compartidos; tambien en CPU para lotes pequenos si se aplica cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama y TGI pueden cargar el backbone Qwen3.5, pero la logica de slots QAG y la calibracion por temperatura dependen del modulo `inference.DecisionEngine` del repo, que es la via de despliegue documentada. vLLM es viable para el backbone, no para la formula `slot_h @ (w_yes - w_no)` sin reimplementacion.
- Latencia y throughput: 28,00 ms por decision en el entorno del autor; el modelo base tardaba 37,16 ms. No se especifica hardware ni batch para esas cifras, ni se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea QAG | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeyStone-0.8B-OB-SeedQuery | 852.985.920 | No disponible | AUROC 0,9248 (held-out n=143) | Apache-2.0 | Hugging Face, repo de 1,7 GB |
| Qwen/Qwen3.5-0.8B | No disponible | No disponible | AUROC 0,6760 como verificador directo | Apache-2.0 | Hugging Face |
| Verificadores basados en LLM generativo (critica libre) | Depende del backbone | Depende del backbone | No comparable: latencia de cientos de tokens frente a 28 ms | Variable | Depende del modelo |

No se han identificado en la informacion proporcionada otros verificadores QAG compilados para Sistemas de evaluacion equivalentes; las alternativas mas cercanas serian el propio backbone Qwen3.5-0.8B o verifiers generativos, sin datos cuantitativos que permitan una comparacion directa.

## Limitaciones y advertencias

- La evaluacion held-out es pequena (n = 143) y corresponde a un unico banco (`qag_ob_seed_query`, v1.0.0); generalizar a otros bancos requiere recompilar slots y recalibrar temperaturas.
- El modelo no genera texto libre: devuelve decisiones binarias por slot. No debe usarse como asistente conversacional.
- Depende de un contrato de estado estricto (seed_doc, axis_spec, query con maximos de 2200, 600 y 1000 caracteres); entradas que superen esos limites no estan cubiertas por la documentacion.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, con la condicion de mantener avisos y el fichero NOTICE.
- No hay informacion sobre sesgos, composicion de datos de entrenamiento, idiomas garantizados ni evaluacion fuera del conjunto sintetico del autor.
- El pipeline del Hub declara text-classification, pero los tags incluyen image-text-to-text; no hay documentacion que respalde capacidades de vision, por lo que deben considerarse no soportadas.
- La API `DecisionEngine` vive en un modulo `inference.py` del repositorio; no es un formato estandar y su mantenimiento no esta garantizado.
- Riesgo de alucinacion en sentido clasico es bajo al no generar texto, pero un falso positivo en un gate duro puede admitir consultas invalidas; el autor reporta 0,00 % de FPR en gates duros, cifra que conviene vigilar con el watchdog de deriva (prior 0,4286).
- Modelo con 0 descargas y 0 likes en el Hub en el momento de redactar la ficha: sin comunidad ni soporte externo verificado.

## Enlaces

- Hugging Face: https://huggingface.co/essobi/KeyStone-0.8B-OB-SeedQuery
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
