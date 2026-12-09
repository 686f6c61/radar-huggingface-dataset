# Manish1806/spider-text-to-sql

## Resumen

`Manish1806/spider-text-to-sql` es un ajuste fino supervisado (SFT) del modelo Qwen2.5-Coder-1.5B-Instruct orientado a la tarea de text-to-SQL sobre SQLite. Lo desarrolla el usuario Manish1806 y se distribuye como adaptador LoRA (PEFT) junto con un archivo GGUF cuantizado a Q4_K_M que fusiona base y adaptador. Resuelve el problema de traducir una pregunta en ingles y un esquema de base de datos (sentencias `CREATE TABLE`) a una unica consulta SQLite valida.

El modelo parte de una arquitectura transformer decoder-only de 1.500 millones de parametros (1.543.714.304 reales en safetensors) con una ventana de contexto heredada de Qwen2.5. El ajuste se realizo con QLoRA en 4 bits NF4 sobre el split de entrenamiento de Spider 1.0, con 6.514 preguntas y rango de LoRA 16 sobre los modulos de atencion y MLP. Su relevancia actual radica en que demuestra que un modelo pequeno puede superar en +10,5 puntos de exactitud de ejecucion (EX) a su base en Spider dev, alcanzando 74,1% EX en fp16 y 72,0% con la cuantizacion Q4_K_M ejecutable en CPU.

La distribucion incluye tanto los pesos del adaptador (73,9 MB) como el GGUF fusionado (986 MB), lo que facilita el despliegue en entornos sin GPU. La licencia es CC BY-SA 4.0 para los archivos del repositorio, mientras que el modelo base conserva su licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-Coder-1.5B-Instruct; no especificada en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF publicado); adaptador en fp16/bf16 segun base; base entrenada en 4-bit NF4 |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 (archivos del repo); base Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF (Q4_K_M fusionado) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2.5-Coder, con 1.500 millones de parametros y atencion causal estandar. Sobre el se aplica un adaptador LoRA de rango 16 y alpha 32, sin dropout, sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se realizo con QLoRA (base en 4 bits NF4) en una Colab T4, calculando la perdida unicamente sobre los tokens de la respuesta (la consulta SQL dorada). El formato de cada ejemplo incluye el prompt de sistema, el esquema en `CREATE TABLE` y la pregunta, con la consulta normalizada (sin punto y coma final).

Los datos provienen del split `train_spider` de Spider 1.0, excluyendo unas 10 bases de datos reservadas para validacion, resultando en 6.514 preguntas. Spider dev (1.034 preguntas) se uso exclusivamente para la evaluacion final. No se emplearon salidas de modelos API (Gemini, Groq u otros) en el entrenamiento. Se documento tambien un intento de GRPO con recompensa basada en ejecucion sobre este checkpoint, que aporto +0,5 EX (IC 95% -0,2 a 1,2; McNemar p = 0,54), sin significacion estadistica, y que no se publico. DPO no se utilizo.

## Capacidades

- Generacion de consultas SQLite a partir de una pregunta en ingles y un esquema en `CREATE TABLE`.
- Salida estructurada: devuelve la consulta dentro de un bloque de codigo `sql`.
- Razonamiento sobre esquemas relacionales: identifica tablas, columnas y relaciones a partir de las sentencias DDL.
- Soporte de conversacion multi-turno mediante plantilla de chat (formato system/user).
- Capacidad base de generacion de codigo y texto heredada de Qwen2.5-Coder-1.5B-Instruct (no evaluada especificamente en esta ficha).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente de consultas para analistas de negocio: el modelo traduce preguntas en lenguaje natural a SQLite contra un esquema dado, permitiendo a usuarios no tecnicos obtener datos sin escribir SQL. Adecuado por su entrenamiento especifico en Spider y su tamano reducido.
- Integracion en herramientas de BI y notebooks: genera la consulta que luego se ejecuta contra la base de datos, con validacion previa por un humano o un comprobador de sintaxis.
- Despliegue en local sin GPU: el GGUF Q4_K_M corre en CPU con 2,14 GiB de memoria pico y 5,3 s de latencia mediana, lo que permite usarlo en portatiles para consultas ad hoc.
- Prototipado rapido de interfaces text-to-SQL: sirve como baseline para evaluar pipelines de generacion y ejecucion de SQL antes de escalar a modelos mayores.
- Educacion y formacion en SQL: el modelo muestra como se construye una consulta a partir de un esquema, util en entornos docentes con ejemplos controlados.
- Automatizacion de informes internos: dado un esquema fijo de SQLite, genera consultas recurrentes para extraer metricas y alimentar dashboards.
- Evaluacion comparativa de metodos de ajuste: el repositorio documenta SFT y un intento de GRPO, por lo que sirve como referencia reproducible para estudiar tecnicas de alineacion en text-to-SQL.

## Benchmarks y rendimiento

Resultados sobre Spider dev (1.034 preguntas), decodificacion greedy, EX = exactitud de ejecucion oficial single-database, EM = exact-set match oficial.

| Sistema | EX | IC 95% EX | EM |
|---|---:|---|---:|
| Base zero-shot (HF fp16) | 63,5 | 54,9–72,6 | 36,2 |
| Adaptador (HF fp16) | 74,1 | 65,9–83,2 | 68,8 |
| Fine-tune GGUF F16 | 74,0 | 65,6–83,2 | 68,7 |
| Fine-tune GGUF Q4_K_M | 72,0 | 63,5–81,6 | 66,6 |

- SFT frente a base: +10,5 EX (IC 95% 6,9–14,7; McNemar p < 0,0001), significativo tras correccion de Holm.
- Q4_K_M frente a F16: -1,9 EX (McNemar p = 0,017), no significativo tras correccion de Holm.
- Q4_K_M en CPU (Intel Core Ultra 5 125H, 15,4 GiB RAM, sin GPU, llama-cpp-python 0.3.36): latencia mediana 5,30 s, p90 10,33 s, 17,9 tokens/s de decodificacion, memoria pico 2,14 GiB; las 1.034 salidas fueron SQL valido.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica 4–6 GB.
- VRAM estimada con cuantizacion Q4_K_M: alrededor de 1 GB de pesos; el autor reporta 2,14 GiB de memoria pico en CPU.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) para fp16; A100/H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6 GB o mas; tambien en CPU sin GPU.
- Opciones de despliegue: Transformers + PEFT (adaptador), llama.cpp / llama-cpp-python (GGUF), y potencialmente Ollama o vLLM para el modelo fusionado (no documentado por el autor).
- Latencia y throughput: en CPU, 5,30 s mediana y 17,9 tokens/s con Q4_K_M; no se publican cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EX en Spider dev | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este modelo (SFT QLoRA) | 1,5B | No disponible | 74,1 (fp16) / 72,0 (Q4_K_M) | CC BY-SA 4.0 | Hugging Face (adaptador + GGUF) |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | No disponible | 63,5 | Apache-2.0 | Hugging Face |
| Alternativas text-to-SQL de 1–2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados de otros modelos text-to-SQL comparables; la unica comparacion documentada es contra el modelo base.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles y sobre SQLite; el rendimiento en otros dialectos (PostgreSQL, MySQL) o en otros idiomas no esta evaluado.
- Especializado en Spider 1.0; puede degradarse en esquemas grandes, consultas anidadas complejas o dominios fuera de la distribucion de entrenamiento.
- Riesgo de alucinacion: puede generar columnas o tablas inexistentes, o consultas sintacticamente validas pero semanticamente incorrectas; se recomienda validacion y ejecucion controlada.
- La metrica EX reportada es single-database sobre las bases originales, no Test Suite accuracy; la comparacion con otros trabajos debe hacerse con cautela.
- Licencia CC BY-SA 4.0 en los archivos del repositorio: impone atribucion y compartir igual, lo que puede condicionar el uso comercial; el modelo base es Apache-2.0.
- El repositorio del proyecto enlazado (GitHub) estaba privado en el momento de la publicacion, por lo que los scripts de evaluacion y entrenamiento pueden no ser reproducibles de inmediato.
- El adaptador requiere cargar el modelo base en la revision `2e1fd397` para reproducir resultados.
- Sin datos publicados sobre sesgos especificos, comportamiento multi-turno prolongado ni robustez ante prompts adversarios.

## Enlaces

- Hugging Face: https://huggingface.co/Manish1806/spider-text-to-sql
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio del proyecto (privado en la fecha de publicacion): https://github.com/Manish7685/text-to-sql
- Paper Spider (referencia del dataset): https://arxiv.org/abs/1809.08887
- Paper QLoRA: https://arxiv.org/abs/2305.14314
- Paper DeepSeekMath (GRPO): https://arxiv.org/abs/2402.03300
- Paper DPO: https://arxiv.org/abs/2305.18290
