# BH-Language-AI/bs-sft-375m-v4

## Resumen

bs-sft-375m-v4 es un modelo de lenguaje de 375 millones de parametros (442,5 millones reales en los pesos safetensors) desarrollado por BH-Language-AI, orientado especificamente al bosnio (bs) con soporte secundario de ingles. Se trata de un modelo entrenado desde cero (from-scratch) y afinado mediante SFT sobre 34.693 ejemplos que cubren tool calling con 36 herramientas, clasificacion, variante ijekavica, lectura tipo cloze, diacriticos y clasificacion de topicos.

El modelo emplea una arquitectura transformer densa de 24 capas con dimension oculta de 1024 y un vocabulario propio de 65.536 tokens (tokenizer `bs-65k`). Su ventana de contexto es de solo 1.024 tokens, lo que lo situa en el segmento de modelos pequenos para tareas acotadas y no para conversacion de proposito general.

Su relevancia radica en ser uno de los pocos modelos abiertos centrados en bosnio con licencia Apache 2.0 y pesos en safetensors, lo que facilita su inspeccion y despliegue. No obstante, los propios resultados publicados por el autor (47,18% global ponderado en BosnianBench v3.0) y sus advertencias explicitas indican que no esta pensado para produccion en chat ni para documentos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 24 capas, d=1024, vocabulario 65.536 |
| Parametros totales | 442.549.248 (nominal 375M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | bosnio (bs), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `custom_code`) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 24 capas con dimension de modelo 1024 y un tokenizer propio (`bs-65k`) de 65.536 entradas, con IDs especiales `<pad>`=0, `<s>`=1, `</s>`=2 y `<unk>`=3. Se ha entrenado desde cero (from-scratch) para bosnio, lo que explica el vocabulario dedicado y la inclusion de una tarea especifica de diacriticos (caracteres č, ć, š, ž, đ).

La fase de instruccion es un SFT sobre 34.693 ejemplos que combinan seis tipos de tarea: tool_call con 36 herramientas, clasificacion, variante ijekavica, lectura (cloze), diacriticos y topic. La model card no detalla el numero de tokens de preentrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos figuran como no disponibles. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en bosnio e ingles dentro de ventanas de hasta 1.024 tokens.
- Tool calling / function calling con un conjunto predefinido de 36 herramientas (43,33% de acierto en BosnianBench v3.0).
- Clasificacion de textos (89,60% en la tarea de classification del benchmark).
- Clasificacion de topicos sobre el conjunto sib200 (76,96%).
- Normalizacion y restauracion de diacriticos bosnios (34,14% de acierto, aproximadamente un tercio de los casos).
- Manejo de la variante ijekavica del bosnio (74,75%).
- Razonamiento multi-paso y agentes: no documentado de forma especifica; el soporte de tool calling es de una sola llamada por turno segun la formulacion de la tarea.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Clasificacion de textos bosnios en pipelines de moderacion o enrutado: con un 89,60% en la tarea de classification del benchmark, el modelo es adecuado para etiquetar mensajes cortos o tickets en un servicio de atencion al cliente en bosnio, siempre con validacion humana en los casos limite.
- Etiquetado de topicos de noticias o documentos breves: el 76,96% en topic_sib200 lo hace util para categorizar articulos o resenas en un CMS, procesando fragmentos de hasta 1.024 tokens.
- Normalizacion ortografica de corpus bosnios: la tarea de diacriticos permite un primer paso automatico de restauracion de caracteres en textos informales, aunque con una tasa de acierto del 34,14% requiere revision posterior.
- Enrutado de intenciones con tool calling en asistentes internos: el modelo puede seleccionar entre 36 herramientas definidas para tareas acotadas (consultas de estado, busquedas simples) en un backend de bajo coste.
- Experimentacion e investigacion en PLN de lenguas eslavas del sur: al ser from-scratch y Apache 2.0, sirve como linea base reproducible para comparar tecnicas de SFT en bosnio con presupuesto reducido.
- Prototipado de asistentes de dominio limitado en ingles y bosnio: para demos con respuestas cortas y contexto pequeno, el modelo cabe en una sola GPU consumer y permite iterar rapidamente.
- Generacion de variantes ijekavica para herramientas de conversion dialectal: el 74,75% en esa tarea lo hace viable como ayuda de post-edicion en flujos editoriales, no como sustituto de un revisor.

## Benchmarks y rendimiento

Resultados publicados por el autor en BosnianBench v3.0 (2.704 items):

| Tarea | n | Puntuacion | IC 95% |
|---|---|---|---|
| tool_call | 300 | 43,33% | 38,0–48,7 |
| classification | 500 | 89,60% | 87,0–92,2 |
| ijekavica | 400 | 74,75% | 70,5–78,5 |
| reading | 600 | 0,44% | 0,0–0,8 |
| topic_sib200 | 204 | 76,96% | 71,1–82,4 |
| diacritics | 700 | 34,14% | 30,7–37,6 |
| Global ponderado | 2.704 | 47,18 | — |

Referencias del propio autor: seleccion aleatoria = 5,99; Qwen3-0.6B = 8,49 (escala v2); base 375M del mismo autor = 0,54. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en fp16, los 442,5 millones de parametros ocupan aproximadamente 0,9 GB; con overhead de activaciones y cache KV para 1.024 tokens, el consumo se mantiene por debajo de 2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) es sobrada; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas, e incluso en iGPU con llama.cpp si se generan pesos GGUF (no publicados).
- Opciones de despliegue: transformers (requiere `trust_remote_code` por el `custom_code`), vLLM y TGI para servir en GPU; llama.cpp u Ollama solo tras conversion manual a GGUF, ya que no se distribuyen esos formatos.
- Latencia y throughput: no disponibles; por tamano, se espera un throughput alto en GPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| bs-sft-375m-v4 | 442,5M | 1.024 | Apache 2.0 | bs, en | Especializado en bosnio, tool calling acotado |
| Qwen3-0.6B | 0,6B | no disponible en la informacion | Apache 2.0 | multilingue amplio | Referencia citada por el autor (8,49 en escala v2) |
| Base 375M del mismo autor | 375M | no disponible | no disponible | bs, en | Punto de partida sin SFT (0,54 en BosnianBench) |

No se dispone de comparaciones directas con otros modelos especializados en bosnio en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor indica que el modelo no es para chat de produccion, ni para documentos largos, ni para idiomas distintos de bs y en.
- La tarea de reading (cloze sobre textos largos) obtiene un 0,44%, practicamente nulo: el modelo no puede responder preguntas que requieran comprender pasajes extensos.
- La restauracion de diacriticos solo es correcta en aproximadamente un tercio de los casos (34,14%), insuficiente para uso editorial sin revision.
- El contexto de 1.024 tokens limita cualquier flujo multi-turno o de documentos; no admite RAG con pasajes largos.
- El tool calling se evalua con 36 herramientas y un 43,33% de acierto: el riesgo de seleccion erronea de herramienta es alto en produccion.
- Riesgo de alucinacion elevado en generacion libre, dado el tamano y el enfoque SFT; no se documentan mitigaciones.
- No se documentan sesgos especificos, pero el entrenamiento from-scratch sobre un corpus no descrito impide evaluar su cobertura dialectal y de registro.
- La licencia Apache 2.0 permite uso comercial, pero el estado del modelo y sus metricas desaconsejan ese uso sin validacion exhaustiva.
- Requiere `trust_remote_code` por el `custom_code` del repositorio, lo que implica ejecutar codigo del autor; conviene auditar ese codigo antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bs-sft-375m-v4
- Conjunto de evaluacion citado (per-item): `gamai-io/cua` (referenciado en la model card; no se dispone de URL directa en la informacion proporcionada)
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
