# jke-kang/showme-1.5b-v3

## Resumen

ShowMe-1.5B-v3 es un modelo de lenguaje de 1.543.714.304 parámetros (aproximadamente 1,5B), desarrollado por Null Labs y publicado bajo el identificador `jke-kang/showme-1.5b-v3` en Hugging Face. Se trata de un ajuste fino (fine-tuning) mediante LoRA del modelo base `Qwen/Qwen2.5-Coder-1.5B-Instruct`, con pesos fusionados y publicados en formato safetensors. Su propósito no es la generación de texto genérica, sino una tarea muy concreta: convertir una tabla de hoja de cálculo y una pregunta en lenguaje natural en una lista JSON ordenada de interpretaciones de fórmula competidoras y conductualmente distintas, expresadas en el DSL de ShowMe, o devolver una lista vacía (`[]`) para abstenerse cuando la pregunta no puede expresarse como una fórmula escalar sobre una única tabla.

La relevancia del modelo radica en su enfoque en la desambiguación y la abstención controlada. En lugar de forzar una única respuesta ante preguntas ambiguas (por ejemplo, "ingresos medios por cliente", que puede resolverse de varias maneras legítimas), el modelo devuelve varias lecturas alternativas y deja que el motor ShowMe las evalúe y clarifique con el usuario. La versión v3 añade aproximadamente un 20% de ejemplos sintéticos de abstención fuera de alcance, lo que reduce las respuestas inventadas ante consultas que el DSL no puede representar.

Es un modelo pequeño, con licencia Apache 2.0, pensado para ejecutarse en GPU de consumo (el entrenamiento se realizó en una RTX 4070 Ti) y para integrarse en una aplicación de hoja de cálculo asistida por IA. No dispone de información publicada sobre longitud de contexto, idiomas soportados ni benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (derivado de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (recomendado en GPU); GGUF Q8_0 disponible en `jke-kang/showme-1.5b-v3-gguf` para CPU |
| Idiomas soportados | No disponible (la model card no declara idiomas; las preguntas de ejemplo están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,1 GB); GGUF Q8_0 en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-Coder-1.5B-Instruct`, un transformer denso de la familia Qwen2 orientado a código. Sobre ese base se aplicó un ajuste fino mediante LoRA con rango `r=16` y `alpha=32` sobre todas las proyecciones de atención y MLP, con enmascaramiento de pérdida de entropía cruzada solo en las respuestas del asistente (assistant-only loss masking). Se entrenó durante 1 época con tasa de aprendizaje `lr=2e-4` y planificador coseno, y los pesos LoRA se fusionaron en un único conjunto de safetensors. El entrenamiento se ejecutó en una RTX 4070 Ti (job `job_031`).

Los datos de entrenamiento son 3.800 ejemplos puramente sintéticos distribuidos en 17 dominios de oficina y enciclopédicos, con 3 dominios adicionales reservados para validación sintética. Aproximadamente el 80% son fórmulas multi-lectura verificadas por ejecución y el 20% son abstenciones fuera de alcance (`[]`). La novedad de v3 es precisamente ese bloque de abstención: ejemplos derivados de la especificación del DSL que cubren búsquedas de entidades o celdas como cadenas, preguntas de argmax/argmin por nombre, listas de filas, top-N/ranking/ordenación, estadísticas no soportadas (mediana, percentil, desviación estándar, correlación), tendencias temporales, manipulación de texto, gráficos, edición de hojas y consultas sobre columnas inexistentes, emparejados de forma contrastiva con formulaciones imperativas naturales dentro de alcance ("Give me...", "Show...", "Add up...").

La model card advierte explícitamente de que los conjuntos de evaluación de desarrollo (`gen_dev`) y de abstención (`gen_oos`) influyeron en el diseño de los patrones de v2/v3, por lo que sus puntuaciones deben interpretarse como diagnósticos de desarrollo y no como afirmaciones de generalización. Los conjuntos retenidos (WTQ-50, Twins), `data/scope_blind.json` y `data/gen_oos.py` no se inspeccionaron durante el diseño ni el entrenamiento.

## Capacidades

- Síntesis de fórmulas de hoja de cálculo en el DSL de ShowMe a partir de una tabla y una pregunta en lenguaje natural.
- Generación de múltiples lecturas alternativas y conductualmente distintas de una misma pregunta, devueltas como lista JSON ordenada.
- Abstención explícita devolviendo `[]` cuando la consulta queda fuera del alcance del DSL (estadísticas no soportadas, manipulación de texto, gráficos, edición de hojas, columnas inexistentes, etc.).
- Desambiguación conversacional: el modelo está pensado para ser interpelado por el motor ShowMe con preguntas aclaratorias simuladas o reales.
- Generación de texto y código en el dominio del DSL de ShowMe (hereda capacidades generales del base Qwen2.5-Coder-1.5B-Instruct, aunque no están documentadas en la model card).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de hoja de cálculo en navegador: integrado en la interfaz local `python -m showme.web`, el modelo recibe una tabla CSV y una pregunta del usuario y devuelve las interpretaciones candidatas de la fórmula; el motor ShowMe las evalúa y pregunta al usuario cuál encaja. Es adecuado porque el modelo está entrenado específicamente para producir varias lecturas en lugar de una sola respuesta forzada.
- Generación de fórmulas en CLI para analistas de datos: mediante `python -m showme clarify data.csv "Average revenue per customer" --out result.xlsx`, el modelo traduce preguntas de negocio en fórmulas ejecutables y exporta el resultado a Excel. Su tamaño de 1,5B permite ejecutarlo en un portátil con GPU de consumo o en CPU con la cuantización GGUF Q8_0.
- Desambiguación de métricas de negocio: ante preguntas como "ingresos medios por cliente", el modelo devuelve varias fórmulas que difieren en cómo se agrega o se filtra; un sistema de BI puede presentarlas al usuario para que elija la definición correcta, reduciendo errores de interpretación en informes.
- Control de abstención en pipelines de datos: el bloque de entrenamiento de abstención (aproximadamente 20% de los ejemplos) permite que el modelo rechace consultas que el DSL no puede expresar (medianas, percentiles, correlaciones, tendencias temporales), evitando que un sistema automático genere fórmulas inválidas o engañosas.
- Evaluación de calidad de preguntas en encuestas o formularios: el modelo puede clasificar si una pregunta sobre una tabla es respondible con una fórmula escalar de una sola tabla o si requiere procesamiento adicional, sirviendo como filtro previo en un flujo de análisis de datos.
- Investigación en desambiguación y abstención en LLM pequeños: el modelo y su conjunto de evaluación retenido (WTQ-50, Twins) sirven como banco de pruebas para estudiar cómo modelos de 1,5B manejan la ambigüedad y la abstención frente a modelos de 7B, con la ventaja de que todo el código y los datos sintéticos son reproducibles.
- Prototipado educativo de agentes de hoja de cálculo: al ser Apache 2.0 y caber en una RTX 4070 Ti, es adecuado para cursos y talleres donde se quiera mostrar el ciclo completo de fine-tuning LoRA, fusión de pesos y despliegue local sin depender de infraestructura en la nube.

## Benchmarks y rendimiento

La model card publica una evaluación de transferencia retenida sobre el motor ShowMe congelado (`8cb0f5e`), con respuestas simuladas perfectas (sin estudio con humanos). Una tarea se considera resuelta solo si el programa DSL devuelto coincide con la referencia en la tabla actual y en todas las sondas de transferencia (12 sondas en WTQ-50, 11 en Twins). Las abstenciones y las agrupaciones vacías cuentan como fallos. La evaluación verifica solo la evaluación del DSL, no el recálculo del `.xlsx`.

| Política | WTQ-50 (/50) | Twins (/48) | Twins Both (/24) | Media de preguntas (WTQ / Twins) |
|---|---:|---:|---:|---:|
| Primera elección del modelo | 18 | 10 | 0 | 0 / 0 |
| Pedir la respuesta exacta de hoy | 20 | 18 | 4 | 0,90 / 0,96 |
| Edición aleatoria pequeña ≤1Q | 21,75 [20–24] | 16,90 [15–19] | 3,10 [1–5] | 0,88 / 0,79 |
| Edición aleatoria con vocabulario ShowMe ≤1Q | 20,70 [18–24] | 18,65 [16–21] | 4,70 [3–7] | 0,90 / 0,83 |
| **ShowMe ≤1Q** | **27** | **21** | **7** | 0,90 / 0,83 |
| **ShowMe ≤3Q** | **28** | **25** | **11** | 1,20 / 1,40 |

Con ≤3 preguntas, ShowMe-1.5B-v3 en modo greedy recuperó todas las tareas cuya fórmula de referencia llegó al grupo de candidatos (28/50 en WTQ, 25/48 en Twins), pero las interpretaciones ausentes siguieron siendo sustanciales: se abstuvo en 11 tareas de WTQ y 12 de Twins, y devolvió un programa que falló la prueba estricta, pese a haber recibido feedback simulado perfecto cuando se le preguntó, en 11/50 de WTQ y 11/48 de Twins (seis de esos 11 casos de Twins no hicieron ninguna pregunta de previsualización porque el grupo de candidatos no se separaba).

La model card indica además que el techo general de transferencia más alto lo alcanzó el modelo sin ajustar `Qwen2.5-Coder-7B-Instruct` con 8 muestras, no los modelos ajustados. En una comprobación ciega de abstención con decodificación greedy, el 7B sin ajustar respondió 11/30 preguntas fuera de alcance, frente a 2/30 de ShowMe-1.5B-v3. El tiempo de ejecución completo fue de aproximadamente 15 minutos para el 7B (`job_044`) frente a aproximadamente 1 minuto para el 1,5B (`job_040`) en una RTX 4070 Ti.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,543.714.304 parámetros en fp16, los pesos ocupan aproximadamente 3,1 GB; sumando caché KV y overhead de ejecución, se estiman entre 4 y 6 GB de VRAM para contextos moderados. La model card no publica una cifra exacta.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM puede ejecutar el modelo en fp16. El entrenamiento se realizó en una RTX 4070 Ti, lo que indica que esa clase de GPU es suficiente para ajuste y despliegue.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB), RTX 4070 Ti, RTX 4090, entre otras. Para CPU sin GPU ni PyTorch, la model card remite al GGUF Q8_0 en `jke-kang/showme-1.5b-v3-gguf`.
- Opciones de despliegue: la model card documenta el motor ShowMe (`python -m showme.web` y `python -m showme clarify`) con la opción `--full-precision` para fp16 en GPU. Los tags del Hub incluyen `text-generation-inference` y `endpoints_compatible`, lo que sugiere compatibilidad con TGI y endpoints. No se documenta despliegue con vLLM, Ollama o llama.cpp, aunque el GGUF Q8_0 permite su uso con motores compatibles con GGUF.
- Latencia y throughput estimados: la model card indica aproximadamente 1 minuto para una ejecución completa de `job_040` (1,5B, fp16, greedy) en una RTX 4070 Ti, frente a aproximadamente 15 minutos para el 7B en NF4 (`job_044`). No se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea ShowMe | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShowMe-1.5B-v3 | 1,5B | No disponible | WTQ-50: 28/50 con ≤3Q; Twins: 25/48 con ≤3Q | Apache 2.0 | Hugging Face (`jke-kang/showme-1.5b-v3`) y GGUF Q8_0 |
| Qwen2.5-Coder-1.5B-Instruct (base sin ajustar) | 1,5B | No disponible | Inferior al ajustado en greedy (la model card señala una ganancia grande del fine-tuning a 1,5B) | Apache 2.0 | Hugging Face (`Qwen/Qwen2.5-Coder-1.5B-Instruct`) |
| Qwen2.5-Coder-7B-Instruct (sin ajustar, 8 muestras) | 7B | No disponible | Techo de transferencia más alto de la comparativa; 11/30 respuestas en preguntas fuera de alcance frente a 2/30 del 1,5B | Apache 2.0 | Hugging Face (`Qwen/Qwen2.5-Coder-7B-Instruct`) |

La comparativa se limita a los modelos mencionados en la model card. No se dispone de datos de otros modelos de la misma categoría (síntesis de fórmulas de hoja de cálculo) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos. Al entrenarse con datos puramente sintéticos en 17 dominios de oficina y enciclopédicos, el modelo puede generalizar mal fuera de esos dominios.
- Riesgo de alucinación: la model card reconoce que, incluso con feedback simulado perfecto, el modelo devolvió programas que fallaron la prueba estricta en 11/50 tareas de WTQ y 11/48 de Twins. La abstención reduce pero no elimina este riesgo.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada. Los idiomas soportados no están declarados; las preguntas de ejemplo están en inglés, por lo que el rendimiento en castellano no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución. No obstante, el modelo base Qwen2.5-Coder-1.5B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveats para producción: la model card advierte de que las puntuaciones de `gen_dev` y `gen_oos` son diagnósticos de desarrollo, no afirmaciones de generalización, porque esos conjuntos influyeron en el diseño de los patrones de v2/v3. Las referencias de WTQ-50 son interpretaciones de Null Labs que coinciden con respuestas publicadas, no verificadas por los autores originales, y las tablas públicas pueden aparecer en el preentrenamiento. La evaluación se hizo con respuestas simuladas perfectas, no con usuarios reales. Las puntuaciones de Twins están limitadas por diseño a 24/48 en primera ronda sin feedback. El GGUF Q8_0 no se evaluó en las ejecuciones fp16 en GPU.
- El modelo está especializado en el DSL de ShowMe; fuera de esa tarea no se documenta su comportamiento y no debe asumirse que mantenga las capacidades generales del base Qwen2.5-Coder-1.5B-Instruct.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jke-kang/showme-1.5b-v3
- GGUF Q8_0: https://huggingface.co/jke-kang/showme-1.5b-v3-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- WikiTableQuestions (Pasupat & Liang, CC BY-SA 4.0): no se proporciona URL en la información disponible
- Repositorio del motor ShowMe: no se proporciona URL en la información disponible
- Paper o blog de Null Labs: no se proporciona URL en la información disponible
