# abdurrafeymasood/dbscout

## Resumen

dbscout es un modelo de generacion de texto especializado en text-to-SQL desarrollado por abdurrafeymasood, obtenido mediante un ajuste fino completo de Qwen/Qwen3-4B (4.411 millones de parametros) con aprendizaje por refuerzo multi-turno usando GRPO en SkyRL. El modelo esta disenado para responder preguntas sobre bases de datos que nunca ha visto, ejecutando consultas SQL reales y leyendo los resultados o errores antes de emitir su SQL final.

La relevancia de este modelo reside en su enfoque de entrenamiento: en lugar de aprender de pares pregunta-SQL estaticos, aprende un bucle iterativo de razonamiento, ejecucion y correccion. Sobre BIRD dev (1.534 preguntas en 11 bases de datos no vistas en entrenamiento), el ajuste con RL elevo la precision de respuesta del 58,5% al 60,3%, una mejora de +1,83 puntos (error estandar 0,82) respecto al modelo base.

Es un modelo pequeno (4B) con licencia Apache-2.0, lo que lo hace desplegable en hardware consumer y adecuado para integrarse en pipelines de analisis de datos donde se requiera generar SQL verificable contra esquemas desconocidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B, con modo de razonamiento) |
| Parametros totales | 4.411.424.256 (4,41B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en float32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (un unico archivo de 17,6 GB en float32) |

## Arquitectura y entrenamiento

dbscout parte de Qwen/Qwen3-4B, un transformer decoder-only con capacidad de razonamiento. El ajuste fino es completo (no LoRA) mediante GRPO multi-turno en SkyRL, con el entorno text2sql de SkyRL y el system prompt copiado sin cambios del dataset NovaSky-AI/SkyRL-SQL-653-data-newfmt. El modelo opera en un bucle de hasta 5 turnos: piensa, ejecuta una consulta SQL, lee las filas devueltas o el error, y repite hasta emitir el SQL final.

El conjunto de entrenamiento consta de 3.505 preguntas: 2.283 de 58 bases de datos de BIRD train y 1.222 de 135 bases de datos de Spider train, filtradas para conservar solo aquellas donde las 5 respuestas del modelo base obtenian puntuaciones distintas (senal de aprendizaje util). El entrenamiento se realizo en 70 pasos sobre 8 GPU H100 durante aproximadamente 4,4 horas. Las preguntas y esquemas provienen de seeklhy/OmniSQL-datasets. La evaluacion se realiza con una respuesta por pregunta a temperatura 0,6, top-p 0,95 y hasta 5 turnos; una respuesta se considera correcta si su SQL final devuelve las mismas filas que el SQL correcto.

## Capacidades

- Generacion de SQL (text-to-SQL) sobre esquemas de bases de datos desconocidos.
- Razonamiento multi-turno con ejecucion real de consultas y lectura de resultados o errores.
- Autocorreccion iterativa: el modelo puede reformular una consulta tras observar un error de ejecucion o un resultado inesperado.
- Modo de razonamiento (etiquetas think) heredado de Qwen3-4B.
- Generacion de texto conversacional en el bucle de interaccion con herramientas.
- No se documenta soporte de tool calling generico, agentes fuera del bucle SQL, vision, audio ni capacidades multilingues especificas.

## Casos de uso

- Analisis de datos ad hoc sobre bases de datos nuevas: el modelo puede recibir un esquema desconocido y una pregunta en lenguaje natural, ejecutar SQL, leer las filas y refinar la consulta antes de entregar el resultado final, lo que reduce errores en esquemas no vistos.
- Generacion de SQL en pipelines de BI: integrado en una herramienta que expone la ejecucion de consultas al modelo, puede servir como capa de traduccion pregunta-SQL para dashboards internos, con la ventaja de que autocorrige errores de sintaxis o de columnas inexistentes.
- Asistentes de exploracion de bases de datos: el bucle de hasta 5 turnos permite al modelo inspeccionar resultados intermedios y ajustar filtros o joins, adecuado para usuarios no tecnicos que preguntan en lenguaje natural.
- Evaluacion y benchmarking de text-to-SQL: el modelo esta disenado para ser evaluado con el harness de dbscout sobre BIRD dev, util para investigadores que quieran reproducir o extender el experimento de RL multi-turno.
- Educacion en SQL: el modelo puede mostrar su proceso de razonamiento y las consultas intermedias que ejecuta, lo que resulta didactico para aprender a depurar SQL.
- Prototipado de agentes de datos: al estar entrenado con un system prompt y un bucle concretos, sirve como punto de partida para experimentos de agentes que ejecutan codigo contra bases de datos, con la salvedad de que requiere el entorno dbscout/SkyRL.
- Integracion en entornos con recursos limitados: al ser un modelo de 4B con licencia Apache-2.0, puede desplegarse en una unica GPU consumer para tareas de generacion de SQL en produccion de baja latencia.

## Benchmarks y rendimiento

| Modelo / configuracion | BIRD dev (precision de respuesta) |
|---|---|
| Qwen3-4B base (sin entrenamiento) | 58,5% |
| RL solo con BIRD train | 58,3% (rango 58,0-58,6% en 3 intentos) |
| dbscout (RL con BIRD train + Spider) | 60,3% (semilla 1) / 60,6% (semilla 2) |

Metrica: una respuesta es correcta si su SQL final devuelve las mismas filas que el SQL correcto. Evaluado con una respuesta por pregunta, temperatura 0,6, top-p 0,95, hasta 5 turnos. Solo se evaluo BIRD dev (1.534 preguntas en 11 bases de datos no vistas en entrenamiento); no hay resultados publicados para BIRD test, Spider test ni variantes de Spider.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se publican en float32 (17,6 GB), por lo que la inferencia en float32 requiere aproximadamente 18-20 GB de VRAM. En cuantizacion de 8 bits se estima alrededor de 5-6 GB y en 4 bits alrededor de 3-4 GB, aunque no se han publicado pesos cuantizados oficiales.
- GPU recomendadas: H100 o A100 para el entrenamiento (8 GPU H100 en el experimento del autor). Para inferencia, una RTX 4090 (24 GB) permite cargar los pesos en float32; una RTX 3090 o similar tambien.
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas en float32, o en tarjetas de 8-12 GB si se cuantiza manualmente.
- Opciones de despliegue: el modelo se usa con el harness dbscout (que orquesta el bucle SQL) y es compatible con text-generation-inference y endpoints compatibles segun los tags del Hub. No se documenta soporte directo en llama.cpp, Ollama o vLLM, aunque al ser un Qwen3-4B estandar en safetensors es convertible a GGUF.
- Latencia y throughput: no disponibles. El entrenamiento completo (70 pasos, 3.505 preguntas) tardo aproximadamente 4,4 horas en 8 H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BIRD dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dbscout | 4,41B | no disponible | 60,3% | Apache-2.0 | Hugging Face |
| Qwen3-4B (base) | 4,41B | no disponible | 58,5% | Apache-2.0 | Hugging Face |
| Majority vote de Qwen3-4B (5 respuestas) | 4,41B | no disponible | 60,6% | Apache-2.0 | Hugging Face |

Nota: el propio autor senala que, sin entrenamiento, un majority vote sobre 5 respuestas del modelo base alcanza 60,6% en BIRD dev, comparable al resultado de dbscout. No se dispone de datos de otros modelos text-to-SQL en la informacion proporcionada.

## Limitaciones y advertencias

- La ganancia es pequena: +1,83 y +2,09 puntos en dos semillas (aproximadamente 2,6 errores estandar conjuntos), y el majority vote del modelo base sin entrenamiento iguala o supera el resultado.
- Solo se evaluo BIRD dev; no hay resultados en BIRD test, Spider test ni variantes de Spider, por lo que la generalizacion a otros conjuntos no esta verificada.
- El modelo espera el bucle SQL multi-turno de dbscout y el system prompt de SkyRL; usarlo fuera de ese entorno puede degradar el rendimiento.
- Riesgo de alucinacion en SQL: el modelo puede generar consultas sintacticamente validas pero semanticamente incorrectas; el bucle de ejecucion y lectura de resultados mitiga parcialmente este riesgo, pero no lo elimina.
- Idiomas soportados no documentados; el entrenamiento se realizo sobre preguntas y esquemas de BIRD y Spider, predominantemente en ingles.
- Los pesos en float32 ocupan 17,6 GB, lo que exige hardware con VRAM suficiente o cuantizacion manual.
- Licencia Apache-2.0 (heredada de Qwen3-4B), permisiva para uso comercial, pero el modelo base impone sus propios terminos de uso.
- No se documentan sesgos especificos, pero al derivar de Qwen3-4B hereda los sesgos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/abdurrafeymasood/dbscout
- Repositorio dbscout: https://github.com/abdurmasood/dbscout
- Informe de entrenamiento: https://github.com/abdurmasood/dbscout/blob/main/docs/report.md
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- SkyRL: https://github.com/NovaSky-AI/SkyRL
- Dataset SkyRL-SQL-653-data-newfmt: https://huggingface.co/datasets/NovaSky-AI/SkyRL-SQL-653-data-newfmt
- Dataset OmniSQL: https://huggingface.co/datasets/seeklhy/OmniSQL-datasets
