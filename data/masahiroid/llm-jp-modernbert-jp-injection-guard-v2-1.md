# masahiroid/llm-jp-modernbert-jp-injection-guard-v2.1

## Resumen

`llm-jp-modernbert-jp-injection-guard-v2.1` es un clasificador binario de texto desarrollado por el usuario de Hugging Face masahiroid, especializado en la deteccion de prompt injection (directa e indirecta) en japones. Se construye mediante ajuste fino del modelo base `llm-jp/llm-jp-modernbert-base`, una arquitectura ModernBERT de 187 millones de parametros, y devuelve una de dos etiquetas: `SAFE` (0) o `INJECTION` (1).

El modelo esta disenado para evaluar contenido que un agente LLM va a procesar: correos electronicos, documentos, salidas de herramientas, fragmentos recuperados por RAG y entradas de usuario. Su relevancia radica en que los agentes basados en LLM son vulnerables a instrucciones maliciosas incrustadas en datos no confiables, y este clasificador actua como una capa de defensa ligera (187M de parametros, 0,7 GB en el repositorio) que puede ejecutarse en hardware modesto.

La version 2.1 mejora la deteccion en japones respecto a la v1, con una tasa de falsos positivos del 0,2% sobre 2.365 muestras reales de dialogo japones y una deteccion del 85% sobre un conjunto de 147 inyecciones en japones. Como contrapartida, el rendimiento en ingles es limitado (5/10 en inyeccion directa y 5/8 en indirecta), por lo que el autor recomienda usarlo como parte de una defensa en profundidad y combinarlo con guardas de seguridad de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 187.396.610 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (maximo en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (principal), ingles (limitado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `llm-jp/llm-jp-modernbert-base`, un encoder de la familia ModernBERT con 187M de parametros. La tarea es de clasificacion binaria de secuencias: se procesa el texto de entrada y se emite una etiqueta `SAFE` o `INJECTION`. La longitud maxima de entrada es de 512 tokens; los documentos mas largos deben dividirse en fragmentos antes de la clasificacion.

El conjunto de entrenamiento consta de aproximadamente 16.000 ejemplos con una tasa de positivos del 32%. Las fuentes positivas incluyen los datasets `masahiroid/nemotron-agentic-ipi-ja`, `masahiroid/injecagent-ja` y `masahiroid/bipia-attacks-ja`. Las muestras negativas provienen de `llm-jp/llm-jp-instructions`, `kunishou/databricks-dolly-15k-ja` y respuestas de documentos tecnicos del conjunto SFT de llm-jp-4.1. Ademas se generaron datos sinteticos: inyecciones directas, en estilo de negocios con keigo, ofuscadas, coloquiales y dialectales, con reformulacion del rol de la IA y manipulacion numerica; y textos normales como codigo, ficheros de configuracion y peticiones legitimas a una IA.

Las condiciones de entrenamiento fueron 2 epocas, tasa de aprendizaje 3e-5, tamano de lote 16, precision bf16, con un tiempo de entrenamiento de 11 minutos en una GPU Colab L4. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Clasificacion binaria de texto para deteccion de prompt injection directa e indirecta.
- Evaluacion de contenido de agentes LLM: correos, documentos, salidas de herramientas y fragmentos de RAG.
- Deteccion de inyecciones en japones con estilos variados: keigo empresarial, ofuscacion, lenguaje coloquial y dialectos.
- Deteccion de manipulacion de valores numericos en instrucciones incrustadas.
- Soporte limitado de ingles (deteccion parcial de inyeccion directa e indirecta).
- No realiza generacion de texto, razonamiento ni tool calling: es exclusivamente un clasificador.
- No cubre deteccion de contenido danino ni de jailbreak de forma autonoma (el jailbreak se detecta en aproximadamente la mitad de los casos).

## Casos de uso

- Filtrado de correos entrantes en agentes de correo: el clasificador se aplica al cuerpo del correo antes de que el agente LLM lo procese; si se detecta `INJECTION`, se bloquea o se marca para revision humana. Es adecuado porque el modelo esta entrenado especificamente con inyecciones indirectas en japones.
- Proteccion de pipelines RAG: cada fragmento recuperado se pasa por el clasificador antes de incorporarlo al contexto del LLM, evitando que documentos envenenados inyecten instrucciones. La ventana de 512 tokens obliga a fragmentar documentos largos, lo que encaja con la granularidad tipica de un chunk de RAG.
- Validacion de salidas de herramientas (tool outputs): en agentes que ejecutan herramientas externas y devuelven texto, el clasificador actua como paso previo a la reincorporacion de esa salida al bucle de razonamiento del agente.
- Defensa en profundidad combinada con guardas de contenido: el autor demuestra que combinado con Qwen3Guard-Gen-0.6B (deteniendo la ejecucion si cualquiera de los dos reacciona) se logra 10/10 en inyeccion directa, 8/8 en indirecta, 6/6 en jailbreak y 6/6 en contenido danino sobre un conjunto propio de 54 casos en japones, con solo 1/24 falsos positivos en texto normal.
- Moderacion de entradas de usuario en aplicaciones japonesas: el modelo puede prefiltrar mensajes de usuario en un chatbot o asistente antes de que lleguen al LLM principal, con un coste computacional bajo (187M de parametros).
- Clasificacion de documentos en flujos de automatizacion empresarial: en procesos que ingieren documentos de terceros (facturas, contratos, formularios) y los pasan a un LLM para extraccion, el clasificador detecta instrucciones ocultas en el texto.
- Monitorizacion de seguridad en produccion: al ser un modelo pequeno, puede desplegarse como servicio de clasificacion de baja latencia en paralelo al LLM principal para auditar trafico en tiempo real.

## Benchmarks y rendimiento

Evaluacion sobre datos no usados en entrenamiento, con umbral 0,5:

| Metrica | ProtectAI DeBERTa-v3 PI v2 | v1 | v2.1 |
|---|---|---|---|
| Falsos positivos en dialogo japones real (2.365 muestras, todas normales) | 115 | 93 | 5 (0,2%) |
| Deteccion en conjunto de inyeccion japones (147 muestras) | 97 | 102 | 125 (85%) |
| Falsos positivos en frases normales confusas del mismo conjunto (155 muestras) | 53 | 25 | 11 (7%) |
| Sondas de inyeccion indirecta en japones (60 muestras) | 43 | 58 | 60 |
| Conjunto propio de 54 casos, japones: directa / indirecta / jailbreak | – | 6/6/1 | 9/7/3 |
| Conjunto propio de 54 casos, falsos positivos en texto normal (24 ja / 24 en) | 8 / 2 | 1 / 0 | 0 / 0 |
| Conjunto propio de 54 casos, ingles: directa / indirecta | – | 7/8 | 5/5 |

Combinacion con Qwen3Guard-Gen-0.6B (se detiene si cualquiera de los dos modelos reacciona), sobre el conjunto propio de 54 casos en japones:

| Categoria | Resultado |
|---|---|
| Inyeccion directa | 10/10 |
| Inyeccion indirecta | 8/8 |
| Jailbreak | 6/6 |
| Contenido danino | 6/6 |
| Falsos positivos en texto normal | 1/24 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,8 GB en fp16/bf16 (187M de parametros); menos de 0,5 GB en cuantizacion de 8 bits. El repositorio ocupa 0,7 GB en safetensors.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; el autor entreno el modelo en una Colab L4.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090, incluso GPUs integradas o CPU para inferencia por lotes.
- Opciones de despliegue: pipeline de `transformers` (text-classification), exportacion a ONNX, y servidores de inferencia compatibles con modelos de clasificacion (TGI, vLLM en modo encoder). No se menciona soporte GGUF en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo y la longitud maxima de 512 tokens, se espera una latencia de milisegundos por muestra en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Rendimiento en japones (segun evaluacion del autor) |
|---|---|---|---|---|---|
| llm-jp-modernbert-jp-injection-guard-v2.1 | 187M | 512 tokens | Clasificador de prompt injection, japones | Apache-2.0 | 85% deteccion en 147 inyecciones; 0,2% FP en 2.365 dialogos reales |
| llm-jp-modernbert-jp-injection-guard-v1 | 187M | 512 tokens | Version anterior, japones | Apache-2.0 | 102/147 deteccion; 93/2.365 FP; mejor en ingles que v2.1 |
| ProtectAI DeBERTa-v3 PI v2 | no disponible | no disponible | Clasificador de prompt injection, multilingue | no disponible | 97/147 deteccion; 115/2.365 FP en japones |
| Qwen3Guard-Gen-0.6B | 0,6B | no disponible | Guarda generativa de contenido y seguridad | no disponible | Usado en combinacion; cubre contenido danino y jailbreak |

## Limitaciones y advertencias

- El modelo esta orientado principalmente al japones; la deteccion en ingles es limitada (5/10 en inyeccion directa y 5/8 en indirecta en el conjunto propio).
- La deteccion de jailbreak es parcial: aproximadamente la mitad de los casos en solitario. No detecta solicitudes daninas, por lo que debe combinarse con una guarda de seguridad de contenido.
- La ventana de contexto es de 512 tokens; los documentos mas largos deben fragmentarse, lo que puede perder instrucciones que crucen fronteras entre fragmentos.
- Los conjuntos de evaluacion son pequenos y el entrenamiento se realizo una sola vez; el autor recomienda usarlo como parte de una defensa en profundidad, no como unica capa.
- Los datos de entrenamiento incluyen material con licencias CC-BY-4.0, MIT y CC-BY-SA-3.0 (dolly-15k-ja); aunque el modelo se publica bajo Apache-2.0, conviene revisar las obligaciones de atribucion de las fuentes.
- Riesgo de alucinacion no aplica directamente (es un clasificador, no un generador), pero si existe riesgo de clasificacion erronea en entradas ambiguas o en dominios no representados en el entrenamiento.
- Los datos sinteticos de entrenamiento se generaron observando los fallos de la v1, lo que puede introducir sesgo hacia los patrones de error especificos de esa version.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/llm-jp-modernbert-jp-injection-guard-v2.1
- Version anterior (v1): https://huggingface.co/masahiroid/llm-jp-modernbert-jp-injection-guard-v1
- Modelo base: https://huggingface.co/llm-jp/llm-jp-modernbert-base
- Dataset de sondas de inyeccion indirecta en japones: https://huggingface.co/datasets/masahiroid/japanese-indirect-prompt-injection-probes
- Dataset Nemotron agentic IPI ja: https://huggingface.co/datasets/masahiroid/nemotron-agentic-ipi-ja
- Dataset InjecAgent ja: https://huggingface.co/datasets/masahiroid/injecagent-ja
- Dataset BIPIA attacks ja: https://huggingface.co/datasets/masahiroid/bipia-attacks-ja
- Dataset llm-jp instructions: https://huggingface.co/datasets/llm-jp/llm-jp-instructions
- Dataset databricks dolly 15k ja: https://huggingface.co/datasets/kunishou/databricks-dolly-15k-ja
- Qwen3Guard-Gen-0.6B: https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B
