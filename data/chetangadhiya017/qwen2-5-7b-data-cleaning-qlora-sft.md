# chetangadhiya017/qwen2.5-7b-data-cleaning-qlora-sft

## Resumen

El modelo `chetangadhiya017/qwen2.5-7b-data-cleaning-qlora-sft` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen2.5-7B-Instruct, desarrollado por el usuario chetangadhiya017. Su proposito no es el de un asistente general, sino el de actuar como agente especializado en un entorno de limpieza de datos tabulares denominado open-env-nuclei. En cada paso, el modelo recibe una descripcion de una tabla con problemas de calidad y responde con una unica accion de limpieza en formato JSON, como `fill_missing`, `drop_duplicates` o `cast_type`. El entorno aplica la accion y devuelve una puntuacion.

La relevancia de esta ficha es doble. Por un lado, ejemplifica el patron de adaptacion de un modelo instructivo general de 7B parametros a una tarea agentica muy acotada mediante SFT con QLoRA en 4 bits. Por otro, documenta un resultado llamativo: el adaptador iguala a un experto basado en reglas escrito a mano, con un 0% de acciones invalidas frente al 10-27% del modelo base sin ajustar. El repositorio ocupa unicamente 0,2 GB, ya que contiene solo los pesos del adaptador y no el modelo completo.

Es importante subrayar que no se trata de un modelo de limpieza de datos generalista. El autor lo indica explicitamente: esta entrenado para el formato de prompt y el esquema de acciones de ese entorno concreto, y su comportamiento imita a la politica basada en reglas que genero las demostraciones, incluidas sus limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre modelo base cuantizado en 4 bits NF4 |
| Parametros totales | 7B (modelo base Qwen2.5-7B-Instruct); el adaptador LoRA se anade sobre esa base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | Base cargada en 4-bit NF4 con doble cuantizacion y computo en bf16 (bitsandbytes); el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parametros. El entrenamiento emplea QLoRA: el modelo base se carga en 4 bits NF4 con doble cuantizacion y computo en bf16, y se entrenan adaptadores LoRA con rango 16, alpha 16, dropout 0,014 sobre todas las capas lineales. Los hiperparametros provienen de una busqueda Optuna realizada para el modelo de 1.5B; el modelo de 7B no tuvo busqueda propia, segun indica el autor.

Los datos de entrenamiento consisten en 14.398 pares (prompt, accion del experto) generados a partir de las semillas 100-699 del entorno. El prompt es exactamente el que el agente envia en inferencia y la perdida se calcula solo sobre la completion. El entrenamiento uso tasa de aprendizaje 2,4e-4, schedule coseno, 50 pasos de warm-up, batch efectivo de 16, 300 pasos (aproximadamente un tercio de una epoca) y gradient checkpointing, con una perdida de validacion final de 1,7e-4. Se ejecuto en una unica NVIDIA RTX 4000 Ada (20 GB) durante 2,3 horas, con transformers 5.24.1, trl 1.19.0, peft 0.22.0 y bitsandbytes 0.50.2.

La innovacion tecnica destacable no esta en la arquitectura, sino en el enfoque de destilacion de politica: el adaptador aprende a imitar a un experto basado en reglas dentro de un entorno con grader automatico, lo que permite medir de forma objetiva la calidad de cada accion emitida.

## Capacidades

- Generacion de acciones de limpieza de datos en formato JSON dentro del esquema del entorno open-env-nuclei (por ejemplo `fill_missing`, `drop_duplicates`, `cast_type`).
- Razonamiento de un solo paso sobre la descripcion de una tabla sucia para seleccionar la accion adecuada.
- Emision de acciones validas segun el esquema, con un 0% de acciones invalidas en la evaluacion reportada.
- Capacidad agentica limitada al bucle prompt-accion-puntuacion del entorno de limpieza; no esta disenado para planificacion multi-paso abierta.
- Soporte de tool calling o function calling: no disponible como capacidad general; la "accion" es el mecanismo equivalente dentro de este entorno.
- Capacidades multilingues: no documentadas para esta tarea; el entrenamiento se limita al formato del entorno.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Limpieza automatizada de tablas en un pipeline de datos: el adaptador se integra en el bucle del entorno open-env-nuclei para proponer acciones de limpieza sobre tablas con valores faltantes, duplicados o tipos incorrectos, reduciendo la intervencion manual.
- Sustitucion de reglas heuristicas por un agente aprendido: dado que iguala al experto basado en reglas con menor varianza (desviacion tipica de 0,003-0,005 frente a 0,004-0,006 del experto), puede desplegarse donde las reglas son fragiles o dificiles de mantener.
- Evaluacion y benchmarking de agentes de datos: sirve como referencia de rendimiento en las particiones easy-clean, medium-clean y hard-clean del entorno para comparar nuevos adaptadores o modelos.
- Generacion de datos sinteticos de entrenamiento: las acciones emitidas pueden usarse como pseudoetiquetas para ampliar el conjunto de demostraciones del experto.
- Prototipado rapido de agentes especializados: el patron QLoRA sobre 7B con 2,3 horas en una GPU de 20 GB es replicable para otras tareas tabulares con un grader automatico.
- Docencia e investigacion en destilacion de politicas: el par (modelo base zero-shot, adaptador) con metricas de acciones invalidas ofrece un caso de estudio claro sobre el efecto del SFT en la validez estructural de las salidas.

## Benchmarks y rendimiento

Resultados del grader del entorno, media ± desviacion tipica sobre 10 semillas de test (0-9, no usadas en entrenamiento ni seleccion de modelo), decodificacion greedy:

| Agente | easy-clean | medium-clean | hard-clean | Acciones invalidas |
|---|---|---|---|---|
| do-nothing | 0,854 | 0,795 | 0,608 | 0% |
| Qwen2.5-7B-Instruct (4-bit), zero-shot | 0,929 ± 0,066 | 0,923 ± 0,041 | 0,921 ± 0,038 | 10-27% |
| Este adaptador | 0,967 ± 0,005 | 0,960 ± 0,003 | 0,968 ± 0,003 | 0% |
| Experto basado en reglas (teacher) | 0,967 ± 0,006 | 0,960 ± 0,004 | 0,968 ± 0,003 | 0% |

El adaptador iguala al experto que genero las demostraciones y no lo supera, tal como reconoce el autor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4-bit NF4 ocupa aproximadamente 4-5 GB de pesos; con overhead de activaciones y contexto conviene reservar en torno a 8-10 GB. La configuracion de referencia del autor (4-bit con doble cuantizacion, device_map auto) fue entrenada en una GPU de 20 GB.
- GPU recomendadas: NVIDIA RTX 4000 Ada (20 GB) como referencia de entrenamiento; para inferencia son suficientes GPUs consumer de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090) o profesionales como A100 y H100 para mayor throughput.
- Cabe en GPU consumer: si, en modelos con 12 GB o mas de VRAM usando cuantizacion de 4 bits.
- Opciones de despliegue: transformers con peft y bitsandbytes (metodo documentado por el autor); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles; el autor no reporta metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-7B + LoRA) | 7B + adaptador | no disponible | 0,960-0,968 en las tres particiones; 0% acciones invalidas | apache-2.0 | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct (4-bit), zero-shot | 7B | no disponible | 0,921-0,929; 10-27% acciones invalidas | apache-2.0 (modelo base) | Ampliamente disponible |
| Experto basado en reglas (teacher) | no aplica (reglas) | no aplica | 0,960-0,968; 0% acciones invalidas | no disponible | Codigo del proyecto open-env-nuclei |
| Otros adaptadores QLoRA de 7B para tareas agenticas | 7B | no disponible | no disponible | variable | no disponible |

No se dispone de datos de benchmarks para comparar con alternativas fuera de este entorno concreto.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para el formato de prompt y el esquema de acciones de open-env-nuclei; no es un asistente general de limpieza de datos.
- Imita la politica basada en reglas que genero las demostraciones, incluidos sus puntos ciegos; no supera al experto en las tareas actuales.
- Riesgo de alucinacion fuera del entorno: ante prompts distintos al formato entrenado, las salidas pueden ser invalidas o irrelevantes.
- Los hiperparametros LoRA provienen de una busqueda realizada para el modelo de 1.5B, no para el 7B, lo que puede dejar margen de mejora sin explorar.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen2.5-7B-Instruct, hereda los sesgos del modelo base.
- Limitaciones de contexto e idioma: no documentadas; el entrenamiento se limita al formato del entorno.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-7B-Instruct y del proyecto open-env-nuclei por separado.
- El repositorio tiene 0 descargas y 0 likes; es un artefacto de investigacion sin validacion externa.
- Para produccion, es necesario fijar las versiones de transformers, trl, peft y bitsandbytes indicadas por el autor para reproducir los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/chetangadhiya017/qwen2.5-7b-data-cleaning-qlora-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio del entorno: https://github.com/chetangadhiya5062/open-env-nuclei
