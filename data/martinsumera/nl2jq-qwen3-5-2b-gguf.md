# MartinSumera/nl2jq-Qwen3.5-2B-GGUF

## Resumen

nl2jq-Qwen3.5-2B-GGUF es un ajuste fino (LoRA fusionado sobre los pesos base) de Qwen/Qwen3.5-2B-Base, publicado por el usuario MartinSumera. Su proposito es traducir peticiones en lenguaje natural sobre un documento JSON a un unico programa `jq` valido, sin explicaciones ni envoltorios. El modelo no recibe el documento completo, sino un indice de rutas (`path index`) con la estructura y algunos valores de ejemplo, y devuelve o bien el programa `jq` o una linea `CLARIFY:` cuando la peticion es ambigua.

El modelo se distribuye unicamente en formato GGUF cuantizado a Q4_K_M (aproximadamente 1,27 GB), dividido en tres shards de como maximo 512 MB para facilitar su carga en entornos con memoria limitada, incluido el navegador mediante wllama. Es el motor que impulsa el proyecto jsontalk, una aplicacion que ejecuta el modelo integramente en el cliente. Con 1.881.825.088 parametros (aproximadamente 1,88 mil millones) y licencia Apache 2.0, es una pieza pequena y especializada, no un modelo de proposito general.

Su relevancia actual radica en el nicho: la generacion de `jq` es una tarea con sintaxis estricta y poco representada en modelos generalistas, y este ajuste ofrece una alternativa local, sin dependencia de API, para tareas de consulta y transformacion de JSON. El autor mantiene varias versiones de entrenamiento (steps 4 a 7) con evaluaciones comparativas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen/Qwen3.5-2B-Base; transformer) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres shards de hasta 512 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B-Base y se ha ajustado mediante LoRA para la generacion de programas `jq`, con los adaptadores fusionados en los pesos base. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El ajuste se realizo en varias iteraciones (steps 4 a 7); las versiones 6 y 7 eliminan la linea `Target jq version` del mensaje de sistema y apuntan a jq 1.8.2, mientras que las versiones 4 y 5 se entrenaron con la linea `- Target jq version 1.7.1.` y requieren conservarla en la ejecucion.

El prompt utiliza la plantilla de chat con el modo de razonamiento desactivado (`enable_thinking: false`). El mensaje de sistema instruye al modelo a emitir exclusivamente el texto del programa `jq`, sin explicaciones ni bloques de codigo, y a responder `CLARIFY: <pregunta>` cuando la peticion sea genuinamente ambigua. El mensaje de usuario contiene un indice de rutas del documento JSON (tipo, cardinalidad de arrays, valores de ejemplo) seguido de la peticion. Las evaluaciones de los steps 6 y 7 se realizaron con decodificacion greedy bajo una gramatica GBNF que restringe los builtins permitidos de jq 1.8.2 y su numero de argumentos; las versiones 4 y 5 incluian ademas una gramatica que limitaba las claves de objeto a las presentes en el documento.

## Capacidades

- Generacion de programas `jq` a partir de peticiones en lenguaje natural sobre JSON.
- Generacion de codigo restringida a un dominio (jq), con salida en texto plano sin explicaciones.
- Deteccion de ambiguedad y emision de preguntas aclaratorias mediante el prefijo `CLARIFY:`.
- Razonamiento sobre la estructura de un documento JSON a partir de un indice de rutas, sin acceso al documento completo.
- Generalizacion a documentos con la misma forma pero valores distintos (el prompt prohibe fijar valores del indice).
- Capacidad conversacional segun los tags del Hub (`conversational`), con plantilla de chat.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues mas alla del ingles.

## Casos de uso

- Consulta interactiva de JSON en el navegador: el modelo se ejecuta integramente en el cliente (via wllama) para traducir peticiones de usuario a `jq` sin enviar datos a servidores, gracias a su tamano reducido (Q4_K_M de 1,27 GB) y a la division en shards para carga progresiva.
- Automatizacion de pipelines de datos: generacion de filtros `jq` a partir de descripciones en lenguaje natural para transformar ficheros JSON en procesos ETL o scripts de shell, ejecutados con `jq -c '<program>'`.
- Asistentes para desarrolladores en herramientas de linea de comandos: integracion con `llama-server --jinja` para ofrecer un comando que traduzca peticiones a `jq` y las ejecute sobre el fichero indicado.
- Generacion de expresiones para APIs de consulta JSON: construccion de filtros y proyecciones sobre respuestas JSON de servicios web sin escribir la sintaxis manualmente.
- Sistemas de preguntas aclaratorias: cuando la peticion es ambigua, el modelo devuelve `CLARIFY:` con una pregunta corta, lo que permite construir interfaces conversacionales que resuelven la ambiguedad antes de ejecutar el programa.
- Evaluacion y benchmarking de generacion de codigo en dominio especifico: el modelo sirve como referencia para medir la precision de sintesis de `jq` bajo restricciones gramaticales (GBNF) en tareas de dificultad creciente.
- Despliegue en entornos con recursos limitados: al caber en CPU y en GPUs de consumo, permite ofrecer funcionalidad de traduccion NL a `jq` en dispositivos sin acelerador dedicado.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan las versiones de entrenamiento bajo decodificacion greedy, cuantizacion Q4_K_M y jq 1.8.2.

Step 6 frente a step 5:

| Suite | Tareas | Step 5 | Step 6 |
|---|---:|---:|---:|
| nl2jq-bench test | 400 | 0.730 | 0.877 |
| jq feature probe (todos los grupos) | 378 | 0.209 | 0.558 |
| hard tasks | 220 | 0.209 | 0.545 |
| real user requests | 60 | 0.350 | 0.817 |
| product eval P0 (pooled) | 164 | 0.939 | 0.939 |

Step 7 frente a step 6:

| Suite | Tareas | Step 6 | Step 7 |
|---|---:|---:|---:|
| simulated user requests, judged | 299 | 0.328 | 0.431 |
| nl2jq-bench test | 400 | 0.877 | 0.902 |
| jq feature probe (todos los grupos) | 378 | 0.558 | 0.563 |
| hard tasks | 220 | 0.545 | 0.595 |
| real user requests | 60 | 0.817 | 0.767 |
| product eval P0 (pooled) | 164 | 0.939 | 0.927 |

El autor senala que el step 7 incorpora filas de entrenamiento escritas como las personas redactan peticiones (cortas, informales y con varias partes), hace menos preguntas innecesarias y es ligeramente peor detectando peticiones realmente ambiguas. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,27 GB con la cuantizacion Q4_K_M publicada, mas la sobrecarga de contexto y del servidor de inferencia.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU con 2 GB o mas de VRAM es suficiente, incluidas GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo y en CPU; el proyecto jsontalk lo ejecuta en el navegador mediante wllama.
- Opciones de despliegue: llama.cpp (el ejemplo de la model card usa `llama-server -m nl2jq-qwen35-2000m-step7-final-q4_k_m-00001-of-00003.gguf --jinja`), wllama y cualquier runtime compatible con GGUF. El conjunto se carga desde el primer shard.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base Qwen/Qwen3.5-2B-Base comparte arquitectura y licencia Apache 2.0, pero no esta especializado en `jq` ni se distribuye en GGUF Q4_K_M dividido en shards. No hay datos publicados que permitan comparar rendimiento frente a otros modelos de generacion de `jq`.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar entrenado solo en ingles, el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion: el modelo puede emitir programas `jq` sintacticamente validos pero semanticamente incorrectos; el autor recomienda evaluar con la gramatica GBNF y con documentos de la misma forma pero valores distintos.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada y el unico idioma soportado es el ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor aclara que es un ajuste independiente no revisado ni respaldado por Alibaba Cloud ni por el equipo de Qwen.
- Caveats para produccion: el modelo no ve el documento completo, solo un indice de rutas; la calidad depende de que ese indice sea representativo. Las versiones 4 y 5 requieren mantener la linea `- Target jq version 1.7.1.` en el mensaje de sistema. El step 7 es ligeramente peor que el step 6 en deteccion de ambiguedad y en `real user requests` (0,767 frente a 0,817). El unico formato publicado es GGUF Q4_K_M, sin versiones en safetensors ni otras cuantizaciones. Las evaluaciones se realizaron con decodificacion greedy y gramatica restringida, por lo que el rendimiento sin esas restricciones no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MartinSumera/nl2jq-Qwen3.5-2B-GGUF
- Aplicacion jsontalk: https://jsontalk.pages.dev
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
