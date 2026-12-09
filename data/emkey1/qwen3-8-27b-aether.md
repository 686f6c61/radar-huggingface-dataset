# emkey1/Qwen3.8-27B-Aether

## Resumen

Qwen3.8-27B-Aether es un ajuste fino por LoRA del modelo base Qwen/Qwen3.8-27B, desarrollado por el usuario emkey1. Su propósito es muy concreto: que el modelo escriba programas en Aether sin necesidad de incluir en el prompt la guía de unos 14.000 tokens que el modelo base requiere para producir código correcto en este lenguaje. Aether es un lenguaje pequeño, de tipado estático, con efectos explícitos (bloques `fx { }`), contratos (`@pre`/`@post`), registros con métodos, arrays bidimensionales, mapas (`Map[Text, T]`) y una API integrada de JSON/TOON; al ser nuevo, los modelos generales no lo conocen. El adaptador internaliza ese conocimiento en los pesos.

El repositorio publicado contiene el modelo fusionado en bf16 (el adaptador plegado sobre los pesos base), con 27.781.427.952 parámetros y un tamaño de repo de 105,2 GB. Existe también un repositorio separado con el adaptador LoRA puro. La licencia es Apache 2.0 y el único idioma declarado es el inglés. La revisión actual (2026-10-21) está entrenada sobre Aether 1.0-beta (versión de lenguaje 2026-10-20-12, release `1.0-beta2`) y sustituye a la primera release del 2026-10-19.

Es relevante ahora porque demuestra un patrón de especialización extrema: un adaptador pequeño convierte un modelo general en un especialista de un DSL concreto, superando al modelo base con guía en el prompt en los conjuntos principales, a costa de degradar notablemente su rendimiento en Python. Es, por tanto, un caso de estudio tanto de especialización eficaz como de olvido catastrófico controlado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`); ajuste fino LoRA fusionado |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card menciona `num_ctx 3276...` truncado en un ejemplo de Modelfile) |
| Tipos de cuantizacion | no disponible (el repo publica pesos bf16; no se listan GGUF ni otras cuantizaciones) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer de la familia Qwen3.5 con 27,8 mil millones de parámetros, y se especializa mediante un adaptador LoRA entrenado sobre pares de tareas en Aether. El adaptador se ha fusionado en los pesos base para producir este repositorio en bf16. El entrenamiento se realizó con el modo de razonamiento desactivado y sin mensaje de sistema, y esa es la configuración recomendada para servirlo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación técnica principal es la sustitución de la guía en contexto por conocimiento en los pesos: el modelo base necesita unos 14.000 tokens de documentación de Aether en cada prompt para rendir bien, mientras que este adaptador obtiene resultados superiores sin guía. La revisión actual incorpora los nombres de la versión 1.0-beta (builtins en snake_case, variantes de E/S con prefijo `try_`) y fue entrenada con mapas y con 211 de las 213 builtins de la lista oficial. El autor documenta que la receta es una única ejecución de entrenamiento y que la variación entre semillas de la misma receta en datos anteriores era de una tarea, por lo que diferencias de una o dos tareas entre revisiones son ruido.

## Capacidades

- Generación de código en Aether: programas con efectos explícitos, contratos, registros con métodos, arrays y arrays bidimensionales, mapas y uso de la API JSON/TOON.
- Resolución de tareas de procesamiento de datos TOON y de flujos de memoria (memory streams).
- Reparación iterativa: el modelo aprovecha los diagnósticos del compilador y la salida observada para corregir programas en rondas sucesivas.
- Generación de algoritmos clásicos en Aether (suite de algoritmos: 19 de 19 en el primer intento).
- Capacidad multimodal declarada por los tags del repo (`image-text-to-text`), heredada del modelo base; no se detalla su alcance en la model card.
- Conversación multi-turno y generación de texto general, heredadas del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el adaptador se entrenó con el modo de razonamiento desactivado.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: el adaptador se entrenó con thinking desactivado; se recomienda servir con `enable_thinking: false` o `reasoning_effort: none`.

## Casos de uso

- Generación de código Aether en producción: el modelo escribe programas correctos en Aether sin incluir la guía de 14K tokens en cada petición, lo que reduce el coste por llamada y la latencia frente al modelo base con guía en contexto.
- Asistente de desarrollo para el lenguaje Aether: integrado en un editor o CLI, genera fragmentos, funciones completas y correcciones a partir de diagnósticos del compilador, aprovechando su capacidad de reparación en dos rondas.
- Migración y modernización de código Aether: al conocer los nombres de la versión 1.0-beta (snake_case, `try_`), puede reescribir código escrito con la nomenclatura anterior, como el cambio de `formatfloat` a `format_float`.
- Procesamiento de datos TOON: la suite específica de TOON data processing se resuelve al 100% en el primer intento (14 de 14), lo que lo hace adecuado para pipelines de transformación de datos en este formato.
- Generación de contratos y precondiciones: puede producir programas con bloques `fx { }`, `@pre` y `@post`, útil en entornos donde se exige verificación formal ligera del código generado.
- Evaluación y benchmarking de modelos en DSL: sirve como referencia de especialización por LoRA para comparar contra el modelo base con guía en contexto en tareas de lenguajes poco representados.
- Enseñanza del lenguaje Aether: al generar ejemplos idiomáticos sin guía, puede emplearse para producir material didáctico y ejercicios resueltos en este lenguaje.

## Benchmarks y rendimiento

Resultados de la model card, sin guía en el prompt, temperatura 0, semilla 42, una muestra por tarea y hasta dos rondas de reparación. Cada celda muestra el primer intento y, entre paréntesis, las tareas resueltas tras las reparaciones.

| Suite | Tareas | Base sin guía | Este modelo sin guía | Base + guía de 14K |
|---|---:|---:|---:|---:|
| core | 35 | 0 (2) | 35 (35) | 33 (35) |
| hard: TOON data processing | 14 | 0 (0) | 14 (14) | 13 (13) |
| hard: other | 5 | 0 (0) | 3 (4) | 4 (4) |
| algorithms | 19 | 0 (1) | 19 (19) | 17 (18) |
| **Total principal** | **73** | **0 (3)** | **71 (72), 97%** | **67 (70)** |
| held-out: surface | 15 | 0 (0) | 9 (12) | 15 (15) |
| held-out: algorithmic | 14 | 0 (0) | 10 (13) | 10 (13) |
| held-out: specification | 12 | 0 (0) | 10 (12) | 12 (12) |
| held-out: TOON / memory streams | 12 | 0 (0) | 8 (9) | 10 (12) |
| **Total held-out** | **53** | **0 (0)** | **37 (46), 70%** | **47 (52)** |

Rendimiento en Python con el mismo modelo y las mismas tareas:

| Suite | Tareas | Base sin adaptador | Con adaptador Aether |
|---|---:|---:|---:|
| core | 35 | 29 (33) | 14 (30) |
| hard: TOON data processing | 14 | 10 (13) | 6 (13) |
| hard: other | 5 | 5 (5) | 3 (5) |
| algorithms | 19 | 19 (19) | 16 (19) |
| held-out: surface | 15 | 15 (15) | 3 (13) |
| held-out: algorithmic | 14 | 13 (14) | 10 (14) |
| held-out: specification | 12 | 12 (12) | 11 (12) |
| held-out: TOON / memory streams | 12 | 11 (12) | 4 (10) |
| **Total** | **126** | **114 (123)** | **67 (116)** |

La primera release archivada (revisión `r7-2026-10-19`) obtiene 62 de 73 en el conjunto principal y 37 de 53 en held-out en el primer intento, evaluada con el compilador actual. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, 27,8 mil millones de parámetros en bf16 requieren aproximadamente 56 GB solo para los pesos, más memoria para el contexto y el runtime.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el modelo en bf16 no cabe en GPUs de consumo de 24 GB sin cuantización.
- Cabe en consumer GPU: no en bf16; no se han publicado cuantizaciones que permitan confirmarlo en GPUs de consumo.
- Opciones de despliegue: vLLM y transformers (con `chat_template_kwargs={"enable_thinking": false}`); Ollama con el modelo fusionado a través del endpoint compatible con OpenAI `/v1`, enviando `"reasoning_effort": "none"` y configurando el contexto con `PARAMETER num_ctx` en un Modelfile. En vLLM, `--enable-lora` permitiría servir el modelo base y el adaptador en paralelo, aunque el autor indica que no lo ha probado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en Aether (sin guía) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen3.8-27B-Aether | 27,8B | no disponible | 71/72 principal; 37/46 held-out | Apache 2.0 | Hugging Face (fusionado y LoRA) |
| Qwen/Qwen3.8-27B (base, sin guía) | 27,8B | no disponible | 0/3 principal; 0/0 held-out | no disponible en la información | Hugging Face |
| Qwen/Qwen3.8-27B (base, con guía de 14K tokens) | 27,8B | no disponible | 67/70 principal; 47/52 held-out | no disponible en la información | Hugging Face |

No se dispone de datos de otros modelos especializados en Aether para una comparación adicional.

## Limitaciones y advertencias

- Es un especialista de Aether: con el adaptador cargado, el modelo escribe Python notablemente peor (67 de 126 en el primer intento frente a 114 del base) y probablemente también empeora en otros lenguajes. Para cualquier uso que no sea Aether, debe usarse el modelo base o descargar el adaptador.
- La mayoría de los fallos en Python son sintaxis de Aether en una respuesta Python (`fn main`, `let x: Int`, `fx {`); al mostrarle el error de Python suele recuperarse, pero el primer intento es poco fiable.
- En los conjuntos held-out, el modelo base con guía de 14K tokens sigue por delante (47/52 frente a 37/46), lo que indica que la generalización más allá de las tareas de entrenamiento es limitada.
- La revisión es una única ejecución de entrenamiento; diferencias de una o dos tareas entre revisiones deben considerarse ruido.
- El modelo se entrenó con thinking desactivado y sin mensaje de sistema; servirlo de otra forma puede degradar los resultados. En el endpoint `/v1` de Ollama, un `think: false` de nivel superior se ignora y el modelo razona primero.
- Riesgo de alucinación en APIs y builtins de Aether: aunque se entrenó con 211 de las 213 builtins, no se garantiza un uso correcto de las dos restantes ni de construcciones no cubiertas en el dataset.
- Idiomas: solo inglés declarado; no hay soporte documentado de castellano.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; al heredar el modelo base, conserva los suyos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la corrección del código generado; en producción conviene validar la salida con el compilador de Aether.
- Contexto: el dato exacto de longitud de contexto no está disponible; la referencia a `num_ctx 3276...` aparece truncada en la model card y no debe interpretarse como el máximo del modelo.

## Enlaces

- Modelo fusionado en Hugging Face: https://huggingface.co/emkey1/Qwen3.8-27B-Aether
- Adaptador LoRA: https://huggingface.co/emkey1/Qwen3.8-27B-Aether-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del lenguaje Aether: https://github.com/emkey1/aether
