# alessandrolattao/alessandro-sh-functiongemma-270m

## Resumen

alessandrolattao/alessandro-sh-functiongemma-270m es un ajuste fino de google/functiongemma-270m-it, un modelo de 270 millones de parametros orientado a function calling, realizado por Alessandro Lattao para el LLM shell alessandro.sh, una aplicacion que se ejecuta integramente en el navegador del visitante mediante WebAssembly en un Web Worker. El modelo esta especializado en invocar once herramientas concretas del shell (meteorologia, geolocalizacion, hora, calidad del aire, terremotos, ISS, calculo aritmetico, memoria, recordatorios, chistes y biografia del creador) y en responder en ingles, italiano, aleman, frances y espanol.

Se distribuye en el formato binario propio del motor del shell, escrito en Go, con cuantizacion int8 en grupos de 32 con escala f16 por grupo y normas en f32; no son safetensors y `transformers` no puede cargarlos. El autor publica evaluaciones con el motor del shell (93,2% de acierciones completas en un conjunto ciego de 250 casos y 98,7% en el conjunto de puerta de release de 4470 casos) y sin el shell (92,0% y 98,6% respectivamente).

Su relevancia radica en ser un ejemplo de ajuste fino muy pequeno y altamente especializado para llamadas a herramientas en navegador, con un peso de repositorio de 0,9 GB y un modelo de licencia Gemma que permite redistribucion bajo sus terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (base: google/functiongemma-270m-it); no se detalla en la model card |
| Parametros totales | 270 millones (segun nombre del ID y modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 en grupos de 32 con escala f16 por grupo para capas lineales, embedding y LM head; normas en f32 |
| Idiomas soportados | en, it, de, fr, es |
| Licencia | Gemma Terms of Use (modelo derivado) |
| Formato de pesos | Formato propio del motor del shell (`model.bin` con cabecera JSON y tensores), `prefix.bin` (KV cache del prefijo fijo), `tokenizer.json` (formato Hugging Face `tokenizers`). No safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/functiongemma-270m-it, un modelo de 270 millones de parametros de la familia FunctionGemma disenada para function calling, y se somete a un ajuste fino por parte de Alessandro Lattao para adaptarlo a la shell alessandro.sh. No se detalla en la model card la arquitectura interna, el numero de tokens de entrenamiento ni la composicion del dataset; la unica pista sobre el proceso es el prompt de FunctionGemma, al que se anade el mensaje de desarrollador del shell con las declaraciones de las once herramientas y una cabecera en cada turno de usuario, de modo que el modelo conoce exactamente esos esquemas y ninguno mas.

La publicacion incluye una cuantizacion a int8 en grupos de 32 con escalas f16 por grupo y normas en f32, convertida al formato binario del motor propio del shell (`model.bin` con cabecera JSON y tensores). Tambien se incluye `prefix.bin`, la KV cache del prefijo fijo de todos los prompts (el turno de desarrollador con las declaraciones de herramientas), etiquetada con el hash sha256 de `model.bin`, lo que reduce el coste de inferencia en cada peticion. No se mencionan tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto y respuestas conversacionales en ingles, italiano, aleman, frances y espanol.
- Function calling restringido a once herramientas del shell: `get_weather`, `get_location`, `get_time`, `get_air_quality`, `get_earthquakes`, `get_iss`, `calculate`, `memory`, `schedule`, `get_joke` y `about_creator`, con los esquemas exactos que define el shell.
- Razonamiento de un solo paso orientado a la seleccion y relleno de argumentos de la herramienta correcta.
- Aritmetica basica mediante la herramienta `calculate` (con debilidades documentadas en numeros escritos con letras).
- Gestion de estado ligero del visitante: guardar su nombre o ciudad (`memory`) y programar recordatorios o tareas repetidas (`schedule`).
- Consulta de datos externos a traves de las herramientas del shell (meteorologia hasta 6 dias, calidad del aire hasta 4 dias, terremotos, posicion de la ISS).
- Capacidades multilingues de peticiones y respuestas en los cinco idiomas declarados.
- No se documentan capacidades de vision, audio, tool calling arbitrario fuera de las once herramientas ni modo de pensamiento explicito.

## Casos de uso

- Asistente meteorologico en navegador: el modelo decide cuando llamar a `get_weather` o `get_air_quality` a partir de una frase del visitante, pasa la ciudad o usa `get_location`, y devuelve la respuesta en el idioma del visitante. Es adecuado porque los esquemas de herramientas se ajustaron a los once del shell y la inferencia se ejecuta en WebAssembly en un Web Worker.
- Calculadora conversacional en la web: el modelo enruta expresiones aritmeticas a `calculate` en lugar de calcular en sus propios pesos, aprovechando que las cuentas se resuelven fuera del modelo con resultados exactos.
- Widget de informacion en tiempo real: con `get_time`, `get_iss` y `get_earthquakes`, un portal o una web informativa puede responder "donde esta la ISS" o "el ultimo terremoto cerca de" invocando las herramientas y formateando la salida.
- Recordatorios personales locales: `schedule` y `memory` permiten que una aplicacion web ligera almacene el nombre o la ciudad del visitante y programe recordatorios o tareas repetidas a partir de frases en lenguaje natural, sin backend.
- Demo de function calling para formacion: al ser un modelo de 270 M en int8 y con las etiquetas think heredadas del formato FunctionGemma, sirve para ensenar a desarrolladores como funciona un agente con llamadas a herramientas restringidas a un esquema fijo, con un consumo de memoria bajo.
- Localizacion multilingue de asistentes web: el modelo cubre en, it, de, fr y es con evaluaciones por idioma (ingles 100%, italiano 94%, espanol 94%, aleman 90%, frances 88% en conjunto ciego dentro del shell), lo que lo hace util para demos en varios idiomas sin modelos separados.
- Evaluacion de tecnicas de puesta en cache de prefijo: `prefix.bin` ejemplifica una cache de KV del turno de desarrollador reutilizable, util para estudiar el ahorro de trabajo por peticion en entornos muy pequenos de un solo modelo especializado.

## Benchmarks y rendimiento

| Conjunto | Aciertos completos en el shell | Aciertos completos del modelo solo |
|---|---|---|
| Conjunto ciego (250 casos escritos a mano) | 233 de 250 (93,2%) | 230 de 250 (92,0%) |
| Puerta de release (4470 casos, manuales y generados) | 4413 de 4470 (98,7%) | 4409 de 4470 (98,6%) |

Desglose del conjunto ciego dentro del shell por idioma: ingles 100%, italiano 94%, espanol 94%, aleman 90%, frances 88%.

Un caso se considera correcto solo si lo son todas las llamadas, todos los argumentos y la respuesta. El shell corrige antes de invocar la herramienta si el modelo copia mal una ciudad, un nombre o un recordatorio de la linea del visitante, por lo que los numeros del modelo solo, fuera del shell, son los de la columna derecha. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- Con 270 millones de parametros en int8, el peso aproximado ronda los 0,27 GB (mas escalas f16 de grupos de 32, normas f32 y tokenizer); el repositorio completo ocupa 0,9 GB.
- Cabe con holgura en cualquier GPU de consumo (RTX 3060, GTX 1060 y anteriores con 4 GB o mas de VRAM) y tambien en CPU, ademas de ejecutarse en navegador via WebAssembly en un Web Worker.
- No se documentan requisitos minimos concretos de VRAM, GPU recomendadas ni latencia o throughput medidos; no estan disponibles.
- Despliegue alla de donde no se describe en la model card: `transformers` no puede cargar `model.bin`; se requiere el motor del shell escrito en Go y empaquetado en WebAssembly. No se indica soporte para vLLM, llama.cpp, Ollama, TGI u otros servidores.
- El `prefix.bin` precalcula el KV cache del prefijo fijo de todos los prompts, reduciendo el trabajo por peticion; tambien esta etiquetado con el sha256 de `model.bin`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / distribucion | Licencia | Notas |
|---|---|---|---|---|---|
| alessandrolattao/alessandro-sh-functiongemma-270m | 270 M | no disponible | formato propio del shell (binario, int8); 0,9 GB | Gemma Terms of Use | Ajuste fino para once herramientas de alessandro.sh, 5 idiomas, evaluacion 93,2% en conjunto ciego |
| google/functiongemma-270m-it | 270 M | no disponible | safetensors (modelo base) | Gemma Terms of Use | Modelo base oficial de function calling; no disponible en la informacion ritual evaluaciones comparativas |
| Alternativas de function calling de 270 M | no disponible | no disponible | no disponible | no disponible | No se ha proporcionado informacion de modelos comparables de este tamano y tarea |

La unica comparacion documentada es con el modelo base google/functiongemma-270m-it, del que este modelo es un ajuste fino y una conversion a int8 con formato binario del motor. No se han proporcionado benchmarks de terceros que permitan compara con otros modelos de function calling.

## Limitaciones y advertencias

- Formato propietario: los pesos no son safetensors y `transformers` no puede cargarlos; solo el motor del shell en Go/WebAssembly sabe leerlos.
- Restricciones de licencia: es un modelo derivado de Gemma y esta sujeto a Gemma Terms of Use (archivo `GEMMA_TERMS.md` incluido), que prohiben los usos de la Gemma Prohibited Use Policy y cualquier uso contrario a la legislacion aplicable.
- Especializacion cerrada: el modelo conoce exactamente los once esquemas del shell y ninguno otro; fuera de esos casos su rendimiento no esta caracterizado.
- Errores documentados: nombres dados sin verbo ("max, de Budapest") y numeros escritos con letras en aritmetica ("ventisiete por catorce" puede convertirse en 27*41).
- Dependencia del shell: parte de la precision (93,2% frente a 92,0% en el conjunto ciego) depende de la correccion previa de argumentos que hace el shell, no del modelo solo.
- Diferencias por idioma: en el conjunto ciego dentro del shell, frances (88%) y aleman (90%) rinden peor que ingles (100%), italiano (94%) y espanol (94%).
- Riesgo de alucinacion no cuantificado; la model card no informa sobre sesgos ni sobre seguridad de contenidos.
- Revision v6: la model card indica que una version posterior actualizara esta ficha, por lo que el comportamiento puede variar respecto a la descripcion publicada.
- Sin datos de tokens de entrenamiento ni de composicion del dataset, no es posible auditar el origen de los sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alessandrolattao/alessandro-sh-functiongemma-270m
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Terminos de Gemma: https://gemma.ai/resources/terms
- Terminos de Gemma (Google): https://ai.google.dev/gemma/terms
- Politica de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
