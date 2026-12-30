# mradermacher/OAra-Instinct-2-2B-GGUF

## Resumen

OAra-Instinct-2-2B es un modelo de lenguaje de 2B de parametros (1.881.825.088 pesos segun los metadatos del Hub) desarrollado por OAraLabs y orientado a lo que el autor denomina "system-1": tool calling y agent routing. Este repositorio concreto, publicado por mradermacher, contiene las cuantizaciones GGUF estaticas del modelo original en formato transformers, pensadas para ejecucion local con llama.cpp y derivados.

El modelo esta etiquetado como conversacional y especializado en enrutamiento de agentes, una tarea que exige baja latencia mas que profundidad de razonamiento: decidir que herramienta invocar y con que parametros. Su tamano reducido lo hace apto para ejecutarse en GPU de consumo y en entornos donde el coste por token importa.

La relevancia de esta publicacion radica en la disponibilidad de pesos cuantizados en 12 variantes (desde Q2_K de 1,1 GB hasta f16 de 3,9 GB) bajo licencia Apache 2.0, lo que facilita el despliegue en produccion sin depender de infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformers; no se detalla transformer/MoE/SSM) |
| Parametros totales | 1.881.825.088 (~2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |
| Modelo base | OAraLabs/OAra-Instinct-2-2B |
| Tamano del repositorio | 18,2 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: los metadatos solo indican que el modelo base se distribuye con la libreria transformers y que las cuantizaciones son estaticas, sin cuantizacion ponderada ni imatrix. No se especifica si emplea attention completa, attention lineal, arquitectura hibrida o un transformer convencional, ni el numero de capas, dimensiones ocultas o cabezas de atencion.

Tampoco se publican datos sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones de codigo o datos sinteticos) ni sobre el proceso de alineacion (RLHF, DPO u otras tecnicas). El unico dato de entrenamiento implicito es la orientacion funcional declarada en las etiquetas: tool-calling, agent-routing y system-1, lo que sugiere entrenamiento especifico para tareas de decision rapida en lugar de razonamiento profundo.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling, segun las etiquetas del repositorio.
- Agent routing: seleccion y enrutamiento de herramientas o sub-agentes dentro de un flujo de agente.
- Patron "system-1": respuestas rapidas de baja latencia para decisiones simples, no para cadenas largas de razonamiento.
- Capacidad multilingue: limitada al ingles (etiqueta language: en).
- Razonamiento encadenado extenso, vision, audio, modo de pensamiento o matematicas avanzadas: no documentados en la informacion disponible.

## Casos de uso

- Enrutamiento de agentes en produccion: el modelo recibe la consulta del usuario y decide que herramienta o agente especializado debe atenderla, aprovechando su entrenamiento especifico en agent routing y su baja latencia.
- Seleccion de funciones en pipelines de automatizacion: dada una lista de herramientas disponibles, genera la llamada con parametros correctos; su tamano de 2B permite ejecutarlo junto a un modelo mayor que redacte la respuesta final.
- Clasificacion de intenciones con salida estructurada: al ser un modelo pequeno y conversacional, puede emplearse para etiquetar tickets o mensajes antes de pasarlos a un LLM de mayor capacidad, reduciendo el coste por peticion.
- Orquestacion de microservicios conversacional: uso como primer salto en arquitecturas de tres capas (router 2B, ejecutor mediano, redactor grande), una configuracion habitual para controlar costes.
- Despliegue en entornos con recursos limitados: las variantes Q4_K_S y Q4_K_M (1,3-1,4 GB) permiten ejecutar el modelo en portatiles o servidores sin GPU dedicada, util para demos y prototipos de agentes.
- Pruebas de regresion de agentes: al caber en CPU y tener pesos cuantizados deterministas, sirve como modelo de referencia en tests de integracion de flujos de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en Q2_K/Q3_K_S, 1,3 GB en Q4_K_S/IQ4_XS, 1,4 GB en Q4_K_M, 1,5 GB en Q5_K_S/Q5_K_M, 1,7 GB en Q6_K, 2,1 GB en Q8_0 y 3,9 GB en f16, mas el overhead de la ventana de contexto (la longitud de contexto no esta documentada).
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM libre es suficiente en cuantizaciones Q4-Q5; en f16, una GPU de 6-8 GB.
- GPU de consumo: cabe holgadamente en GTX 1660, RTX 3050, RTX 3060, RTX 4060 y superiores; tambien funciona en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python y servidores compatibles con GGUF; el repositorio incluye la etiqueta endpoints_compatible. El modelo base puede servirse con vLLM o TGI en formato transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano, se espera una latencia muy baja en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos comparativos de benchmarks en la informacion proporcionada. A continuacion se comparan caracteristicas objetivas con alternativas de la misma clase (modelos pequenos para tool calling y enrutamiento):

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Orientacion |
|---|---|---|---|---|---|
| OAra-Instinct-2-2B (esta ficha) | ~1,88B | no disponible | Apache 2.0 | Si (12 variantes) | tool calling y agent routing ("system-1") |
| Alternativas 2B de proposito general | ~2B | no disponible | variable | Si | conversacion general |
| Comparativa de rendimiento | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada modelos comparables especificos con datos verificables, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- Solo ingles: el modelo no declara soporte multilingue, por lo que su uso en castellano no esta garantizado.
- Especializacion estrecha: las etiquetas apuntan a un modelo "system-1" para routing y tool calling; no debe esperarse buen rendimiento en razonamiento largo, matematicas complejas o generacion creativa.
- Riesgo de alucinacion en llamadas a herramientas: no hay datos publicados sobre tasa de acierto en seleccion de funciones ni sobre manejo de herramientas inexistentes.
- Contexto desconocido: al no documentarse la longitud de contexto, no es posible planificar conversaciones multi-turno largas sin pruebas previas.
- Cuantizaciones agresivas: Q2_K y Q3_K_S (1,1 GB) degradan la calidad; la propia model card recomienda Q4_K_S y Q4_K_M como opciones rapidas y Q6_K/Q8_0 para maxima calidad.
- No hay cuantizaciones ponderadas ni imatrix publicadas por este autor en el momento de la ficha.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la model card del modelo base (OAraLabs/OAra-Instinct-2-2B) por si anade condiciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia de uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OAra-Instinct-2-2B-GGUF
- Modelo base: https://huggingface.co/OAraLabs/OAra-Instinct-2-2B
- Pagina de descargas del autor: https://hf.tst.eu/model#OAra-Instinct-2-2B-GGUF
- Guia de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
