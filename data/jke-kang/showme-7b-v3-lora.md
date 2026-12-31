# jke-kang/showme-7b-v3-lora

## Resumen

ShowMe-7B-v3-LoRA es un adaptador LoRA de aproximadamente 155 MB, entrenado por Null Labs sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct, para la tarea ShowMe: convertir una tabla de hoja de calculo y una pregunta en lenguaje natural en una lista JSON ordenada de lecturas de formula competidoras y conductualmente distintas en el DSL de ShowMe, o devolver `[]` para abstenerse cuando la pregunta no puede expresarse como una formula escalar de tabla unica.

El adaptador no es un modelo completo: se aplica sobre el Qwen2.5-Coder-7B-Instruct (7.000 millones de parametros, licencia Apache-2.0) y se distribuye en formato PEFT/safetensors. Su interes radica en que aborda un problema poco cubierto por los asistentes genericos de hojas de calculo: la desambiguacion de intencion, es decir, proponer varias interpretaciones plausibles de una pregunta ambigua en lugar de imponer una sola, y abstenerse de forma explicita cuando la peticion queda fuera del alcance del DSL.

La version v3 anade aproximadamente un 20 % de ejemplos sinteticos de abstencion fuera de alcance, derivados de la especificacion del DSL, emparejados de forma contrastiva con formulaciones imperativas naturales dentro de alcance. El backend HFBackend de ShowMe detecta automaticamente `adapter_config.json`, por lo que el identificador `jke-kang/showme-7b-v3-lora` funciona directamente en 4 bits (unos 6,3 GB de VRAM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA PEFT sobre atencion y proyecciones MLP; rango r=16, alpha=32 |
| Parametros totales | Modelo base Qwen2.5-Coder-7B-Instruct (7B); adaptador LoRA de ~155 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | NF4 (4 bits) con computo fp16; fp16/bf16 |
| Idiomas soportados | No disponibles (las preguntas de entrenamiento son en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA); tamano del repo 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA en bf16 sobre Qwen/Qwen2.5-Coder-7B-Instruct, aplicado a todas las proyecciones de atencion y MLP, con enmascaramiento de perdida de entropia cruzada solo en el turno del asistente, 1 epoca, tasa de aprendizaje 1e-4 y esquema coseno (trabajo `job_032` en A100-80GB). El modelo base es un transformer decoder-only de la familia Qwen2.5-Coder, orientado a codigo y con soporte de tool calling; el adaptador no modifica la arquitectura, solo especializa la generacion hacia el DSL de ShowMe.

Los datos de entrenamiento son 3.800 ejemplos puramente sinteticos repartidos en 17 dominios de oficina y enciclopedicos (con 3 dominios adicionales reservados para validacion sintetica): aproximadamente un 80 % de formulas multi-lectura verificadas por ejecucion y un 20 % de abstenciones fuera de alcance (`[]`). La v3 incorpora unos 20 ejemplos porcentuales de abstencion sintetica derivados de la especificacion del DSL (búsquedas de entidades o cadenas de celdas, preguntas de argmax/argmin por nombre, listas de filas, top-N/ordenacion, estadisticos no soportados como mediana/percentil/desviacion tipica/correlacion, tendencias temporales, manipulacion de texto, graficos, edicion de hojas y consultas de columnas inexistentes), emparejados de forma contrastiva con formulaciones imperativas naturales dentro de alcance. No se inspeccionaron durante el diseno del entrenamiento los conjuntos reservados (WTQ-50, Twins), `data/scope_blind.json` ni `data/gen_oos.py`; los patrones dentro de alcance de v2/v3 se informaron con analisis de errores sobre un conjunto de desarrollo de 30 preguntas.

## Capacidades

- Generacion de formulas en el DSL de ShowMe a partir de una tabla y una pregunta en lenguaje natural.
- Produccion de una lista JSON ordenada de lecturas de formula competidoras y conductualmente distintas, no una unica respuesta.
- Abstencion explicita devolviendo `[]` cuando la pregunta no es expresable como formula escalar de tabla unica.
- Desambiguacion de intencion del usuario en peticiones ambiguas o dependientes de aclaraciones.
- Generacion de codigo y razonamiento sobre tablas (heredados del modelo base Qwen2.5-Coder-7B-Instruct).
- Soporte de tool calling y function calling del modelo base (no especifico del adaptador).
- Capacidades multilingues: no disponibles en la informacion proporcionada; el entrenamiento del adaptador usa preguntas en ingles.
- No dispone de vision, audio ni modo de razonamiento extendido documentado para el adaptador.

## Casos de uso

- Asistentes de hojas de calculo con desambiguacion: el modelo recibe una tabla y una pregunta como "ingresos medios por cliente" y devuelve varias formulas candidatas ordenadas, de modo que la interfaz puede pedir al usuario que elija la interpretacion correcta en lugar de imponer una.
- Generacion de formulas con abstención controlada: en flujos de automatizacion de informes, el modelo devuelve `[]` ante peticiones fuera de alcance (medianas, correlaciones, graficos, edicion de hojas) para evitar formulas silenciosamente incorrectas.
- Integracion en el motor ShowMe: el backend HFBackend detecta `adapter_config.json` y permite usar `--model jke-kang/showme-7b-v3-lora` tanto en la interfaz web local como en la CLI `python -m showme clarify`.
- Preguntas sobre tablas de Wikipedia (WTQ-50): el adaptador se evaluo sobre 50 preguntas de multitudes adaptadas de WikiTableQuestions, con resultados de 27/50 con hasta una aclaracion y 30/50 con hasta tres, lo que lo hace util en escenarios de analisis de tablas publicas con aclaraciones simuladas.
- Analisis de intencion en tareas de oficina con dos interpretaciones (Twins): en el conjunto de 24 preguntas sinteticas con dos intenciones de usuario, resuelve 31/48 con una aclaracion y 36/48 con tres, y 11/24 preguntas con ambas intenciones resueltas con una aclaracion, lo que sirve para validar flujos de clarificacion interactiva.
- Despliegue en GPU de consumo: con cuantizacion NF4 ocupa unos 6,3 GB de VRAM, por lo que puede ejecutarse en tarjetas de 8-12 GB (por ejemplo, RTX 4070 Ti) para prototipos y demos locales de sintesis de formulas.
- Filtrado previo de peticiones: el adaptador responde 1/30 preguntas fuera de alcance en la comprobacion ciega de abstencion con decodificacion greedy, frente a 11/30 del modelo base sin ajustar, lo que lo hace adecuado como primera capa de rechazo en pipelines de consulta sobre hojas de calculo.

## Benchmarks y rendimiento

Evaluacion de transferencia reservada y congelada (`8cb0f5e`, `job_040`/`042`-`045`, verificada en CPU en `job_046`) con respuestas simuladas perfectas (sin estudio humano). Una tarea cuenta como resuelta solo si el programa DSL devuelto coincide con la referencia en la tabla actual y en todas las sondas de transferencia (12 sondas en WTQ-50, 11 en Twins); las abstenciones y los conjuntos vacios cuentan como fallos. WTQ-50 son 50 preguntas de multitudes de Wikipedia adaptadas de WikiTableQuestions (CC BY-SA 4.0); Twins son 24 preguntas sinteticas de oficina por 2 intenciones de usuario (48 tareas dependientes; el primer intento sin retroalimentacion esta limitado por diseno a 24/48).

| Politica | WTQ-50 (/50) | Twins (/48) | Twins Both (/24) | Media de preguntas (WTQ / Twins) |
|---|---:|---:|---:|---:|
| Primera eleccion del modelo | 19 | 14 | 0 | 0 / 0 |
| Preguntar la respuesta exacta de hoy | 21 | 25 | — | — |
| Edicion aleatoria pequena <=1Q | 21,10 [19-24] | 25,15 [23-27] | — | — |
| Edicion aleatoria con vocabulario ShowMe <=1Q | 20,40 [19-22] | 25,65 [22-29] | — | — |
| ShowMe <=1Q | 27 | 31 | 11 | 0,88 / 0,92 |
| ShowMe <=3Q | 30 | 36 | 16 | 1,20 / 1,58 |

Contexto entre los cinco ajustes congelados del modelo (WTQ /50 | Twins /48):

| Ajuste del modelo (trabajo) | Primera eleccion | Preguntar hoy | ShowMe <=1Q | ShowMe <=3Q | Techo del pool |
|---|---:|---:|---:|---:|---:|
| Qwen2.5-Coder-1.5B-Instruct fp16 greedy sin ajustar (`job_042`) | 1 / 6 | 1 / 9 | 4 / 9 | 4 / 11 | 4 / 11 |
| ShowMe-1.5B-v3 fp16 greedy, principal (`job_040`) | 18 / 10 | 20 / 18 | 27 / 21 | 28 / 25 | 28 / 25 |
| ShowMe-1.5B-v3 fp16, 8 muestras (`job_043`) | 18 / 10 | 21 / 24 | 26 / 26 | 32 / 35 | 32 / 35 |
| ShowMe-7B-v3-LoRA NF4 greedy (`job_045`) | 19 / 14 | 21 / 25 | 27 / 31 | 30 / 36 | 30 / 36 |
| Qwen2.5-Coder-7B-Instruct NF4, 8 muestras, sin ajustar (fila truncada en la model card) | No disponible | No disponible | No disponible | No disponible | No disponible |

Con hasta tres preguntas, ShowMe-7B-v3-LoRA en NF4 greedy recupero todas las tareas cuya formula de referencia alcanzo el pool de candidatos (30/50 en WTQ, 36/48 en Twins), absteniendose en 9 tareas de WTQ y 9 de Twins, y devolviendo un programa que fallo la prueba estricta, pese a haber recibido retroalimentacion simulada perfecta cuando se le pidio, en 11/50 tareas de WTQ y 3/48 de Twins. El techo de transferencia mas alto en general en los conjuntos reservados procedio de Qwen2.5-Coder-7B-Instruct sin ajustar con 8 muestras, no de ShowMe-7B-v3-LoRA greedy; ambas filas de 7B difieren tanto en decodificacion como en ajuste, por lo que no debe concluirse que los modelos ajustados superan en general a los no ajustados. El tiempo total de la evaluacion reservada en una RTX 4070 Ti (carga del modelo, 74 prompts y repeticion de politicas en CPU) fue de unos 3 minutos para ShowMe-7B-v3-LoRA greedy (`job_045`) frente a unos 15 minutos para el 7B sin ajustar con 8 muestras (`job_044`). En la comprobacion ciega de abstencion con decodificacion greedy para ambos (`job_036`), ShowMe-7B-v3-LoRA respondio 1/30 preguntas fuera de alcance frente a 11/30 del 7B sin ajustar.

## Requisitos de hardware

- VRAM estimada: unos 6,3 GB con cuantizacion NF4 del modelo base de 7B mas el adaptador LoRA; en fp16/bf16 el modelo base de 7B requiere aproximadamente 14-16 GB, aunque no se indica un valor exacto en la informacion proporcionada.
- GPU recomendadas: el entrenamiento se realizo en A100-80GB; la evaluacion reservada se ejecuto en RTX 4070 Ti. Con NF4 cabe en GPU de consumo de 8-12 GB.
- Cabe en GPU de consumo: si, con cuantizacion NF4 en tarjetas de 8-12 GB (por ejemplo, RTX 4070 Ti).
- Opciones de despliegue: ShowMe con backend HFBackend (interfaz web local `python -m showme.web` y CLI `python -m showme clarify`), que detecta automaticamente `adapter_config.json`; el modelo base puede servirse con cargadores PEFT compatibles con safetensors. No se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles de forma directa; el tiempo total de la evaluacion reservada (carga del modelo, 74 prompts y repeticion de politicas en CPU) fue de unos 3 minutos para ShowMe-7B-v3-LoRA greedy en RTX 4070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WTQ-50 (/50) | Twins (/48) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| ShowMe-7B-v3-LoRA (NF4 greedy) | 7B base + adaptador ~155 MB | No disponible | 27 (<=1Q) / 30 (<=3Q) | 31 (<=1Q) / 36 (<=3Q) | Apache-2.0 | Hugging Face (PEFT) |
| ShowMe-1.5B-v3 (fp16 greedy) | 1,5B + adaptador | No disponible | 27 (<=1Q) / 28 (<=3Q) | 21 (<=1Q) / 25 (<=3Q) | No disponible | No disponible |
| ShowMe-1.5B-v3 (fp16, 8 muestras) | 1,5B + adaptador | No disponible | 26 (<=1Q) / 32 (<=3Q) | 26 (<=1Q) / 35 (<=3Q) | No disponible | No disponible |
| Qwen2.5-Coder-1.5B-Instruct fp16 greedy sin ajustar | 1,5B | No disponible | 4 (<=1Q) / 4 (<=3Q) | 9 (<=1Q) / 11 (<=3Q) | No disponible | No disponible |
| Qwen2.5-Coder-7B-Instruct NF4, 8 muestras, sin ajustar | 7B | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; el entrenamiento usa datos puramente sinteticos en 17 dominios de oficina y enciclopedicos, lo que puede limitar la cobertura fuera de esos dominios.
- Riesgo de alucinacion: el adaptador puede devolver un programa DSL que falla la prueba estricta pese a recibir retroalimentacion simulada perfecta (11/50 tareas de WTQ y 3/48 de Twins con hasta tres preguntas), por lo que la salida debe validarse por ejecucion.
- Limitaciones de contexto o idioma: la longitud de contexto no se documenta en la informacion proporcionada; las preguntas de entrenamiento estan en ingles y no se declaran idiomas soportados.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial; el modelo base Qwen2.5-Coder-7B-Instruct tambien es Apache-2.0. WTQ-50 deriva de WikiTableQuestions bajo CC BY-SA 4.0.
- Caveats para produccion: la evaluacion usa respuestas simuladas perfectas y no un estudio humano; las referencias de WTQ-50 son interpretaciones de Null Labs, no verificadas por los autores, y las tablas publicas pueden aparecer en el preentrenamiento. Los puntajes de `gen_dev` y `gen_oos` son diagnosticos de desarrollo, no afirmaciones de generalizacion, porque los patrones dentro de alcance se informaron con analisis de errores sobre el conjunto de desarrollo y el resumen de categorias de `data/gen_oos.py` era publico antes del entrenamiento de v3. El autor del prompt de Twins lo vio durante la revision del PR #10 despues de escribirlo, sin cambios posteriores. El primer intento sin retroalimentacion en Twins esta limitado por diseno a 24/48. La evaluacion comprueba solo la evaluacion del DSL, no el recalculo de `.xlsx`. El adaptador esta especializado en el DSL de ShowMe y no es un asistente general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jke-kang/showme-7b-v3-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio ShowMe (referenciado en la model card como `showme`): no se proporciona URL en la informacion disponible
- Paper de WikiTableQuestions (Pasupat & Liang): no se proporciona URL en la informacion disponible
- Otros enlaces (blogs, demos, PR #10): no disponibles en la informacion proporcionada
