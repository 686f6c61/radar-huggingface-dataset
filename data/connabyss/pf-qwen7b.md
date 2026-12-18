# connabyss/pf-qwen7b

## Resumen

pf-qwen7b es un ajuste fino (QLoRA) de Qwen/Qwen2.5-Coder-7B-Instruct especializado en generar programas en Past Forever, un lenguaje de programacion experimental basado en numeros 10-adicos con bucles que pueden ejecutarse indefinidamente. Lo desarrolla el usuario connabyss y se distribuye en formato GGUF cuantizado Q4_K_M con un tamano de repositorio de 4,7 GB, lo que permite ejecutarlo en un PC domestico con 8 GB de VRAM o incluso en CPU.

Su relevancia radica en que demuestra que un ajuste fino pequeno y barato (entrenado en una GPU T4 gratuita de Google Colab con 7.421 ejemplos generados por script y verificados contra el motor real del lenguaje) puede superar a modelos frontera en un dominio muy especifico cuando estos no tienen conocimiento del lenguaje. Segun la model card, obtiene 49/50 en el benchmark publico "Can your AI survive Past Forever?" sin documentacion en el prompt, frente a 0/50 de gpt-oss-20b en las mismas condiciones.

El modelo esta disenado exclusivamente para escribir Past Forever: no es un asistente generalista y, de hecho, rinde peor que su modelo base en conversacion general y en otros lenguajes de programacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7B (heredados del modelo base; no se proporciona recuento verificado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso max length 1024) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada en el repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct en su build de 4 bits de Unsloth y se ajusta mediante QLoRA con Unsloth: rango LoRA 16, 1 epoca, batch 4 con 2 pasos de acumulacion de gradiente, learning rate 2e-4, optimizador adamw_8bit, longitud maxima 1024 y calculo de perdida solo sobre las respuestas. El entrenamiento se realizo en una GPU T4 gratuita de Google Colab y se exporto a GGUF Q4_K_M.

El dataset consta de 7.421 elementos de practica generados por script, todos ellos ejecutados contra el motor real de Past Forever (forever.js) para descartar ejemplos rotos: 5.136 tareas de "escribe un programa que haga X", 1.288 de "que muestra este programa?", 856 de "corrige este programa" (con errores tipicos como `print` en lugar de `show`, `while True:` en lugar de `forever:`, `**` en lugar de `^` o `%` en lugar de `mod`) y 141 ejemplos extraidos de la documentacion y muestras del repositorio del lenguaje. Se aplicaron comprobaciones de fuga para garantizar que ningun programa de test (ni el mismo programa con variables renombradas) ni ningun prompt de test apareciera en el entrenamiento. La version de Past Forever cubierta es el commit `ccca1ab`.

## Capacidades

- Generacion de programas en Past Forever a partir de instrucciones en lenguaje natural, sin necesidad de pegar documentacion en el prompt.
- Razonamiento sobre la semantica del lenguaje: numeros 10-adicos, bucles infinitos, reglas aritmeticas del lenguaje.
- Tareas de lectura de codigo: predecir la salida de un programa Past Forever.
- Tareas de depuracion: corregir errores sintacticos y semanticos tipicos en programas Past Forever.
- Generacion de codigo en un unico bloque, respetando el formato solicitado (mejor que modelos frontera en estricto segun la model card).
- Conversacional (pipeline text-generation, tag conversational), aunque con rendimiento degradado respecto al base en charla general.
- No dispone de tool calling, vision, audio ni modo de razonamiento extendido documentados.

## Casos de uso

- Generacion de programas Past Forever desde cero: un usuario describe en lenguaje natural la operacion deseada (por ejemplo, "eleva 5 al cuadrado para siempre en e y muestra e×7 − e×3") y el modelo produce el programa directamente, sin documentacion en el prompt, gracias al ajuste especifico sobre 5.136 ejemplos de este tipo.
- Prediccion de salida de programas: dado un programa Past Forever, el modelo infiere que mostrara al ejecutarse, util para ensenar el lenguaje o para validar programas antes de ejecutarlos en forever.js.
- Correccion automatica de programas: integrado en un editor o linter, el modelo detecta y corrige errores tipicos (`print` por `show`, `while True:` por `forever:`, `**` por `^`, `%` por `mod`) gracias a los 856 ejemplos de depuracion del dataset.
- Entorno educativo para lenguajes esotericos: al ejecutarse en 4,7 GB y caber en 8 GB de VRAM o en CPU, puede desplegarse en aulas o portatiles para que estudiantes experimenten con aritmetica 10-adica y bucles infinitos sin depender de la nube.
- Evaluacion y benchmarking de modelos en dominios de nicho: sirve como referencia para medir la capacidad de generalizacion de LLM a lenguajes que no aparecen en sus datos de preentrenamiento, usando el scorer publico del benchmark.
- Asistente local de programacion Past Forever en LM Studio o llama.cpp: con el system prompt recomendado y temperatura 0, se integra en flujos de trabajo locales sin conexion a internet, generando programas listos para ejecutar en el playground o con forever.js.
- Generacion de datos sinteticos para Past Forever: el modelo puede producir programas de ejemplo que, tras pasar por el motor, alimenten nuevos ciclos de entrenamiento o documentacion del lenguaje.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion mediante ejecucion en el motor real forever.js, sin juicio humano):

| Modelo | Ayuda en el prompt | Fresh strict (33) | Fresh lenient (33) | Main (100) |
|---|---|---|---|---|
| pf-qwen7b (Q4_K_M, 4,7 GB) | ninguna | 27/33 | 28/33 | 94/100 |
| Claude Sonnet 5.5 | README + GUIDE | 21/33 | 27/33 | no ejecutado |
| gpt-oss-20b | README + GUIDE | 21/33 | 22/33 | no ejecutado |
| Qwen3-Coder-30B-A3B | README + GUIDE | 16/33 | 21/33 | no ejecutado |
| Qwen2.5-Coder-7B-Instruct (base) | README + GUIDE | 15/33 | 17/33 | 50/100 |
| Qwen2.5-Coder-7B-Instruct (base) | ninguna | no ejecutado | no ejecutado | 1/100 |

Benchmark publico "Can your AI survive Past Forever?" (50 tareas nuevas, nunca vistas en entrenamiento):

| Modelo | Ayuda en el prompt | Publico 50 |
|---|---|---|
| pf-qwen7b | ninguna | 49/50 |
| pf-qwen7b | SPEC.md completo | 41/50 |
| gpt-oss-20b | SPEC.md completo | 26/50 |
| gpt-oss-20b | ninguna | 0/50 |

Caveats explicitos de la model card: el conjunto "Fresh" tiene 33 tareas (muestra pequena); 22 de las 50 tareas publicas comparten forma de programa con los datos de practica (en las otras 28 el modelo obtiene 27/28); ambos conjuntos de test fueron escritos por Claude, la misma IA que ayudo a construir los datos de entrenamiento; los modelos locales se ejecutaron con decodificacion greedy (temperatura 0) y Sonnet con su muestreo por defecto. El propio autor senala que, en evaluacion lenient, Sonnet con documentacion practicamente empata con este modelo (27 frente a 28), por lo que la afirmacion honesta es que un modelo local gratuito de 4,7 GB sin documentacion iguala a un modelo frontera que si la lee, no que lo supere.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion Q4_K_M publicada (archivo de 4,7 GB).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM; la model card indica que cabe en 8 GB "con margen de sobra". Funciona tambien en CPU, con mayor latencia.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB como RTX 3060 Ti, RTX 4060, RTX 3070 o superiores.
- Opciones de despliegue: LM Studio (flujo recomendado por el autor), llama.cpp (`llama-cli` con `--temp 0` y system prompt), y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia gestionados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Past Forever (publico 50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pf-qwen7b | 7B | no disponible | 49/50 sin documentacion | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | no disponible | 1/100 en Main sin documentacion; 50/100 con README + GUIDE | Apache 2.0 | Hugging Face |
| gpt-oss-20b | 20B (aprox.) | no disponible | 0/50 sin documentacion; 26/50 con SPEC.md | no disponible | no disponible |
| Claude Sonnet 5.5 | no disponible | no disponible | 27/33 lenient en Fresh con documentacion | propietaria | API de Anthropic |

La comparativa relevante no es de capacidad general sino de especializacion: pf-qwen7b supera ampliamente a su propio modelo base y a modelos mucho mayores en la tarea concreta de escribir Past Forever, a costa de degradar sus capacidades generales de chat y programacion en otros lenguajes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al ser un ajuste de Qwen2.5-Coder-7B-Instruct, hereda los del modelo base.
- Riesgo de alucinacion: el modelo a veces inventa sintaxis que suena plausible pero no existe (por ejemplo, `is prime`). El motor de Past Forever detecta estos errores con un error explicito, lo que mitiga el riesgo en produccion.
- Errores matematicos: puede equivocarse en reglas aritmeticas del lenguaje en casos raros, como dividir por un numero con factor 2 o 5, operacion que el lenguaje no permite.
- Conocimiento congelado: solo conoce Past Forever hasta el commit `ccca1ab`; las caracteristicas nuevas del lenguaje no estan cubiertas.
- Degradacion fuera de dominio: rinde peor que el modelo base en conversacion general y en otros lenguajes de programacion; no debe usarse como asistente generalista.
- Curiosidad documentada: incluir la especificacion completa (SPEC.md) en el prompt empeora el resultado (41/50 frente a 49/50 sin documentacion).
- Restricciones de licencia: Apache 2.0, igual que el modelo base, por lo que permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Caveats de evaluacion: los conjuntos de test son pequenos (33 y 50 tareas) y fueron escritos por Claude; las diferencias de pocos puntos deben tratarse como ruido.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: el modelo es muy reciente y no tiene validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/connabyss/pf-qwen7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio de Past Forever: https://gitlab.com/connabyss1/past-forever
- Benchmark publico "Can your AI survive Past Forever?": https://connabyss-past-forever.static.hf.space/bench.html
- Dataset y scorer del benchmark: https://huggingface.co/datasets/connabyss/past-forever-bench
- Playground de Past Forever: https://huggingface.co/spaces/connabyss/past-forever
