# Nanthasit/sakthai-context-3b-merged-v4

## Resumen

SakThai Context 3B — Merged v4 es un modelo de generacion de texto de 3.000 millones de parametros derivado de Qwen/Qwen2.5-3B-Instruct, desarrollado por el autor Nanthasit dentro de la familia SakThai (House of Sak). Se trata de un merge de pesos completos obtenido a partir de un adaptador QLoRA (rango 16) entrenado sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.6.0, y esta especializado en tool calling y function calling para agentes.

El modelo resuelve el problema de invocar funciones externas de forma fiable en flujos conversacionales y multi-paso, un requisito habitual en pipelines de agentes. Su relevancia practica reside en que ofrece pesos completos en safetensors y cuantizaciones GGUF (Q4_K_M y Q8_0) para despliegue local con Ollama o llama.cpp, con un tamano de repositorio de 16,6 GB. La model card lo marca explicitamente como deprecado y superado por sakthai-context-3b-merged-v8.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, derivado de Qwen2.5-3B-Instruct) |
| Parametros totales | 3B (segun denominacion del modelo y modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, GGUF Q8_0; pesos fp16 en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-research (Qwen Research License, solo uso no comercial) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros, y se construye mediante un merge de pesos completos a partir de un adaptador QLoRA de rango 16 entrenado sobre el dataset Nanthasit/sakthai-cycle-suite-v1 en su version v1.6.0. El entrenamiento se realizo en una Kaggle T4 durante 2 epocas, solo en ingles, con comprobacion de fugas de datos y con ponderacion reforzada de las categorias irrelevance_no_tool (x2) e irrelevance_near_miss (x2). El merge se efectuo en CPU de Colab en fp16.

No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron etapas de RLHF o DPO. La innovacion tecnica destacable es el enfoque de entrenamiento orientado a la seleccion y generacion de llamadas a herramientas, con tracks especificos para preguntas sin herramienta relevante.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Tool calling y function calling: seleccion de la funcion adecuada y generacion de argumentos en formato estructurado.
- Razonamiento multi-paso para agentes, con soporte de llamadas paralelas segun la documentacion del autor.
- Manejo de preguntas sin herramienta aplicable (tracks de irrelevancia del dataset de entrenamiento).
- Capacidad multilingue limitada al ingles (idioma declarado: en).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno en ingles e invoca funciones de consulta de pedidos, devoluciones o estado de cuenta mediante tool calling, con una tasa de seleccion de herramienta del 93,31% en BFCL v3 Non-Live Selection.
- Orquestacion de agentes en produccion: sirve como capa de enrutamiento que decide que herramienta invocar en cada paso de una tarea multi-paso, gracias a su entrenamiento especifico en function calling y a los 92,7% de acierto en herramientas no vistas (held-out) de SakThai Bench v2.
- Integracion en pipelines de CI/CD: puede invocar funciones de consulta de estado de builds o lanzamiento de tareas a traves de APIs, con despliegue local en Ollama mediante el GGUF Q4_K_M.
- Asistentes de operaciones internas: para consultar bases de datos o sistemas internos mediante funciones declaradas, aprovechando el formato GGUF Q8_0 para entornos con recursos moderados.
- Prototipado de agentes en investigacion: al ser un modelo de 3B con pesos abiertos y cuantizaciones ligeras, permite iterar rapidamente en entornos de laboratorio sin infraestructura de gran escala.
- Evaluacion comparativa de tool calling: el modelo y sus benchmarks publicados (BFCL v3, SakThai Bench v2) sirven como referencia para calibrar prompts y plantillas de chat en sistemas de agentes.
- Clasificacion de intencion con rechazo de llamadas: el entrenamiento con tracks de irrelevancia permite decidir cuando no debe invocarse ninguna herramienta, util en flujos donde las llamadas erroneas tienen coste.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 90,6 |
| SakThai Bench v2 | Overall Strict | 34,3 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 92,7 |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 93,31 |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 73,81 |
| BFCL v3 (n=1240) | Overall AST (micro) | 75,4 |
| BFCL v3 | Irrelevance | 73,3 (el autor advierte que probablemente esta inflado por contaminacion del dataset) |

El autor corrige ademas en la model card que este modelo no supera a su modelo base en BFCL v3: Qwen2.5-3B-Instruct con su propia plantilla de chat obtiene 84,1% AST frente al 73,8% de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor indica que la variante de 0,5B de la familia cabe en aproximadamente 1 GB, pero no da cifras para la variante de 3B.
- GPU recomendadas: no disponible; el entrenamiento se realizo en Kaggle T4 y el merge en CPU de Colab.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas usando GGUF Q4_K_M, aunque el dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: transformers (AutoModelForCausalLM), Ollama (ollama run hf.co/Nanthasit/sakthai-context-3b-merged-v4), llama.cpp mediante GGUF, y text-generation-inference segun los tags del repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | BFCL v3 AST | Bench-v2 selection | Licencia | Estado |
|---|---|---|---|---|---|---|
| sakthai-context-3b-merged-v4 (este) | 3B | Pesos completos | 73,8% | 90,6% | qwen-research | Deprecado |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | 86,5% | 86,0% | qwen-research | Recomendado por el autor |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6% | 90,6% | qwen-research | Alternativa equilibrada |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6% | 84,4% | qwen-research | Alternativa edge |
| Qwen2.5-3B-Instruct (base) | 3B | Pesos completos | 84,1% (con su plantilla) | no disponible | qwen-research | Modelo base |

## Limitaciones y advertencias

- Modelo marcado como deprecado y superado por sakthai-context-3b-merged-v8.1; el propio autor recomienda migrar.
- La puntuacion de irrelevancia en BFCL v3 (73,3%) esta probablemente inflada por contaminacion del dataset de entrenamiento (nombres de herramientas y preguntas cercanas a BFCL); debe leerse como cota superior.
- No supera a su modelo base Qwen2.5-3B-Instruct en BFCL v3 AST cuando el base usa su propia plantilla de chat (84,1% frente a 73,8%).
- Licencia Qwen Research License: uso exclusivamente no comercial. La model card corrige una indicacion previa erronea de Apache 2.0.
- Entrenado solo en ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en la generacion de argumentos de funciones: la metrica Overall Strict de SakThai Bench v2 es solo del 34,3%, lo que indica que la coincidencia exacta de argumentos es baja pese a la alta seleccion de herramienta.
- Longitud de contexto no documentada; no debe asumirse la del modelo base sin verificacion.
- Los resultados de benchmarks son declarados por el autor y no estan verificados.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Adaptador de origen: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v4
- Dataset de entrenamiento: Nanthasit/sakthai-cycle-suite-v1 (referenciado en la model card)
- Resultados de evaluacion: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Version recomendada: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
