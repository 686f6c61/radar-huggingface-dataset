# jayshil06/CodeSeed-1.3

## Resumen
CodeSeed 1.3 es un modelo de lenguaje especializado en codigo y conversacion en ingles, desarrollado por jayshil06 como modelo por defecto del asistente de terminal CodeSeed desde la version 1.4.0 de su CLI. Es un ajuste fino (fine-tune) de Qwen3-0.6B-Base de Alibaba Cloud, orientado a responder preguntas de programacion, escribir y explicar codigo, mantener conversaciones multi-turno y leer ficheros del proyecto mediante herramientas de solo lectura. Con 596 millones de parametros, esta disenado para ejecutarse en CPU convencional sin necesidad de GPU.

Su relevancia radica en que demuestra que un modelo de menos de 1000 millones de parametros puede alcanzar resultados utiles en tareas de codigo (122 de 257 tareas MBPP resueltas con decodificacion greedy) si se entrena especificamente para el formato de chat y las herramientas de un asistente de terminal. El modelo usa la arquitectura decoder de Qwen3 con 28 capas, anchura 1024, 16 cabezas de consulta y 8 de clave-valor, tokenizador de 151936 tokens, y fue entrenado con conversaciones de hasta 2048 tokens. Los pesos se distribuyen en bfloat16 bajo licencia Apache-2.0.

La propuesta de valor es un asistente de codigo offline, ligero (unos 2,5 GB de memoria) y con capacidad de tool calling para listar, leer y buscar ficheros del proyecto, lo que lo convierte en una alternativa viable para entornos sin GPU o con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3), 28 capas, anchura 1024, 16 cabezas de consulta y 8 de clave-valor |
| Parametros totales | 596.049.920 (aproximadamente 0,6 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens (longitud de entrenamiento; no se especifica contexto nativo del base) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (bfloat16); compatible con transformers y con el motor propio de la CLI |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-0.6B-Base, un decoder transformer denso de 28 capas con anchura 1024 y atencion con 16 cabezas de consulta y 8 de clave-valor. Conserva el tokenizador original de Qwen3-0.6B-Base (151936 tokens). El ajuste fino se realizo en Kaggle con 2 GPU NVIDIA T4 durante 584 pasos (0,9 pasadas sobre 20786 filas empaquetadas de 2048 tokens), aproximadamente 8,1 horas, con 32 filas por paso, tasa de aprendizaje 2e-5, 50 pasos de calentamiento, AdamW de 8 bits y autocast en float16. Solo se aprendio sobre las palabras del asistente; la perdida en validacion bajo de 0,795 en el paso 200 a 0,771 al final.

Los datos de entrenamiento incluyen 34241 conversaciones de codigo en 11 lenguajes (775 en validacion), 15699 conversaciones en ingles de OpenAssistant/oasst2 (53 en validacion), 15079 trazas de uso de herramientas (listar, leer y buscar ficheros) con 189 en validacion, 5751 peticiones con ejemplos de referencia (225 en validacion), 1284 rechazos de peticiones daninas (68 en validacion), 66 respuestas de identidad y 27 de consulta de documentacion (3 en validacion). Las fuentes de codigo provienen de nvidia/OpenCodeInstruct (tareas Python con tests superados, CC BY 4.0), bigcode/self-oss-instruct-sc2-exec-filter-50k (ODC-By, generado por StarCoder2-15B bajo BigCode OpenRAIL-M) y codeparrot/github-code-clean (funciones documentadas en 10 lenguajes de repositorios con licencias permisivas). Se eliminaron ficheros de GitHub con claves o tokens, se reemplazaron correos por `user@example.com` y se excluyeron datasets generados por modelos de OpenAI.

## Capacidades
- Generacion de codigo y respuestas a preguntas de programacion en ingles, en 11 lenguajes para las conversaciones de entrenamiento.
- Explicacion de codigo y mantenimiento de conversaciones multi-turno con formato ChatML (etiquetas `im_start` e `im_end`).
- Tool calling para listar, leer y buscar ficheros del proyecto mediante herramientas de solo lectura; en 192 conversaciones de herramientas retenidas, eligio la herramienta y los argumentos correctos 189 veces.
- Respuestas con ejemplos de referencia (pack de CodeSeed 1.2) que el CLI inyecta en la peticion.
- Rechazo de peticiones claramente daninas: con las reglas de seguridad de la CLI desactivadas, rechazo 11 de 12 peticiones daninas y 1 de 10 inofensivas.
- Identidad del asistente y consultas de documentacion.
- No ejecuta codigo, no accede a internet y solo lee los ficheros que se le indican.
- No dispone de modo de razonamiento extendido (thinking mode) ni capacidades multimodales.

## Casos de uso
- Asistente de terminal para programacion offline: el modelo se integra en la CLI CodeSeed y responde preguntas sobre el proyecto leyendo ficheros locales mediante tool calling, sin conexion a internet y con unos 2,5 GB de memoria, lo que permite usarlo en portatiles sin GPU.
- Revision explicativa de funciones en proyectos pequenos: con el formato ChatML y el prompt de sistema del CLI, el modelo explica funciones documentadas en 10 lenguajes extraidas de repositorios permisivos, siendo util como primera lectura de codigo heredado.
- Generacion de funciones Python a partir de una descripcion: su ajuste con OpenCodeInstruct y self-oss-instruct le permite proponer implementaciones que luego se validan con tests unitarios; en MBPP resuelve 122 de 257 tareas con decodificacion greedy sin referencias.
- Automatizacion de tareas de busqueda en el repositorio: las trazas de herramientas entrenadas (listar, leer y buscar) permiten construir comandos que localizan definiciones o referencias en un arbol de ficheros y devuelven un resumen, con una tasa de acierto de 189/192 en el conjunto retenido.
- Filtro previo de peticiones daninas en un asistente: el modelo rechaza la mayoria de peticiones claramente nocivas (11 de 12 en pruebas con las reglas del CLI desactivadas), por lo que puede actuar como primera capa antes de un modelo mayor.
- Docencia y demos de LLM en CPU: al ejecutarse en CPU (7 a 10 tokens por segundo en un portatil de 4 nucleos), sirve para ensenar el funcionamiento de un asistente con herramientas y formato ChatML sin infraestructura GPU.
- Prototipado rapido de asistentes de codigo con el pack de referencia: con el pack, HumanEval sube de 55 a 59 tareas resueltas y MBPP de 122 a 110 (disminuye), por lo que el pack es util para determinados estilos de peticion del CLI pero no mejora de forma uniforme.

## Benchmarks y rendimiento

| Benchmark | CodeSeed 1.2 | CodeSeed 1.3 |
|---|---|---|
| HumanEval (164), sin referencias | 14 | 55 |
| HumanEval, con el pack | 15 | 59 |
| MBPP (257), sin referencias | 22 | 122 |
| MBPP, con el pack | 28 | 110 |

Resultados medidos con decodificacion greedy, en formato de chat, sobre CPU de Kaggle. En la comparativa inicial del modelo base en 2 T4, Qwen3-0.6B-Base resolvio 47 de 164 tareas HumanEval y 117 de 257 tareas MBPP, frente a Qwen2.5-Coder-0.5B con 46 y 123 respectivamente. En 192 conversaciones de herramientas retenidas, el modelo eligio la herramienta y los argumentos correctos 189 veces. Con las reglas de seguridad del CLI desactivadas, rechazo 11 de 12 peticiones daninas y 1 de 10 inofensivas.

## Requisitos de hardware
- Memoria estimada: aproximadamente 2,5 GB de RAM para la CLI en float32; el repo pesa 1,2 GB en bfloat16.
- GPU: no requiere GPU; se ejecuta en CPU de 4 nucleos con un rendimiento aproximado de 7 a 10 tokens por segundo.
- Cabe en cualquier GPU de consumo, aunque no es necesario; el entrenamiento se realizo en 2 x NVIDIA T4.
- Opciones de despliegue: motor propio de la CLI CodeSeed (sin transformers), libreria transformers con AutoModelForCausalLM y AutoTokenizer, y text-generation-inference por los tags del Hub; tambien es compatible con endpoints.
- Latencia y throughput: 7 a 10 tokens por segundo en CPU de 4 nucleos; no se publican datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | MBPP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CodeSeed 1.3 | 596 M | 2048 tokens entrenados | 55/164 sin pack, 59 con pack | 122/257 sin pack, 110 con pack | Apache-2.0 | Hugging Face |
| Qwen3-0.6B-Base | 0,6 B | No disponible | 47/164 (test harness de CodeSeed) | 117/257 (test harness de CodeSeed) | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B | 0,5 B | No disponible | 46/164 (test harness de CodeSeed) | 123/257 (test harness de CodeSeed) | Apache-2.0 | Hugging Face |
| CodeSeed 1.2 | No disponible | No disponible | 14/164 sin pack, 15 con pack | 22/257 sin pack, 28 con pack | Apache-2.0 | CLI CodeSeed |

Comparativa basada en los datos de la model card; Qwen2.5-Coder-0.5B supera a CodeSeed 1.3 en MBPP (123 frente a 122) pero queda muy por debajo en HumanEval (46 frente a 55) con el mismo harness. CodeSeed 1.3 anade ademas capacidades de chat y tool calling entrenadas especificamente para la CLI.

## Limitaciones y advertencias
- Es un modelo pequeno: el codigo que genera a menudo es incorrecto y debe probarse antes de usarlo; su punto mas debil es la correccion de errores en codigo existente.
- No conoce nada posterior a sus datos de entrenamiento y solo lee los ficheros que se le indican; no ejecuta codigo ni accede a internet.
- Las peticiones en idiomas distintos del ingles funcionan mal (el modelo solo existe en ingles).
- La licencia Apache-2.0 permite uso comercial, pero parte de los datos provienen de salidas de StarCoder2-15B bajo BigCode OpenRAIL-M, cuyas restricciones de uso pueden aplicar a modelos entrenados con su salida; conviene revisar el uso comercial de ese componente.
- Requiere el prompt de sistema del CLI (`codeseed/chat.py`) y el formato ChatML; con otro prompt de sistema o sin el, las respuestas empeoran.
- Aunque rechaza la mayoria de peticiones daninas, ni el modelo ni las reglas del CLI detectan todos los casos.
- El pack de referencias mejora HumanEval (59 frente a 55) pero empeora MBPP (110 frente a 122), por lo que su uso debe evaluarse por tarea.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jayshil06/CodeSeed-1.3
- Repositorio de CodeSeed: https://github.com/Jayshil06/CodeSeed
- Inicio rapido del CLI: https://github.com/Jayshil06/CodeSeed#quick-start
- Formato de chat del CLI: https://github.com/Jayshil06/CodeSeed/blob/main/codeseed/chat.py
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset bigcode/self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset codeparrot/github-code-clean: https://huggingface.co/datasets/codeparrot/github-code-clean
