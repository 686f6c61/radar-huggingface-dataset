# ankitpokhrel/nanoSQL-Coder-1.5B-RL

## Resumen

nanoSQL-Coder-1.5B-RL es un adaptador LoRA para Qwen2.5-Coder-1.5B especializado en text-to-SQL: recibe un esquema de base de datos y una pregunta en ingles, y devuelve una consulta SQL ejecutable. Lo desarrolla ankitpokhrel como modelo final del proyecto educativo nanoSQL, en el que se construye un sistema text-to-SQL paper a paper. El resultado es un modelo compacto (1.54B parametros en el base, 18.5M parametros entrenables en el adaptador) con licencia Apache 2.0.

El interes practico esta en su tamano y su metodo de entrenamiento: primero un ajuste supervisado sobre Spider y una base de datos de juguete, y despues una fase de refuerzo con GRPO que optimiza la exactitud de ejecucion (que la consulta devuelva las mismas filas que la referencia) en lugar de la coincidencia literal de texto. Con ello alcanza un 69.0% de exactitud de ejecucion en Spider test con una sola consulta y un 70.9% con votacion sobre 8 muestras, con un coste de inferencia muy bajo.

El modelo esta pensado como componente de un pipeline mayor: el repositorio nanoSQL lee el esquema de SQLite, Postgres o MySQL, ejecuta las consultas en modo solo lectura, traduce el SQL al dialecto del motor y puede aplicar votacion. No es un modelo de proposito general: su alcance es la generacion de SQL sobre esquemas de estilo Spider, en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B) con adaptador LoRA |
| Parametros totales | 1.54B en el modelo base; adaptador de 18.5M parametros entrenables (1.2% del base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-Coder-1.5B) |
| Tipos de cuantizacion | no disponible; el ejemplo de uso carga el base en float32 y fusiona el adaptador con merge_and_unload |
| Idiomas soportados | ingles (preguntas y esquemas en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 74 MB); requiere el base Qwen/Qwen2.5-Coder-1.5B |
| Configuracion LoRA | rango 16, alpha 32, aplicado a todas las proyecciones de atencion y MLP |
| Tamano del repo | 0.1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 insertado en todas las proyecciones de atencion y MLP de Qwen2.5-Coder-1.5B, un transformer decoder-only de 1.54B parametros. El adaptador tiene 18.5M parametros entrenables y ocupa 74 MB. En inferencia se fusiona con el base mediante `merge_and_unload`, de modo que no anade latencia respecto al modelo original.

El entrenamiento tiene dos fases. La primera es un ajuste supervisado con perdida de siguiente token calculada solo sobre el SQL, usando el conjunto de entrenamiento de Spider (8.656 preguntas sobre 146 bases de datos) mas un numero equivalente de preguntas sobre una base de datos de tienda de juguete. La segunda es una fase de refuerzo con GRPO (Shao et al., 2024) de 300 pasos: se generan 8 muestras por pregunta y se asigna recompensa 1 si la consulta devuelve las mismas filas que la referencia, con penalizacion KL respecto al modelo de la fase 1. Las preguntas cuya respuesta de referencia es vacia se excluyen del entrenamiento, porque una consulta vacia obtendria recompensa en ellas. Esta optimizacion directa sobre exactitud de ejecucion es la innovacion principal frente al ajuste supervisado clasico.

## Capacidades

- Generacion de SQL a partir de un esquema (tablas, columnas, claves foraneas) y una pregunta en lenguaje natural.
- Salida en SQL de estilo SQLite en una sola linea.
- Razonamiento sobre joins, agrupaciones y anidamiento, con rendimiento decreciente segun la dificultad de la consulta.
- Ejecucion con votacion: el pipeline puede generar 8 consultas adicionales, ejecutarlas y quedarse con el resultado mas frecuente.
- No soporta tool calling ni function calling segun la informacion disponible.
- No es un modelo de agentes ni de razonamiento multi-paso general.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Asistente de consultas sobre bases de datos internas: el modelo recibe el esquema de una base SQLite, Postgres o MySQL y la pregunta del usuario, y devuelve el SQL; el pipeline lo ejecuta en solo lectura, lo que permite ofrecer acceso a datos a perfiles no tecnicos sin escribir SQL.
- Generacion de SQL en herramientas de analitica de autoservicio: con 1.5B parametros puede desplegarse en una sola GPU consumer y responder en milisegundos, lo que lo hace adecuado para interfaces interactivas donde el usuario reformula la pregunta varias veces.
- Aceleracion de tareas de analista de datos: borradores de consultas para joins y agregaciones que el analista revisa antes de ejecutar, utiles en esquemas pequenos y bien documentados.
- Votacion sobre multiples muestras para aumentar la fiabilidad: cuando la respuesta es critica, generar 8 consultas y ejecutar todas para quedarse con el resultado mayoritario eleva la exactitud de ejecucion del 69.0% al 70.9% en Spider test.
- Base para investigacion en RL aplicado a text-to-SQL: el repositorio nanoSQL documenta el proceso completo (ajuste supervisado, GRPO, recompensa por ejecucion), lo que sirve como referencia reproducible para experimentar con tecnicas de refuerzo sobre modelos pequenos.
- Filtro previo en pipelines de datos: generar candidatos de consulta para validacion automatica contra el esquema antes de pasar a un modelo mayor, reduciendo coste en entornos con muchas peticiones.
- Educacion y prototipado: por su tamano y licencia Apache 2.0, es adecuado para demostraciones y entornos de aprendizaje donde no se justifica un modelo grande.

## Benchmarks y rendimiento

Exactitud de ejecucion: una consulta se considera correcta solo si devuelve las mismas filas que la consulta de referencia. La columna "voting" genera 8 consultas adicionales, las ejecuta y conserva el resultado con el que la mayoria coincide.

| Modelo | Spider test (una / voting) | Spider dev (una / voting) | 100 preguntas de tienda escritas a mano (una / voting) |
|---|---|---|---|
| Tras la fase 1 (solo ajuste supervisado) | 64.6 / 69.6 | 64.1 / 67.1 | 90 / 92 |
| nanoSQL-Coder-1.5B-RL (este modelo) | 69.0 / 70.9 | 67.9 / 70.3 | 85 / 86 |

Spider test (2.147 preguntas, 40 bases de datos) se uso una sola vez, solo para obtener estas cifras. Desglose por dificultad en Spider test con una sola respuesta: una tabla 86%, agrupacion 76%, un join 62%, varios joins o anidamiento 49%.

## Requisitos de hardware

- VRAM estimada: el base de 1.54B en float32 requiere aproximadamente 6 GB; en float16 unos 3 GB; en cuantizacion de 8 bits alrededor de 1.6 GB y en 4 bits alrededor de 1 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para float16 o float32; una RTX 4090, A100 o H100 no son necesarias para este tamano, pero permiten mayor throughput con lotes grandes.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, e incluso en GPUs integradas con cuantizacion agresiva.
- Opciones de despliegue: transformers con PEFT (flujo documentado por el autor), vLLM o TGI tras fusionar el adaptador con el base, y llama.cpp u Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; el tamano del modelo sugiere latencias de pocos milisegundos por consulta en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| nanoSQL-Coder-1.5B-RL | 1.54B base + 18.5M adaptador | no disponible | Text-to-SQL con ajuste supervisado y GRPO sobre Spider | Apache 2.0 |
| Qwen2.5-Coder-1.5B (base) | 1.54B | no disponible en esta ficha | Generacion de codigo general; sin entrenamiento especifico de text-to-SQL | Apache 2.0 |
| Modelos text-to-SQL de mayor tamano (por ejemplo, variantes de 7B o superiores) | 7B o mas | variable | Mayor capacidad en esquemas complejos, mayor coste de inferencia | variable |

La comparacion con alternativas concretas de la misma categoria no esta disponible en la informacion proporcionada. Frente a su base, la diferencia medible es la exactitud de ejecucion en Spider test (69.0% con una consulta), que el base sin ajuste no alcanza por no estar entrenado para esta tarea.

## Limitaciones y advertencias

- Acierta aproximadamente 7 de cada 10 preguntas en una base de datos que no ha visto; conviene revisar el SQL antes de fiarse del resultado.
- Entrenado con preguntas en ingles y esquemas de estilo Spider; los esquemas largos o desordenados y las consultas anidadas son su punto debil (49% en preguntas con varios joins o anidamiento).
- El rendimiento cae en el conjunto de tienda escrito a mano tras la fase de refuerzo (del 90% al 85% con una consulta), lo que sugiere un cierto sobreajuste a la distribucion de Spider.
- Riesgo de alucinacion: puede generar columnas o tablas inexistentes, por lo que la salida debe tratarse como no fiable y ejecutarse en modo solo lectura, como hace la aplicacion de referencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-Coder-1.5B, tambien Apache 2.0.
- No soporta tool calling ni razonamiento multi-paso general; no debe usarse como sustituto de un modelo de proposito general.
- Solo ingles: las preguntas en castellano no estan cubiertas por el entrenamiento.
- El adaptador requiere cargar el modelo base; no es un modelo autonomo en un unico repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ankitpokhrel/nanoSQL-Coder-1.5B-RL
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Repositorio del proyecto nanoSQL: https://github.com/ankitpokhrel08/nanoSQL
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ankitpokhrel/nanoSQL
- Dataset de entrenamiento: https://huggingface.co/datasets/ankitpokhrel/nanoSQL-data
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Paper de GRPO (Shao et al., 2024): https://arxiv.org/abs/2402.03300
