# Duy007/vitinsql-2b-gguf

## Resumen

ViTinSQL 2B (GGUF) es un modelo de generacion de texto especializado en traduccion de preguntas en vietnamita a consultas SQL sobre SQLite. Lo desarrolla el usuario Duy007 y parte del modelo base Qwen/Qwen3.5-2B, afinado primero con datos destilados de DeepSeek y despues con GRPO (Group Relative Policy Optimization) usando recompensas de ejecucion, es decir, premiando las consultas que producen el resultado correcto al ejecutarse.

El modelo esta pensado para funcionar en local, incluso en portatiles con GPU de 6 GB de VRAM, gracias a sus cuantizaciones GGUF. Con 1.881.825.088 parametros, ofrece un equilibrio entre calidad y requisitos de hardware: la version Q8_0 (2,01 GB) alcanza un 76,2 % de Execution Accuracy en el conjunto dev de 985 preguntas y un 70,7 % en test_ood (420 preguntas sobre bases de datos vietnamitas propias), frente al 49,9 % y 38,1 % del Qwen3.5-2B sin entrenar.

Su relevancia actual radica en que demuestra que un modelo pequeno, cuantizado y ejecutable offline puede resolver tareas de text-to-SQL en un idioma de recursos medios como el vietnamita, con una mejora de mas de 26 puntos sobre el modelo base en dev y mas de 32 en test_ood, y con una licencia permisiva Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B), no disponible el detalle interno |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion recomendada en llama-server con `-c 8192`) |
| Tipos de cuantizacion | GGUF Q8_0 (2,01 GB) y Q4_K_M (1,29 GB); el autor tambien menciona una version sin comprimir para comparacion |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, comprimido con llama.cpp `b13727`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (segun la model card, entrenado a partir de unsloth/Qwen3.5-2B) y se afina en dos fases. Primero se hace fine-tuning supervisado sobre datos destilados de DeepSeek, y despues se aplica GRPO con recompensas basadas en ejecucion: se ejecuta la consulta SQL generada y la de referencia y se comparan las tablas resultantes, ignorando el orden de columnas. Los datos de entrenamiento provienen de Spider y ViSpider (`hoadm`), ambos bajo CC BY-SA 4.0, excluyendo las preguntas traducidas por GPT, y se complementan con datos generados mediante la API de DeepSeek.

La model card indica que cada version se entreno una sola vez, sin repeticiones con distintas semillas. El modelo requiere que se le proporcione el esquema de la base de datos y que se desactive el modo de razonamiento (thinking) durante la inferencia; en llama.cpp esto se hace con `--chat-template-kwargs '{"enable_thinking": false}'`. Se recomienda usar `temperature = 0` y aportar unas pocas filas de datos de ejemplo para que el modelo conozca el formato de los valores.

## Capacidades

- Generacion de consultas SQLite a partir de preguntas en vietnamita, devolviendo la consulta dentro de un bloque de codigo `sql`.
- Comprension de esquemas de base de datos (CREATE TABLE) y de filas de ejemplo incluidas en el prompt.
- Razonamiento sobre estructuras relacionales: joins, agregaciones, filtros y ordenaciones (con debilidades en joins combinados con ordenacion y en intersecciones de dos grupos).
- Generacion de texto conversacional (pipeline text-generation, tag `conversational`).
- Soporte de modo thinking en el modelo base, que debe desactivarse para esta tarea segun las instrucciones del autor.
- No dispone de soporte de vision, audio, tool calling ni capacidades de agente documentadas en la informacion disponible.
- Capacidad multilingue limitada al vietnamita (unico idioma declarado en la model card).

## Casos de uso

- Asistente de consultas para bases de datos SQLite en aplicaciones vietnamitas: el modelo traduce preguntas de usuario final a SQL, permitiendo que personal no tecnico consulte datos sin escribir codigo, siempre que se le pase el esquema y unas filas de ejemplo.
- Generacion de SQL en pipelines de analitica offline: al ejecutarse con llama.cpp en portatiles con 6 GB de VRAM, puede integrarse en herramientas locales de exploracion de datos sin depender de la nube.
- Educacion y formacion en SQL: sirve como generador de consultas de referencia para estudiantes vietnamitas, con la advertencia de que aproximadamente 3 de cada 10 respuestas en bases de datos nuevas son incorrectas.
- Prototipado de interfaces de lenguaje natural sobre bases de datos: gracias a su tamano reducido (Q4_K_M de 1,29 GB), permite iterar rapidamente en entornos de desarrollo con recursos limitados.
- Automatizacion de informes sobre tablas SQLite: el modelo puede generar consultas de agregacion (conteos, sumas, agrupaciones) a partir de preguntas en vietnamita, adecuado para tareas de reporting sencillas.
- Evaluacion comparativa de tecnicas de RL para text-to-SQL: el modelo y su codigo en GitHub sirven como referencia reproducible de GRPO con recompensas de ejecucion en un idioma de recursos medios.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse completamente offline con llama.cpp, los datos de la base de datos no salen de la maquina, lo que lo hace apto para datos sensibles.

## Benchmarks y rendimiento

Los datos publicados en la model card miden Execution Accuracy (se ejecutan la consulta del modelo y la de referencia y se comparan las tablas resultantes, ignorando el orden de columnas):

| Version | Tamano | dev (985 preguntas) | test_ood (420 preguntas) |
|---|---|---|---|
| vitinsql-2b-grpo-Q8_0.gguf | 2,01 GB | 76,2 % | 70,7 % |
| vitinsql-2b-grpo-Q4_K_M.gguf | 1,29 GB | 73,1 % | 66,7 % |
| Version sin comprimir | no disponible | 76,3 % | 70,0 % |
| Qwen3.5-2B original sin entrenar | no disponible | 49,9 % | 38,1 % |

El conjunto dev son preguntas en vietnamita sobre bases de datos de Spider (se excluyeron 49 preguntas con respuesta vacia). test_ood son 5 bases de datos vietnamitas creadas por el autor y no usadas en entrenamiento. El propio autor advierte que estos resultados no deben compararse directamente con puntuaciones de Spider publicadas por otros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB con Q8_0 (2,01 GB de pesos) y aproximadamente 1,3 GB con Q4_K_M (1,29 GB), mas el overhead de contexto (hasta 8192 tokens).
- El autor indica que el modelo esta pensado para ejecutarse offline en portatiles con GPU de 6 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 2070); tambien puede ejecutarse en CPU mediante llama.cpp, aunque el rendimiento no esta documentado.
- Opciones de despliegue: llama.cpp (comando documentado con `llama-server -m vitinsql-2b-grpo-Q8_0.gguf -ngl 99 -c 8192 --jinja --chat-template-kwargs '{"enable_thinking": false}'`); al ser GGUF, es compatible con el ecosistema llama.cpp (incluido Ollama), aunque no hay instrucciones especificas para otras herramientas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Execution Accuracy (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViTinSQL 2B (GGUF) | ~1,88 mil millones | 8192 tokens | 76,2 % (Q8_0) | Apache 2.0 | Hugging Face (GGUF) |
| Qwen3.5-2B original | ~1,88 mil millones | no disponible | 49,9 % | Apache 2.0 (segun el modelo base) | Hugging Face |
| Otros modelos text-to-SQL en vietnamita | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible en la informacion es frente al Qwen3.5-2B sin entrenar, con una mejora de 26,3 puntos en dev y 32,6 puntos en test_ood. No se dispone de datos de otros modelos especializados en text-to-SQL para vietnamita.

## Limitaciones y advertencias

- En bases de datos nuevas, aproximadamente 3 de cada 10 respuestas son incorrectas, y la mayoria de las incorrectas aun se ejecutan sin error; el autor recomienda revisar el SQL antes de confiar en el resultado y dar al modelo solo permisos de lectura sobre la base de datos.
- Debilidad en consultas que combinan joins con ordenacion y en consultas que buscan la parte comun de dos grupos.
- Solo es valido para SQLite; no se ha entrenado para otros dialectos SQL.
- Requiere obligatoriamente el esquema de la base de datos y que se desactive el modo thinking; sin estas condiciones el rendimiento puede degradarse.
- Cada version se entreno una sola vez, sin repeticiones con distintas semillas, por lo que no hay estimacion de varianza.
- Los resultados de test_ood provienen de bases de datos creadas por el propio autor, lo que puede introducir sesgo de diseno.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el propio autor senala que las consultas erroneas suelen ejecutarse sin error, lo que dificulta detectar fallos automaticamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial; los datos de entrenamiento (Spider y ViSpider) son CC BY-SA 4.0, lo que puede implicar obligaciones de atribucion y share-alike sobre los datos derivados.
- El modelo solo declara soporte de vietnamita; el rendimiento en otros idiomas no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Duy007/vitinsql-2b-gguf
- Codigo: https://github.com/Elemental-Sight/ViTinSQL
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Version usada para el entrenamiento: https://huggingface.co/unsloth/Qwen3.5-2B
