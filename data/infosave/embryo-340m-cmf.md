# infosave/Embryo-340M-cmf

## Resumen

Embryo-340M-cmf es un modelo de lenguaje de 340 millones de parametros totales (170 millones activos por token) desarrollado por infosave, construido desde cero sobre 37.500 millones de tokens sin reutilizar pesos de otros modelos. No es un transformer convencional: emplea una arquitectura propia (denominada "cmf") con atencion o1 y enrutamiento por resonancia, junto con un formato de fichero y un runtime propios (cortiq) desarrollados por Oleg Kirichenko. Su proposito no es la conversacion libre, sino actuar como nucleo de comandos de un agente: llamar herramientas en formato OpenAI, recuperar fichas de referencia y delegar la aritmetica exacta al motor.

La caracteristica mas diferenciadora es su gestion de memoria: el estado por secuencia es de 20,1 MB sea cual sea la longitud del contexto, de modo que pasar de 512 a 131.072 tokens solo incrementa el proceso en 6 MB. En un MacBook Air M4 sin ventilador mantiene entre 195 y 227 tok/s de decodificacion. Esto lo situa en una categoria aparte frente a modelos densos de tamano similar, cuyo coste de KV cache crece linealmente con el contexto.

Se publica como "test alpha": una version temprana y funcional, solida en formatos, llamadas a herramientas y seguimiento de instrucciones pautadas, pero debil en conocimiento factual y razonamiento largo. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Propietaria "cmf" (cortiq), con atencion o1 y resonance-routing; no es un transformer clasico |
| Parametros totales | 340 M |
| Parametros activos | 170 M por token |
| Longitud de contexto | 131.072 tokens (entrenado y validado desde 512 hasta 131.072) |
| Tipos de cuantizacion | q8_2f (348 MB) y f16 (685 MB); formato propietario .cmf |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | .cmf (formato propio de cortiq); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo se apoya en una arquitectura propia disenada por Oleg Kirichenko, que combina atencion o1 con un mecanismo de enrutamiento por resonancia (resonance-routing). El rasgo arquitectonico mas relevante es el estado de memoria constante: 20,1 MB por secuencia independientemente de la longitud del contexto, lo que evita el crecimiento lineal tipico de la KV cache en transformers densos. El modelo se distribuye en un formato de fichero propio (.cmf) que transporta la plantilla de chat y la configuracion de decodificacion greedy por defecto, y se ejecuta sobre el runtime cortiq (version 0.9.27 o superior), tambien propio.

El entrenamiento se realizo desde cero sobre 37.500 millones de tokens, sin pesos heredados de otros modelos. Incluye una fase especifica de entrenamiento para uso de herramientas: la model card reporta que la tasa de llamadas correctas en BFCL v4 paso del 25,7 % al 33,7 % tras ese entrenamiento, y la capacidad de responder en texto plano cuando ninguna herramienta encaja subio del 2,1 % al 35,8 %. No se detalla la composicion del dataset ni si hubo RLHF o DPO. El modelo suele emitir un bloque breve con etiquetas think antes de responder, que el servidor devuelve por separado como `reasoning_content`.

## Capacidades

- Generacion de texto en ingles, con calidad limitada en conversacion libre (el propio autor la senala como su punto mas debil).
- Llamada a funciones en formato OpenAI: el servidor devuelve `tool_calls` estructurados a partir de las etiquetas `tool_call` que emite el modelo.
- Herramientas de motor integradas: `calc` (aritmetica exacta con racionales) y `table` (operaciones count, sum, min, max, mean, get, argmax, argmin y diff sobre columnas y filas de una salida pegada), resueltas por el runtime con hasta cuatro rondas de generacion.
- Herramienta `lookup`: recupera una ficha de referencia, rellena su plantilla y ejecuta el comando con `terminal`; si ninguna ficha encaja, responde `NONE` en lugar de inventar un comando.
- Razonamiento multi-paso orientado a agentes: encadenamiento de llamadas a herramientas dentro de una misma peticion.
- Seguimiento de instrucciones estrictas (IFEval prompt-level strict: 25,3 %).
- Bloque de razonamiento previo (etiquetas think) expuesto como `reasoning_content` en la API.
- No dispone de vision, audio ni capacidades multimodales.

## Casos de uso

- Automatizacion de operaciones sobre salidas de shell: el usuario pega la salida de `wc -l`, `df -h` o `ls -l` y pregunta por sumas, conteos o comparaciones; el modelo emite una llamada `table` y el motor devuelve el numero exacto (por ejemplo, 611 lineas sumando dos ficheros, o 110 GB usados entre dos puntos de montaje). Es adecuado porque la aritmetica no pasa por el modelo.
- Agente de escritorio o CLI con comandos acotados: con `lookup` y `terminal`, el modelo selecciona una ficha de referencia, la rellena y ejecuta el comando, y responde `NONE` cuando no hay ficha aplicable, lo que reduce comandos inventados en produccion.
- Integracion en pipelines con function calling: al exponer una API compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/healthz`), puede sustituir a un modelo mayor en pasos de enrutamiento de herramientas dentro de un orquestador existente.
- Despliegue en hardware de bajos recursos: con 20,1 MB de estado por secuencia y 348 MB en q8_2f, cabe en un portatil sin GPU dedicada y mantiene 192 tok/s en CPU (M4) y 324 tok/s en GPU (M4), lo que permite servir varias secuencias concurrentes en un solo equipo.
- Procesamiento de contextos muy largos a coste constante: con 131.072 tokens de ventana y memoria plana, es viable analizar ficheros de log o transcripciones extensas sin que el consumo crezca con la longitud.
- Generacion de JSON estructurado y extraccion de campos: la plantilla de chat y la decodificacion greedy por defecto facilitan salidas deterministas para tareas de formateo (por ejemplo, devolver un objeto con nombre y edad a partir de una frase).
- Prototipado e investigacion de arquitecturas alternativas: al ser un modelo desde cero con runtime y formato propios, sirve como banco de pruebas para estudiar atencion o1 y enrutamiento por resonancia sin depender de ecosistemas tipo transformers.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| BFCL v4 (llamadas a funciones) | 33,7 % sobre 1.298 llamadas | 25,7 % antes del entrenamiento con herramientas |
| BFCL v4 (respuesta en texto plano cuando no hay herramienta) | 35,8 % de las peticiones | 2,1 % antes |
| IFEval prompt-level strict | 25,3 % | 8,0 % antes |
| Preguntas sobre salida de comandos | 39 de 40 exactas | no disponible |
| Perplejidad (4.096 tokens de texto tecnico en ingles) | 21,94 | igual en q8_2f y f16 |

Rendimiento de decodificacion en MacBook Air 15" (Apple M4, 24 GB, sin ventilador), cortiq 0.9.27, mediana de tres ejecuciones:

| Fichero | Tamano | GPU M4 (tok/s) | CPU M4 (tok/s) | Perplejidad |
|---|---|---|---|---|
| embryo-340m-alpha-q8_2f.cmf | 348 MB | 324 | 192 | 21,94 |
| embryo-340m-alpha-f16.cmf | 685 MB | 234 | 137 | 21,94 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de conocimiento general en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero q8_2f ocupa 348 MB y el f16 685 MB; a ello se suman 20,1 MB de estado por secuencia, de modo que una sola secuencia cabe en menos de 1 GB en ambos casos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; el autor valida explicitamente Apple M4 (24 GB unificados). Para servir muchas secuencias concurrentes conviene una GPU de 8 GB o mas (RTX 3060/4060, RTX 4090, A100, H100), aunque el modelo no aprovechara su capacidad de computo por su tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer; tambien funciona en CPU pura con `CMF_GPU=0`.
- Opciones de despliegue: exclusivamente el runtime cortiq (`cortiq run`, `cortiq serve` con API compatible con OpenAI). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato .cmf propietario. La variable `CMF_EMBRYO_RESIDENT=1` mantiene el modelo residente en GPU.
- Latencia y throughput: 324 tok/s en GPU M4 y 192 tok/s en CPU M4 con q8_2f; 234 y 137 tok/s respectivamente con f16. La decodificacion se mantiene en el rango 195-227 tok/s en contextos de 512 a 131.072 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Embryo-340M-cmf | 340 M (170 M activos) | 131.072 | Agente y function calling, memoria constante | Apache 2.0 | Hugging Face, runtime cortiq |
| Qwen2.5-0.5B-Instruct | 500 M | 32.768 | Chat general e instrucciones | Apache 2.0 | Hugging Face, transformers, GGUF, vLLM |
| SmolLM2-360M-Instruct | 360 M | 8.192 | Chat general e instrucciones | Apache 2.0 | Hugging Face, transformers, GGUF |
| Functionary-small | 7-8 B | 8.192-32.768 | Function calling | MIT / Apache 2.0 segun version | Hugging Face, vLLM |

La comparacion directa es limitada: Embryo-340M no compite en conocimiento general con los modelos pequenos de proposito general, sino en coste de memoria y en formato de llamadas a herramientas. Frente a SmolLM2-360M, ofrece un contexto 16 veces mayor con memoria plana, pero un ecosistema de despliegue mucho mas restringido (solo cortiq) y menor calidad conversacional. No se dispone de datos cruzados de benchmarks entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Version "test alpha": el autor la describe como una version temprana y en aprendizaje; no debe tratarse como un modelo estable para produccion sin validacion propia.
- Debil en conocimiento factual y razonamiento largo: no es adecuado para preguntas de cultura general, analisis complejo ni tareas que exijan recuperar hechos.
- Conversacion libre limitada: el propio autor senala el chat abierto como su punto mas debil; el modelo esta entrenado para trabajo de agente.
- Solo ingles: no hay soporte multilingue declarado.
- Riesgo de alucinacion en comandos y hechos; el diseno mitiga parte del problema con `NONE` en `lookup` y con el motor para la aritmetica, pero no lo elimina.
- Ecosistema cerrado: el formato .cmf y el runtime cortiq son propietarios; no hay conversion a GGUF ni safetensors, lo que limita la portabilidad y ata el despliegue al proyecto cortiq.
- Rendimiento en function calling aun moderado: 33,7 % en BFCL v4 implica que aproximadamente dos de cada tres llamadas no son correctas en ese benchmark.
- IFEval del 25,3 %: el seguimiento de instrucciones estrictas es bajo comparado con modelos de su tamano.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del runtime cortiq, que se distribuye por separado.
- Perplejidad de 21,94 sobre texto tecnico: valor alto que refleja un modelo pequeno y especializado, no un modelo de proposito general.
- Sin garantias de soporte ni hoja de ruta publicada; el proyecto depende de un unico autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Embryo-340M-cmf
- Demo interactiva (Space): https://huggingface.co/spaces/infosave/embryo-340m
- Fichero q8_2f: https://huggingface.co/infosave/Embryo-340M-cmf/resolve/main/embryo-340m-alpha-q8_2f.cmf
- Fichero f16: https://huggingface.co/infosave/Embryo-340M-cmf/resolve/main/embryo-340m-alpha-f16.cmf
- Imagen explicativa de herramientas: https://huggingface.co/infosave/Embryo-340M-cmf/resolve/main/assets/tools_en.png
- Runtime cortiq (instalacion via cargo): `cargo install cortiq-cli --features gpu`
