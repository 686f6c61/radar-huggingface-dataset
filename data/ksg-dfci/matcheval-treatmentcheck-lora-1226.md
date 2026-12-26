# ksg-dfci/MatchEval-TreatmentCheck-LoRA-1226

## Resumen

MatchEval-TreatmentCheck-LoRA-1226 es un adaptador LoRA (PEFT) que se superpone al modelo base ksg-dfci/MatchEval-1226, desarrollado por el equipo ksg-dfci dentro del proyecto MatchMiner-AI. Su funcion es resolver una tarea concreta de oncologia clinica: comprobar si un tratamiento propuesto ("FOLFOX + bev", "carbo/pem", "SBRT to the lung lesion") figura como opcion en el espacio de tratamiento de una guia clinica y si se cumplen las condiciones que esa opcion establece para el paciente.

El adaptador recibe como entrada el espacio de la guia (fuente, poblacion y lista numerada de opciones con sus categorias y condiciones), un resumen del paciente y la propuesta, y responde en una sola pasada una bateria de preguntas si/no por opcion (vague, same, partial, met, not_met). A partir de esas respuestas con umbral 0.5 se deriva el veredicto final, replicando las reglas del chequeo LLM de MatchMiner-AI: listed, listed con condiciones poco claras o no cumplidas, partly listed, not listed o too vague.

Su relevancia es metodologica: el adaptador se entreno con pacientes sinteticos y espacios de guias NCI PDQ usando etiquetas generadas por NVIDIA Nemotron 3.5 Super, y se evaluo sobre espacios de NCCN Guidelines con pacientes sinteticos y pacientes reales de un centro oncologico. Esta publicado como parte de la release MatchMiner-AI 1226 y tiene un uso declarado exclusivamente de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base ksg-dfci/MatchEval-1226 |
| Parametros totales | No disponible (el adaptador PEFT no declara numero de parametros; el repo ocupa 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo card no declara idiomas) |
| Licencia | Other, identificada como LFM 1.0 (license_name: lfm1.0), con archivo LICENSE en el repositorio |
| Formato de pesos | safetensors (formato PEFT/LoRA); libreria peft |
| Modelo base | ksg-dfci/MatchEval-1226 (revision 6de6f5ece6c2ef387f1076a80066d23335fd46f0) |
| Revision del adaptador | ec86d0f623a7d7abad569634ec0d069d631bdb52 |
| Dataset de entrenamiento | ksg-dfci/mmai-synthetic-1226 |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA para PEFT que se fusiona sobre MatchEval-1226 mediante `merge_and_unload()`. El modelo base expone una API propia (`base.engine`, denominada System One API en la model card) que se conserva tras la fusion. La inferencia se plantea en una sola pasada hacia adelante (`one forward pass`) sobre todas las preguntas si/no del conjunto, lo que evita ejecutar una generacion autoregresiva por opcion.

El adaptador se entreno con pacientes sinteticos y espacios de guia NCI PDQ, y las etiquetas supervisoryas proceden del chequeo LLM de MatchMiner-AI ejecutado por NVIDIA Nemotron 3.5 Super. El conjunto de preguntas incluye `vague`, `same_<n>`, `partial_<n>`, `met_<n>` y `not_met_<n>`, cada una con su plantilla de prompt propia (por ejemplo `decision.treatment_check.same.txt`). La model card advierte que el adaptador fue entrenado con el conjunto completo de preguntas y que las respuestas a un subconjunto parcial no reproducen lo aprendido. El veredicto se construye por reglas: primero se comprueba `vague`, luego las opciones identicas, despues las parcialmente coincidentes y finalmente el estado de las condiciones de cada opcion emparejada, con umbral 0.5 por pregunta sin ajuste posterior.

## Capacidades

- Clasificacion si/no por opcion de tratamiento dentro de un espacio de guia clinica, en una unica pasada de inferencia.
- Deteccion de propuestas demasiado vagas (sin farmaco, regimen, clase terapeutica ni tipo de tratamiento local identificable).
- Emparejamiento exacto de opciones, incluyendo equivalentes por nombre comercial o generico, opciones de clase farmacologica y formas mas especificas de un tratamiento local.
- Emparejamiento parcial: detecta opciones que comparten componente principal y anaden, omiten o sustituyen uno.
- Evaluacion de condiciones propias de cada opcion frente a un resumen de paciente: cumplidas, no cumplidas o poco claras.
- Derivacion de veredictos agregados (listed, listed with conditions unclear, listed with conditions not met, partly listed, not listed, too vague) siguiendo las reglas del chequeo LLM de MatchMiner-AI.
- Integracion con la libreria transformers y peft, con soporte de `trust_remote_code` para la API del modelo base.
- Sin capacidades declaradas de vision, audio, tool calling, agentes o modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Revision previa a la solicitud de ensayo clinico: dado un paciente y un tratamiento propuesto, el adaptador comprueba si ese tratamiento figura en las opciones de la guia para su poblacion, actuando como senal de cribado antes de la revision humana.
- Auditoria de adherencia a guias en registros clinicos: procesar en lote pares de resumen de paciente y tratamiento administrado frente a espacios de NCCN o PDQ para detectar desviaciones respecto a las opciones listadas.
- Triaje automatizado de propuestas ambiguas: la pregunta `vague` permite rechazar entradas sin farmaco ni tipo de tratamiento identificable antes de ejecutar el resto del chequeo, ahorrando consultas costosas.
- Sistemas de cribado de cohortes: al evaluar un medicamento o regimen nuevo contra un espacio de guia, las preguntas `partial` identifican opciones con componente principal compartido, utiles para detectar alternativas equivalentes o casi equivalentes.
- Soporte a comites de tumores: el desglose met/not_met indica que condicion de la opcion no se cumple segun el resumen del paciente, lo que ayuda a preparar la discusion sin sustituir el juicio clinico.
- Integracion en pipelines MatchMiner-AI: el adaptador se fusiona en una copia privada de MatchEval-1226 y se conserva la copia usada para puntuar pacientes contra ensayos, permitiendo actualizar el chequeo de tratamiento sin alterar el resto del sistema.
- Investigacion sobre extraccion estructurada a partir de guias: el conjunto de prompts y el esquema de preguntas sirven como plantilla reproducible para validar modelos de menor coste frente a un LLM juez mas grande (Nemotron 3.5 Super).

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona que el adaptador se evaluo sobre espacios de NCCN Guidelines con pacientes sinteticos y pacientes reales de un centro oncologico, y que sus respuestas producen los mismos veredictos que el chequeo LLM de MatchMiner-AI, pero no se incluyen cifras concretas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La model card muestra el ejemplo de uso en GPU con `dtype=torch.bfloat16` y `.to("cuda")`, pero no cuantifica memoria.
- GPU recomendadas: no disponible. El modelo base no declara tamanos de parametros en la informacion proporcionada.
- Encaje en GPU de consumo: no se puede confirmar sin conocer el tamano del modelo base.
- Opciones de despliegue: el acceso documentado es mediante `transformers` y `peft` (carga del modelo base con `trust_remote_code=True`, carga del adaptador con `PeftModel.from_pretrained` y fusion con `merge_and_unload()`). No se documentan vLLM, llama.cpp, Ollama ni TGI; llama.cpp y Ollama quedarian descartados en principio por el formato PEFT/safetensors y la necesidad de `trust_remote_code`.
- Latencia y throughput: no disponible. La unica indicacion es que todas las preguntas por opcion se resuelven en una unica pasada hacia adelante, lo que reduce el coste frente a generacion autoregresiva.
- Nota de despliegue: hay que fijar las revisiones exactas del modelo base (`6de6f5ec...`) y del adaptador (`ec86d0f6...`) y realizar la fusion sobre una copia privada para no alterar la instancia usada en la puntuacion paciente-ensayo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA para verificacion de tratamiento frente a guias oncologicas). Como referencia interna del propio proyecto, el adaptador se compara implicitamente con el chequeo LLM de MatchMiner-AI ejecutado por NVIDIA Nemotron 3.5 Super, que genero las etiquetas de entrenamiento; la model card afirma veredictos equivalentes, sin cifras publicadas.

| Modelo | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| MatchEval-TreatmentCheck-LoRA-1226 | Adaptador LoRA sobre MatchEval-1226 | Chequeo de tratamiento frente a guias | LFM 1.0 (other) | Hugging Face, ksg-dfci |
| Chequeo LLM de MatchMiner-AI con Nemotron 3.5 Super | LLM juez de referencia | Misma tarea, generador de etiquetas | No disponible | No disponible como modelo publico en esta ficha |

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card marca explicitamente "Research use only". Cualquier uso clinico requeriria validacion adicional y revision regulatoria.
- El chequeo solo compara la propuesta con las opciones listadas en la guia; no juzga si el tratamiento es buena practica clinica ni la idoneidad del paciente.
- Las respuestas son senales de cribado para revision humana, no decisiones clinicas.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; el sistema depende de la fidelidad de las respuestas si/no y de una derivacion determinista por reglas con umbral 0.5 fijado sin ajuste.
- Sesgos de datos: el adaptador se entreno con pacientes sinteticos y guias NCI PDQ, y se evaluo con guias NCCN y pacientes reales de un solo centro oncologico; la generalizacion a otras guias, sistemas sanitarios y poblaciones no esta documentada.
- Sesgo geografico y linguistico: el ejemplo del modelo card usa un paciente y terminos en ingles; no se declaran idiomas soportados.
- Necesidad de conjunto completo de preguntas: la model card advierte que el adaptador fue entrenado con todas las preguntas y que un subconjunto parcial produce respuestas no representativas de lo aprendido.
- Dependencia del modelo base y de `trust_remote_code`: el despliegue exige fijar revisiones y fusionar el adaptador en una copia privada para no degradar la puntuacion paciente-ensayo.
- Restricciones de licencia: licencia "other" identificada como LFM 1.0, con archivo LICENSE en el repositorio; las condiciones exactas de uso comercial no estan detalladas en la informacion disponible y deben consultarse en dicho archivo.
- Repositorio sin senal de adopcion: 0 descargas y 0 likes en el momento de la consulta, tamano de repo 0.0 GB, lo que sugiere un despliegue muy reciente o de acceso restringido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ksg-dfci/MatchEval-TreatmentCheck-LoRA-1226
- Modelo base: https://huggingface.co/ksg-dfci/MatchEval-1226
- Dataset de entrenamiento: https://huggingface.co/datasets/ksg-dfci/mmai-synthetic-1226
- Coleccion MatchMiner-AI 1226: https://huggingface.co/collections/ksg-dfci/matchminer-ai-1226-6b02079780cbeb2146ee081c
- Paper referenciado en el modelo (arXiv 2412.17228): https://arxiv.org/abs/2412.17228
