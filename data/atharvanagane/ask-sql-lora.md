# atharvanagane/ask-sql-lora

## Resumen

ask-sql-lora es un adaptador LoRA (Low-Rank Adaptation) para generación de SQL a partir de lenguaje natural (text-to-SQL), desarrollado por atharvanagane. Se construye sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros especializado en código, y se entrena mediante QLoRA sobre el conjunto de datos Spider (variante xlangai/spider), un benchmark de referencia en traducción de preguntas en inglés a consultas SQL sobre esquemas de bases de datos relacionales.

El adaptador resuelve el problema de convertir preguntas en lenguaje natural en consultas SQL ejecutables, una tarea crítica para interfaces de consulta sobre bases de datos, asistentes de análisis y herramientas de business intelligence. Frente al modelo base sin ajuste, el adaptador mejora la precisión de ejecución en el conjunto de desarrollo de Spider de 64,12 a 71,08 cuando se proporcionan tres filas de ejemplo del esquema, según los datos reportados por el autor.

Es relevante por su tamaño reducido (repositorio de 0,1 GB, adaptador LoRA con r=16 y alpha=32), lo que permite desplegarlo sobre el modelo base de 1,5B en hardware de consumo. La licencia Apache 2.0 facilita su uso comercial, aunque el autor advierte que la evaluación se realizó con un script simplificado y no con el evaluador oficial de Spider.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | No disponible (adaptador LoRA con r=16, alpha=32 sobre base de 1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-Coder-1.5B-Instruct, no especificada en la informacion) |
| Tipos de cuantizacion | QLoRA (entrenamiento en 4 bits); cuantizaciones del adaptador no especificadas |
| Idiomas soportados | No disponible (entrenado sobre Spider, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea la técnica LoRA con rango r=16 y alpha=32, aplicada sobre el modelo base Qwen2.5-Coder-1.5B-Instruct. El entrenamiento se realizó mediante QLoRA, es decir, con el modelo base cuantizado a 4 bits durante el ajuste, lo que reduce los requisitos de memoria. Se entrenó durante 2 épocas con semilla 42 sobre 7.345 ejemplos del conjunto Spider (variante xlangai/spider), un dataset de referencia para text-to-SQL que empareja preguntas en lenguaje natural con consultas SQL y esquemas de bases de datos SQLite.

No se especifica en la información disponible la composición detallada del dataset, el número de tokens de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es el ajuste eficiente en parámetros sobre un modelo de código pequeño, orientado a una tarea concreta (generación de SQL) con un coste computacional bajo. El adaptador se distribuye como pesos PEFT en formato safetensors.

## Capacidades

- Generación de consultas SQL a partir de preguntas en lenguaje natural, condicionada por el esquema de la base de datos.
- Mejora de la precisión de ejecución cuando se proporcionan filas de ejemplo del esquema (3 filas de ejemplo en la evaluación reportada).
- Ajuste especializado sobre SQLite (el autor indica que el entrenamiento y la evaluación se limitan a SQLite).
- Capacidades heredadas del modelo base Qwen2.5-Coder-1.5B-Instruct: generación de texto y código, aunque no se documentan explícitamente en la información disponible.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, visión ni audio en la información proporcionada.
- Capacidades multilingües: no disponibles; el entrenamiento se realizó sobre Spider, predominantemente en inglés.

## Casos de uso

- Interfaz de consulta en lenguaje natural sobre bases de datos SQLite: el adaptador traduce preguntas de usuarios a consultas SQL ejecutables, adecuado para prototipos y herramientas internas donde el esquema se proporciona en el prompt.
- Asistentes de análisis de datos para equipos no técnicos: un usuario formula una pregunta en lenguaje natural y el modelo genera la consulta SQL que un analista revisaría antes de ejecutar, reduciendo la barrera de acceso a datos.
- Generación de SQL en pipelines de business intelligence: integrado en un flujo que recibe el esquema y la pregunta, genera la consulta y la ejecuta en modo de solo lectura para producir informes.
- Herramienta educativa para aprendizaje de SQL: el adaptador puede mostrar la traducción de una pregunta a SQL, sirviendo como referencia en entornos de formación, siempre con revisión humana.
- Automatización de consultas recurrentes sobre catálogos de datos: con el esquema fijo y ejemplos de filas, el modelo genera consultas para informes periódicos sobre bases SQLite.
- Prototipado rápido de interfaces text-to-SQL en aplicaciones de bajo recursos: al ser un adaptador LoRA sobre un modelo de 1,5B, puede desplegarse en hardware de consumo para validar ideas antes de invertir en modelos mayores.
- Componente de un agente de análisis que encadena generación de SQL, ejecución y resumen de resultados: el adaptador aporta la fase de traducción, aunque el autor no documenta capacidades de agente multi-paso.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, evaluados sobre Spider dev (1.034 preguntas, 4 bits, decodificación greedy):

| Configuracion | Precision de ejecucion |
|---|---|
| Modelo base, solo esquema | 59,57 |
| Modelo base + 3 filas de ejemplo | 64,12 |
| Este adaptador + 3 filas de ejemplo | 71,08 |

El autor advierte que la puntuación se obtuvo con un script simplificado de precisión de ejecución, no con el evaluador oficial de Spider. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade una sobrecarga mínima (repositorio de 0,1 GB); el modelo base de 1,5B en 4 bits requiere aproximadamente 1-2 GB de VRAM, y en precisión completa (FP16) en torno a 3-4 GB, aunque estas cifras no se especifican en la información disponible.
- GPU recomendadas: no especificadas por el autor; por el tamaño del modelo base, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, así como en A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base Qwen2.5-Coder-1.5B-Instruct y aplicar el adaptador; compatible con librerías PEFT de Hugging Face, y potencialmente con vLLM, llama.cpp u Ollama si se fusionan los pesos, aunque no se documenta en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ask-sql-lora (este) | Adaptador sobre 1,5B | No disponible | Text-to-SQL (LoRA sobre Qwen2.5-Coder-1.5B) | Apache 2.0 | Hugging Face |
| Modelo base Qwen2.5-Coder-1.5B-Instruct | 1,5B | No disponible en la informacion | Generacion de codigo general | Apache 2.0 | Hugging Face |
| Alternativas text-to-SQL de mayor tamano | No disponible | No disponible | Text-to-SQL | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores text-to-SQL en la información proporcionada. La comparación más directa es con el modelo base sin ajuste, cuyos resultados se recogen en la tabla de benchmarks (64,12 frente a 71,08 de precisión de ejecución con 3 filas de ejemplo).

## Limitaciones y advertencias

- La evaluación se realizó con un script simplificado de precisión de ejecución, no con el evaluador oficial de Spider, por lo que las cifras pueden no ser directamente comparables con la literatura.
- Entrenamiento con una sola semilla (seed 42), lo que limita la robustez estadística de los resultados.
- Limitado a SQLite: no se documenta soporte para otros dialectos SQL (PostgreSQL, MySQL, etc.).
- El SQL generado puede ser incorrecto; el autor recomienda ejecutarlo en modo de solo lectura.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre Spider, predominantemente en inglés, el rendimiento en otros idiomas es incierto.
- Riesgo de alucinación: no cuantificado; como modelo generativo, puede producir consultas sintácticamente válidas pero semánticamente incorrectas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen2.5-Coder-1.5B-Instruct (Apache 2.0 según los tags) y las condiciones del dataset Spider.
- Para producción: se recomienda validación humana y ejecución con permisos restringidos, dado que el autor no garantiza la corrección de las consultas generadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atharvanagane/ask-sql-lora
- Repositorio de código: https://github.com/atharva-nagane/ask-sql
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset Spider (xlangai/spider): https://huggingface.co/datasets/xlangai/spider
