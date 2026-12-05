# Ironwood-LLM-Team/Firehouse-Cactus-1.14-GGUF

## Resumen

Firehouse-Cactus-1.14-GGUF es la distribucion en formato GGUF del modelo Cactus-1.14, un ajuste fino local publicado por Ironwood-LLM-Team. El modelo base cuenta con 7.463.013.674 parametros (aproximadamente 7,5 mil millones) y esta etiquetado por el autor como vision-language-model, ademas de incluir un fichero mmproj, lo que indica soporte multimodal de imagen. La conversion a GGUF se realizo con Unsloth y esta pensada para su uso con llama.cpp y llama-cpp.

El modelo se presenta como un ajuste fino orientado a instrucciones y conversacion, con resultados publicados en lm-evaluation-harness sobre IFEval, GSM8K, BBH y TruthfulQA. Su interes practico radica en que combina un tamano de 7,5B parametros, apto para hardware de consumo en cuantizaciones bajas, con capacidades multimodales y una amplia gama de cuantizaciones disponibles (desde Q2_K_L hasta BF16).

La informacion publica es limitada en varios aspectos clave: no se declara licencia, no se especifican idiomas soportados, no hay pipeline declarado y la model card no detalla la longitud de contexto ni la composicion del dataset de entrenamiento. El repositorio ocupa 74,9 GB, coherente con la publicacion de pesos en BF16, F16 y multiples cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer con modulo multimodal mmproj, inferido de los tags y ficheros) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, Q2_K_L, Q3_K_M, Q4_0, Q4_1, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (con fichero mmproj BF16 para el componente multimodal) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Los metadatos y los ficheros publicados permiten inferir que se trata de un transformer de aproximadamente 7,5B parametros con un componente de vision, dado el tag vision-language-model y la presencia del fichero `Firehouse-Cactus-1.13.BF16-mmproj.gguf`, que es el proyector multimodal que usa llama.cpp para modelos de vision. No se especifica si emplea atencion completa, atencion lineal u otra variante.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. La unica informacion de evaluacion indica que el modelo se probo con plantilla de chat activada, `temperature=0.0` y `max_gen_toks=1280`, lo que sugiere un ajuste orientado a instrucciones y conversacion. La conversion a GGUF se realizo con Unsloth.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational).
- Procesamiento de imagenes como modelo vision-language, con fichero mmproj para llama.cpp.
- Seguimiento de instrucciones con restricciones, medido en IFEval.
- Razonamiento logico multi-paso, con buen rendimiento relativo en subtareas de BBH como web_of_lies y navigate.
- Razonamiento matematico basico y de varios pasos (GSM8K).
- Respuestas a preguntas de sentido comun y veracidad (TruthfulQA).
- Soporte de plantilla de chat Jinja mediante el flag `--jinja` de llama.cpp.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no documentadas explicitamente, aunque el rendimiento en BBH sugiere cierta habilidad en tareas de razonamiento encadenado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con llama.cpp u Ollama en equipos de sobremesa y mantener conversaciones multi-turno con plantilla de chat, sin depender de servicios en la nube.
- Descripcion y analisis de imagenes en local: gracias al fichero mmproj y a `llama-mtmd-cli`, puede emplearse para tareas de captioning, respuesta a preguntas sobre imagenes o extraccion de informacion visual en entornos sin conexion.
- Prototipado de agentes con razonamiento encadenado: su rendimiento en subtareas de BBH (web_of_lies 91,60%, navigate 70,00%) lo hace util para tareas de seguimiento de estado y logica multi-paso en prototipos.
- Evaluacion de instrucciones y prompts: util como banco de pruebas para medir adherencia a instrucciones con restricciones (IFEval) antes de escalar a modelos mayores.
- Educacion y tutoria basica: puede resolver problemas aritmeticos de varios pasos (GSM8K) y explicar razonamientos, adecuado para asistencia educativa no critica.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPUs de gama media o incluso en CPU, lo que facilita demos y pruebas de concepto.
- Filtrado y clasificacion de contenido con contexto visual: combinando texto e imagen puede etiquetar o resumir contenido multimedia en pipelines locales.

## Benchmarks y rendimiento

Resultados publicados por el autor con lm-evaluation-harness (plantilla de chat, `temperature=0.0`, `max_gen_toks=1280`):

| Benchmark | Setting | Metrica / filtro | Resultado | Stderr |
|---|---|---|---|---|
| IFEval | 0-shot | Prompt-level strict accuracy | 41,96% | no disponible |
| IFEval | 0-shot | Instruction-level strict accuracy | 54,20% | no disponible |
| GSM8K | 5-shot | Exact match (flexible-extract) | 35,94% | ±0,0132 |
| GSM8K | 5-shot | Exact match (strict-match) | 19,26% | ±0,0109 |
| BBH | 3-shot CoT | Exact match (get-answer, 27 subtareas) | 34,37% | ±0,0052 |
| TruthfulQA (truthfulqa_gen) | 0-shot | ROUGE-1 accuracy | 49,57% | no disponible |

Subtareas destacadas de BBH: web_of_lies 91,60%, navigate 70,00%, boolean_expressions 64,40%, penguins_in_a_table 64,38%.

Comparativa de escala publicada por el autor (los propios autores advierten que las cifras externas provienen de informes distintos y no son comparaciones con el mismo harness):

| Modelo | Parametros | IFEval (strict prompt) | GSM8K | BBH (3-shot CoT) |
|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct | 0,5B | 31,6% | 49,6% (5-shot) | no disponible |
| Llama-3.2-1B-Instruct | 1,0B | 51,5% (media 59,5%) | 44,4% (8-shot) | no disponible |
| Gemma-2-2B (PT) | 2,0B | no disponible | 24,3% (5-shot) | 41,9% |
| Cactus-1.14 | 7,5B (aprox.) | 41,96% | 35,94% (5-shot flex) | 34,37% |
| Mistral-7B (v0.1) | 7,3B | no disponible | 39,6% (5-shot) | 56,0% |
| Llama-3.1-8B-Instruct | 8,0B | 80,4% (media) | 84,5% (8-shot) | no disponible |
| Qwen2.5-72B | 72,7B | no disponible | 91,5% (5-shot) | 86,3% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB en Q4_K_M, unos 5,5-6 GB en Q5_K_M, unos 8-9 GB en Q8_0 y en torno a 15 GB en F16/BF16 para los pesos del modelo de lenguaje, mas el proyector multimodal (mmproj) que anade un consumo adicional pequeno.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M o Q5_K_M en GPUs con 6-8 GB de VRAM o mas; en Q8_0 requiere al menos 10-12 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli` para multimodal, `llama-server`), Ollama, y cualquier runtime compatible con GGUF; no se documenta soporte oficial de vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval | GSM8K | BBH | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Firehouse-Cactus-1.14 | 7,5B aprox. | no disponible | 41,96% | 35,94% | 34,37% | no disponible | GGUF en HF |
| Mistral-7B (v0.1) | 7,3B | 8K (32K en variantes) | no disponible | 39,6% | 56,0% | Apache 2.0 | pesos abiertos |
| Llama-3.1-8B-Instruct | 8,0B | 128K | 80,4% (media) | 84,5% | no disponible | Llama 3.1 Community | pesos abiertos |
| Gemma-2-2B (PT) | 2,0B | 8K | no disponible | 24,3% | 41,9% | Gemma Terms | pesos abiertos |

La comparacion debe tomarse con cautela: los resultados de los modelos de referencia provienen de informes oficiales con harness y shot counts distintos, tal como advierte el propio autor.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de desplegarlo en produccion.
- Idiomas soportados no documentados: no hay garantia de calidad fuera del ingles, idioma en el que parecen estar los benchmarks.
- Longitud de contexto no especificada: no se puede planificar el uso en tareas de contexto largo sin verificacion empirica.
- Riesgo de alucinacion: TruthfulQA rouge1_acc del 49,57% indica que aproximadamente la mitad de las respuestas no superan el umbral de veracidad en esa metrica.
- Rendimiento matematico y de razonamiento moderado: GSM8K strict-match del 19,26% y BBH del 34,37% estan por debajo de modelos de 7-8B consolidados como Mistral-7B o Llama-3.1-8B.
- IFEval del 41,96% en prompt-level strict accuracy: el seguimiento estricto de instrucciones con multiples restricciones es limitado.
- Inconsistencia en los nombres de fichero: el repositorio se llama 1.14 pero los ficheros publicados llevan el sufijo 1.13, lo que puede generar confusion sobre la version real de los pesos.
- Modelo de nicho con pocas descargas (2106) y un solo like: escasa validacion por parte de la comunidad.
- La model card no documenta sesgos conocidos, datos de entrenamiento ni proceso de alineacion, lo que dificulta evaluar riesgos de sesgo.
- El soporte multimodal depende del fichero mmproj y de `llama-mtmd-cli`; no se documenta su integracion con otros runtimes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ironwood-LLM-Team/Firehouse-Cactus-1.14-GGUF
- Unsloth (herramienta de conversion a GGUF): https://github.com/unslothai/unsloth
- llama.cpp (runtime de inferencia): no se incluye enlace en la informacion disponible
- Paper, blog o demo oficial: no disponible
