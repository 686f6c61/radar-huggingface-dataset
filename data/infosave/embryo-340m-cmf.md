# infosave/Embryo-340M-cmf

## Resumen

Embryo-340M-cmf es un modelo de lenguaje de 340 millones de parametros (170 millones activos por token) desarrollado por infosave, construido desde cero sobre 37.500 millones de tokens sin pesos de terceros. Utiliza una arquitectura propia denominada CMF (Constant Memory Format), con attention tipo "o1-attention" y enrutamiento por resonancia (resonance-routing), y se distribuye en un formato de fichero propio (.cmf) que se ejecuta mediante el runtime cortiq. Su proposito es actuar como nucleo de comandos de un agente: llamada a herramientas en formato OpenAI, recuperacion de tarjetas de referencia y delegacion de la aritmetica exacta al motor.

La caracteristica diferencial es que su estado de memoria no crece con el contexto: 20,1 MB de estado por secuencia a cualquier longitud, con un crecimiento total de solo 6 MB al pasar de 512 a 131.072 tokens. Esto permite mantener velocidades de decodificacion de 195-227 tok/s en un MacBook Air M4 sin ventilador. Incluye un router que separa las peticiones con herramientas de las del nucleo congelado, de modo que las tareas de instrucciones y agente no degradan el rendimiento base.

Se trata de una version "test alpha" temprana: es solida en formatos, llamadas a herramientas y seguimiento de tarjetas, pero debil en conocimiento factual y razonamiento largo. Su licencia Apache 2.0 y su reducido tamano la hacen adecuada para experimentacion con agentes y function calling en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CMF (Constant Memory Format) con o1-attention y resonance-routing; router de tareas sobre nucleo congelado |
| Parametros totales | 340 M |
| Parametros activos | 170 M por token |
| Longitud de contexto | 512 a 131.072 tokens (estado constante de 20,1 MB por secuencia) |
| Tipos de cuantizacion | q8_2f (8 bits, formato propio) y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | .cmf (formato propio, ejecutado con cortiq 0.9.39 o superior) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura propia de infosave construida sobre las tecnologias de Oleg Kirichenko: arquitectura, formato de fichero, router, runtime y entrenador. El nucleo usa attention denominada "o1-attention" y un mecanismo de enrutamiento por resonancia (resonance-routing) que mantiene un estado de memoria constante independientemente de la longitud del contexto. Sobre el nucleo congelado se entrena una tarea de herramientas separada, accesible mediante un router que lee el turno de sistema y la peticion del usuario: las peticiones de herramientas se dirigen a la tarea especializada y el resto al nucleo, de forma que las instrucciones, las tareas de agente y la perplejidad se mantienen identicas a las del nucleo.

El entrenamiento se realizo desde cero sobre 37.500 millones de tokens, sin pesos de terceros. No se especifica en la informacion disponible la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es la separacion entre calculo y decision: las herramientas `calc` y `table` se ejecutan dentro del runtime cortiq con numeros exactos (racionales), y el modelo solo indica que calcular. Ademas, la herramienta `lookup` recupera tarjetas de referencia que el modelo rellena y ejecuta con `terminal`, respondiendo `NONE` cuando ninguna tarjeta encaja en lugar de inventar un comando.

## Capacidades

- Generacion de texto en ingles, con modo de razonamiento breve mediante etiquetas think que el servidor devuelve por separado como `reasoning_content`.
- Llamada a funciones y herramientas en formato OpenAI, con devolucion de `tool_calls` estructurados.
- Respuesta en texto plano cuando ninguna herramienta encaja, en lugar de forzar una llamada.
- Recuperacion de tarjetas de referencia (`lookup`) y ejecucion de comandos (`terminal`) a partir de plantillas.
- Delegacion de aritmetica exacta al motor (`calc` y `table`: count, sum, min, max, mean, get, argmax, argmin, diff, entre otras).
- Enrutamiento automatico entre tarea de herramientas y nucleo general mediante el router integrado.
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Agentes de automatizacion de tareas: el modelo actua como nucleo de comandos que decide que herramienta invocar y con que argumentos, delegando la ejecucion al runtime; adecuado por su entrenamiento especifico en function calling y su bajo coste computacional.
- Asistentes de linea de comandos: mediante `lookup` y `terminal`, el modelo recupera una tarjeta de referencia, rellena su plantilla y ejecuta el comando, lo que permite construir interfaces de shell en lenguaje natural.
- Calculo exacto en pipelines: con `calc` y `table` ejecutandose en el motor con racionales exactos, el modelo sirve para tareas donde la aritmetica debe ser precisa (contabilidad, agregaciones, estadisticas descriptivas) sin riesgo de errores de calculo del propio modelo.
- Despliegue en dispositivos sin GPU: con 20,1 MB de estado por secuencia y velocidades de 195-227 tok/s en un MacBook Air M4 sin ventilador, es viable para asistentes locales en portatiles y equipos de bajos recursos.
- Procesamiento de documentos largos con memoria acotada: al no crecer el estado con el contexto hasta 131.072 tokens, puede emplearse en tareas de extraccion o clasificacion sobre entradas extensas con un consumo de memoria predecible.
- Prototipado de sistemas de tool calling: su API compatible con OpenAI y su router permiten integrarlo en frameworks de agentes existentes para validar flujos de llamadas a herramientas antes de escalar a modelos mayores.
- Experimentacion en investigacion de arquitecturas: al ser un modelo desde cero con formato y runtime propios, sirve para estudiar attention de memoria constante y enrutamiento de tareas sobre nucleos congelados.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| BFCL v4 (tools q8_2f) | 35,2 % sobre 1.298 llamadas |
| BFCL v4 (tools f16) | 35,1 % |
| BFCL v4 (alpha q8_2f) | 33,0 % |
| BFCL v4 (alpha f16) | 33,7 % |
| BFCL v4 antes del entrenamiento de herramientas | 25,7 % |
| Respuesta en texto plano cuando ninguna herramienta encaja | 43,3 % (2,1 % antes del entrenamiento) |
| IFEval prompt-level strict | 25,3 % (8,0 % antes) |
| Preguntas sobre salida de comandos respondidas exactamente | 39 de 40 |
| Perplejidad (4.096 tokens de texto tecnico en ingles) | 21,94 (todos los ficheros) |

Rendimiento por fichero (MacBook Air 15", Apple M4, 24 GB, sin ventilador; mediana de tres ejecuciones):

| Fichero | Tamano | BFCL v4 | GPU M4 (tok/s) | CPU M4 (tok/s) |
|---|---|---|---|---|
| embryo-340m-alpha-tools-q8_2f.cmf | 672 MB | 35,2 | 323 | 225 |
| embryo-340m-alpha-tools-f16.cmf | 1.322 MB | 35,1 | 245 | 174 |
| embryo-340m-alpha-q8_2f.cmf | 348 MB | 33,0 | 324 | 192 |
| embryo-340m-alpha-f16.cmf | 685 MB | 33,7 | 234 | 137 |

## Requisitos de hardware

- VRAM estimada: el fichero q8_2f de herramientas ocupa 672 MB y el f16 1.322 MB; el estado por secuencia es de 20,1 MB independientemente de la longitud del contexto.
- Cabe en cualquier GPU de consumo: los ficheros mas grandes (1.322 MB) se ejecutan sin problema en tarjetas con 4 GB o mas; tambien funciona en CPU.
- GPU recomendadas: no se especifican modelos concretos; el autor reporta mediciones en Apple M4 (24 GB) con aceleracion GPU mediante `CMF_EMBRYO_RESIDENT=1`.
- Despliegue: runtime cortiq (version 0.9.39 o superior para los ficheros `tools`, 0.9.27 para los `alpha`), instalable con `cargo install cortiq-cli --features gpu` o mediante binario de GitHub releases. Servidor con API compatible con OpenAI mediante `cortiq serve`.
- Latencia y throughput: 323 tok/s en GPU M4 y 225 tok/s en CPU M4 con el fichero tools q8_2f; 245/174 tok/s con f16; en CPU, una peticion que responde el nucleo obtiene el primer token con la misma rapidez con o sin router.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el unico runtime soportado es cortiq.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia de categoria, el modelo se situa en el segmento de modelos pequenos (sub-500M) orientados a function calling y despliegue en dispositivos, pero no se han publicado comparaciones directas con alternativas como Qwen2.5-0.5B, SmolLM2-360M o Functionary-Small en la documentacion disponible.

| Modelo | Parametros | Contexto | Licencia | Runtime |
|---|---|---|---|---|
| Embryo-340M-cmf | 340 M (170 M activos) | 131.072 tokens | Apache 2.0 | cortiq |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Version "test alpha": el propio autor la describe como una version temprana y en aprendizaje; es debil en conocimiento factual y razonamiento largo.
- El chat libre es su punto mas flojo; esta entrenado principalmente para tareas de agente y llamada a herramientas.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion en conocimiento factual; el modelo mitiga la invencion de comandos respondiendo `NONE` cuando ninguna tarjeta encaja, pero no se documentan garantias en otros dominios.
- IFEval prompt-level strict de solo 25,3 %, lo que indica un seguimiento de instrucciones limitado.
- BFCL v4 de 35,2 %, adecuado para su tamano pero lejos de modelos mayores; no apto para flujos de agentes que requieran alta precision en llamadas complejas.
- Dependencia total del runtime cortiq y del formato .cmf: no es compatible con ecosistemas estandar como transformers, vLLM o llama.cpp, lo que limita su integracion en produccion.
- No se documentan sesgos conocidos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero al ser una version alpha no se recomienda para produccion sin validacion exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Embryo-340M-cmf
- Space de pruebas y chat: https://huggingface.co/spaces/infosave/embryo-340m
- Fichero q8_2f con herramientas: https://huggingface.co/infosave/Embryo-340M-cmf/resolve/main/embryo-340m-alpha-tools-q8_2f.cmf
- Fichero f16 con herramientas: https://huggingface.co/infosave/Embryo-340M-cmf/resolve/main/embryo-340m-alpha-tools-f16.cmf
- Fichero q8_2f del nucleo: https://huggingface.co/infosave/Embryo-340M-cmf/resolve/main/embryo-340m-alpha-q8_2f.cmf
- Fichero f16 del nucleo: https://huggingface.co/infosave/Embryo-340M-cmf/resolve/main/embryo-340m-alpha-f16.cmf
