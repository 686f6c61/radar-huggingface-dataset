# ksg-dfci/MatchEval-Guideline-LoRA-1226

## Resumen

MatchEval-Guideline-LoRA-1226 es un adaptador LoRA (PEFT) publicado por ksg-dfci sobre el modelo base ksg-dfci/MatchEval-1226. Responde a una pregunta binaria muy acotada sobre una nota clinica: si esa nota documenta que se ha realizado un paso concreto de un protocolo de guia clinica (por ejemplo, TC de torax, test de HER2 o colonoscopia). Cada respuesta es una probabilidad de "si" que se obtiene en una unica pasada forward, de modo que una nota se evalua frente a todos los pasos de workup de un paciente a la vez.

El adaptador se ha destilado a partir de etiquetas a nivel de nota generadas por NVIDIA Nemotron 3.5 Super sobre pacientes sinteticos y pasos de guia del catalogo NCI PDQ. Forma parte de la release MatchMiner-AI 1226 y esta pensado para verificaciones de concordancia con guias clinicas en oncologia, integrandose en el metodo `note_decision_model` de MatchMiner-AI, que agrega las respuestas por paciente tomando el maximo de P(done) entre todas sus notas.

Su relevancia actual es metodologica: demuestra un patron de evaluacion de notas clinicas largas con ventana de 24.000 caracteres, particionado con solapamiento de 500 caracteres y agregacion por maximo, todo con un adaptador ligero sobre un modelo base privado. El uso declarado es exclusivamente de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base MatchEval-1226; la arquitectura del base no se detalla en la informacion disponible |
| Parametros totales | No disponible (el repositorio ocupa 0.0 GB; no se indican parametros del adaptador ni del base) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible como ventana del modelo; el pipeline parte notas de mas de 24.000 caracteres en fragmentos con solapamiento de 500 caracteres |
| Tipos de cuantizacion | No disponible; la model card indica ejecucion en bfloat16 con Transformers |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (etiquetada como "other" en los metadatos) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con PEFT que se fusiona (`merge_and_unload`) sobre una copia privada de ksg-dfci/MatchEval-1226. La inferencia se realiza en proceso con la API `System One` del modelo base (`model.system_one_batch`), con preguntas de tipo `noul` (probabilidad de si) y `trust_remote_code=True`. La model card indica explicitamente que vLLM no sirve esta arquitectura, por lo que el despliegue queda limitado a Transformers en bfloat16.

El entrenamiento se construyo sobre 3.400 pacientes sinteticos muestreados con semilla 23 del dataset ksg-dfci/mmai-synthetic-1226 (87.890 pacientes sinteticos), manteniendo los splits originales: 3.000 de train (2.998 tras eliminar dos pacientes sin pasos de workup), 200 de validacion y 200 de test. Se usaron todas las notas sinteticas de cada paciente (46.317 notas), que generan 40.753 unidades de nota en train, 2.791 en validacion y 2.774 en test. Los pasos de guia proceden de los catalogos NCI PDQ construidos por el pipeline de guias de MatchMiner-AI y publicados en el mismo dataset bajo `guideline_catalogs/pdq/`; cada paciente se empareja con su espacio de guia PDQ mas cercano segun similitud coseno de TrialSpace-1226. Las etiquetas a nivel de nota las escribio NVIDIA Nemotron 3.5 Super. Las instrucciones estan fijadas en dos plantillas del repositorio: `prompts/decision.workup_note.state.txt` (encabezado de nota con numero, fecha y tipo) y `prompts/decision.workup_note.done.txt` (nombre y detalles del paso).

## Capacidades

- Clasificacion de notas clinicas frente a pasos de guia, con salida en forma de probabilidad de "si" en una sola pasada forward.
- Evaluacion conjunta de todos los pasos de workup de un paciente sobre una misma nota.
- Procesamiento de notas de mas de 24.000 caracteres mediante fragmentos solapados 500 caracteres; la respuesta de la nota es el maximo de sus fragmentos.
- Distincion entre documentado como realizado (incluidos resultados reportados o menciones de historial previo) y estados no realizados (pedido, programado, planificado, recomendado, ofrecido, rechazado, comentado o pendiente).
- Tratamiento de pruebas con nombres parcialmente coincidentes: un test distinto que solo comparte una palabra se puntua como "no".
- Reglas compuestas: cuando un paso exige varios tests, todos deben estar documentados; cuando ofrece alternativas, basta con una.
- Agregacion a nivel de paciente en codigo, tomando el maximo de P(done) entre notas, con umbral configurable (0.5 por defecto).
- Produccion de estado por paso (met, not met o unknown) y evidencia (P(done) maximo, nota asociada y distribucion entre notas) cuando se usa a traves del paquete `matchminer_ai`.
- Sin soporte documentado de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Revision de concordancia con guias NCI PDQ en cohortes de investigacion: el adaptador evalua cada nota sintetica frente a los pasos de workup del paciente y devuelve P(done) por paso, lo que permite medir conciliacion con la guia sin anotacion manual.
- Precribado de pacientes para ensayos clinicos: al integrarse en el metodo `note_decision_model` de MatchMiner-AI, genera senales de cribado que un revisor clinico valida antes de la elegibilidad final.
- Agregacion multinota por paciente: combinando el maximo de P(done) entre todas las notas del paciente, se obtiene una vista consolidada de que pasos estan documentados y con que nota como evidencia.
- Auditoria de documentacion clinica: al exigir evidencia textual por paso, el flujo permite localizar notas concretas donde consta un test, util en revisiones de calidad retrospectivas.
- Procesamiento de informes largos: las notas que superan 24.000 caracteres se parten en fragmentos con solapamiento de 500, lo que hace viable el analisis de historiales extensos sin recortes manuales.
- Evaluacion comparativa de modelos de extraccion clinica: sirve como referencia reproducible sobre el dataset sintetico `mmai-synthetic-1226` con splits fijos y semilla 23 para comparar adaptadores o modelos alternativos.
- Deteccion de ambiguedad documental: la distincion entre "pedido", "programado" y "realizado" permite marcar pasos pendientes y generar listas de seguimiento para equipos asistenciales.
- Cribado de tests con nombres parecidos: la regla que penaliza coincidencias parciales de nombre (por ejemplo, un test distinto que comparte una palabra) reduce falsos positivos en catalogos con terminologia homogenea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona "resultados con datos reales" para elegir el umbral de corte, pero no incluye cifras ni tablas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el adaptador ocupa 0.0 GB en el repositorio y el consumo vendra determinado por el modelo base MatchEval-1226, que no se detalla. La carga en memoria se hace en bfloat16 (2 bytes por parametro del base, mas el adaptador fusionado).
- GPU recomendadas: no disponible. La model card emplea `.to("cuda")` en bfloat16, lo que implica GPU con soporte de bfloat16.
- Encaje en GPU de consumo: no disponible; depende del tamano del base, no especificado.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y PEFT/peft (`merge_and_unload`), o bien el paquete `matchminer_ai` (`review_patient_workup_note_by_note`). vLLM no es compatible con esta arquitectura segun la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste por nota es de una pasada forward por fragmento y por conjunto de pasos de workup; las notas de mas de 24.000 caracteres se dividen en fragmentos con solapamiento de 500.
- Consideracion de memoria: es necesario mantener separadas una copia privada del base fusionada con el adaptador (para revision de workup) y una copia sin cambios para el scoring paciente-ensayo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MatchEval-Guideline-LoRA-1226 | Adaptador LoRA sobre base no especificado | No disponible (particionado a 24.000 caracteres) | Sin benchmarks publicados en la informacion disponible | lfm1.0 | Hugging Face, 0 descargas, 0 likes |
| Variantes de la release MatchMininer-AI 1226 (por ejemplo, MatchEval-1226 base) | No disponible | No disponible | No disponible | No disponible | Coleccion publica en Hugging Face |
| Otros adaptadores de extraccion clinica LoRA | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay modelos comparables documentados en la informacion proporcionada mas alla del propio modelo base y las variantes de la coleccion MatchMiner-AI 1226.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: las respuestas son senales de cribado para revision clinica y no constituyen juicios sobre la calidad de la asistencia recibida por el paciente.
- Un paso realizado pero no documentado en las notas se lee como no realizado; el modelo evalua documentacion, no la realidad clinica.
- No se evalua si un paso de guia aplica o no al paciente: la pertinencia del paso queda fuera del alcance del adaptador.
- Sesgos conocidos: entrenado sobre pacientes sinteticos generados con semilla 23 y etiquetas escritas por NVIDIA Nemotron 3.5 Super, por lo que hereda el sesgo y las pautas de anotacion del generador.
- Riesgo de alucinacion: no se documentan tasas de error ni calibracion; la eleccion del umbral (0.5 por defecto) debe ajustarse segun los resultados con datos reales, que no se publican con cifras en la informacion disponible.
- Limitaciones de idioma: el autor no declara idiomas soportados.
- Restricciones de licencia: lfm1.0 (etiquetada como "other" en la ficha de Hugging Face), con archivo `LICENSE` en el repositorio; deben revisarse los terminos antes de cualquier uso comercial.
- Dependencia de la API del base: la inferencia requiere `trust_remote_code=True` y la API `System One` de MatchEval-1226; ademas, vLLM no sirve esta arquitectura, lo que limita el despliegue a gran escala.
- Fijar revisiones: la model card recomienda fijar las revisiones del base (`6de6f5ece6c2ef387f1076a80066d23335fd46f0`) y del adaptador (`9aaf3d724a03af086181e9372c484649dfdb14f0`).
- El soporte dentro del paquete `matchminer_ai` para `patients.workup_notes` aun estaba en fusion segun la model card.
- Repositorio con 0 descargas y 0 likes: no hay evidencia publica de uso en produccion ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ksg-dfci/MatchEval-Guideline-LoRA-1226
- Modelo base: https://huggingface.co/ksg-dfci/MatchEval-1226
- Dataset sintetico: https://huggingface.co/datasets/ksg-dfci/mmai-synthetic-1226
- Coleccion MatchMiner-AI 1226: https://huggingface.co/collections/ksg-dfci/matchminer-ai-1226-6b02079780cbeb2146ee081c
- Articulo: arXiv:2412.17228 (referenciado en los tags del repositorio)
- Licencia: archivo `LICENSE` dentro del repositorio (lfm1.0)
