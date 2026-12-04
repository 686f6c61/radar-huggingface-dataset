# Alpericon/tiny-sql-rl

## Resumen

tiny-sql-rl es un modelo especializado en text-to-SQL construido a partir de Qwen3-1.7B y ajustado mediante GRPO (Group Relative Policy Optimization) con una recompensa basada en ejecución: una consulta generada recibe recompensa cuando su resultado coincide con el de la consulta de referencia sobre la base de datos. Lo desarrolla el usuario Alpericon y se publica bajo licencia Apache 2.0. El objetivo es resolver la traducción de preguntas en lenguaje natural a SQL ejecutable sobre esquemas relacionales, un problema clásico pero todavía abierto, especialmente en bases de datos grandes y desordenadas.

La relevancia del modelo es doble. Por un lado, demuestra que es posible aplicar RL con recompensa de ejecución en hardware de consumo: el entrenamiento se hizo como QLoRA de 4 bits sobre una única GPU de portátil de 8 GB (RTX 3070 Ti Laptop). Por otro, publica resultados con rigor estadístico poco habitual en modelos de este tamaño: comparaciones pareadas con McNemar exacto, tres semillas de entrenamiento y evaluación en el conjunto de test de Spider (2.147 preguntas, 40 bases de datos no vistas) y en el dev de BIRD (1.534 preguntas, 11 bases de datos).

El modelo tiene 1.720.574.976 parámetros (1,7B), una longitud de contexto heredada de Qwen3-1.7B (no especificada en la model card, aunque Qwen3 soporta hasta 32.768 tokens nativos) y se distribuye en tres formatos: el adaptador LoRA, el modelo fusionado en bf16 y una exportación GGUF Q8_0 para llama.cpp. Está pensado para inglés y para tareas de generación de SQL, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste GRPO sobre Qwen3-1.7B |
| Parametros totales | 1.720.574.976 (1,7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | bf16 (modelo fusionado), nf4 (usada en entrenamiento y evaluación), GGUF Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado y adaptador LoRA), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso, y se ajusta con GRPO, una variante de optimización por política proximal que estima ventajas relativas dentro de un grupo de muestras para la misma pregunta. La recompensa es de ejecución: se ejecuta la consulta generada contra la base de datos y se compara su resultado con el de la consulta de referencia. Esto evita depender de coincidencia exacta de cadenas SQL y premia consultas semánticamente correctas aunque difieran en forma.

El entrenamiento se realizó como QLoRA de 4 bits (nf4) sobre una RTX 3070 Ti Laptop de 8 GB, con datos de Spider filtrados por tasa de acierto (pass-rate filtering). La ablación en dev de Spider muestra que el filtrado aporta 58,5% frente a 57,1% sin filtrar (diferencia no significativa, p=0,34). La receta se replicó con tres semillas (3407, 1 y 2), con resultados muy estables: 61,7%, 61,9% y 61,7% de EX oficial en test de Spider. El autor documenta además dos ejecuciones adicionales con resultados nulos. La inferencia recomendada incluye un reintento ante errores SQL, anclaje de literales, tres filas de ejemplo por tabla en el prompt y poda de esquema (schema pruning).

## Capacidades

- Generación de consultas SQL a partir de preguntas en lenguaje natural, con evaluación por ejecución sobre el esquema.
- Razonamiento multi-paso limitado dentro del prompt: la configuración recomendada encadena reintento ante errores SQL, anclaje de literales y poda de esquema.
- Modo thinking desactivado en la evaluación (thinking off), aunque el modelo base Qwen3 soporta etiquetas think; el ajuste se hizo con decodificación greedy y 256 tokens nuevos.
- Manejo de esquemas con nombres de columna crípticos (evaluado en BIRD), incluyendo el uso de pistas de evidencia experta añadidas al prompt.
- Tolerancia a permutaciones de columnas en la métrica propia del proyecto (multiset EX), lo que refleja cierta robustez ante variaciones de orden.
- Capacidades multilingües: no disponibles; el modelo está entrenado y evaluado solo en inglés.
- Tool calling y function calling: no documentado.
- Soporte de agentes: no documentado.

## Casos de uso

- Asistente de consultas para analistas de datos: el modelo traduce preguntas en inglés a SQL ejecutable sobre un esquema dado, con poda de esquema para reducir el prompt en bases de datos grandes. Es adecuado porque su entrenamiento con recompensa de ejecución prioriza resultados correctos sobre forma exacta.
- Generación de SQL en pipelines de BI: integrado como paso previo a la ejecución en un motor como DuckDB o PostgreSQL, con reintento automático ante errores de sintaxis o columnas inexistentes (la configuración recomendada reduce errores `no such column` de 427 a 280 en BIRD).
- Prototipado en hardware de consumo: al caber en 8 GB de VRAM en nf4 y ofrecer GGUF Q8_0, permite desplegar un generador de SQL local en portátiles para pruebas y demos sin depender de la nube.
- Enseñanza e investigación en RL: el repositorio incluye adaptador LoRA, logs de entrenamiento y código, lo que lo convierte en una referencia reproducible para estudiar GRPO con recompensa de ejecución en modelos pequeños.
- Preprocesado de preguntas sobre bases de datos heredadas: en esquemas con nombres de columna poco descriptivos (caso BIRD), el modelo usa pistas de evidencia y filas de ejemplo para desambiguar, con una tasa de acierto del 30,2% en la configuración recomendada.
- Filtrado y validación de consultas generadas por otros sistemas: puede usarse como generador de candidatos SQL que luego se validan por ejecución, aprovechando que su entrenamiento está alineado con la corrección ejecutable y no con la coincidencia textual.
- Automatización de informes ad hoc: para preguntas simples y moderadas sobre bases de datos pequeñas, la configuración recomendada alcanza 39,6% en BIRD simple, suficiente para borradores que un humano revisa.

## Benchmarks y rendimiento

Resultados de EX (execution accuracy) con decodificación greedy, thinking off, 256 tokens nuevos y nf4. "Oficial" es el script de evaluación de Spider; "Ours" es la métrica propia tolerante a permutación de columnas.

Spider test (2.147 preguntas, 40 bases de datos no vistas):

| Configuración | EX oficial test | EX oficial dev |
|---|---|---|
| Qwen3-1.7B zero-shot | 56,3% | 54,1% |
| Este modelo (GRPO) | 61,7% | 59,0% |
| + reintento ante errores SQL + anclaje de literales | 64,2% | 60,9% |
| + 3 filas de ejemplo por tabla | 65,7% | 63,4% |
| + poda de esquema (recomendada) | 66,3% | 65,9% |

BIRD dev (1.534 preguntas, 11 bases de datos), métrica BIRD EX propia del proyecto:

| Configuración | BIRD EX | Simple | Moderate | Challenging |
|---|---|---|---|---|
| Qwen3-1.7B zero-shot | 20,5% | 27,2% | 10,1% | 11,0% |
| Este modelo (GRPO) | 23,6% | 31,7% | 11,0% | 12,4% |
| Configuración recomendada | 30,2% | 39,6% | 16,2% | 15,2% |

Comparación con Qwen2.5-Coder-1.5B-Instruct en el mismo ajuste:

| Modelo | Spider test oficial | BIRD dev |
|---|---|---|
| Qwen2.5-Coder-1.5B zero-shot | 55,1% | 21,9% |
| Este modelo | 61,7% | 23,6% |
| Coder + pasos de inferencia recomendados | 57,5% | 25,7% |
| Este modelo, configuración recomendada | 66,3% | 30,2% |

Estabilidad entre semillas (Spider test oficial / BIRD dev): semilla 3407, 61,7% / 23,6%; semilla 1, 61,9% / 23,3%; semilla 2, 61,7% / 23,9%. La ganancia media de GRPO sobre zero-shot es de +5,5 puntos en Spider test (rango 5,4–5,6) y +3,1 en BIRD dev (rango 2,8–3,3), con p<0,0001 en todas las comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2–1,5 GB en nf4 (4 bits), unos 2 GB en GGUF Q8_0 y unos 3,5 GB en bf16 para los pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantización de 4 bits; RTX 3070 Ti Laptop (8 GB) fue suficiente para el entrenamiento QLoRA y sirve para inferencia holgada. Para bf16 se recomienda 8 GB o más (RTX 3060 Ti, RTX 4060, A10).
- Cabe en GPU de consumo: sí, en tarjetas de 4–8 GB como RTX 3050, RTX 3060, RTX 4060, RTX 3070 Ti Laptop.
- Opciones de despliegue: transformers (librería declarada), llama.cpp mediante el GGUF Q8_0, text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y presumiblemente Ollama y vLLM a partir del modelo fusionado, aunque no se documentan explícitamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Spider test (EX oficial) | BIRD dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tiny-sql-rl (este modelo) | 1,7B | No disponible | 61,7% (66,3% config. recomendada) | 23,6% (30,2% config. recomendada) | Apache 2.0 | Hugging Face, GGUF incluido |
| Qwen3-1.7B (base) | 1,7B | No disponible | 56,3% | 20,5% | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | No disponible | 55,1% (57,5% con pasos de inferencia) | 21,9% (25,7% con pasos) | Apache 2.0 | Hugging Face |

La comparación con Qwen2.5-Coder-1.5B-Instruct es la más directa por tamaño y tarea. El autor advierte que parte de la ventaja se debe al formato: Coder a menudo explica paso a paso y agota los 256 tokens sin bloque SQL (10–19% de las respuestas), mientras que este modelo fue entrenado con ese prompt exacto. También señala que Coder podría haber visto Spider o el dev de BIRD en preentrenamiento, lo que favorecería a Coder y no se puede comprobar.

## Limitaciones y advertencias

- El nivel absoluto es bajo: en BIRD dev, aproximadamente el 70% de las respuestas siguen siendo incorrectas. No es una cifra de leaderboard ni apta para producción sin revisión humana.
- El modelo está entrenado y evaluado solo en inglés; no se documenta soporte de otros idiomas.
- La ventana de contexto no se especifica en la model card; conviene verificar la de Qwen3-1.7B antes de usarlo con esquemas muy grandes.
- Riesgo de alucinación de columnas y tablas: la configuración recomendada reduce errores `no such column` de 427 a 280 en BIRD, pero no los elimina.
- La evaluación se hizo con decodificación greedy, thinking off y 256 tokens nuevos; otros ajustes de inferencia pueden degradar los resultados.
- Parte de la ventaja frente a Qwen2.5-Coder-1.5B-Instruct se atribuye al formato del prompt y a posibles contaminaciones de preentrenamiento no verificables.
- Las ganancias de las filas de ejemplo (+1,5, p=0,073) y de la poda de esquema (+0,6, p=0,28) no son significativas en test de Spider, aunque sí en dev.
- El filtrado de datos por pass-rate no mostró diferencia significativa frente al entrenamiento sin filtrar (p=0,34).
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos de Spider y BIRD.
- El modelo no documenta soporte de tool calling, agentes ni multimodalidad; no debe asumirse.

## Enlaces

- Hugging Face: https://huggingface.co/Alpericon/tiny-sql-rl
- Repositorio con código, logs de entrenamiento y resultados: https://github.com/alpericon/tiny-sql-rl
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
