# flintglass/Gemma-4-E4B-PrismSQL

## Resumen

Gemma-4-E4B-PrismSQL es un ajuste fino especializado en text-to-SQL desarrollado por flintglass sobre el modelo multimodal google/gemma-4-e4b-it. Su proposito es convertir preguntas en lenguaje natural, junto con un esquema de base de datos SQLite, en consultas SQL ejecutables de alta complejidad analitica: CTEs multi-paso, funciones de ventana, subconsultas correlacionadas, joins multiples, operaciones de conjuntos y agregaciones complejas. El modelo mantiene intactos los codificadores de vision y audio del modelo base, por lo que conserva la compatibilidad multimodal completa de Gemma-4.

El modelo parte de una arquitectura Gemma-4 con aproximadamente 7.941 millones de parametros totales en formato safetensors (etiquetado E4B por el autor, orientado a despliegue en el borde). Se entrena exclusivamente sobre datos con licencia Apache-2.0, en concreto el corpus flintglass/PrismSQL-Hard-Corpus y gretelai/synthetic_text_to_sql, con verificacion de ejecucion real contra bases SQLite.

Su relevancia actual radica en el salto de rendimiento reportado: pasa del 10,88% al 86,33% en el conjunto OOD PrismSQL-Hard (717 consultas) y del 55,90% al 81,00% en el conjunto original PrismSQL (1.000 consultas), con un 100% de SQL ejecutable en bruto y una reduccion de tokens de salida del 17-19%. Un modelo de tamano borde supera asi a alternativas mayores como PrismSQL-9B-v2 en el conjunto dificil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma-4 (image-text-to-text), ajuste fino supervisado |
| Parametros totales | 7.941.100.832 (etiquetado E4B por el autor) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (5,0 GB), Q5_K_M (5,4 GB), Q8_0 (7,5 GB); pesos originales en bfloat16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint google/gemma-4-e4b-it, un transformer multimodal de la familia Gemma-4 que procesa texto e imagen (pipeline image-text-to-text). El ajuste se centra en la generacion de SQL para SQLite y deja congelados los codificadores de vision y audio, preservando la compatibilidad multimodal del modelo base. El entrenamiento se realiza sobre el corpus flintglass/PrismSQL-Hard-Corpus y gretelai/synthetic_text_to_sql, ambos con licencia Apache-2.0, con consultas verificadas mediante ejecucion real en SQLite.

La innovacion principal es el enfoque de evaluacion y entrenamiento sobre ejecucion live-SQLite: cada consulta generada se ejecuta en una base de datos real y se compara el conjunto de resultados, en lugar de medir similitud textual. El modelo se evalua con decodificacion greedy (temperature=0.0, enable_thinking=False). El autor advierte que el conjunto de test PrismSQL-Hard comparte el mismo pipeline generador sintetico que el split de entrenamiento (esquemas y consultas disjuntos, pero no OOD humano independiente), lo que matiza la interpretacion de las cifras.

## Capacidades

- Generacion de SQL ejecutable para SQLite a partir de esquema y pregunta en lenguaje natural.
- Consultas analiticas complejas: CTEs multi-paso, funciones de ventana, subconsultas correlacionadas, joins multiples, operaciones de conjuntos y agregaciones complejas.
- Salida de SQL en bruto sin explicaciones (100% de SQL ejecutable en las suites evaluadas).
- Eficiencia de tokens: 30,9 tokens medios en el conjunto original y 155,6 en el conjunto dificil (reduccion del 17-19% frente al base).
- Conserva las capacidades multimodales de Gemma-4 (vision y audio) al mantener congelados esos codificadores.
- Soporte de plantilla de chat con control de modo thinking (enable_thinking=False en evaluacion).
- Capacidad conversacional y de generacion de texto heredada del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analitica de autoservicio sobre SQLite: un usuario formula una pregunta en lenguaje natural y el modelo devuelve la consulta SQL ejecutable para obtener la respuesta, gracias a su soporte de agregaciones complejas y funciones de ventana.
- Generacion de informes con CTEs multi-paso: el modelo construye consultas encadenadas para calcular metricas derivadas a partir de varias tablas, adecuado por su 84,17% en la categoria cte_multi_step.
- Cuadros de mando en dispositivos de borde: con cuantizacion Q4_K_M de 5,0 GB, puede desplegarse en equipos con recursos limitados para resolver consultas SQL localmente sin conexion.
- Asistente de BI integrado en aplicaciones: dado el esquema de la base de datos y una pregunta, genera SQL listo para ejecutar, reduciendo la friccion para usuarios no tecnicos.
- Automatizacion de pipelines de datos: genera consultas para transformaciones y extracciones sobre SQLite en scripts o tareas programadas, con salida en bruto que evita post-procesado.
- Educacion y formacion en SQL: sirve como referencia para mostrar consultas analiticas correctas sobre esquemas concretos, incluyendo joins multiples (92,50%) y subconsultas correlacionadas (85,27%).
- Extraccion de datos estructurados combinada con vision: al conservar los codificadores multimodales, puede procesar entradas imagen-texto en flujos que combinen documentos e imagen con consultas SQL.

## Benchmarks y rendimiento

Resultados de precision de ejecucion live-SQLite (decodificacion greedy, temperature=0.0, enable_thinking=False):

| Modelo | Parametros | PrismSQL original (1.000) | OOD PrismSQL-Hard (717) | Media 2 suites | SQL en bruto % | Tokens medios (orig / hard) |
|---|---:|---:|---:|---:|---:|---:|
| google/gemma-4-e4b-it (base) | E4B | 55,90% | 10,88% | 33,39% | 71,7% / 13,5% | 37,3 / 191,1 |
| flintglass/PrismSQL-9B-v2 | 9B | 82,70% | 77,68% | 80,19% | no disponible | no disponible |
| flintglass/Gemma-4-E4B-PrismSQL | E4B | 81,00% | 86,33% | 83,67% | 100,0% / 100,0% | 30,9 / 155,6 |
| Delta vs base | — | +25,10 pts | +75,45 pts | +50,28 pts | +28,3 / +86,5 | -17% / -19% |

Desglose por categoria en PrismSQL-Hard (717 consultas OOD):

| Categoria | Base gemma-4-e4b-it | Gemma-4-E4B-PrismSQL | Delta |
|---|---:|---:|---:|
| multiple_joins (160) | 0,00% | 92,50% | +92,50 pts |
| window_functions (122) | 23,77% | 88,52% | +64,75 pts |
| correlated_subqueries (129) | 6,98% | 85,27% | +78,29 pts |
| cte_multi_step (120) | 12,50% | 84,17% | +71,67 pts |
| complex_aggregation (118) | 0,85% | 83,90% | +83,05 pts |
| set_operations (68) | 35,29% | 77,94% | +42,65 pts |

Baselines del leaderboard.json en PrismSQL-Hard citados por el autor: GPT-OSS-120B 92,61%, Qwen3.8-27B 91,91%, Gemma-4-31B-IT 91,49%, Qwen3.6-35B-A3B 90,38%, DeepSeek-V3.2 89,68%.

## Requisitos de hardware

- VRAM estimada en bfloat16: alrededor de 16 GB para los pesos completos (7,94 mil millones de parametros), mas overhead de activaciones y KV cache.
- Cuantizacion GGUF: Q4_K_M 5,0 GB, Q5_K_M 5,4 GB, Q8_0 7,5 GB; las versiones Q4 y Q5 caben en GPU de consumo con 8 GB o mas.
- GPU recomendadas: A100 o H100 para inferencia en bfloat16 con mayor throughput; RTX 4090 (24 GB) para bfloat16 o cuantizaciones altas; RTX 3060/4060 (8-12 GB) para Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: si, en configuraciones Q4_K_M y Q5_K_M; Q8_0 requiere al menos 8-10 GB.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp u Ollama con los GGUF del repositorio flintglass/Gemma-4-E4B-PrismSQL-GGUF; vLLM y TGI no confirmados en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PrismSQL-Hard (OOD) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Gemma-4-E4B-PrismSQL | E4B (~7,94 mil M) | no disponible | 86,33% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| PrismSQL-9B-v2 | 9B | no disponible | 77,68% | no disponible | Hugging Face |
| google/gemma-4-e4b-it (base) | E4B | no disponible | 10,88% | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 91,49% | no disponible | Hugging Face |

El modelo supera a PrismSQL-9B-v2 en el conjunto dificil (+8,65 pts) con un tercio menos de parametros, y se queda 5,16 pts por debajo de Gemma-4-31B-IT, un modelo de mayor tamano.

## Limitaciones y advertencias

- El conjunto de test PrismSQL-Hard comparte el mismo pipeline generador sintetico que el split de entrenamiento (esquemas y consultas disjuntos, pero no OOD humano independiente), por lo que las cifras pueden no generalizar a consultas reales escritas por humanos.
- Soporte unicamente de ingles; no se garantiza calidad en otros idiomas.
- Especializado en SQLite: no se ha validado su rendimiento en otros dialectos SQL (PostgreSQL, MySQL, etc.).
- Riesgo de alucinacion en esquemas o columnas inexistentes y en consultas logicamente incorrectas que aun ejecutan sin error.
- El modelo esta disenado para devolver solo SQL sin explicaciones; no es adecuado como asistente conversacional general.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-e4b-it debe respetarse segun sus propios terminos.
- Los codificadores de vision y audio estan congelados: conservan el comportamiento del base, sin mejoras especificas para tareas multimodales.
- No hay datos publicados sobre tool calling, comportamiento agente ni longitud de contexto, lo que limita su uso en pipelines complejos sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQL
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Dataset complementario: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQL-GGUF
- Modelo hermano PrismExtract: https://huggingface.co/flintglass/Gemma-4-E4B-PrismExtract
- Coleccion Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
