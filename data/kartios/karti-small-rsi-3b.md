# KartiOS/Karti-Small-RSI-3B

## Resumen

Karti-Small-RSI-3B (publicado internamente como Karti-Small-Agent-3B) es un ajuste fino de SmolLM3-3B orientado a tool calling en agentes locales. Lo desarrolla KartiOS partiendo de los pesos abiertos de HuggingFaceTB y aplicando un bucle de mejora iterativa con recompensas verificables: recogida de evidencias, LoRA SFT acotado, evaluacion en un arnes de agentes real y promocion humana explicita. El objetivo declarado es que un modelo de 3B pueda convivir con ASR y TTS en una sola maquina local y operar una superficie de herramientas real (estado del dispositivo, trabajos programados, capturas de navegador, enrutado por niveles).

La propuesta tecnica mas interesante no es el modelo en si, sino la metodologia: el autor documenta publicamente un fallo de paridad train/serve en el renderizado de tool calls que invalido varias rondas de evaluacion, y describe como lo detecto y corrigio. Es un caso practico de por que la plantilla de chat debe producir exactamente los mismos bytes en entrenamiento y en inferencia.

En el momento de redactar esta ficha los pesos no estan publicados: el repositorio es una pagina de referencia con la receta, el bucle y los resultados a medida que se obtienen. Cualquier evaluacion practica del modelo es por tanto imposible todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B) |
| Parametros totales | 3B (modelo base SmolLM3-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de SmolLM3-3B) |
| Tipos de cuantizacion | no disponible (el ajuste se hace en BF16 LoRA; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (pesos no publicados; el ajuste se aplica como LoRA sobre safetensors del base) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B en la revision fijada `a07cc9a04f16550a088caea529712d1d335b0ac1` y aplica un LoRA en BF16 con TRL sobre la superficie de herramientas. No se reformula la arquitectura: se conserva el transformer decoder-only del base y se modifica el comportamiento mediante supervised fine-tuning acotado, con candidatos cortados cuando la evidencia lo justifica y no segun calendario.

El entrenamiento se organiza en un bucle de cinco fases: recogida de semillas publicas revisadas y evidencia propia autorizada y saneada; verificacion de derechos, redaccion, procedencia e intencion de herramienta; entrenamiento de un candidato LoRA acotado desde una revision fija del base; evaluacion en un arnes de agentes en contenedor (Prime Intellect Verifiers) con 12 tareas reservadas; y mejora de la siguiente mezcla de datos y diseno de recompensas a partir del fallo medido. La representacion de herramientas es estilo Hermes con tool calls estructurados, y el objetivo es comportamiento exacto, valido contra esquema y de solo propuesta.

El hallazgo tecnico mas relevante documentado es el desajuste de plantilla: el entrenamiento renderizaba los tool calls del asistente en dialecto XML de Hermes desde Python y luego pasaba texto plano a la plantilla de chat, mientras que vLLM aplicaba la plantilla nativa de SmolLM3 a `tool_calls` estructurados, que solo renderiza `message.content`. El resultado eran turnos de asistente vacios en inferencia. La correccion fue una plantilla que renderiza `tool_calls` y el rol `tool` con los mismos bytes que produce el entrenamiento, verificada como 75/75 prefijos identicos byte a byte en 25 filas y tres puntos de corte; sobre pesos sin cambios, el paso fallido paso de 0/8 a 7/8.

## Capacidades

- Tool calling estructurado sobre una superficie de seis herramientas, con argumentos exactos y validos contra esquema.
- Enrutado de peticiones al nivel adecuado (routing por tiers) y seleccion de la ruta capaz mas pequena.
- Lectura de estado de dispositivo mediante una herramienta de broker (`phone`).
- Inspeccion de trabajos programados y captura de estado de navegador.
- Capacidad de rechazo explicito de peticiones fuera de politica.
- Entrega de la respuesta final a traves de una herramienta en lugar de prosa suelta.
- Operacion como agente local multi-paso en un bucle de observacion y accion.
- Ajuste disenado para convivir en la misma maquina con ASR y TTS.

## Casos de uso

- Asistente de dispositivo local: el modelo lee el estado del dispositivo mediante la herramienta `phone` y responde en funcion de la observacion real, sin inventar datos de estado. Adecuado porque toda la superficie de entrenamiento gira en torno a esa consulta.
- Automatizacion de tareas programadas: inspecciona trabajos programados, informa de su estado y propone cambios, con la restriccion de que el comportamiento entrenado es de solo propuesta y no de ejecucion directa.
- Automatizacion de navegador en local: toma una captura de estado del navegador como paso previo a una accion, lo que permite agentes que verifican la pantalla antes de decidir.
- Enrutado de peticiones en un sistema multi-nivel: clasifica la peticion y la dirige al tier adecuado, util como componente barato delante de modelos mayores.
- Filtro de politica y rechazo: actua como primera linea que rechaza peticiones que no debe atender, liberando al modelo grande de esa carga.
- Agente de voz integrado: al caber junto a ASR y TTS en una sola maquina, sirve como capa de decision de un asistente hablado sin dependencia de la nube.
- Prototipado de arneses de agentes: util para equipos que quieran reproducir la metodologia de evaluacion con recompensas verificables en un modelo de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las cifras anteriores de esta linea se recogieron por una ruta de renderizado no verificada y no miden lo que decian medir, y que las nuevas se publicaran junto con el checkpoint que describan. Los unicos datos citados son del arnes interno: el paso de entrega final paso de 0/8 a 7/8 sobre pesos sin cambios tras corregir la plantilla, y la verificacion de paridad de 75/75 prefijos identicos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por tamano del base (3B), en BF16 rondaria 6-7 GB de pesos y en cuantizacion de 4 bits aproximadamente 2 GB, pero no hay confirmacion del autor.
- GPU recomendadas: no disponibles. El autor menciona despliegue con vLLM, lo que en la practica implica GPU con suficiente memoria para el modelo y la cache KV.
- GPU de consumo: previsiblemente viable en tarjetas de 8 GB o mas en cuantizacion, aunque no esta verificado ni documentado.
- Opciones de despliegue: vLLM con plantilla de chat consciente de tool calls es la unica ruta documentada. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Pesos |
|---|---|---|---|---|---|
| Karti-Small-RSI-3B | 3B | no disponible | Tool calling en agentes locales con bucle RSI | Apache-2.0 | No publicados |
| SmolLM3-3B | 3B | no disponible en la informacion | Modelo generalista abierto | Apache-2.0 | Publicos |
| Qwen2.5-3B-Instruct | 3B | no disponible en la informacion | Instrucciones generales con soporte de tool calling | Apache-2.0 | Publicos |
| Llama-3.2-3B-Instruct | 3B | no disponible en la informacion | Instrucciones generales | Licencia comunitaria Llama | Publicos |

La comparacion significativa es contra SmolLM3-3B, su base directo: Karti anade un ajuste especifico de tool calling y una metodologia de evaluacion, pero no publica pesos ni cifras que permitan afirmar mejora sostenida fuera de su propio arnes.

## Limitaciones y advertencias

- Los pesos no estan publicados; el repositorio es solo documentacion. No es desplegable hoy.
- No hay benchmarks publicos validos. El propio autor invalida las cifras anteriores por un fallo de renderizado en la ruta de evaluacion.
- La superficie de herramientas es de seis y esta disenada a proposito para ser pequena; no cubre tool calling general.
- El comportamiento entrenado es de solo propuesta: no ejecuta acciones, lo que limita su uso como agente autonomo.
- Riesgo de alucinacion en argumentos de herramientas no cubiertas por el entrenamiento; el autor insiste en la exactitud de argumentos como criterio, lo que sugiere que es un modo de fallo conocido.
- Idiomas soportados no documentados; no hay garantia de comportamiento multilingue mas alla del base.
- Sesgos conocidos: no documentados.
- La licencia Apache-2.0 permite uso comercial, pero al no haber pesos publicados la cuestion es teorica por ahora.
- Dependencia critica de la plantilla de chat: usar una plantilla distinta a la de entrenamiento reproduce el fallo de turnos vacios descrito por el autor. Cualquier despliegue debe verificar paridad byte a byte.
- Modelo con 0 descargas y 8 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KartiOS/Karti-Small-RSI-3B
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Arnes de evaluacion Prime Intellect Verifiers: no disponible como enlace en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
