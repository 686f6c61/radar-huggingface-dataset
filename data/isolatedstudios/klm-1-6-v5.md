# isolatedstudios/KLM-1.6-V5

## Resumen

KLM-1.6-V5 es un modelo de lenguaje de 99 millones de parametros desarrollado por isolatedstudios, derivado de MinimaLabs/KLM-1.6-Chat mediante cuantizacion y ajuste posterior. Su propuesta principal es ofrecer capacidades de razonamiento y uso de herramientas (tool calling) en un modelo extremadamente pequeno, con un peso de apenas 72,4 MB en cuantizacion Q4 y un consumo de memoria de entorno a 75,6 MB en CPU, orientado a entornos edge, portatiles y sistemas sin GPU dedicada.

La version V5 se distingue por incorporar un motor nativo en C puro que integra busqueda web (`web_search`) mediante WinHTTP/libcurl, con soporte de Wikipedia sin clave API y DuckDuckGo Lite como respaldo, ademas de un modo offline. Tambien introduce un ajuste DPO anti-bucle y guardas de nombres de herramientas que restringen las llamadas emitidas a herramientas registradas activamente. Segun los datos declarados por el autor, esto eleva la precision en QA con anclaje web del 8,0 % al 100,0 % en un conjunto de validacion de 50 ejemplos, aunque sin verificacion independiente.

El modelo declara una ventana de contexto de 32K tokens, licencia Apache-2.0 y pesos en formato GGUF, lo que facilita su despliegue en CPU y CUDA sin necesidad de instalar el toolkit de CUDA ni Python. Es relevante para desarrolladores interesados en agentes ligeros con tool calling y busqueda web en dispositivos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia KLM-1.6, detalles exactos no disponibles) |
| Parametros totales | 98.975.308 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | Q4, Q8_0, BF16 (formato GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Motor de inferencia | Motor propio en C puro (klm_v5) con soporte CPU y CUDA; soporte de llama.cpp no confirmado |
| Tamano en disco | 72,4 MB (Q4) / 110,8 MB (Q8_0) / 198,8 MB (BF16) |

## Arquitectura y entrenamiento

La arquitectura es de tipo transformer, perteneciente a la familia KLM-1.6, tomando MinimaLabs/KLM-1.6-Chat como modelo base. No se detalla en la informacion disponible el numero de capas, dimensiones de atencion ni el mecanismo de atencion empleado. El modelo se distribuye en formato GGUF con tres niveles de cuantizacion y se ejecuta mediante un motor propio en C11 (klm_v5) con rutas de computo en CPU y CUDA.

El entrenamiento posterior utiliza un conjunto amplio de datasets, entre ellos TinyNX/GroundInstruct, aimar00/OpenFrontier-10K, hermes_reasoning_tool_use, Llama-Nemotron-Post-Training-Dataset, OpenCodeReasoning, SWE-Zero-openhands-trajectories, CodeIO-PyEdu-Reasoning, GSM8K, smoltalk y smoltalk2, nl2bash-custom, ultrachat_200k, ifeval-like-data, MetaMathQA y hermes-function-calling-v1. Se aplica DPO (optimizacion directa de preferencias) orientada a evitar bucles en la generacion, junto con guardas que imponen que las llamadas `<tool_call>` solo nombren herramientas registradas. El motor incorpora ademas hints de error en JavaScript dependientes del contexto, un limite duro de 2 reintentos, terminacion de listas descontroladas y compactacion automatica de contexto cuando se supera el 75 %. No se indica el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento conversacional en ingles.
- Uso de herramientas (tool calling) con llamadas paralelas y restriccion de nombres a herramientas registradas activamente.
- Busqueda web nativa integrada en el motor (Wikipedia sin clave, DuckDuckGo Lite como respaldo, SearXNG opcional via `--search-url` y modo `--offline`).
- Razonamiento multi-paso orientado a agentes, con etiquetas think para el modo de pensamiento.
- Ejecucion de JavaScript mediante QuickJS para calculos y validaciones, con hints de error dependientes del contexto.
- Generacion y razonamiento sobre codigo Python, segun el uso de datasets como OpenCodeReasoning y CodeIO-PyEdu-Reasoning.
- Soporte limitado de matematicas (precision declarada baja en GSM8K).
- Cumplimiento de instrucciones de formato (IFEval).
- Soporte de conversaciones en multi-turno gracias a la ventana de 32K tokens y la compactacion automatica de contexto.

## Casos de uso

- Agentes ligeros de busqueda y respuesta anclada: el modelo puede realizar una consulta web y fundamentar la respuesta en el contenido recuperado, lo que lo hace adecuado para asistentes en dispositivos con recursos limitados que necesitan informacion actualizada.
- Automatizacion de flujos con tool calling en entornos edge: la restriccion de nombres de herramientas y el limite de reintentos reducen la probabilidad de bucles y llamadas invalidas en integraciones como Raspberry Pi o mini-PC sin GPU.
- Asistente de linea de comandos con ejecucion de JavaScript: la integracion de QuickJS permite validar expresiones, fechas y pequenas cuentas durante la conversacion sin salir del motor.
- Prototipado de agentes multi-paso en portatiles: al consumir 75,6 MB de RAM en CPU (Q4), es posible ejecutar varias instancias en paralelo o incrustarlo en aplicaciones de escritorio.
- Clasificacion y extraccion guiada por instrucciones: con IFEval en el orden del 39-42 % en modo estricto y laxo, puede usarse para tareas acotadas de formato bien especificado, siempre con validacion posterior.
- Investigacion en la frontera de modelos diminutos: util como referencia para estudiar DPO anti-bucle, guardas de herramientas y anclaje web en modelos de menos de 100M de parametros.
- Despliegue en navegador mediante el playground WebGPU del autor (KLM-1.6-WebGPU), para demos y pruebas sin instalacion.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (sin verificacion independiente):

| Dataset | Metrica | Valor |
|---|---|---|
| Grounded QA (val_ground, N=50) | Accuracy (+web_search) | 100,0 |
| Grounded QA (val_ground, N=50) | Accuracy (No-Search) | 8,0 |
| GSM8K (N=200) | Accuracy (No-Tools, temp=0.7) | 15,0 |
| GSM8K (N=200) | Accuracy (+Tools, temp=0.7) | 13,0 |
| CodeIO-PyEdu-Reasoning (Held-Out N=50) | Accuracy (Greedy) | 14,0 |
| IFEval (N=150) | Prompt Strict (temp=0.7) | 39,3 |
| IFEval (N=150) | Prompt Loose (temp=0.7) | 42,0 |
| MMLU (0-Shot N=200) | Accuracy | 25,5 |

El resto de resultados declarados en la model card son cualitativos: precision de perplexity de 5,0508 (-7,99 % frente a V3), 5/6 en algoritmos JavaScript no vistos con 0 bucles de listas, 4/5 en matematica de fechas de calendario, 5/5 de cumplimiento de formato con herramientas activas y 3x frente a V4 en GSM8K +Tools (diagnostico 6, 30,0 %).

## Requisitos de hardware

- VRAM de inferencia (con `-cuda`): 86,9 MB con Q4, 123,5 MB con Q8_0 y 207,4 MB con BF16.
- RAM de CPU (ctx=4096): 75,6 MB con Q4 (80,5 MB con QuickJS y busqueda activos), 112,0 MB con Q8_0 y 191,5 MB con BF16.
- Cabe sin dificultad en practicamente cualquier GPU consumer, integrada o en CPU, dado su tamano inferior a 250 MB.
- Velocidad declarada en CPU de 6 nucleos: 121-169,5 tk/s (Q4), 100,8 tk/s (Q8_0) y 82,5 tk/s (BF16).
- Opciones de despliegue: motor propio klm_v5 en C11/CUDA (repositorio GitHub `xisolatedev/KLM-1.6`, rama V5); soporte de llama.cpp no confirmado en la informacion disponible; playground WebGPU en Spaces.
- No requiere Python ni instalacion del CUDA Toolkit para el ejecutable en C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| KLM-1.6-V5 | 99M | 32K | Apache-2.0 | Tool calling, web_search, QuickJS, motor propio en C |
| KLM-1.6-V4 | No disponible | No disponible | No disponible | Version previa de la familia; V5 reporta 3x en GSM8K +Tools y mejora de guardas (0/5 vs 3/5 hijacks) |
| KLM-1.6-V3 | No disponible | No disponible | No disponible | Version previa; V5 reporta menor perplexity (-7,99 %) |
| Otros modelos de menos de 200M con tool calling | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El conocimiento interno del modelo es muy limitado: en Grounded QA sin busqueda la precision es del 8,0 % y en MMLU 0-shot del 25,5 %; practicamente por encima del azar aleatorio en tareas de conocimiento general.
- Las tareas matematicas son punto debil: GSM8K 15 % sin herramientas y 13 % con herramientas, por debajo de modelos mucho mas grandes.
- La generacion de codigo Python en CodeIO-PyEdu-Reasoning se situa en 14 %; no es un modelo fiable para programacion autonoma sin verificacion.
- Solo soporta ingles; no se contemplan otros idiomas.
- Los resultados de benchmark son declarados por el autor y no verificados por terceros; las muestras son pequenas (N=50 a N=200).
- La ficha del autor menciona etiquetas think como parte del formato; cualquier integracion debe respetar el formato de chat del motor klm_v5.
- El motor recomendado es un ejecutable en C propio del autor: usar llama.cpp u otros engines puede no funcionar sin adaptaciones, segun el propio aviso del modelo.
- Licencia Apache-2.0 permite uso comercial con atribucion y sin restricciones copyleft; revisar los terminos de los datasets de entrenamiento si se redistribuye el modelo.
- Riesgo de alucinacion en preguntas factuales sin busqueda web activa; conviene activar el modo en linea o validar las respuestas contra fuentes externas.

## Enlaces

- Hugging Face: https://huggingface.co/isolatedstudios/KLM-1.6-V5
- Repositorio del motor (rama V5): https://github.com/xisolatedev/KLM-1.6/tree/V5
- Instrucciones de herramientas personalizadas: https://github.com/xisolatedev/KLM-1.6/blob/V5/tests/README.md
- Version anterior KLM-1.6-V3: https://huggingface.co/isolatedstudios/KLM-1.6-V3
- Version anterior KLM-1.6-V4: https://huggingface.co/isolatedstudios/KLM-1.6-V4
- Playground WebGPU: https://huggingface.co/spaces/isolatedstudios/KLM-1.6-WebGPU
- Modelo base: MinimaLabs/KLM-1.6-Chat (ID referenciado en la model card, sin URL directa proporcionada)
