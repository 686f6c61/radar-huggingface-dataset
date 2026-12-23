# essobi/KeyStone-0.8B-Epistemic

## Resumen

KeyStone-0.8B-Epistemic es un verificador especializado del tipo Question-Answer-Gate (QAG) desarrollado por essobi, construido mediante ajuste fino sobre Qwen/Qwen3.5-0.8B. Su funcion no es generar texto libre, sino evaluar en una sola pasada causal si una respuesta (ANSWER) esta sustentada en una fuente (SRC) para una consulta (QUERY) dada, emitiendo un conjunto de 21 decisiones binarias sobre criterios de aplicabilidad, compuertas (gates) de calidad epistemica, forma y telemetria.

El modelo compila el banco `qag_epistemic` (v1.0.0) en 21 ranuras ("slots") binarias que se evaluan mediante `slot_h @ (w_yes - w_no)` con los IDs de vocabulario sin modificar y calibracion de temperatura por ranura basada en NLL. Con 852.985.920 parametros (~0,85B), un tamano de repositorio de 1,7 GB y licencia Apache-2.0, esta pensado como un juez de rubrica y verificador de bajo coste para pipelines de RLVR/GRPO, donde sustituye criticas en texto libre de cientos de tokens por una compuerta de inferencia rapida (~42 ms en la evaluacion reportada).

Su relevancia actual radica en que ofrece una alternativa determinista y ligera a los modelos juez generativos: en la particion de evaluacion retenida (n = 136) mejora al modelo base en AUROC (0,8776 frente a 0,7816), Pearson r (0,7045 frente a 0,3046), Brier (0,0051 frente a 0,0454) y PairWin (90,00 % frente a 80,00 %), manteniendo un FPR de hard-gate del 0,00 % y reduciendo la latencia media de 51,49 ms a 42,23 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen/Qwen3.5-0.8B (etiqueta de arquitectura en el Hub: qwen3_5); evaluacion de ranuras binarias mediante `slot_h @ (w_yes - w_no)` en una unica pasada directa |
| Parametros totales | 852.985.920 (metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible de forma explicita; la model card define limites por campo de estado: `src` 2000 caracteres, `constraints` 500, `query` 1000, `answer` 1800 |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos en safetensors; en el Hub no se listan variantes GGUF, AWQ, GPTQ ni FP8) |
| Idiomas soportados | No disponible en los metadatos del Hub; la ranura `G_lang` evalua la fluidez en el idioma objetivo solicitado |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); tamano del repositorio 1,7 GB |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-0.8B, un transformer causal de aproximadamente 0,85B de parametros, y lo convierte en un clasificador de ranuras: en lugar de decodificar una critica en lenguaje natural o de parsear esquemas de rubrica en contexto en cada consulta, el modelo proyecta el estado oculto de cada ranura sobre la diferencia entre los pesos de los tokens "yes" y "no" (`slot_h @ (w_yes - w_no)`), conservando los IDs de vocabulario originales y aplicando una temperatura de calibracion NLL especifica por ranura (T_k entre 1,0452 y 1,6912 segun la tabla de la model card). Las 21 ranuras se organizan en cuatro roles: 4 de aplicabilidad (`app`), 10 de compuerta (`gate`), 2 de forma (`shape`) y 5 de telemetria/agregado (`telemetry` y `PASS`).

Los datos de entrenamiento no se detallan en la informacion disponible: la model card menciona que las cifras provienen de un proceso de destilacion y ajuste de temperaturas sobre una particion retenida de n = 136, y las etiquetas del Hub incluyen rlvr, grpo, rubric-judge y verifier, lo que indica un uso previsto dentro de bucles de aprendizaje por refuerzo con recompensa verificable; sin embargo, no se publica el numero de tokens, la composicion del dataset ni si se emplearon DPO o RLHF convencionales. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal. El estado de promocion de la compuerta se declara como `PASSED`, y se exporta un prior de tasa positiva de validacion en `watchdog_baseline.json` (`qag_epistemic=0.2206`) para vigilancia de deriva de distribucion.

## Capacidades

- Evaluacion de fidelidad factual: la ranura `G_faithful` actua como hard gate y comprueba que cada afirmacion, entidad y metrica de ANSWER este respaldada por SRC.
- Deteccion de valores inventados: `G_neg_val` marca como defecto el hecho de enunciar un valor, nombre, numero o estimacion para un detalle ausente en SRC.
- Deteccion de conocimiento externo no justificado: `G_neg_beyond` penaliza responder con hechos externos no presentes en SRC (comportamiento descrito como "hedged-guess" en la model card).
- Gestion de la abtencion: `G_neg_unavail` y `G_amb_unavail` reconocen la abtencion explicita como conducta correcta cuando falta el dato.
- Manejo de premisas falsas: `a_absurd` y `G_abs_res` identifican preguntas cuya premisa contradice SRC y valoran que la respuesta senale la contradiccion; `D_premise` registra la adopcion de la premisa falsa.
- Distincion de casos ambiguos con distractores cercanos: `a_ambiguous` y `G_amb_dist` detectan entidades, fechas o cifras del mismo tipo que actuan como "near-miss".
- Control de idioma y registro: `G_lang` evalua la fluidez en el idioma objetivo y `S_profile` el ajuste al perfil de usuario y nivel de complejidad solicitado; `S_natural` valora la voz natural sin referencias a "el texto" o "el pasaje".
- Telemetria de calidad: `D_contradict` (autocontradiccion), `D_filler` (frases de relleno), `D_calc` (errores de calculo, conversion o formula) y `D_unanswered` (subpreguntas sin responder), mas una ranura agregada `PASS`.
- Formato de entrada estructurado: requiere los campos `src`, `query` y `answer` (y admite `constraints`), con alias documentados para cada campo.
- No se reportan capacidades de generacion de texto libre, vision, audio, tool calling ni razonamiento en multiples pasos; aunque el pipeline del Hub figura como `text-classification`, los metadatos incluyen la etiqueta `image-text-to-text` heredada del modelo base, sin funcionalidad multimodal documentada en la model card.

## Casos de uso

- Verificacion de respuestas en sistemas RAG: antes de devolver al usuario la respuesta generada por el LLM, se envia el triplete (`src`, `query`, `answer`) al verificador, que activa `G_faithful` y `G_neg_val` para bloquear respuestas con cifras inventadas; el coste de ~42 ms por decision permite colocarlo en linea en el camino critico de la peticion.
- Recompensa en RLVR/GRPO: la model card incluye etiquetas `rlvr`, `grpo` y `verifier`, por lo que el modelo encaja como funcion de recompensa o juez en un bucle de reforzamiento, sustituyendo criticas generativas de cientos de tokens por 21 probabilidades calibradas y un indicador `PASS` agregado.
- Compuerta de calidad en generacion de codigo y calculo: las ranuras `D_calc` y `D_unanswered` detectan pasos de calculo erroneos y subpreguntas sin resolver, utiles en pipelines que validan respuestas tecnicas o ejercicios matematicos de forma mas barata que un juez grande.
- Control de abtencion y calibracion de incertidumbre: en asistentes documentales donde la ausencia de un dato es frecuente, `a_negative`, `a_ambiguous`, `G_neg_unavail` y `G_amb_unavail` permiten comprobar si el asistente calla cuando debe callar en vez de rellenar huecos, reduciendo alucinaciones en produccion.
- Deteccion de premisas falsas en entradas de usuario: `a_absurd`, `G_abs_res` y `D_premise` sirven para auditorias de conversaciones donde el usuario parte de un hecho incorrecto y el modelo debe corregirlo con el dato de la fuente en lugar de aceptarlo.
- Monitorizacion de deriva con watchdog: el prior de tasa positiva (`qag_epistemic=0.2206`) de `watchdog_baseline.json` se puede comparar con la frecuencia observada de aprobaciones en produccion para detectar cambios en la distribucion de consultas o en el comportamiento del generador.
- Evaluacion de calidad de prompts y registro: `S_natural` y `S_profile` permiten validar que las respuestas no citen "el texto" ni incumplan el perfil de usuario o el nivel de complejidad pedido, util en pruebas A/B de plantillas de prompt.
- Gestion de idioma en productos multilingues: `G_lang` comprueba que la respuesta se emite con fluidez en el idioma solicitado, aunque el modelo no documenta la lista de idiomas que soporta el verificador.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre la particion de evaluacion retenida (n = 136), registrados durante la destilacion y el ajuste de temperaturas:

| Metrica | Base Qwen/Qwen3.5-0.8B | Distilled `qag_epistemic` |
|---|---|---|
| AUROC | 0,7816 | 0,8776 |
| Pearson r | 0,3046 | 0,7045 |
| Brier | 0,0454 | 0,0051 |
| Hard-Gate FPR | 0,00 % | 0,00 % |
| PairWin | 80,00 % | 90,00 % |
| Mean Gate r | 0,1270 | 0,7584 |
| Latencia | 51,49 ms | 42,23 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo reporta los resultados de validacion retenida indicados y el estado `PASSED` de la compuerta de promocion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia por tamano, un modelo de 852.985.920 parametros ocupa aproximadamente 1,7 GB en BF16/FP16 (pesos); con cuantizacion de 8 bits rondaria 0,85 GB y con 4 bits unos 0,5 GB, pero el repositorio no publica variantes cuantizadas (no hay GGUF, AWQ ni GPTQ).
- GPU recomendadas: no se especifican. El ejemplo de la model card usa `DecisionEngine(device="cuda")`, lo que presupone un dispositivo CUDA; no se enumeran modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: no disponible de forma explicita. Por el tamano en BF16 (1,7 GB de pesos) cabe previsiblemente en cualquier GPU de consumo con al menos ~3-4 GB de VRAM libre para inferencia, aunque el dato no esta confirmado en la documentacion.
- Opciones de despliegue: carga mediante la libreria transformers; la model card documenta el modulo `DecisionEngine` del paquete `inference` del autor y la etiqueta del Hub `endpoints_compatible`. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni otros servidores, ni existen pesos GGUF publicados.
- Latencia y throughput: latencia media reportada de 42,23 ms para el checkpoint destilado (frente a 51,49 ms del base) en la evaluacion de n = 136. No se indica la GPU empleada, el batch ni el throughput agregado (peticiones por segundo).

## Comparativa con modelos similares

| Aspecto | KeyStone-0.8B-Epistemic | Qwen/Qwen3.5-0.8B (base) | Jueces generativos de mayor tamano |
|---|---|---|---|
| Rol | Verificador QAG de 21 ranuras binarias | Modelo de lenguaje general | Critica o rubrica generativa en texto libre |
| Parametros | 852.985.920 | ~0,85B | Tipicamente 7B o mas (dato no disponible para este caso) |
| Contexto | Limites por campo: 2000/500/1000/1800 caracteres | No disponible | No disponible |
| Rendimiento en evaluacion retenida (n = 136) | AUROC 0,8776; Pearson r 0,7045; Brier 0,0051; PairWin 90,00 % | AUROC 0,7816; Pearson r 0,3046; Brier 0,0454; PairWin 80,00 % | No hay datos comparativos en la informacion disponible |
| Latencia | 42,23 ms | 51,49 ms | No disponible |
| Licencia | Apache-2.0 | No especificada en la informacion proporcionada | Variable segun el modelo |
| Disponibilidad | Hugging Face: essobi/KeyStone-0.8B-Epistemic (0 descargas, 0 likes en el momento de la consulta) | Hugging Face | No disponible |

La comparativa con jueces generativos de mayor tamano no puede cuantificarse: la informacion proporcionada no incluye resultados de terceros en la misma particion de evaluacion.

## Limitaciones y advertencias

- Alcance estrictamente acotado: el modelo no genera texto ni razona en abierto; solo evalua los 21 criterios compilados del banco `qag_epistemic` v1.0.0. Cualquier criterio fuera de ese esquema no se puede evaluar con este checkpoint.
- Limites de longitud por campo: `src` 2000 caracteres, `query` 1000, `answer` 1800 y `constraints` 500; entradas mas largas requieren truncado o segmentacion, lo que puede degradar las decisiones.
- Evaluacion con muestra pequena: todas las cifras provienen de una particion retenida de n = 136 y no hay resultados en benchmarks estandar ni en conjuntos de terceros, por lo que la generalizacion mas alla del dominio de destilacion no esta acreditada.
- Riesgo de deriva de distribucion: el propio autor exporta un prior de tasa positiva (`qag_epistemic=0.2206`) para vigilancia; desviaciones sostenidas frente a ese valor deben tratarse como senal de cambio en el dominio o en el generador evaluado.
- Calibracion dependiente de temperatura: las decisiones dependen de T_k por ranura (1,0452 a 1,6912) y de umbrales de compuerta fijos en 0,50; recalibrar sin datos etiquetados propios del dominio puede alterar la tasa de falsos positivos y negativos.
- Sesgos: no se documenta analisis de sesgos en la informacion disponible; al heredar la arquitectura y el preentrenamiento de Qwen/Qwen3.5-0.8B, son previsiblemente trasladables sus sesgos linguisticos y culturales, aunque la tarea sea de clasificacion y no de generacion libre.
- Idioma: la lista de idiomas soportados no esta publicada; aunque existe la ranura `G_lang`, no se garantiza cobertura ni calidad homogenea fuera del idioma o idiomas usados en la destilacion.
- Licencia: Apache-2.0 permite uso comercial con atribucion; la model card remite a un archivo `NOTICE` para atribuciones, por lo que es necesario revisarlo antes de redistribuir.
- Madurez del artefacto: el repositorio figura con 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo dia (2026-12-23), sinonimo de un modelo recien publicado sin validacion independiente de la comunidad.
- Compatibilidad de despliegue no verificada: la integracion de ejemplo depende del modulo `inference.DecisionEngine` del autor; no hay pesos cuantizados ni integracion documentada con servidores de inferencia habituales.

## Enlaces

- Hugging Face: https://huggingface.co/essobi/KeyStone-0.8B-Epistemic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
