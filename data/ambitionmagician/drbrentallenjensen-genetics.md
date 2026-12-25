# ambitionmagician/drbrentallenjensen-genetics

## Resumen
`drbrentallenjensen-genetics` es un modelo especializado en genetica distribuido en formato GGUF Q4_K_M por ambitionmagician (Dr. Brent Allen Jensen, investigador independiente de Radical Blueprinting Research). Se trata de un fine-tune del modelo base HuggingFaceTB/SmolLM3-3B, con un adaptador de especializacion en genetica fusionado y posteriormente cuantizado a 4 bits. El resultado es un checkpoint de aproximadamente 3.075 millones de parametros y 1,9 GB de tamano que puede ejecutarse de forma local y offline en hardware de consumo.

El modelo esta pensado como herramienta de estudio y consulta rapida sobre genes, herencia y variacion: explicar conceptos, resolver problemas de herencia, comparar opciones o generar preguntas de repaso. Su propuesta de valor principal es el despliegue sin nube ni cuenta, integrandose directamente con Ollama y cualquier runner compatible con llama.cpp.

Su relevancia actual es limitada pero representativa de una tendencia relevante: derivados especializados de modelos pequenos y abiertos que se empaquetan en cuantizaciones GGUF listas para consumo en entornos sin conectividad. Conviene tratarlo como una demo con licencia permisiva (Apache-2.0) y no como un sistema valido para uso clinico o profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM3-3B); detalles internos no disponibles |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo parte de HuggingFaceTB/SmolLM3-3B, un transformer decoder-only de 3.075 millones de parametros, sobre el que el autor ha fusionado un adaptador de especializacion en genetica. Posteriormente el checkpoint fusionado se ha cuantizado a GGUF Q4_K_M. No se especifican en la informacion disponible la arquitectura interna detallada (tipo de atencion, capas, cabezas, uso de atencion por ventanas), la longitud de contexto nativa ni si el base model empleaba tecnicas como Grouped Query Attention o attention esparsa.

Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset de especializacion ni si hubo fases de RLHF, DPO o alineamiento posterior. El unico dato cuantitativo de entrenamiento publicado es una cifra de validacion: delta +0,7057 de F1 medio sobre conjuntos de tokens frente al modelo base en un examen de genetica propio del autor, con ejercicios plantillados dentro de la distribucion (in-distribution drills). El propio autor advierte que ese resultado de examen no equivale a garantia en uso real.

## Capacidades
- Generacion de texto conversacional en ingles con foco en genetica, herencia y biologia molecular.
- Explicacion de conceptos a distintos niveles de detalle: simplificar una idea, comparar alternativas o desarrollar un ejemplo guiado.
- Resolucion guiada de problemas de herencia y variacion (ejercicios de estilo academico).
- Generacion de material de estudio: preguntas de repaso, quizzes, redaccion de preguntas para consultar a un experto.
- Uso offline en entornos sin conectividad: campo, aviones, zonas sin red.
- Etiquetas de conversacion y compatibilidad con endpoints (la metadata del Hub incluye `conversational` y `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el modelo card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso
- Estudio de genetica basica: un estudiante carga el GGUF en Ollama y pide explicaciones de conceptos como dominancia incompleta, herencia ligada al sexo o ligamiento; el modelo responde offline sin cuota de gasolina de API.
- Resolucion guiada de ejercicios de herencia: se plantea un problema de cruzamientos o probabilidades de genotipos y se solicita un desarrollo paso a paso; el modelo actua como acompanante de estudio.
- Preparacion de examenes: generar preguntas tipo test y quizzes a partir de un tema concreto, aprovechando la especializacion del adaptador.
- Interpretacion inicial de un informe genetico personal: para un lector sin formacion avanzada, el modelo puede explicar terminos tecnicos o conceptos de variacion; sirve como apoyo de lectura, no como diagnostico.
- Redaccion de preguntas para un profesional: el usuario prepara una lista de dudas precisas para llevar a una consulta genetica, con terminologia correcta.
- Uso en campo o en despliegues sin internet: investigadores o docentes en entornos aislados cargan el modelo en un portatil con llama.cpp y disponen de una referencia conversacional local.
- Prototipado de aplicaciones conversacionales especializadas: al ser un GGUF pequeno con licencia Apache-2.0 y compatibilidad con endpoints, se puede integrar en una demo de asistente educativo sectorial.

## Benchmarks y rendimiento
El autor solo publica una cifra propia en el modelo card:

| Evaluacion | Resultado |
|---|---|
| Examen de genetica del autor (ejercicios plantillados in-distribution) | Delta +0,7057 de F1 medio sobre conjuntos de tokens frente al modelo base |
| MMLU, HumanEval, GSM8K u otros benchmarks publicos | No disponible |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La cifra del autor procede de una evaluacion propia sobre ejercicios plantillados y no es directamente comparable con resultados de terceros.

## Requisitos de hardware
- VRAM para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 1,9 GB en disco; se recomienda reservar entre 2,5 y 4 GB de VRAM para seguridad, teniendo en cuenta el contexto y los buffers de llama.cpp.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650 4 GB, RTX 3060 6-12 GB, RTX 4090, A100 y H100 como opciones de gama alta); en A100 o H100 quedara muy infrautilizada.
- Cabe en tarjetas de consumo: si, en la practica totalidad de GPU de los ultimos ocho-anos con 4 GB o mas; tambien puede ejecutarse en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-genetics`), llama.cpp o cualquier runner compatible con GGUF; teoricamente servible via vLLM o TGI si se convierte a otro formato, aunque no esta documentado.
- Latencia y throughput: no disponibles; al ser un modelo de 3.000 millones en Q4, en GPU de consumo se espera una generacion interactiva fluida, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Comentario |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-genetics (este) | ~3.075 M (Q4_K_M) | no disponible | Genetica | Apache-2.0 | Demo offline; cifras de rendimiento propias no verificables |
| HuggingFaceTB/SmolLM3-3B | ~3.075 M | no disponible en la fuente | Proposito general | Apache-2.0 | Modelo base del que deriva; mayor cobertura general, menor foco en genetica |
| Otros derivados especializados de SmolLM3-3B | ~3.075 M | no disponible | Diversas | Apache-2.0 | no disponible en detalle |

Comparar con modelos de mayor tamano (7B-8B especializados en biomedicina) es posible pero no se dispone de datos concretos en la informacion proporcionada; el autor indica que existe una version "Pro kit" con un modelo mas grande pero no publica specs, licencias ni benchmarks.

## Limitaciones y advertencias
- Es una demo: el autor advierte explicitamente de que el modelo "puede ser fluido y equivocado" y que las afirmaciones criticas deben verificarse contra fuentes primarias.
- Sesgos: no hay informacion disponible sobre evaluaciones de sesgo; al derivar de un modelo generalista de 3.000 millones en Q4, es previsible una cobertura sesgada y superficial de temas biomedicos.
- Riesgo de alucinacion: alto, especialmente en terminologia tecnica, cifras geneticas o afirmaciones clinicas que el modelo puede emitir con seguridad injustificada.
- Limitacion idiomatica: el modelo card declara solo ingles. Su uso en castellano no esta soportado ni validado.
- Contexto y ventana: no disponibles; cualquier tarea que requiera contexto largo deberia tratarse con cautela.
- Cuantizacion Q4_K_M: introduce degradacion en tareas sensibles a precision; no se han publicado comparativas con el modelo sin cuantizar.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion; sin embargo, el modelo card describe el resultado como "estudio y ayuda de referencia, no sustituto de juicio profesional". Para uso clinico o sanitario se necesita revision y validacion adicional por parte del integrador.
- Al ser un adaptador fusionado y cuantizado, no se publica la receta completa de entrenamiento, lo que dificulta la reproducibilidad.
- La cifra delta +0,7057 F1 procede de ejercicios plantillados in-distribution del autor; no debe extrapolarse a problemas de genetica reales ni a dominios fuera de distribucion.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-genetics
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-genetics
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B (referencia del base_model en la metadata)
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Papers, blogs y repos adicionales: no disponibles en la informacion proporcionada.
