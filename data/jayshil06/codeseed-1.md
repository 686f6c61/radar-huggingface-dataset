# jayshil06/CodeSeed-1

## Resumen

CodeSeed 1.1 es un modelo de generacion de codigo de pequeno tamano (110,97 millones de parametros) desarrollado por jayshil06 para su asistente de terminal CodeSeed. Se trata de un transformer decoder-only entrenado desde cero en GPUs Kaggle (2 x NVIDIA T4) que escribe codigo Python corto y tiene soporte experimental para otros diez lenguajes de programacion, todo ello ejecutable en una CPU convencional. El repositorio incluye tambien CodeSeed 1.2, el modelo por defecto del CLI desde la version 1.3.0, que genera a partir de ejemplos similares encontrados en un pack de referencias local.

Su relevancia radica en que demuestra que es posible entrenar un asistente de codigo funcional y ligero con datos de acceso permisivo, eliminando secretos y direcciones de correo de los datasets, e incorporando rechazos de peticiones daninas. Ademas, el modelo no se carga con la libreria `transformers`, sino con pesos PyTorch propios, lo que lo convierte en un caso interesante para quienes exploran pipelines de entrenamiento desde cero con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 110.971.392 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos PyTorch propios, no se menciona cuantizacion) |
| Idiomas soportados | Ingles (instrucciones); lenguajes de programacion: Python, JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, PHP y shell |
| Licencia | MIT with third-party references (`mit-with-third-party-references`) |
| Formato de pesos | PyTorch propio (`transformer.pt`, `bpe.json`, `language.bin`, `weights.bin`) |

## Arquitectura y entrenamiento

El modelo principal es un transformer decoder-only de 12 capas, 12 cabezas de atencion y ancho 768, con un tokenizador BPE a nivel de byte de 32.768 tokens. El entrenamiento se dividio en dos fases: un preentrenamiento (CodeSeed 1) de 4.303 pasos sobre aproximadamente 1.130 millones de tokens durante unas 9,7 horas, con codigo de los once lenguajes y pares peticion-respuesta mezclados en el ultimo 15% de los pasos; y un ajuste fino (CodeSeed 1.1) de 1.235 pasos sobre unos 324 millones de tokens (75% pares peticion-respuesta y 25% codigo plano) durante unas 2,7 horas. Los pares consisten en 159.513 funciones documentadas independientes en los diez lenguajes distintos de Python, 160.000 pares anteriores y 1.344 rechazos de peticiones daninas.

Los datos provienen de `codeparrot/github-code-clean`, `bigcode/commitpackft`, `bigcode/self-oss-instruct-sc2-exec-filter-50k` y `nvidia/OpenCodeInstruct`, restringidos a repositorios con licencias permisivas (MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, ISC, CC0-1.0 o Unlicense), excluyendo datasets generados por modelos de OpenAI. Se eliminaron ficheros con claves, tokens o claves privadas y se anonimizaron las direcciones de correo. El repositorio incluye tambien un pequeno modelo reconocedor del tipo de peticion (`language.bin`) y un decoder auxiliar (`weights.bin`).

## Capacidades

- Generacion de codigo Python corto como lenguaje principal.
- Soporte experimental de JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, PHP y shell: el modelo escribe en el estilo correcto, pero la logica suele ser erronea y el CLI solo muestra esos borradores cuando el modelo tiene mucha confianza.
- Reconocimiento del tipo de peticion mediante un modelo auxiliar (`language.bin`).
- Generacion de codigo a partir de un pack de referencias locales (`references.jsonl` / `references.db`) en CodeSeed 1.2.
- Rechazo de peticiones daninas incorporado en el ajuste fino (1.344 ejemplos de rechazo), complementado con un filtro previo en el CLI.
- Instrucciones escritas en ingles.
- No se menciona soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Asistente de terminal offline: la CLI de CodeSeed descarga los pesos una vez y funciona sin conexion; el modelo genera fragmentos Python cortos directamente en la terminal gracias a sus 110,97 millones de parametros y su contexto de 1.024 tokens.
- Completar funciones independientes documentadas: el ajuste fino se realizo sobre 159.513 funciones con comentario de documentacion convertido en peticion, por lo que el modelo esta especializado en tareas de una sola funcion con contexto corto.
- Prototipado rapido en Python en equipos sin GPU: al ejecutarse en CPU, puede usarse en portatiles modestos para generar borradores que el desarrollador revise.
- Tareas de Python con pruebas unitarias: los datos de `nvidia/OpenCodeInstruct` incluyen tareas cuyas respuestas pasaron sus tests, lo que lo hace util como generador de candidatos en ejercicios de programacion.
- Filtrado de seguridad en herramientas de generacion de codigo: sus 1.344 ejemplos de rechazo permiten evaluar o reutilizar politicas de denegacion de peticiones daninas.
- Educacion y demostracion de entrenamiento desde cero: sirve como referencia reproducible para quienes quieren ver un pipeline completo de preentrenamiento y ajuste fino en GPUs T4.
- Generacion de borradores en lenguajes distintos de Python (JavaScript, C++, Go, etc.): util solo como sugerencia de estilo, ya que la logica suele ser incorrecta y hace falta revision humana.

## Benchmarks y rendimiento

Medidos el 2026-12-24 con decodificacion voraz en una CPU de portatil (Intel Core i5-11400H), ejecutando cada respuesta contra los tests en sandbox, un intento por tarea (pass@1). El modelo solo (`/raw`) se compara con el modelo anterior CodeSeed 1.0 de 6,37 millones de parametros.

| Benchmark | CodeSeed 1.1 | CodeSeed 1.0 |
|---|---|---|
| HumanEval, Python (164 tareas) | 14 (8,5%) | 0 |
| MBPP sanitized test, Python (257 tareas) | 18 (7,0%) | 0 |
| HumanEvalPack JavaScript (164 tareas) | 0 | 0 |
| HumanEvalPack C++ (164 tareas) | 0 | 0 |

Otros datos: con el prompt crudo de HumanEval en lugar de una instruccion, el modelo acierta 12 de 164 tareas. En C++, respondio en C++ 81 veces de 164 y en Python 74 veces; en JavaScript, respondio en JavaScript 151 veces y en Python 13. La perdida de validacion al final del ajuste fino fue de 1,484 nats por token en codigo apartado (1,49 antes del ajuste fino) y 1,609 en pares peticion-respuesta apartados.

## Requisitos de hardware

- Con 110,97 millones de parametros y pesos en precision estandar PyTorch, el consumo de memoria es de cientos de megabytes; el repositorio completo ocupa 0,6 GB.
- Se ejecuta en CPU; los benchmarks se midieron en un Intel Core i5-11400H sin GPU.
- Entrenado originalmente en 2 x NVIDIA T4; para inferencia no se requieren GPUs dedicadas.
- Cabe sobradamente en cualquier GPU de consumo (RTX 3050, RTX 4090, etc.), aunque no es necesario usarla.
- No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI; los pesos son PyTorch propios y no se cargan con `transformers`. El despliegue se realiza mediante la CLI de CodeSeed.
- Latencia y throughput: no disponibles de forma explicita; el entrenamiento completo (4.303 + 1.235 pasos) requirio aproximadamente 12,4 horas en dos T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeSeed 1.1 | 110,97M | 1.024 tokens | 8,5% (14/164) | MIT con referencias de terceros | Hugging Face y CLI CodeSeed |
| CodeSeed 1.0 | 6,37M | No disponible | 0% | No disponible | Referenciado en la model card |
| StarCoder2-15B | 15B | No disponible | No disponible en la informacion | BigCode OpenRAIL-M | Hugging Face (origen de los pares self-oss-instruct) |

No se dispone de datos de otros modelos comparables de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El soporte de los diez lenguajes distintos de Python es experimental: el estilo es correcto pero la logica suele ser erronea; en HumanEvalPack de JavaScript y C++ el resultado es 0%.
- En C++ el modelo responde a veces en Python (74 de 164 tareas), lo que indica confusion de lenguaje.
- El contexto de 1.024 tokens limita el tamano de los prompts y de las tareas; no es apto para repositorios largos ni conversaciones multi-turno extensas.
- Las instrucciones deben escribirse en ingles; el modelo no esta entrenado para otros idiomas naturales.
- Riesgo de alucinacion y de codigo incorrecto: el propio autor advierte que solo se muestran borradores de lenguajes no Python cuando la confianza es alta, y `/raw` los ensena sin comprobar.
- Contaminacion potencial: se comprobo que no hay texto de benchmarks en los pares self-oss-instruct, pero ni OpenCodeInstruct ni el codigo de GitHub se escanearon, por lo que no se descarta cierta contaminacion.
- Restricciones de licencia: los 50.661 pares de self-oss-instruct fueron generados por StarCoder2-15B bajo BigCode OpenRAIL-M, cuyas restricciones de uso pueden aplicarse a modelos entrenados con su salida; la licencia del modelo remite a un fichero `references-NOTICE.md`.
- Fallos en el rechazo de peticiones daninas: sin palabras clave habituales el modelo rechazo 0 de 4 peticiones; con redacciones diferentes rechazo 7 de 12; y rechazo por error 2 de 14 peticiones inocuas ("a port checker for my own server" y "a bomb defusal game"). El CLI aplica ademas un filtro previo que bloqueo 11 de las 12 peticiones daninas reformuladas.
- Segundo numero de perdida de validacion (1,609) ligeramente optimista porque el conjunto de pares compartia algunos rechazos repetidos con el entrenamiento.
- Los pesos no son compatibles con `transformers`; cualquier integracion debe usar el codigo de CodeSeed o adaptar la carga manual.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/jayshil06/CodeSeed-1)
- [Repositorio CodeSeed en GitHub](https://github.com/Jayshil06/CodeSeed)
- [Aviso de licencia y referencias de terceros](https://huggingface.co/jayshil06/CodeSeed-1/blob/main/references-NOTICE.md)
- [Dataset codeparrot/github-code-clean](https://huggingface.co/datasets/codeparrot/github-code-clean)
- [Dataset bigcode/commitpackft](https://huggingface.co/datasets/bigcode/commitpackft)
- [Dataset bigcode/self-oss-instruct-sc2-exec-filter-50k](https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k)
- [Dataset nvidia/OpenCodeInstruct](https://huggingface.co/datasets/nvidia/OpenCodeInstruct)
- [Licencia CC BY 4.0 de OpenCodeInstruct](https://creativecommons.org/licenses/by/4.0/)
