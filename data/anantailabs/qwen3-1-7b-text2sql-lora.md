# anantailabs/qwen3-1.7b-text2sql-lora

## Resumen

`anantailabs/qwen3-1.7b-text2sql-lora` es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario anantailabs, que convierte una pregunta en lenguaje natural junto con un esquema SQLite y filas de ejemplo en una única consulta SQLite. El adaptador fue entrenado con SFT (TRL) sobre 2.000 ejemplos del dataset sintético `gretelai/synthetic_text_to_sql`, filtrando únicamente consultas `SELECT` ejecutables en SQLite. El repositorio contiene solo el adaptador (aproximadamente 70 MB, 0,1 GB de tamaño total del repo), por lo que es necesario descargar el modelo base para su uso.

El proyecto se presenta como un ejercicio de aprendizaje realizado en un MacBook Pro (M2 Pro, 16 GB), lo que resulta relevante para desarrolladores que quieran reproducir un ajuste text-to-SQL de bajo coste en hardware de consumo. La mejora principal declarada es de +9,0 ± 6,5 puntos de exactitud de ejecución sobre el modelo base en 200 preguntas de test (46,0% a 55,0%), con un aumento de SQL válido del 90,5% al 97,0%. La licencia es Apache-2.0 y el idioma declarado es inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen/Qwen3-1.7B) |
| Parámetros totales | No disponible para el adaptador; el modelo base Qwen3-1.7B tiene 1,7 mil millones |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible; el ejemplo de uso emplea bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere el modelo base Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parámetros. La configuración LoRA emplea r=16, alpha=32, dropout 0,05 y se aplica a todas las capas lineales. El entrenamiento se realizó con `SFTTrainer` de TRL, con la pérdida calculada únicamente sobre los tokens de la consulta SQL, 2 épocas, tasa de aprendizaje 2e-4 con decaimiento coseno, tamaño de lote efectivo 16 y precisión bf16. Se seleccionó el checkpoint con menor pérdida de validación (0,174, paso 228 de 250).

Los datos provienen de 2.000 ejemplos de `gretelai/synthetic_text_to_sql` (Apache-2.0), filtrando solo consultas `SELECT` cuyo esquema y consulta de referencia se ejecutan en SQLite y devuelven un resultado. El prompt de entrenamiento incluye un mensaje de sistema que instruye a devolver únicamente la consulta SQL, sin explicaciones ni markdown, y el ejemplo de uso indica ejecutar el modelo con el modo de razonamiento desactivado (`enable_thinking=False`, es decir, sin etiquetas think).

## Capacidades

- Generación de consultas SQLite a partir de una pregunta en lenguaje natural y un esquema con filas de ejemplo.
- Soporte de conversación mediante plantilla de chat de Qwen3, con mensaje de sistema y mensaje de usuario.
- Salida restringida a una única consulta SQL, sin explicaciones ni markdown, según el formato de entrenamiento.
- Cobertura de consultas `SELECT` con distintos niveles de complejidad: SQL básico, agregaciones, joins simples y múltiples, operaciones de conjunto, subconsultas y funciones de ventana.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni capacidades multimodales.
- Capacidad multilingüe limitada al inglés según la metadata del repositorio.

## Casos de uso

- Asistente de consultas sobre bases de datos SQLite internas: el adaptador recibe el esquema y una pregunta del usuario y devuelve una consulta ejecutable, útil para herramientas de análisis ad hoc sobre bases pequeñas o medianas.
- Generación de SQL en entornos de desarrollo: integrado en un IDE o notebook, permite traducir preguntas de negocio a consultas `SELECT` sobre el esquema activo, acelerando la exploración de datos.
- Automatización de informes periódicos: para consultas repetitivas sobre tablas con esquemas simples, el modelo puede generar la consulta a partir de una descripción en lenguaje natural y ejecutarse en un pipeline con acceso de solo lectura.
- Educación y formación en SQL: el adaptador sirve como ejemplo reproducible de ajuste LoRA con TRL sobre un modelo de 1,7B, ejecutable en un portátil con 16 GB de RAM.
- Prototipado de interfaces de lenguaje natural sobre bases de datos: permite validar rápidamente una capa text-to-SQL antes de invertir en modelos mayores o en ajustes con datos propios.
- Evaluación de pipelines de generación de SQL: al incluir métricas de exactitud de ejecución y SQL válido sobre 200 preguntas, puede usarse como referencia en pruebas comparativas internas de herramientas text-to-SQL.
- Filtrado y preprocesado de consultas: dado que el 97,0% de las salidas son SQL válido, puede emplearse para generar borradores de consultas que un humano revise antes de ejecutar.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 200 preguntas de test del dataset, equilibradas entre 7 niveles de complejidad. La exactitud de ejecución indica que la consulta predicha devuelve las mismas filas que la consulta de referencia en la base de ejemplo.

| Métrica | Modelo base | Adaptador |
|---|---|---|
| Exactitud de ejecución | 46,0% | 55,0% |
| Exactitud permisiva (ignora columnas extra o reordenadas y redondeo) | 51,5% | 59,5% |
| SQL válido | 90,5% | 97,0% |
| Coincidencia exacta | 8,5% | 19,5% |

Desglose por complejidad:

| Complejidad | n | Modelo base | Adaptador |
|---|---|---|---|
| SQL básico | 29 | 82,8% | 89,7% |
| Agregación | 29 | 65,5% | 72,4% |
| Join simple | 29 | 37,9% | 51,7% |
| Joins múltiples | 29 | 41,4% | 51,7% |
| Operaciones de conjunto | 26 | 26,9% | 46,2% |
| Subconsultas | 29 | 44,8% | 44,8% |
| Funciones de ventana | 29 | 20,7% | 27,6% |

Evaluación de capacidad general con lm-evaluation-harness (zero-shot, sin plantilla de chat):

| Benchmark | n | Modelo base | Adaptador | Cambio (puntos, margen 95%) |
|---|---|---|---|---|
| ARC-Easy (acc) | 500 | 69,4% | 72,4% | +3,0 ± 2,4 |
| HellaSwag (acc) | 500 | 41,8% | 44,2% | +2,4 ± 1,6 |
| HellaSwag (acc_norm) | 500 | 53,4% | 53,8% | +0,4 ± 2,3 |
| MMLU (acc, 9 preguntas por asignatura) | 513 | 59,5% | 61,6% | +2,1 ± 2,1 |

El autor advierte que son benchmarks parciales y que las pequeñas subidas no evidencian una mejor capacidad general.

## Requisitos de hardware

- El adaptador pesa aproximadamente 70 MB (0,1 GB el repositorio) y requiere cargar el modelo base Qwen/Qwen3-1.7B en bf16, lo que implica del orden de 3,4 GB de VRAM solo para pesos, más memoria para el contexto y la caché KV.
- Entrenado en un MacBook Pro con M2 Pro y 16 GB de memoria unificada, lo que indica que el ajuste es viable en hardware de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en bf16; con cuantización del modelo base (no incluida en el adaptador) podría caber en GPUs de gama media como RTX 3060 o superiores.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft`; no se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI con este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anantailabs/qwen3-1.7b-text2sql-lora | 1,7B (base) + LoRA | No disponible | Text-to-SQL SQLite | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Otros modelos text-to-SQL de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente a su propio modelo base: el adaptador mejora la exactitud de ejecución en +9,0 ± 6,5 puntos y el SQL válido en +6,5 puntos. No se dispone de datos de benchmarks frente a otros modelos text-to-SQL en la información proporcionada.

## Limitaciones y advertencias

- El modelo falla en aproximadamente el 45% de las preguntas de evaluación; el autor recomienda revisar el SQL antes de confiar en él y ejecutarlo con acceso de solo lectura.
- Entrenado con datos sintéticos de esquemas pequeños y simples; las bases de datos reales grandes no han sido probadas.
- Solo cubre consultas `SELECT` para SQLite; otros dialectos SQL y operaciones de modificación de datos no están probados.
- Rara vez emplea funciones de ventana, y las subconsultas no mejoraron respecto al modelo base.
- Algunas consultas de referencia del dataset son ambiguas o incorrectas, lo que afecta tanto al entrenamiento como a las métricas.
- El idioma soportado es únicamente inglés.
- El adaptador requiere el modelo base Qwen/Qwen3-1.7B y debe usarse con el modo de razonamiento desactivado (sin etiquetas think) para reproducir el formato de entrenamiento.
- Riesgo de alucinación en esquemas o columnas inexistentes no cuantificado en la información disponible.
- No se documentan sesgos específicos más allá de los heredados del modelo base y del dataset sintético.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/anantailabs/qwen3-1.7b-text2sql-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
