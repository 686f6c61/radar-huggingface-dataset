# ahpah/Qwen3.5-4B-Heretic-CSharp-Frontend-Knowledge-GGUF

## Resumen

Qwen3.5-4B-Heretic-CSharp-Frontend-Knowledge-GGUF es una cuantizacion Q5_K_M en formato GGUF del checkpoint abliterado Qwen3.5-4B de saidutta69, publicada por el usuario ahpah. El modelo base es un transformer denso de 4.205.751.296 parametros derivado de la familia Qwen3.5, al que se le ha aplicado la tecnica de abliteration (ablacion de la direccion de rechazo en el espacio de activaciones) para reducir el comportamiento de negativa a responder. Sobre esa base, esta release incorpora una innovacion poco habitual: nueve guias de ingenieria empaquetadas dentro de la plantilla de chat Jinja, de modo que el contexto se inyecta en tiempo de inferencia segun las palabras clave de la peticion.

El modelo esta orientado especificamente a desarrollo en C#, .NET, ASP.NET, Blazor, React y diseno frontend, ademas de incluir una guia de razonamiento para tareas de resolucion de problemas. No se trata de un fine-tuning: los 426 tensores empaquetados son byte a byte identicos al GGUF Q5_K_M del checkpoint original, y toda la especializacion reside en la logica de la plantilla. Es relevante porque demuestra un patron de aumentacion de conocimiento sin reentrenamiento, reproducible y verificable, que permite obtener respuestas tecnicas mas precisas en dominios concretos con un modelo de apenas 4B de parametros y 3,08 GB en disco.

La release esta pensada para inferencia local en llama.cpp con soporte de plantillas Jinja, y fue validada en una RTX 5070 con 8.192 tokens de contexto y un consumo de VRAM en GPU de 4.178 MiB. La licencia es Apache 2.0 y el pipeline declarado es text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), derivado del checkpoint saidutta69/Qwen3.5-4B-heretic |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens en la configuracion de validacion reportada; el maximo nativo del modelo base no se especifica en la informacion disponible |
| Tipos de cuantizacion | Q5_K_M (unico archivo publicado, 3,08 GB) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (426 tensores empaquetados) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-4B, un transformer denso de 4,2B parametros. El checkpoint intermedio saidutta69/Qwen3.5-4B-heretic aplica abliteration sobre el modelo original: se identifica la direccion de activacion asociada a las respuestas de rechazo y se proyecta fuera de los pesos, lo que reduce la tasa de negativas sin un reentrenamiento completo. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta release concreta es la aumentacion de prompt mediante plantilla. El archivo `tokenizer.chat_template` contiene nueve guias de ingenieria en Markdown (C#, React, diseno, razonamiento, entre otras) y un enrutador que detecta terminos como C#, .NET, ASP.NET, Blazor, LINQ o React para inyectar solo las guias relevantes en cada peticion. El script `embed_knowledge.py` combina las guias con el GGUF fuente fijado por commit, escribe el nuevo archivo y verifica la igualdad byte a byte del payload de tensores. La desactivacion del mecanismo se hace con `chat_template_kwargs: {"frontend_knowledge": false}`, lo que permite comparaciones controladas con el mismo modelo y pesos. La validacion reportada incluye 33 capas offloaded en una RTX 5070 a 8.192 de contexto y pruebas de enrutamiento para C#, .NET, Blazor, peticiones mixtas React/C# y herramientas.

## Capacidades

- Generacion de texto y codigo en C# y .NET: sintaxis por version del lenguaje, referencias nullable, pattern matching, async/await, cancelacion, genericos, colecciones y LINQ.
- Desarrollo frontend: React (estado y efectos), diseno responsive, accesibilidad, rendimiento, fetching y depuracion.
- Trabajo mixto React + ASP.NET: una misma peticion puede recibir simultaneamente las guias de frontend y de backend.
- Razonamiento estructurado: la guia de reasoning cubre restricciones, invariantes y comprobacion de casos limite para tareas de resolucion de problemas.
- Soporte de tool calling y function calling: la validacion incluye pruebas de enrutamiento con herramientas, aunque no se detalla el formato exacto soportado.
- Comportamiento conversacional multi-turno, con la plantilla Jinja gestionando el contexto inyectado.
- Reduccion de rechazos heredada del checkpoint abliterado, con variabilidad segun el prompt.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Asistencia a desarrolladores de C# en local: el modelo responde consultas de sintaxis por version (C# 12, C# 7.3) con la guia inyectada automaticamente al detectar terminos como C# o .NET, lo que reduce errores de compilacion en el codigo generado.
- Generacion de endpoints ASP.NET y controladores: al activarse la guia de .NET, el modelo produce codigo con patrones de inyeccion de dependencias, validacion y manejo de errores coherentes con el ecosistema.
- Construccion de componentes React: la guia de React aporta patrones de estado, efectos y fetching, util para prototipar interfaces con un modelo de 3 GB ejecutable en portatil.
- Proyectos full-stack React + ASP.NET: una peticion que describa frontend y API recibe ambas guias, lo que permite generar contratos de API y componentes cliente consistentes entre si.
- Formacion y onboarding tecnico: las guias embebidas actuan como referencia consultable, de modo que el modelo puede explicar conceptos de nullable reference types, LINQ o accesibilidad con un nivel de detalle superior al de un 4B generico.
- Laboratorio de investigacion sobre aumentacion de prompt: el flag `frontend_knowledge: false` permite medir el efecto de la inyeccion de conocimiento con pesos identicos, util para estudiar tecnicas de RAG ligero sin infraestructura externa.
- Despliegue en entornos con recursos limitados: con 3,08 GB en Q5_K_M y 4.178 MiB de VRAM medidos a 8.192 de contexto, cabe en GPU de consumo y sirve para autocompletado o chat tecnico offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica evaluacion reportada es una prueba de humo determinista con prompts de C#: en cuatro prompts con los mismos pesos, Roslyn compilo 4/4 respuestas con la guia activada y 3/4 con la guia desactivada. La comprobacion verifico sintaxis y requisitos estaticos sin ejecutar los ensamblados generados, usando C# 12 y C# 7.3. Se trata de una muestra pequena y no equivale a un benchmark de codigo general.

Datos de rendimiento de inferencia reportados: 33 capas offloaded en RTX 5070 a 8.192 de contexto, con pico de memoria GPU de 4.178 MiB. No se proporcionan cifras de latencia ni de throughput en tokens por segundo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,1 GB en GPU para el archivo Q5_K_M a 8.192 de contexto (4.178 MiB medidos en RTX 5070 con todas las capas offloaded).
- GPU recomendadas: RTX 5070 (configuracion validada), RTX 4090, A100 y H100 para mayor throughput y contextos mas largos.
- GPU de consumo: si, cabe en tarjetas con 6 GB o mas de VRAM; con 4-5 GB es ajustado pero viable segun el contexto configurado.
- Despliegue: llama.cpp con soporte de plantillas Jinja (probado con la build b12777 en Windows CUDA), mediante `llama-server`; tambien es compatible con el ecosistema GGUF de llama.cpp y con clientes que respeten la plantilla o carguen el archivo Jinja suministrado.
- Opciones alternativas de despliegue (vLLM, TGI, Ollama): no verificadas en la informacion proporcionada; Ollama requeriria adaptar la plantilla embebida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Enfoque |
|---|---|---|---|---|
| Qwen3.5-4B-Heretic-CSharp-Frontend-Knowledge (este) | 4,2B | 8.192 en validacion | GGUF Q5_K_M, Apache 2.0 | Aumentacion de prompt via plantilla Jinja con guias de C# y frontend |
| saidutta69/Qwen3.5-4B-heretic | 4,2B | no disponible | safetensors y GGUF Q5_K_M, licencia no disponible | Checkpoint base abliterado sin guias embebidas |
| Qwen3.5-4B original | 4,2B | no disponible | safetensors, licencia no disponible | Modelo base con comportamiento de rechazo estandar |

La comparativa se limita a la cadena de derivacion del propio modelo, ya que la informacion proporcionada no incluye datos de benchmarks ni especificaciones de alternativas de otros autores. No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- La abliteration reduce los rechazos pero no los elimina; el propio autor advierte que el comportamiento de negativa varia segun el prompt, lo que complica garantizar filtros de seguridad en produccion.
- La validacion es una prueba de humo con cuatro prompts de C#; no hay evidencia de mejora en tareas generales de codigo ni en otros lenguajes.
- Las guias se inyectan en la plantilla de chat: clientes que sustituyan la plantilla integrada perderan la aumentacion salvo que carguen el archivo Jinja suministrado.
- El enrutamiento depende de palabras clave (C#, .NET, ASP.NET, Blazor, LINQ, React); peticiones que no las mencionen pueden no recibir la guia adecuada.
- Riesgo de alucinacion propio de un modelo de 4B, especialmente en APIs poco documentadas o versiones recientes de .NET.
- Idiomas soportados no declarados; el rendimiento fuera del ingles no esta verificado.
- El contexto de 8.192 tokens es el usado en validacion, no necesariamente el maximo nativo; contextos mayores pueden degradar el rendimiento o exceder la VRAM.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el checkpoint intermedio no declaran licencia en la informacion disponible, lo que conviene verificar antes de un despliegue comercial.
- Requiere una build de llama.cpp con soporte de plantillas Jinja; versiones antiguas pueden ignorar la logica de inyeccion.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ahpah/Qwen3.5-4B-Heretic-CSharp-Frontend-Knowledge-GGUF)
- [Descarga directa del GGUF Q5_K_M](https://huggingface.co/ahpah/Qwen3.5-4B-Heretic-CSharp-Frontend-Knowledge-GGUF/resolve/main/Qwen3.5-4B-Heretic-CSharp-Frontend-Knowledge-Q5_K_M.gguf)
- [Guias de conocimiento](https://huggingface.co/ahpah/Qwen3.5-4B-Heretic-CSharp-Frontend-Knowledge-GGUF/tree/main/knowledge)
- [Modelo base saidutta69/Qwen3.5-4B-heretic](https://huggingface.co/saidutta69/Qwen3.5-4B-heretic)
- [GGUF fuente fijado por commit](https://huggingface.co/saidutta69/Qwen3.5-4B-heretic/resolve/fa5f2b7770ad98297f1cd15ff194150ba90182f7/Qwen3.5-4B-heretic-Q5_K_M.gguf)
- [Release de llama.cpp b12777](https://github.com/ggml-org/llama.cpp/releases/tag/b12777)
- [Informe de verificacion de tensores](validation/embedding-report.json)
- [Ejemplos y resultados de C#](validation/csharp-results.json)
- [Atribucion](NOTICE)
