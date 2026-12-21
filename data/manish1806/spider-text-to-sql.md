# Manish1806/spider-text-to-sql

## Resumen

`Manish1806/spider-text-to-sql` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen2.5-Coder-1.5B-Instruct`, especializado en la tarea de text-to-SQL sobre bases de datos SQLite. El autor, Manish1806, lo publica junto a una versión fusionada y cuantizada en GGUF Q4_K_M. El modelo recibe una pregunta en inglés y un esquema SQLite expresado como sentencias `CREATE TABLE`, y devuelve una única consulta SQL en un bloque de código `sql`.

La relevancia del modelo reside en su enfoque práctico: un ajuste supervisado (SFT) con QLoRA sobre el conjunto de entrenamiento de Spider 1.0 (6.514 preguntas tras retener unas 10 bases de datos para validación), con una mejora medida de +10,5 puntos de exactitud de ejecución (EX) sobre el modelo base en el split dev de Spider (1.034 preguntas): 74,1% frente a 63,5%. La versión cuantizada Q4_K_M alcanza 72,0% de EX con una latencia mediana de 5,30 s en CPU de portátil (Intel Core Ultra 5 125H), lo que permite ejecutar el modelo sin GPU.

El proyecto se distribuye con licencia CC BY-SA 4.0 para los ficheros del repositorio, mientras que el modelo base mantiene su licencia Apache 2.0. El tamaño del repositorio es de 1,1 GB e incluye tanto el adaptador (73,9 MB) como el GGUF Q4_K_M (986 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 1,5B en el modelo base; adaptador LoRA de 73.911.112 bytes (r=16, alpha=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF F16 y GGUF Q4_K_M; adaptador en safetensors (base en 4-bit NF4 durante entrenamiento) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC BY-SA 4.0 para los ficheros del repositorio; Apache 2.0 para el modelo base |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (fichero fusionado Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA de `Qwen/Qwen2.5-Coder-1.5B-Instruct` (revisión `2e1fd397`), un transformer decoder-only de 1,5B parámetros. El entrenamiento se realizó con QLoRA sobre una GPU Colab T4: base cuantizada en 4-bit NF4, LoRA con r=16, alpha=32, dropout 0, aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`.

Los datos de entrenamiento provienen del split `train_spider` de Spider 1.0, excluyendo unas 10 bases de datos retenidas para validación, lo que deja 6.514 preguntas. Cada ejemplo sigue el formato de prompt de inferencia (mensaje de sistema con la instrucción de experto en SQLite, mensaje de usuario con el esquema y la pregunta) y la respuesta es la consulta gold normalizada (espacios normalizados, `;` final eliminado). La pérdida se calcula únicamente sobre los tokens de la respuesta. No se usaron salidas de modelos API (Gemini, Groq u otros) en el entrenamiento. El split dev de Spider se reservó exclusivamente para las métricas finales de test.

Como experimento adicional se probó GRPO con recompensa basada en ejecución sobre el checkpoint SFT, pero la mejora de +0,5 EX no resultó estadísticamente significativa (McNemar p = 0,54). DPO no se utilizó: era solo un plan de respaldo si GRPO resultaba inviable.

## Capacidades

- Generación de consultas SQLite a partir de una pregunta en inglés y un esquema `CREATE TABLE`.
- Salida estructurada en un bloque de código `sql` con una única consulta.
- Razonamiento sobre esquemas de bases de datos relacionales (tablas, columnas, claves primarias).
- Soporte de conversación multi-turno mediante plantilla de chat (formato system/user).
- Capacidad de ejecución en CPU mediante llama.cpp / llama-cpp-python con el fichero GGUF Q4_K_M.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Asistente de consultas para bases de datos SQLite en aplicaciones de escritorio o móviles: el modelo traduce preguntas en lenguaje natural a SQL ejecutable, y su versión Q4_K_M permite integrarlo en un portátil sin GPU con latencia mediana de 5,3 s por consulta.
- Herramientas de análisis de datos para usuarios no técnicos: un analista de negocio formula preguntas sobre un esquema conocido y obtiene la consulta SQL lista para ejecutar, con un 72-74% de exactitud de ejecución en el benchmark Spider dev.
- Generación de consultas en pipelines de BI o ETL: el modelo puede generar SQL para informes recurrentes a partir de esquemas fijos, reduciendo el trabajo manual de escritura de consultas.
- Educación y formación en SQL: el modelo sirve como generador de ejemplos de consultas correctas a partir de preguntas y esquemas didácticos.
- Prototipado de interfaces de lenguaje natural sobre bases de datos SQLite existentes: permite añadir una capa de consulta en lenguaje natural a aplicaciones con esquemas modestos.
- Evaluación y benchmarking de text-to-SQL: el adaptador y el GGUF publicados, junto con las métricas de EX y EM, sirven como referencia reproducible para comparar técnicas de ajuste (SFT frente a GRPO).

## Benchmarks y rendimiento

Resultados en Spider dev (1.034 preguntas), decodificación greedy con el mismo prompt para todas las filas. EX = exactitud de ejecución oficial single-database; EM = exact-set match oficial.

| Sistema | EX | IC 95% EX | EM |
|---|---:|---|---:|
| Modelo base, zero-shot (HF fp16) | 63,5 | 54,9–72,6 | 36,2 |
| Este adaptador (HF fp16) | 74,1 | 65,9–83,2 | 68,8 |
| Este fine-tune, GGUF F16 | 74,0 | 65,6–83,2 | 68,7 |
| Este fine-tune, GGUF Q4_K_M | 72,0 | 63,5–81,6 | 66,6 |

- SFT frente a base: +10,5 EX (IC 95% 6,9–14,7; McNemar p < 0,0001), significativo tras corrección de Holm.
- Q4_K_M frente a F16: −1,9 EX (McNemar p = 0,017), no significativo tras corrección de Holm.
- Q4_K_M en CPU (Intel Core Ultra 5 125H, 15,4 GiB RAM, sin GPU, llama-cpp-python 0.3.36): latencia mediana 5,30 s, p90 10,33 s, decodificación mediana 17,9 tokens/s, memoria pico del proceso 2,14 GiB; las 1.034 salidas fueron SQL válido.
- GRPO sobre el checkpoint SFT: +0,5 EX (IC 95% −0,2 a 1,2; McNemar p = 0,54), no significativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. El GGUF Q4_K_M ocupa 986 MB en disco y el pico de memoria en CPU medido es de 2,14 GiB.
- GPU recomendadas: no se especifican; el autor reporta resultados en CPU (Intel Core Ultra 5 125H). El entrenamiento se realizó en una Colab T4.
- Cabe en GPU de consumo: sí, por el tamaño del modelo base (1,5B) y el fichero Q4_K_M de menos de 1 GB; no se detallan modelos concretos de GPU.
- Opciones de despliegue: Transformers + PEFT (adaptador safetensors), llama.cpp / llama-cpp-python (GGUF Q4_K_M con su plantilla de chat integrada). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: en CPU con Q4_K_M, latencia mediana 5,30 s, p90 10,33 s, 17,9 tokens/s de decodificación mediana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EX Spider dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Base Qwen2.5-Coder-1.5B-Instruct (zero-shot) | 1,5B | No disponible | 63,5 | Apache 2.0 | Hugging Face |
| Este adaptador (fp16) | 1,5B + LoRA | No disponible | 74,1 | CC BY-SA 4.0 | Hugging Face |
| Este fine-tune (GGUF Q4_K_M) | 1,5B cuantizado | No disponible | 72,0 | CC BY-SA 4.0 | Hugging Face |

No se dispone de datos de otros modelos especializados en text-to-SQL en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en inglés y sobre esquemas SQLite; no se documenta soporte para otros dialectos SQL (PostgreSQL, MySQL, etc.) ni otros idiomas.
- La exactitud de ejecución en Spider dev es del 72-74%, lo que implica que aproximadamente una de cada cuatro consultas generadas no se ejecuta correctamente o no responde a la pregunta.
- La licencia CC BY-SA 4.0 de los ficheros del repositorio impone obligaciones de atribución y compartir-igual para usos derivados; el modelo base mantiene Apache 2.0.
- El proyecto de código asociado (`Manish7685/Text-To-SQL`) figura como privado en la model card, por lo que los resultados detallados no son verificables públicamente en el momento de la consulta.
- El adaptador requiere cargar el modelo base en la revisión exacta `2e1fd397` para reproducir los resultados; otras revisiones pueden alterar el comportamiento.
- No se documentan sesgos conocidos ni tasas de alucinación específicas más allá de las métricas de exactitud reportadas.
- El prompt debe seguir exactamente el formato de entrenamiento (mensaje de sistema con la instrucción de experto en SQLite y mensaje de usuario con esquema y pregunta); desviaciones del formato pueden degradar el rendimiento.
- El modelo no incluye mecanismos de tool calling, agentes ni razonamiento multi-paso documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Manish1806/spider-text-to-sql
- Repositorio del proyecto (privado en el momento de la consulta): https://github.com/Manish7685/Text-To-SQL
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Paper Spider (arXiv:1809.08887): https://arxiv.org/abs/1809.08887
- Paper QLoRA (arXiv:2305.14314): https://arxiv.org/abs/2305.14314
- Paper DeepSeekMath / GRPO (arXiv:2402.03300): https://arxiv.org/abs/2402.03300
- Paper DPO (arXiv:2305.18290): https://arxiv.org/abs/2305.18290
