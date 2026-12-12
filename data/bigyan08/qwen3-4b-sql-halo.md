# Bigyan08/qwen3-4b-sql-halo

## Resumen

Qwen3-4B-SQL-Halo es un ajuste fino del modelo Qwen3-4B de Alibaba Qwen, especializado en generación de consultas SQLite a partir de un esquema de base de datos y una pregunta en lenguaje natural (text-to-SQL). Lo desarrolla Bigyan08 como participación en la competición WhiteCircle Halo (pista ft-hf) y se entrenó con la herramienta Halo 1.3.0. El checkpoint publicado es la mezcla ponderada (blend) de los pesos del paso 3 de entrenamiento con un 20% de los pesos del Qwen3-4B original, en precisión bf16.

El modelo resuelve un problema acotado y muy práctico: traducir preguntas a SQL ejecutable sobre SQLite con robustez frente a variaciones del esquema (columnas y filas eliminadas). Sobre el conjunto de evaluación Spider dev alcanza una precisión de 0,747, frente a 0,651 del Qwen3-4B base, y una exactitud robusta de 0,733 (0,621 en el base) cuando se prueban copias de la base de datos con el 25% y el 50% de las filas borradas.

Es relevante porque demuestra que un modelo de 4.000 millones de parámetros, ajustado con LoRA y GRPO offline sobre datos sintéticos de rechazo, puede superar de forma clara a su base en una tarea estructurada concreta, manteniendo un tamaño que cabe en GPU de consumo. La arquitectura subyacente es la de Qwen3-4B (transformer denso, sin mezcla de expertos), con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B) con adaptadores LoRA fusionados y mezcla de pesos |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16; admite las cuantizaciones estándar de la familia Qwen3) |
| Idiomas soportados | no disponible; el entrenamiento y la evaluación son en inglés (preguntas SQL en inglés) |
| Licencia | Apache 2.0 (sigue la licencia de Qwen3-4B); datos de entrenamiento CC-BY-SA-4.0 |
| Formato de pesos | safetensors (bf16, checkpoint fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4.000 millones de parámetros. El ajuste se hizo en cuatro fases. Primero, un SFT con LoRA (rango 32, alpha 64, todas las capas lineales, lr 5e-5 coseno, 2 épocas, semilla 42) sobre 13.434 filas del dataset Bigyan08/sqlrl-sft-data; 200 pasos en 901 segundos en una H100. Segundo, una ronda de GRPO offline con 1.882 grupos mixtos de 8 respuestas muestreadas del modelo SFT (LoRA rango 32, lr 2e-5, KL 0,05), que se detuvo en el paso 666 de 941 por límite de tiempo y del que se fusionó el adaptador del paso 640.

Tercero, un SFT por muestreo de rechazo: 3.441 filas de respuestas correctas generadas por el propio modelo GRPO (también válidas sobre las copias con filas eliminadas), con un solo bloque de código y cortas, hasta 2 filas por prompt donde el modelo divagaba; LoRA rango 32, lr 2e-5, 2 épocas, 54 pasos. Cuarto, una mezcla de pesos W = base + 0,8 × (paso 3 − base), que es el checkpoint publicado. La recompensa del GRPO valora con 1,0 si la consulta se ejecuta y devuelve las filas correctas en la base real y en dos copias con el 25% y el 50% de filas eliminadas, 0,1 si se ejecuta pero es incorrecta y 0 en otro caso. El prompt de entrenamiento y evaluación es idéntico (definido en `sqlrl/prompts.py`), con thinking desactivado y un system prompt fijo de experto en SQLite.

## Capacidades

- Generación de consultas SQLite a partir de un esquema (sentencias CREATE TABLE) y una pregunta en lenguaje natural, devolviendo una única consulta dentro de un bloque de código SQL.
- Robustez ante variaciones del esquema: se entrenó y evaluó con copias de la base de datos con el 25% y el 50% de las filas eliminadas.
- Razonamiento de un solo paso orientado a la tarea; no está pensado para cadenas de agentes largas.
- Soporte de tool calling heredado de Qwen3-4B (0,900 en la prueba de uso de herramientas frente a 0,880 del base).
- Capacidades generales de texto, matemáticas y seguimiento de instrucciones heredadas del base, con ligeras variaciones (ver benchmarks).
- Capacidades multilingües: no verificadas; el modelo se entrenó y evaluó con preguntas en inglés.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Asistente de consultas sobre bases de datos SQLite embebidas: el modelo recibe el esquema y la pregunta del usuario y devuelve la consulta lista para ejecutar, adecuado para aplicaciones de escritorio o móviles que usan SQLite como almacén local.
- Generación de SQL en herramientas de BI y analítica: integrado en un panel donde el usuario escribe en lenguaje natural y el modelo produce la consulta sobre el esquema cargado, con la ventaja de su robustez ante cambios en los datos (filas eliminadas).
- Automatización de tareas de extracción de datos en pipelines internos: traducir preguntas de negocio a consultas ejecutables sobre réplicas de bases de datos, aprovechando que el modelo tolera esquemas parciales.
- Evaluación y anotación de datasets text-to-SQL: usar el modelo para generar consultas candidatas sobre el conjunto Spider o similares y compararlas con las de referencia, dado su rendimiento de 0,747 en Spider dev.
- Formación y prototipado de sistemas text-to-SQL: servir de punto de partida para ajustes posteriores con LoRA sobre dominios específicos, ya que el proceso completo es reproducible con `competition/reproduce.sh` en una H100 en 103 minutos.
- Despliegue en entornos con recursos limitados: al ser un modelo de 4.000 millones de parámetros en bf16, puede ejecutarse en GPU de consumo con cuantización, lo que permite incorporar text-to-SQL en aplicaciones sin infraestructura de servidor dedicada.
- Verificación de robustez de esquemas: emplear el modelo para detectar consultas frágiles frente a cambios en la base de datos, comparando su salida con y sin filas eliminadas.

## Benchmarks y rendimiento

Resultados en Spider dev (961 preguntas, 3 semillas, temperatura 0,6), según la model card:

| Modelo | Spider dev | Elementos nuevos | Tokens medios |
|---|---|---|---|
| Qwen3-4B | 0,651 | 0,938 | 31,8 |
| SFT | 0,687 | 0,933 | 34,5 |
| SFT + GRPO | 0,740 | 0,990 | 108 |
| SFT + GRPO + SFT por muestreo de rechazo (paso 3, sin mezclar) | 0,752 | 0,992 | 53,4 |
| Paso 3 mezclado con 20% del base (este modelo) | 0,747 | 0,988 | 40,7 |

Exactitud robusta (también correcta en copias con el 25% y el 50% de filas eliminadas): base 0,621, este modelo 0,733. Evaluador oficial de test-suite (cualquier orden de columnas): base 0,615, este modelo 0,715.

Comprobación general frente al Qwen3-4B base (greedy, sin prompt SQL), primera ejecución individual:

| Prueba | Este modelo | Qwen3-4B base |
|---|---|---|
| IFEval | 0,769 | 0,793 |
| MMLU (muestra) | 0,615 | 0,625 |
| GSM8K | 0,916 | 0,916 |
| Uso de herramientas | 0,900 | 0,880 |

Repetición emparejada con más preguntas: IFEval 0,776 frente a 0,782 (intervalo del 95% de −3,9 a +2,8); MMLU con 1.500 preguntas 0,629 frente a 0,647 (intervalo de −3,1 a −0,6); GSM8K 0,914 frente a 0,920 con thinking desactivado y 0,907 frente a 0,914 con thinking activado; uso de herramientas 0,900 frente a 0,880. Solo la caída en MMLU se separa de cero por su intervalo, y se atribuye sobre todo al formato de respuesta (el modelo mezclado empieza a explicar y agota el límite de 32 tokens antes de dar la letra).

En BIRD dev sin pistas, con el evaluador propio del autor: 0,233 frente a 0,192 del Qwen3-4B. Otros modelos abiertos de 7B o menos, como Arctic-Text2SQL-R1-7B, Qwen2.5-Coder-7B, OmniSQL-7B y Qwen3-4B-Instruct-2507, obtienen puntuaciones superiores en ese conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 8 GB solo para los pesos (4.022 millones de parámetros), más overhead de activaciones y caché KV; con cuantización de 8 bits o 4 bits el requisito baja notablemente, pero no se publican cifras exactas.
- GPU recomendadas: H100 para entrenamiento y reproducción (el entrenamiento completo se hizo en una H100 en 103 minutos); para inferencia, A100, H100 o GPU de consumo con suficiente VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más en cuantización, aunque el autor no publica una tabla de requisitos por cuantización.
- Opciones de despliegue: al ser un checkpoint safetensors de la familia Qwen3, es compatible con vLLM, TGI, llama.cpp y Ollama mediante conversión a GGUF; el autor no documenta configuraciones específicas.
- Latencia y throughput: no disponibles. La model card solo indica que las respuestas medias del modelo mezclado son de 40,7 tokens frente a 31,8 del base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Spider dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-SQL-Halo (este modelo) | 4.022 M | no disponible | 0,747 | Apache 2.0 | Hugging Face |
| Qwen3-4B (base) | 4.022 M | no disponible | 0,651 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 | no disponible | no disponible | superior en BIRD dev según la model card | Apache 2.0 | Hugging Face |
| Arctic-Text2SQL-R1-7B | ~7B | no disponible | superior en BIRD dev según la model card | no disponible | Hugging Face |
| OmniSQL-7B | ~7B | no disponible | superior en BIRD dev según la model card | no disponible | Hugging Face |

La model card solo aporta comparaciones numéricas directas con Qwen3-4B base y con los modelos citados en BIRD dev (sin cifras concretas para estos últimos). No se dispone de datos de contexto ni de parámetros exactos de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en SQLite y en el formato de prompt exacto de entrenamiento (system prompt fijo, thinking desactivado, turno de usuario con esquema y pregunta); usarlo fuera de ese formato degrada los resultados.
- Antes de la mezcla, el 3,4% de las respuestas divagaban tras la consulta ("Wait, ...") y la reescribían, siendo correctas solo el 27% de las veces; el autor no contabilizó este problema en el modelo mezclado, cuyas respuestas son más cortas de media.
- El evaluador lee el último bloque de código; si se integra en producción hay que replicar esa lógica de extracción.
- En BIRD dev sin pistas obtiene 0,233, por debajo de varios modelos abiertos de 7B o menos; el 13% de sus respuestas fallan por columna desconocida. Adoptó el estilo de alias T1/T2 de Spider, y las respuestas con alias fallan por ese error aproximadamente el 19% de las veces, frente al 11% de las demás.
- El autor no reclama resultados más allá de Spider dev, BIRD dev y bases de datos generadas.
- Riesgo de alucinación de columnas o tablas no presentes en el esquema, como muestran los fallos por columna desconocida en BIRD.
- La caída en MMLU (0,629 frente a 0,647) se atribuye al formato de respuesta, pero conviene verificarla en el caso de uso concreto antes de desplegar.
- Licencia Apache 2.0 para los pesos, con la condición de que los datos de entrenamiento son CC-BY-SA-4.0 (Spider es share-alike), lo que puede afectar a la redistribución de derivados entrenados con esos datos.
- Idiomas: no se documenta soporte multilingüe; el entrenamiento y la evaluación son en inglés.
- Solo 4 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bigyan08/qwen3-4b-sql-halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento SFT: https://huggingface.co/datasets/Bigyan08/sqlrl-sft-data
- Dataset de evaluación Spider dev: https://huggingface.co/datasets/Bigyan08/sqlrl-spider-dev-eval
- Repositorio de envío con código y registros (carpetas `sqlrl/` y `competition/`, según la model card): no disponible como enlace directo en la información proporcionada
- Competición WhiteCircle Halo: no disponible como enlace directo en la información proporcionada
