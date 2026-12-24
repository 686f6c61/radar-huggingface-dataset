# ambitionmagician/drbrentallenjensen-champion-base-tool-use-1.7b

## Resumen

Champion Tool Use 1.7B es un modelo ajustado de 1.700 millones de parametros —1.711.376.384 exactos segun los metadatos del Hub— derivado de `HuggingFaceTB/SmolLM2-1.7B` y publicado por el investigador independiente Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician/drbrentallenjensen-champion-base-tool-use-1.7b`. Su proposito es concreto: emitir llamadas a herramientas en JSON dentro de etiquetas `<tool_call>` y responder de forma fundamentada a partir del resultado devuelto por la herramienta, sin inventar datos. El repositorio se publica ya cuantizado en GGUF Q4_K_M (1,06 GB, tamano total del repo 1,1 GB) para ejecucion completamente offline en Ollama o cualquier runtime compatible con llama.cpp.

La relevancia de esta publicacion es practica: no es un modelo generalista de altas prestaciones, sino una demostracion de ajuste fino de bajo coste sobre una base pequena para una tarea acotada (tool calling). El autor reporta una mejora de 0,1375 a 0,50625 en un examen held-out de 160 ejemplos (delta +0,36875) con una tasa de JSON valido del 100 % tras el ajuste, y califica el resultado como aprobado. Es, por tanto, un candidato para prototipado de agentes ligeros en entornos sin GPU de gran formato y sin acceso a red.

El modelo se distribuye bajo licencia Apache-2.0, soporta unicamente ingles y esta etiquetado con `endpoints_compatible`, `llama.cpp` y `tool-use`. No se dispone de informacion sobre arquitectura interna, longitud de contexto, composicion del dataset de entrenamiento ni resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de HuggingFaceTB/SmolLM2-1.7B (detalles internos de capas y atencion: no disponible) |
| Parametros totales | 1.711.376.384 (1,7 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de SmolLM2-1.7B; no se especifica en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado, 1,06 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`), compatible con llama.cpp y Ollama |

## Arquitectura y entrenamiento

La arquitectura de partida es la de `HuggingFaceTB/SmolLM2-1.7B`, un transformer denso de 1,7 B de parametros sobre el que se ha realizado un ajuste fino orientado a tool calling. La model card no detalla el numero de capas, la dimension del modelo, el esquema de atencion ni el contexto maximo; estos datos habria que consultarlos en la ficha del modelo base. El artefacto publicado es unicamente la version cuantizada en Q4_K_M de 4 bits, que ocupa 1,06 GB y prescinde de pesos en precision completa en el repositorio.

El entrenamiento se centra en una plantilla de conversacion especifica con tokens de rol `<|system|>`, `<|user|>` y `<|assistant|>`, en la que el asistente debe emitir la llamada como JSON exacto entre etiquetas `<tool_call>...</tool_call>`, no inventar resultados y, tras recibir la respuesta de la herramienta, fundamentar la respuesta final estrictamente en los datos devueltos. El prompt de sistema recomendado incluye ademas la instruccion de no ejecutar acciones destructivas, aunque el propio autor aclara que el modelo solo emite la llamada y que la ejecucion la decide el codigo anfitrion. No se informa del volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o post-entrenamiento adicional; los unicos datos de evaluacion del ajuste son la metrica del examen held-out (0,1375 base frente a 0,50625 ajustado, n=160, tasa de JSON valido 1,0).

## Capacidades

- Generacion de texto en ingles orientada a dialogo de un solo turno de herramienta (peticion, emision de `<tool_call>` y respuesta tras el resultado).
- Emision de llamadas a herramientas en JSON estructurado dentro de etiquetas `<tool_call>`, con esqueleto `{"name": ..., "arguments": {...}}`.
- Encadenamiento basico peticion-seleccion de herramienta-respuesta fundamentada (grounding en el resultado devuelto).
- Respuesta tras resultado de herramienta siguiendo la instruccion de no inventar datos.
- Razonamiento multi-paso y uso como agente: no documentado de forma explicita en la model card.
- Capacidades multilingues: no, solo ingles.
- Function calling nativo segun formato propio, no segun esquemas de chat de otros ecosistemas como OpenAI; compatible via Ollama Modelfile.
- Vision y audio: no disponibles.

## Casos de uso

- Prototipado de agentes de herramienta en local y sin conexion: el modelo se ejecuta como GGUF Q4_K_M (1,06 GB) en Ollama o llama.cpp y permite validar un bucle completo de tool calling sin costes de API ni envio de datos a terceros.
- Automatizacion de consultas a APIs internas acotadas: el flujo peticion -> `{"name": ..., "arguments": {...}}` -> resultado -> respuesta es suficiente para, por ejemplo, consultar el estado de un ticket, el saldo de una cuenta o la disponibilidad de una reserva a partir de un endpoint REST interno.
- Ejecucion en dispositivos de borde o entornos de baja GPU: al ocupar ~1 GB en Q4_K_M y no requerir red, encaja en portatiles, mini PC o equipos de laboratorio para flujos automatizados de lectura de sensores o registros.
- Ensenanza y evaluacion de tecnicas de ajuste fino en tool calling: el autor publica la metrica del examen held-out (n=160, +0,36875 sobre la base), lo que convierte al modelo en una referencia reproducible para practicas de post-entrenamiento sobre SmolLM2.
- Enrutador previo ligero en arquitecturas multi-modelo: como primer eslabon que descompone la peticion en una llamada a herramienta y delega la generacion larga en un modelo mayor, reduciendo latencia y consumo en el tramo de planificacion.
- Pruebas de integracion de Ollama en pipelines de CI: al estar etiquetado `endpoints_compatible` y publicarse con archivo GGUF, puede montarse en un contenedor de test para verificar que el codigo anfitrion parsea correctamente las etiquetas `<tool_call>` y gestiona errores de JSON.
- Demos educativas de grounding frente a alucinacion: la plantilla obliga a responder solo con el resultado de la herramienta, lo que permite ensenar la diferencia entre respuesta sin herramienta y respuesta fundamentada en un entorno controlado.

## Benchmarks y rendimiento

Unicos datos publicados por el autor (evaluacion propia, no benchmarks estandar):

| Metrica | Valor |
|---|---|
| Examen held-out (base SmolLM2-1.7B) | 0,1375 |
| Examen held-out (modelo ajustado) | 0,50625 |
| Delta | +0,36875 |
| Tamano de muestra (n) | 160 |
| Tasa de JSON valido | 1,0 (100 %) |
| Veredicto del autor | PASS |

No se han publicado resultados de MMLU, HumanEval, GSM8K, IFEval ni de suites de function calling comparables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,5-2,5 GB en Q4_K_M, incluyendo la KV cache y overhead del runtime; el archivo de pesos pesa 1,06 GB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier tarjeta con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100, H100) es sobrada y ejecutara en modo memory-bound.
- Cabe en GPU de consumo: si, en la practica totalidad del mercado actual (RTX 3060 12 GB, RTX 4060 Ti, portatiles con grafica integrada de 4-8 GB compartida en algunos casos).
- Opciones de despliegue: Ollama (comando `ollama run ambitionmagician/drbrentallenjensen-champion-base-tool-use-1.7b`), llama.cpp y cualquier runner compatible con GGUF; etiquetado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles; el autor no reporta cifras. En CPU de gama media y modelos de 1,7 B en Q4_K_M es habitual el rango de decenas de tokens por segundo, pero no hay medicion publicada para este modelo.
- Almacenamiento: ~1,1 GB por copia (tamano del repositorio).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Champion Tool Use 1.7B (este) | 1,7 B | no disponible | Tool calling en GGUF Q4_K_M, offline | Apache-2.0 | Hugging Face y Ollama; 0 descargas, 0 likes en la fecha de consulta |
| HuggingFaceTB/SmolLM2-1.7B (base) | 1,7 B | no disponible en la informacion proporcionada | Modelo generalista en ingles | Apache-2.0 | Hugging Face |
| Alternativas de tool calling de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante y verificable es frente a su propio modelo base: el ajuste eleva la puntuacion en el examen held-out del autor de 0,1375 a 0,50625, a costa de especializar el modelo hacia la plantilla `<|system|>/<|user|>/<|assistant|>` y el formato de etiquetas `<tool_call>`. No se dispone de comparaciones contra otros modelos pequenos de function calling en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: el propio autor advierte de que "este es un modelo pequeno y puede equivocarse"; la puntuacion de 0,50625 en el examen held-out implica que aproximadamente la mitad de los casos evaluados no se resuelven correctamente.
- Formato de prompt acoplado: el modelo espera los tokens `<|system|>`, `<|user|>` y `<|assistant|>` y emite llamadas dentro de etiquetas `<tool_call>`; usarlo con plantillas de chat de terceros (por ejemplo, esquemas de function calling de OpenAI) puede degradar la tasa de JSON valido.
- Idioma: solo ingles; cualquier interaccion en castellano u otros idiomas no esta soportada de forma declarada.
- Contexto: no se especifica la ventana maxima; el autor recomienda mantener prompts y salidas de herramienta compactos, lo que sugiere un margen limitado para conversaciones largas o resultados voluminosos.
- Seguridad de ejecucion: el modelo solo emite la llamada; el codigo anfitrion decide que se ejecuta. Cualquier accion destructiva debe quedar detras de un humano o de una lista blanca estricta, tal como indica la model card.
- Sin verificacion independiente: los datos de mejora proceden exclusivamente del autor, con n=160 y sin metodologia detallada; no hay benchmarks de terceros ni evaluacion reproducible publicada.
- Cuantizacion unica: solo se ofrece Q4_K_M, sin variantes de mayor o menor precision para comparar perdidas de calidad.
- Adopcion y soporte: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 24 de diciembre de 2026 en un intervalo de menos de un minuto; es un artefacto recien publicado y sin validacion de la comunidad.
- Licencia: Apache-2.0 permite uso comercial y modificacion con atribucion y conservacion de avisos; aun asi, conviene revisar que la licencia del modelo base SmolLM2 sea compatible (Apache-2.0 en el base, sin conflicto aparente).
- Grounding: la instruccion de responder solo con los datos de la herramienta no es una garantia tecnica; en produccion debe validarse la fidelidad de la respuesta final frente al resultado recibido.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-champion-base-tool-use-1.7b
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-champion-base-tool-use-1.7b
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
