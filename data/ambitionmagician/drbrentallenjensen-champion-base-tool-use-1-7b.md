# ambitionmagician/drbrentallenjensen-champion-base-tool-use-1.7b

## Resumen

Champion Tool Use 1.7B es un modelo de generacion de texto ajustado para el uso de herramientas (tool calling) y publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician/drbrentallenjensen-champion-base-tool-use-1.7b`. Deriva de SmolLM2-1.7B de Hugging Face y se distribuye exclusivamente en formato GGUF cuantizado en Q4_K_M (1,06 GB), pensado para ejecutarse de forma totalmente offline en Ollama o cualquier runtime compatible con llama.cpp.

El modelo sigue un patron concreto: recibe una peticion del usuario, emite una llamada a herramienta como JSON dentro de etiquetas tool_call y, tras recibir el resultado de la herramienta, construye una respuesta final anclada estrictamente en esos datos. Su relevancia actual reside en que ofrece tool calling en un modelo de 1.711 millones de parametros que cabe en un fichero de 1,06 GB y se ejecuta en equipos sin GPU dedicada, lo que facilita prototipos de agentes y automatizaciones locales sin dependencia de APIs.

El autor reporta una mejora sustancial en su evaluacion interna tras el ajuste: de 0,1375 en el modelo base a 0,50625 en la version afinada, con una tasa de JSON valido de 1,0 sobre 160 ejemplos. La licencia es Apache-2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B; detalles internos no disponibles en la model card) |
| Parametros totales | 1.711.376.384 (~1,7 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada; 1,06 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de SmolLM2-1.7B, un transformer causal de 1.711 millones de parametros con pesos en safetensors en su version original y convertido aqui a GGUF en cuantizacion Q4_K_M. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si se emplearon tecnicas de RLHF, DPO o SFT con datos sinteticos; toda esa informacion figura como no disponible.

La innovacion practica del modelo esta en el protocolo de uso, no en la arquitectura: el prompt de sistema instructivo induce la emision de llamadas a herramientas en JSON exacto dentro de etiquetas tool_call, prohibe inventar resultados de herramientas y exige fundamentar la respuesta final en los datos devueltos. El ajuste se evaluo en un examen de 160 ejemplos con una tasa de JSON valido de 1,0, y el autor indica que el ajuste pasa su criterio de aceptacion con un delta de +0,36875 respecto al modelo base. No hay informacion disponible sobre tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto en ingles con formato conversacional de turnos system/user/assistant.
- Tool calling y function calling mediante JSON emitido dentro de etiquetas tool_call.
- Consumo de resultados de herramientas para construir respuestas finales ancladas en los datos devueltos (patron call-then-answer en dos pasos).
- Formato de prompt especifico de Ollama (`<|system|>`, `<|user|>`, `<|assistant|>`), con Modelfile ya incluido en la publicacion de Ollama.
- Ejecucion completamente offline en llama.cpp u Ollama.
- Capacidad declarada de rechazar resultados inventados de herramientas y de no ejecutar acciones destructivas por si mismo; la ejecucion efectiva queda en manos del codigo anfitrion.
- No se declaran capacidades de vision, audio, razonamiento matematico avanzado ni multilingueismo mas alla del ingles.

## Casos de uso

- Prototipado de agentes locales sin GPU: el modelo cabe en 1,06 GB y se ejecuta en CPU con Ollama, lo que permite construir un bucle agente-herramienta en un portatil para validar prompts y esquemas JSON antes de migrar a un modelo mayor.
- Automatizacion de consultas a APIs internas: el modelo recibe una peticion en lenguaje natural, emite el JSON de llamada con nombre de funcion y argumentos, y el host ejecuta la peticion; su tasa de JSON valido reportada de 1,0 reduce el coste de reintentos.
- Enrutado de peticiones de usuario a herramientas concretas: con un catalogo de funciones compacto en el prompt de sistema, el modelo elige la herramienta adecuada en dominios acotados (clima, busquedas internas, consultas de estado).
- Asistentes de operaciones en entornos sin red: su caracter offline permite desplegarlo en equipos aislados, con el host controlando que acciones se ejecutan y con una lista de permitidos para evitar operaciones destructivas.
- Pruebas de integracion y pipelines de CI sobre esquemas de tool calling: su salida JSON predecible facilita escribir tests unitarios sobre el formato de llamada y sobre el comportamiento de grounding tras un resultado de herramienta.
- Educacion y demostraciones sobre protocolos de tool calling: el modelo sirve para mostrar a alumnos el ciclo completo peticion, llamada JSON, resultado y respuesta fundamentada sin incurrir en costes de API ni infraestructura GPU.
- Preprocesado ligero de documentos y extraccion estructurada: al devolver JSON estricto, puede usarse como extractor de campos en flujos por lotes ejecutados en CPU.

## Benchmarks y rendimiento

La unica evaluacion publicada por el autor es un examen interno retenido (held-out) de 160 ejemplos, sin desglose por tarea conocido:

| Metrica | Modelo base (SmolLM2-1.7B) | Champion Tool Use 1.7B | Delta |
|---|---|---|---|
| Examen retenido (n=160) | 0,1375 | 0,50625 | +0,36875 |
| Tasa de JSON valido | No disponible | 1,0 | No disponible |
| Configuracion de evaluacion | No disponible | No disponible | - |

No se han publicado resultados de MMLU, HumanEval, GSM8K, BFCL ni de ningun otro benchmark estandar en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el fichero Q4_K_M ocupa 1,06 GB, por lo que cabe holgadamente en desktops y portatiles con 8 GB de RAM o menos; es la configuracion natural en Ollama.
- VRAM estimada: alrededor de 1,2 a 1,5 GB con la memoria adicional de contexto y de calculo, segun la longitud de contexto utilizada.
- GPU: no se publican recomendaciones especificas; con ese peso cabe en cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo GTX 1650 4 GB, RTX 3050 4 GB, RTX 4060, RTX 4090) y en GPUs de datacenter (A100, H100) aunque resultan sobredimensionadas para este modelo.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-champion-base-tool-use-1.7b`) y cualquier runtime compatible con llama.cpp (llama.cpp CLI, servidor llama.cpp, bindings de Python); la libreria declarada es `gguf`.
- Latencia y throughput: no disponibles; no se publican cifras de tokens por segundo ni de tiempo hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Champion Tool Use 1.7B (este modelo) | 1,7 B | No disponible | Tool calling, GGUF Q4_K_M | Apache-2.0 | Hugging Face y Ollama |
| SmolLM2-1.7B (modelo base) | 1,7 B | No disponible en la informacion disponible | Modelo generalista de texto | Apache-2.0 | Hugging Face |
| Otros modelos de 1-2 B con tool calling | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, del que deriva y sobre el que el autor reporta la mejora documentada en su examen interno. No hay datos en la informacion disponible para comparar con otras alternativas de la misma categoria en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El tamaño reducido (1,7 B) implica capacidades de razonamiento limitadas; el propio autor advierte de que el modelo puede equivocarse.
- Riesgo de alucinacion en respuestas finales aunque el prompt de sistema exija fundamentar en los datos devueltos por la herramienta; no hay metricas publicas de fidelidad al grounding.
- Solo ingles: cualquier uso en espanol u otros idiomas no esta soportado por el modelo.
- Recomendacion del autor de mantener prompts y salidas de herramientas compactos; no se indica el limite de contexto efectivo.
- El modelo solo emite llamadas; la ejecucion la decide el codigo anfitrion. Cualquier accion destructiva debe quedar detras de revision humana o de una lista de permitidos estricta.
- La evaluacion publicada se reduce a un examen interno de 160 ejemplos sin desglose ni comparacion con benchmarks estandar; no hay verificacion independiente.
- No se ofrece version full-precision en safetensors; solo existe el GGUF Q4_K_M, lo que limita las opciones de cuantizacion y de reentrenamiento a partir de este repositorio.
- Al ser un modelo pequeno y con pocas descargas (122 en el momento de la consulta), conviene validarlo en el entorno propio antes de usarlo en produccion.
- Licencia Apache-2.0: uso comercial permitido cumpliendo las condiciones de la licencia; el prompt de sistema recomienda no ejecutar acciones destructivas, lo que debe reflejarse en el diseno del host.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-champion-base-tool-use-1.7b
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-champion-base-tool-use-1.7b
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Tienda del autor (kits Pro): https://drbrentallenjensen.gumroad.com
