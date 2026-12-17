# Fork1024/Qwen2.5-3B-Instruct-Spider-GSPO-LoRA

## Resumen

Qwen2.5-3B-Instruct-Spider-GSPO-LoRA es un repositorio de adaptadores LoRA publicados por el usuario Fork1024 sobre el modelo base Qwen2.5-3B-Instruct de Alibaba Qwen. Contiene dos adaptadores (r=32, aplicados a todas las capas lineales) especializados en generacion de consultas SQLite a partir de esquema y pregunta en lenguaje natural, entrenados sobre el conjunto de datos Spider mediante tecnicas de aprendizaje por refuerzo con verificacion por ejecucion (RLVR). La particularidad del proyecto es que implementa desde cero, sin TRL, dos objetivos de politica de gradiente distintos: GRPO y GSPO, con el mismo presupuesto de datos, recompensa, hiperparametros y semilla.

El modelo resuelve el problema de text-to-SQL en dominios no vistos durante el entrenamiento: la recompensa proviene de ejecutar la consulta generada contra la base de datos y comparar el resultado con la consulta gold, sin usar la SQL gold como objetivo supervisado. Ambos adaptadores mejoran la precision de ejecucion del modelo base en unos 18 puntos porcentuales sobre un subconjunto fijo de 200 preguntas del conjunto de desarrollo de Spider (de 0,480 a 0,660-0,665).

Es relevante porque documenta de forma reproducible una comparativa controlada entre GRPO y GSPO en una tarea con verificador ejecutable, mostrando que GSPO alcanza la misma precision que GRPO con respuestas mas cortas y un entrenamiento aproximadamente un 35 % mas rapido en una unica GPU T4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptadores LoRA (r=32, alpha=64, todas las capas lineales) |
| Parametros totales | 3B en el modelo base; tamano del repo de adaptadores 0,5 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita en la model card; los prompts de entrenamiento se filtraron a <= 1024 tokens |
| Tipos de cuantizacion | No disponible (adaptadores en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | qwen-research (Qwen RESEARCH LICENSE AGREEMENT, no comercial) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA en subcarpetas GSPO_SQLite/ y GRPO_SQLite/) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. Los adaptadores tienen rango 32 y alpha 64 y se aplican a todas las capas lineales. El entrenamiento se realizo sobre Spider (train_spider.json), conservando 6.075 de 7.000 preguntas tras filtrar aquellas cuya consulta gold no se ejecuta o no devuelve filas, y con prompts de hasta 1024 tokens. La evaluacion se hizo sobre dev.json (985 de 1.034 preguntas conservadas), usando un subconjunto fijo y barajado de 200 preguntas.

La recompensa es puramente por ejecucion: 1,0 si las filas devueltas coinciden con las de la consulta gold (sensible al orden solo si la gold incluye ORDER BY), 0,1 si la consulta se ejecuta pero es incorrecta, 0 si hay error, y un bonus de +0,2 por el formato con etiquetas think y sql. Las ventajas se normalizan por grupo (recompensa menos media del grupo, dividido por la desviacion tipica) y se descartan los grupos donde las 8 respuestas obtienen la misma recompensa. Se aplica una penalizacion KL con estimador k3 hacia el modelo base con beta = 0,03.

La configuracion compartida es: 4 preguntas x 8 muestras por paso, 4 pasos de optimizador por lote, 500 pasos, LR 1e-5, AdamW (beta = 0,9 y 0,99), grad clip 1,0, muestreo puro con temperatura 1,0, maximo 256 tokens nuevos, fp16 con GradScaler, en una Kaggle T4. La diferencia entre adaptadores esta en el objetivo: GRPO usa una ratio a nivel de token pi_theta/pi_old, con clipping por token en [0,8, 1,28] y promedio sobre la respuesta; GSPO usa una ratio a nivel de secuencia, exp(media de los log-ratios por token), con un unico clipping en [1 - 3e-4, 1 + 4e-4] segun los valores del articulo de GSPO.

## Capacidades

- Generacion de consultas SQLite a partir de un esquema (CREATE TABLE) y una pregunta en lenguaje natural.
- Razonamiento breve opcional dentro de un bloque con etiquetas think antes de emitir la consulta (el adaptador GRPO aprendio este formato; el adaptador GSPO no lo adopta).
- Salida estructurada: la consulta se emite dentro de un bloque con etiquetas sql, sin texto posterior.
- Generalizacion a esquemas de bases de datos no vistas durante el entrenamiento (evaluacion en dev de Spider).
- Aprendizaje por refuerzo con verificador ejecutable (RLVR) como metodologia: el adaptador esta especializado en una unica tarea, no es un modelo de proposito general.
- Capacidades heredadas del modelo base Qwen2.5-3B-Instruct (generacion de texto, instrucciones, codigo), aunque el ajuste LoRA puede degradar el comportamiento fuera de la tarea text-to-SQL.
- No hay soporte documentado de tool calling, agentes, vision ni audio en este adaptador.

## Casos de uso

- Asistentes de consulta sobre bases de datos SQLite: el adaptador traduce preguntas en lenguaje natural a SQL ejecutable dado un esquema, con una precision de ejecucion del 66 % en dominios no vistos del conjunto de desarrollo de Spider.
- Automatizacion de informes internos: integrado en un pipeline que recibe el esquema de una base de datos y una pregunta de negocio, el modelo genera la consulta que se ejecuta contra la base para producir el informe, con un coste de inferencia bajo por el tamano de 3B.
- Prototipado de interfaces de analitica conversacional: el modelo puede servir de backend para un chat que permita a usuarios no tecnicos consultar bases de datos sin escribir SQL, usando el esquema como contexto en cada peticion.
- Investigacion en aprendizaje por refuerzo: los dos adaptadores y el codigo de entrenamiento permiten reproducir la comparativa GRPO frente a GSPO en una tarea con verificador ejecutable, util para estudiar el efecto del formato y del nivel de clipping en el comportamiento de la politica.
- Evaluacion de tecnicas de RLVR: el repositorio documenta curvas de entrenamiento, recompensas y precision en pasos intermedios, lo que sirve como referencia para calibrar hiperparametros en otros dominios con recompensa verificable.
- Generacion de consultas en entornos educativos: el modelo puede utilizarse para proponer consultas SQLite a partir de enunciados y esquemas de ejemplo, con la salida estructurada en etiquetas sql facilitando la extraccion automatica.
- Base para ajuste adicional en dominios propios: al ser un adaptador LoRA sobre Qwen2.5-3B-Instruct, se puede combinar o continuar el ajuste con datos de un esquema concreto, partiendo de un modelo ya entrenado en la tarea text-to-SQL.

## Benchmarks y rendimiento

Precision de ejecucion con decodificacion greedy sobre un subconjunto fijo de 200 preguntas del conjunto de desarrollo de Spider (bases de datos no vistas en entrenamiento):

| Modelo | Paso 100 | Paso 200 | Paso 300 | Paso 400 | Paso 500 (final) |
|---|---|---|---|---|---|
| Qwen2.5-3B-Instruct (base) | - | - | - | - | 0,480 |
| + adaptador GSPO | 0,640 | 0,635 | 0,635 | 0,655 | 0,660 (+18,0 pts) |
| + adaptador GRPO | 0,590 | 0,660 | 0,675 | 0,670 | 0,665 (+18,5 pts) |

Comparativa de comportamiento entre algoritmos:

| Metrica | GSPO | GRPO |
|---|---|---|
| Precision final en dev | 0,660 | 0,665 |
| Longitud de respuesta | ~34 tokens durante todo el entrenamiento | ~35 a ~100 tokens (pasos 30-60) |
| Uso del bloque con etiquetas think | No | Si |
| Tiempo de entrenamiento (500 pasos, una T4) | 6,7 h | 10,4 h |

La diferencia de 0,5 puntos entre adaptadores esta dentro del error estandar de +-3,5 puntos de una evaluacion de 200 preguntas, por lo que el autor los considera empatados en precision. El adaptador GRPO aprendio el formato con etiquetas think y sql entre los pasos 30 y 60; aproximadamente +0,22 de su incremento de recompensa de entrenamiento corresponde al bonus de formato de +0,2, y sus respuestas triplicaron su longitud sin mejorar la precision en dev. El adaptador GSPO mantuvo respuestas cortas y entreno un 35 % mas rapido.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 3B parametros; en fp16 requiere aproximadamente 6-7 GB de VRAM para los pesos, mas la memoria de la cache KV segun la longitud de contexto. Los adaptadores LoRA anaden una cantidad marginal (el repo completo ocupa 0,5 GB).
- GPU recomendadas: el entrenamiento se realizo en una unica Kaggle T4 (16 GB), lo que indica que el ajuste LoRA cabe en GPU de gama media. Para inferencia son suficientes GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090; en entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM en fp16 o 4-5 GB con cuantizacion de 4 bits del modelo base.
- Opciones de despliegue: carga mediante transformers y peft (con el parametro subfolder para seleccionar GSPO_SQLite o GRPO_SQLite); el modelo base puede servirse con vLLM, TGI o llama.cpp/Ollama si se fusionan o convierten los adaptadores, aunque el autor solo documenta el uso con transformers y peft.
- Latencia y throughput: no disponibles de forma explicita; el entrenamiento completo de 500 pasos con 4 preguntas x 8 muestras por paso tardo 6,7 h (GSPO) y 10,4 h (GRPO) en una T4, lo que da una idea del coste computacional del ajuste, no de la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B-Instruct-Spider-GSPO-LoRA (GSPO) | 3B + LoRA r=32 | <= 1024 tokens en entrenamiento | Text-to-SQL con RLVR (GSPO) | qwen-research (no comercial) | Hugging Face |
| Qwen2.5-3B-Instruct-Spider-GSPO-LoRA (GRPO) | 3B + LoRA r=32 | <= 1024 tokens en entrenamiento | Text-to-SQL con RLVR (GRPO) | qwen-research (no comercial) | Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3B | No disponible en esta ficha | Modelo de proposito general | qwen-research (no comercial) | Hugging Face |
| Otros modelos text-to-SQL especializados | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base y a los dos adaptadores del mismo repositorio, ya que la informacion proporcionada no incluye resultados de otros modelos text-to-SQL sobre el mismo subconjunto de evaluacion.

## Limitaciones y advertencias

- Evaluado sobre un subconjunto de 200 preguntas del conjunto de desarrollo, no sobre el conjunto completo; el error estandar es de +-3,5 puntos, por lo que diferencias pequenas entre adaptadores no son significativas.
- Un unico seed por algoritmo, lo que limita la solidez estadistica de la comparativa GRPO frente a GSPO.
- El bonus de formato de +0,2 es grande en relacion con el bonus de ejecucion de 0,1 y condiciono el comportamiento de GRPO; los resultados pueden variar con otros pesos de recompensa.
- El adaptador esta especializado en SQLite y en el dominio de Spider; no se ha evaluado su comportamiento en otros dialectos SQL (PostgreSQL, MySQL) ni en esquemas fuera de la distribucion de Spider.
- Solo soporta ingles; no hay evaluacion multilingue.
- Licencia qwen-research (Qwen RESEARCH LICENSE AGREEMENT): uso no comercial. Cualquier uso en produccion comercial requiere revisar los terminos de la licencia del modelo base.
- El ajuste LoRA puede degradar capacidades generales del modelo base fuera de la tarea text-to-SQL; no se han publicado evaluaciones de regresion en tareas generales.
- El boton "Use this model" de Hugging Face espera un adaptador en la raiz del repositorio; es necesario cargar con el parametro subfolder (GSPO_SQLite o GRPO_SQLite).
- Riesgo de alucinacion de columnas o tablas inexistentes en el esquema; el entrenamiento con recompensa por ejecucion reduce pero no elimina este comportamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Fork1024/Qwen2.5-3B-Instruct-Spider-GSPO-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Codigo de entrenamiento (RL_From_Scratch, carpeta text2sql-GSPO-GRPO): https://github.com/Fork1024/RL_From_Scratch/tree/main/text2sql-GSPO-GRPO
- Dataset Spider en Hugging Face: https://huggingface.co/datasets/xlangai/spider
- Articulo de Spider: Yu et al., "Spider: A Large-Scale Human-Labeled Dataset for Complex and Cross-Domain Semantic Parsing and Text-to-SQL Task", EMNLP 2018 (referenciado en la model card; no se proporciona URL directa)
