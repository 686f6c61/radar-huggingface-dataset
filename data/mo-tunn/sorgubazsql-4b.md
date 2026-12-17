# mo-tunn/SorgubazSQL-4B

## Resumen

SorgubazSQL-4B es un adaptador LoRA de generacion de SQL para turco, publicado por el usuario mo-tunn sobre el modelo base Qwen/Qwen3.5-4B. Su tarea concreta es text-to-SQL sobre SQLite: recibe una pregunta en lenguaje natural en turco junto con el esquema de la base de datos y devuelve una unica consulta SQL encerrada en etiquetas `<sql> ... </sql>`, lista para ejecutarse.

El modelo se entrena en tres fases sobre el conjunto TURSpider (text-to-SQL en turco) y BIRDTurk: un SFT inicial de 8.604 ejemplos, una fase de RL con GRPO usando como recompensa la ejecucion real de la consulta en SQLite, y un SFT final mixto. El adaptador resultante ocupa 0,1 GB y requiere el modelo base Qwen3.5-4B congelado en 4-bit NF4.

Su relevancia radica en que un adaptador de 4B parametros con 21,2 M de parametros entrenables alcanza un 62,48 % de Strict Execution Accuracy en TURSpider dev (checkpoint GRPO 2.151), por encima de modelos mucho mayores como gpt-oss-120b (61,70 %) y de especialistas como XiYanSQL-QwenCoder-7B (58,61 %), segun las comparativas publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida sobre Qwen3.5-4B: 8 repeticiones de un bloque con 3 Gated DeltaNet + 1 Full Attention, 32 bloques en total, MLP en cada bloque |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3.5-4B tiene ~4B. El adaptador LoRA tiene 21.233.664 parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base congelada en 4-bit NF4 con double quantization durante el entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Turco (tr) |
| Licencia | No disponible |
| Formato de pesos | Adaptador PEFT (safetensors) sobre el modelo base Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, cuya pila de lenguaje repite ocho veces la secuencia de tres bloques Gated DeltaNet mas un bloque de Full Attention, con 32 bloques en total y un MLP por bloque. Los pesos base se mantienen congelados en 4-bit NF4 con double quantization. El LoRA se inserta en `q_proj`, `k_proj`, `v_proj` y `o_proj` de los ocho bloques de Full Attention, y en `gate_proj`, `up_proj` y `down_proj` del MLP de los 32 bloques: 128 proyecciones en total, con rank 16, alpha 32 y dropout 0,05, sumando 21.233.664 parametros entrenables.

El entrenamiento consta de tres etapas ejecutadas en 2 x NVIDIA Tesla T4 (Kaggle Notebook), con un tiempo total registrado de 40 h 15 min 37 s. La primera es un SFT sobre 8.604 ejemplos filtrados de TURSpider (2.151 pasos de optimizador, 3 h 07 min). La segunda es GRPO con cuatro candidatos SQL por pregunta, recompensa basada en la ejecucion en SQLite y coincidencia de resultado con la consulta de referencia (2.151 pasos, 35 h 22 min; se generaron 34.416 candidatos SQL). La tercera es un SFT mixto final de 1.600 ejemplos de TURSpider mas 1.600 de BIRDTurk (800 pasos, 1 h 46 min), partiendo del checkpoint GRPO 2.151.

## Capacidades

- Generacion de consultas SQLite a partir de pregunta en turco y esquema de base de datos.
- Salida estructurada en una unica consulta encerrada en etiquetas `<sql> ... </sql>`.
- Razonamiento sobre esquemas: identifica tablas y columnas relevantes a partir del esquema proporcionado.
- Aprendizaje por refuerzo con recompensa ejecutable (GRPO sobre SQLite), orientado a consultas que se ejecutan y devuelven el resultado correcto.
- Capacidad multilingue limitada al turco; no se declaran otros idiomas.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Consultas de negocio en lenguaje natural: un usuario sin conocimientos de SQL pregunta en turco ("cuantos pedidos hay por ciudad") y el modelo genera la consulta SQLite ejecutable sobre el esquema de su base de datos, con inferencia local sin API externa.
- Analitica interna autoservicio: integrado en una herramienta de BI, permite a empleados no tecnicos obtener datos sin escribir SQL, manteniendo el esquema y las preguntas dentro del entorno de la organizacion.
- Privacidad de datos: al ejecutarse en local con pesos descargados, el esquema y las preguntas no salen a un proveedor de LLM, lo que encaja en entornos regulados.
- Generacion de consultas en pipelines de datos: el adaptador puede servir como paso previo a la ejecucion de consultas sobre SQLite en procesos ETL o de validacion, con la salida acotada por etiquetas `<sql>`.
- Asistentes para desarrolladores: autocompletar o traducir requisitos funcionales en turco a SQL durante el desarrollo de aplicaciones con SQLite.
- Evaluacion y benchmarking de text-to-SQL en turco: el adaptador sirve como referencia reproducible para comparar con modelos generales o especializados sobre TURSpider dev.
- Demo interactiva: el autor publica un Space en Hugging Face ZeroGPU donde se introduce una pregunta en turco y se ve el SQL generado y su resultado de ejecucion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre TURSpider dev (1.034 preguntas, 20 bases de datos). La columna Sorgubaz corresponde al checkpoint GRPO 2.151 (%62,48 Strict EX); el adaptador final Karma SFT publicado en el repositorio obtiene %61,61.

| Modelo | Strict EX | Correctas / total | SQL ejecutable | Ejecucion |
|---|---:|---:|---:|---|
| Claude Sonnet 5 | 67,21 % | 695/1.034 | 99,52 % | Kaggle Model Proxy |
| Gemini 3.6 Flash | 63,25 % | 654/1.034 | 80,17 % | Kaggle Model Proxy |
| Sorgubaz SQL 4B · GRPO 2.151 | 62,48 % | 646/1.034 | 96,71 % | Pesos locales · Kaggle GPU |
| gpt-oss-120b | 61,70 % | 638/1.034 | 98,65 % | Kaggle Model Proxy |
| GPT-4 | 57,45 % | 594/1.034 | 90,04 % | Repuntuacion de archivo SQL |
| GPT-3.5 Turbo | 56,19 % | 581/1.034 | 95,65 % | Repuntuacion de archivo SQL |

| Modelo | Strict EX | Correctas / total | SQL ejecutable | Ejecucion |
|---|---:|---:|---:|---|
| Sorgubaz SQL 4B · GRPO 2.151 | 62,48 % | 646/1.034 | 96,71 % | Pesos locales · Kaggle GPU |
| XiYanSQL-QwenCoder-7B-2504 | 58,61 % | 606/1.034 | 89,94 % | NF4 · Kaggle GPU |
| Hati Glint SQL 9B v1 | 58,03 % | 600/1.034 | 92,84 % | NF4 · Kaggle GPU |
| TurkcellSQL | 47,68 % | 493/1.034 | 69,15 % | Repuntuacion de archivo SQL |
| SambaLingoSQL | 23,21 % | 240/1.034 | 53,48 % | Repuntuacion de archivo SQL |
| TrendyolSQL | 20,89 % | 216/1.034 | 29,59 % | Repuntuacion de archivo SQL |
| Bilge-9B-base · Pilot | 16,00 % | 24/150 | 60,67 % | llama.cpp · Kaggle CPU |

Strict EX por dificultad (etiquetas originales de TURSpider):

| Modelo | Easy | Medium | Hard | Extra |
|---|---:|---:|---:|---:|
| Sorgubaz SQL 4B · GRPO 2.151 | 82,26 % | 65,70 % | 50,57 % | 36,75 % |
| Claude Sonnet 5 | 83,47 % | 67,49 % | 64,94 % | 44,58 % |
| Gemini 3.5 Flash-Lite | 82,66 % | 66,82 % | 57,47 % | 50,60 % |
| gpt-oss-120b | 79,44 % | 59,42 % | 59,77 % | 43,37 % |
| XiYanSQL-QwenCoder-7B-2504 | 77,42 % | 61,21 % | 48,28 % | 34,34 % |
| Hati Glint SQL 9B v1 | 77,02 % | 60,99 % | 48,28 % | 31,93 % |
| Bilge-9B-base · Pilot | 36,11 % (13/36) | 9,23 % (6/65) | 16,00 % (4/25) | 4,17 % (1/24) |

Alcance de la comparacion segun el autor: presupuesto de generacion de 512 tokens para Sorgubaz y 1.024 tokens nuevos para los modelos de API externa, XiYanSQL y Hati. Las filas de archivo son SQL de los autores de TURSpider repuntuados con el evaluador del proyecto. El piloto de Bilge cubre 150 preguntas. Los resultados corresponden a ejecuciones observadas en el conjunto de desarrollo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador ocupa 0,1 GB y el modelo base Qwen3.5-4B congelado en 4-bit NF4 (como en el entrenamiento) cabria en torno a 3-4 GB de VRAM, aunque el autor no publica cifras de inferencia.
- GPU recomendadas: el entrenamiento se realizo en 2 x NVIDIA Tesla T4; el autor evaluo en Kaggle GPU con pesos locales.
- GPU de consumo: no se documenta; por tamano del base (4B) y cuantizacion 4-bit es plausible en GPUs de consumo con 8-12 GB, pero no hay dato publicado.
- Despliegue: el adaptador es PEFT sobre Qwen3.5-4B; el autor menciona llama.cpp para Bilge en la comparativa, pero no especifica el runtime usado para Sorgubaz. Opciones compatibles no detalladas.
- Latencia y throughput: no disponibles. Se conoce el presupuesto de generacion usado en la evaluacion (512 tokens nuevos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Strict EX (TURSpider dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sorgubaz SQL 4B · GRPO 2.151 | ~4B (base) + 21,2 M adaptador | No disponible | 62,48 % | No disponible | Hugging Face (adaptador PEFT) |
| XiYanSQL-QwenCoder-7B-2504 | 7B | No disponible | 58,61 % | No disponible | Especialista text-to-SQL |
| Hati Glint SQL 9B v1 | 9B | No disponible | 58,03 % | No disponible | Especialista text-to-SQL |
| TurkcellSQL | No disponible | No disponible | 47,68 % | No disponible | Especialista turco |
| gpt-oss-120b | 120B | No disponible | 61,70 % | No disponible | Modelo general de API/proxy |

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente para turco y SQLite; no se declara soporte para otros idiomas ni otros dialectos SQL.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial.
- La salida se limita a una unica consulta SQL encerrada en etiquetas `<sql> ... </sql>`; no se documenta manejo de consultas multiples ni de esquemas muy grandes.
- El resultado publicado en el repositorio (Karma SFT, 61,61 % Strict EX) es ligeramente inferior al del checkpoint GRPO 2.151 mostrado en las tablas (62,48 %); conviene tener en cuenta esa diferencia al reproducir cifras.
- Las comparativas proceden de ejecuciones del autor en el conjunto de desarrollo, con presupuestos de generacion distintos entre modelos (512 frente a 1.024 tokens), lo que puede afectar la comparabilidad.
- Riesgo de alucinacion de tablas o columnas no presentes en el esquema; no se documentan mecanismos de validacion adicionales.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera de TURSpider y BIRDTurk.
- El rendimiento en dificultad Extra cae al 36,75 % Strict EX, por debajo de Claude Sonnet 5 (44,58 %) y Gemini 3.5 Flash-Lite (50,60 %).

## Enlaces

- Hugging Face: https://huggingface.co/mo-tunn/SorgubazSQL-4B
- Demo Space: https://huggingface.co/spaces/mo-tunn/sorgubazsql-demo
- Resultados y archivo de TURSpider: https://github.com/alibugra/TURSpider#results
- Dataset BIRDTurk: https://huggingface.co/datasets/metunlp/birdturk
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
