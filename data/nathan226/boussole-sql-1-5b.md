# Nathan226/Boussole-SQL-1.5B

## Resumen

Boussole-SQL-1.5B es un adaptador LoRA (PEFT) de rango 32 entrenado mediante QLoRA supervisado sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, en un checkpoint fijado (commit `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`). Lo publica el autor Nathan226 (Kabore Wendenda Nathanael) como parte del proyecto Boussole, orientado a asistentes de ventas que traducen lenguaje natural a consultas SQL estructuradas y devuelven una decisión SQL.

El modelo resuelve la tarea text-to-SQL en un escenario muy acotado: generar una consulta SQL válida junto con una decisión estructurada, pensada para integrarse en un asistente de ventas con acceso de solo lectura a base de datos. Su relevancia radica en que demuestra un caso de ajuste fino ligero (0,1 GB de repositorio, adaptador sobre un modelo de 1.5B) desplegable en hardware modesto, aunque con métricas de éxito moderadas y sin garantías de corrección intrínseca.

No es un modelo autónomo: requiere el checkpoint base de Qwen2.5-1.5B-Instruct y el formato de prompt original del proyecto. La licencia del adaptador y del modelo base es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA de rango 32 |
| Parametros totales | No disponible de forma explícita; el adaptador LoRA se distribuye como PEFT (repositorio de 0,1 GB) sobre un modelo base de 1.5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Entrenamiento con QLoRA en NF4; el adaptador se publica en safetensors (PEFT) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador PEFT en safetensors (no son pesos fusionados independientes) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 acoplado al checkpoint base Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parámetros. El ajuste se realizó con QLoRA (cuantización NF4 del base durante el entrenamiento) y supervisión fina (SFT) sobre la tarea text-to-SQL del proyecto Boussole, que produce una decisión SQL estructurada a partir de una petición en lenguaje natural.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. El adaptador requiere el checkpoint base fijado y el formato de prompt original; no se ha publicado una versión fusionada en pesos estándar. La evaluación reportada se realizó sobre un conjunto de test congelado con cuantización NF4.

## Capacidades

- Generación de texto orientada a text-to-SQL: traduce una petición en lenguaje natural a una consulta SQL y a una decisión estructurada.
- Salida con formato estructurado: la model card reporta 134/139 salidas con formato válido en el test congelado.
- Ejecución de consultas SQL: 44/120 consultas ejecutadas correctamente en el test.
- Razonamiento sobre esquema y semántica de consulta en el dominio de ventas del proyecto Boussole.
- Capacidades heredadas del base Qwen2.5-1.5B-Instruct (generación general, instrucciones), aunque no están documentadas ni evaluadas para este adaptador.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Consulta de ventas en lenguaje natural: un usuario pregunta en lenguaje natural por métricas de ventas y el modelo genera la consulta SQL correspondiente para ejecutarla contra una base de datos de solo lectura, con validación posterior de las filas devueltas.
- Asistente interno de informes: integrado en un panel de negocio para traducir preguntas de analistas a consultas SQL sobre tablas de ventas, siempre con inspección humana de la semántica devuelta.
- Prototipado de interfaces text-to-SQL: base ligera (adaptador de 0,1 GB sobre 1.5B) para experimentar con pipelines de generación de SQL en entornos de desarrollo con GPU de consumo.
- Filtrado y decisión estructurada en flujos de ventas: el modelo emite una decisión SQL estructurada que puede alimentar un motor de reglas o un guard de permisos de solo lectura antes de ejecutar la consulta.
- Evaluación de guardas de seguridad: el proyecto reporta dos violaciones de permisos detectadas en el test, por lo que el adaptador sirve como caso de estudio para validar guardas de solo lectura y detección de consultas no permitidas.
- Investigación sobre QLoRA en dominios verticales: referencia reproducible (checkpoint base fijado, licencia Apache-2.0, evidencia de entrenamiento en el portfolio del autor) para estudiar el ajuste fino ligero de modelos de 1.5B en tareas SQL.
- Generación de consultas en entornos con recursos limitados: al ser un adaptador PEFT sobre un modelo de 1.5B, puede desplegarse en GPUs de consumo con cuantización, aunque las métricas de éxito son moderadas y exigen validación.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el test congelado (evaluación en NF4):

| Metrica | Resultado |
|---|---|
| Task success | 44/139 (31,65 %) |
| SQL execution | 44/120 (36,67 %) |
| Valid format | 134/139 |
| Numeric accuracy | 5/120 |
| Permission violations | 2 detectadas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre Qwen2.5-1.5B-Instruct, el requisito depende del modelo base y de la cuantización elegida (el entrenamiento se hizo en NF4).
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí, al ser un modelo base de 1.5B con adaptador LoRA, aunque no se documentan GPUs concretas ni requisitos verificados.
- Opciones de despliegue: PEFT (carga del adaptador sobre el checkpoint base fijado con el formato de prompt original); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boussole-SQL-1.5B (adaptador LoRA) | Base 1.5B + LoRA r=32 | No disponible | Task success 31,65 %; SQL execution 36,67 % (test congelado NF4) | Apache-2.0 | Hugging Face (PEFT) |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1.5B | No disponible | No evaluado para text-to-SQL en esta ficha | Apache-2.0 | Hugging Face |
| Alternativas text-to-SQL de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El propio autor advierte de que la salida no es intrínsecamente segura ni correcta; requiere el guard de servicio de solo lectura original, inspección de las filas devueltas y validación semántica independiente.
- Métricas moderadas: 31,65 % de éxito de tarea y 36,67 % de ejecución SQL correcta en el test congelado; precisión numérica de solo 5/120.
- Se detectaron dos violaciones de permisos en la evaluación, lo que evidencia riesgo de generar consultas no autorizadas si no se aplica un guard.
- No debe usarse sobre datos sensibles.
- Es un adaptador PEFT, no pesos fusionados: requiere el checkpoint base exacto y el formato de prompt original; no es intercambiable con otras variantes del base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el autor recomienda validación independiente de la semántica.
- Limitaciones de contexto e idioma: no documentadas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen2.5-1.5B-Instruct, cuya licencia Apache-2.0 también aplica a sus pesos.
- Caveat de producción: sin el guard de solo lectura y sin validación de resultados, el modelo no es apto para ejecución directa de consultas en entornos productivos.

## Enlaces

- Hugging Face: https://huggingface.co/Nathan226/Boussole-SQL-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Proyecto original: https://github.com/kabNath/boussole-assistant-ventes
- Evidencia de entrenamiento y despliegue: https://github.com/kabNath/boussole-assistant-ventes/tree/master/results/portfolio
