# anantailabs/qwen3-4b-text2sql-lora

## Resumen

`anantailabs/qwen3-4b-text2sql-lora` es un adaptador LoRA de 132 MB entrenado sobre el modelo base Qwen/Qwen3-4B para convertir una pregunta en lenguaje natural junto con un esquema SQLite (y filas de ejemplo) en una única consulta SQLite. Lo desarrolla el usuario anantailabs como proyecto de aprendizaje, entrenado en una NVIDIA A30 alquilada de 24 GB, y se distribuye bajo licencia Apache-2.0. El repositorio contiene solo el adaptador, por lo que es imprescindible descargar también el modelo base.

El problema que aborda es el text-to-SQL restringido a SQLite y a consultas `SELECT`, con un formato de prompt fijo (mensaje de sistema que exige devolver solo la consulta, sin explicación ni Markdown) y con el modo de razonamiento del modelo base desactivado. Es relevante ahora porque demuestra un flujo de ajuste fino ligero (SFT con TRL y PEFT) sobre un modelo de 4B parámetros que cabe en GPU de consumo, con una evaluación honesta que incluye márgenes de error y comprobaciones de olvido catastrófico.

Los resultados son modestos: la precisión de ejecución pasa del 53,5 % del modelo base al 56,5 % con el adaptador, una mejora de +3,0 ± 5,9 puntos que queda dentro del margen de error. El adaptador no muestra degradación apreciable en capacidades generales (ARC-Easy, HellaSwag, MMLU) dentro de los márgenes reportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=16, alpha=32, dropout 0,05, todas las capas lineales) sobre Qwen/Qwen3-4B (transformer decoder-only) |
| Parametros totales | No disponible para el adaptador (132 MB en safetensors); el modelo base Qwen3-4B tiene 4B parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-4B, no especificada) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3-4B, no detalladas aquí) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3-4B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B, un transformer decoder-only de 4B parámetros, mediante LoRA con rango 16, alpha 32, dropout 0,05 y módulos objetivo en todas las capas lineales. El entrenamiento se realizó con `SFTTrainer` de TRL, con la pérdida calculada únicamente sobre los tokens de la consulta SQL, en precisión bf16, 2 épocas, tasa de aprendizaje 2e-4 con decaimiento coseno y tamaño de lote efectivo de 16. Se seleccionó el checkpoint con menor pérdida de validación (0,159, paso 240 de 250).

Los datos provienen de `gretelai/synthetic_text_to_sql` (Apache-2.0): 2.000 ejemplos filtrados para conservar solo consultas `SELECT` cuyo esquema y consulta de referencia se ejecutan en SQLite y devuelven un resultado. El prompt de entrenamiento usa un mensaje de sistema que instruye a devolver solo la consulta SQLite, sin explicación ni Markdown, y el modo de razonamiento del modelo base desactivado (etiquetas think desactivadas mediante `enable_thinking=False`). No se reporta uso de RLHF ni DPO.

## Capacidades

- Generación de consultas SQLite (`SELECT`) a partir de un esquema con filas de ejemplo y una pregunta en lenguaje natural.
- Salida restringida a SQL puro, sin explicaciones ni bloques Markdown, según el formato de prompt de entrenamiento.
- Funcionamiento con el modo de razonamiento del modelo base desactivado (etiquetas think desactivadas).
- Capacidades generales del modelo base Qwen3-4B parcialmente preservadas: ARC-Easy 82,2 %, HellaSwag 48,0 % (acc) / 59,2 % (acc_norm), MMLU 75,8 % en las evaluaciones parciales reportadas.
- No se reporta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Asistente de consultas sobre bases SQLite de desarrollo: el adaptador recibe el esquema y unas filas de ejemplo y devuelve una consulta `SELECT` lista para ejecutar; es adecuado para prototipos y herramientas internas donde el esquema es pequeño y conocido.
- Generación de consultas en cuadernos de análisis de datos: integrado en un flujo de Python con `peft` y `transformers`, permite traducir preguntas de analistas a SQL sobre ficheros `.db` locales antes de revisar la consulta manualmente.
- Enseñanza y demostración de ajuste fino con LoRA: el repositorio sirve como ejemplo reproducible de SFT con TRL sobre un modelo de 4B, con evaluación de precisión de ejecución y comprobación de olvido catastrófico.
- Automatización de informes sobre esquemas pequeños: para preguntas de agregación y uniones simples (donde el adaptador obtiene 75,9 % y 58,6 % respectivamente) puede generar borradores de consulta que un humano valida antes de ejecutar.
- Evaluación comparativa de adaptadores text-to-SQL: el conjunto de métricas reportadas (precisión de ejecución, precisión laxa, SQL válido, coincidencia exacta) y el desglose por complejidad sirven como plantilla de evaluación para otros adaptadores.
- Filtrado previo en pipelines de datos: con acceso de solo lectura a la base, el modelo puede proponer consultas para extraer subconjuntos de datos que luego se revisan en un paso de validación automática (por ejemplo, comprobando que la consulta es válida y no contiene escrituras).

## Benchmarks y rendimiento

Evaluación sobre 200 preguntas reservadas del split de test del dataset, equilibradas en 7 niveles de complejidad. La precisión de ejecución indica que la consulta predicha devuelve las mismas filas que la consulta de referencia sobre la base de ejemplo.

| Metrica | Modelo base | Este adaptador |
|---|---|---|
| Precisión de ejecución | 53,5 % | 56,5 % |
| Precisión laxa (ignora columnas extra o reordenadas y redondeo) | 59,0 % | 64,0 % |
| SQL válido | 98,0 % | 97,5 % |
| Coincidencia exacta | 11,0 % | 17,5 % |

La mejora en precisión de ejecución es de +3,0 ± 5,9 puntos (margen del 95 %, mismas preguntas): 21 preguntas ganadas y 15 perdidas. El propio autor indica que está dentro del margen de error y que el test no demuestra una mejora clara sobre el modelo base.

Desglose por complejidad (n por categoría entre 26 y 29):

| Complejidad | n | Modelo base | Este adaptador |
|---|---|---|---|
| SQL básico | 29 | 82,8 % | 89,7 % |
| Agregación | 29 | 75,9 % | 75,9 % |
| Unión simple | 29 | 48,3 % | 58,6 % |
| Uniones múltiples | 29 | 51,7 % | 62,1 % |
| Operaciones de conjunto | 26 | 30,8 % | 34,6 % |
| Subconsultas | 29 | 58,6 % | 44,8 % |
| Funciones de ventana | 29 | 24,1 % | 27,6 % |

Evaluación de capacidad general con `lm-evaluation-harness` (zero-shot, sin plantilla de chat):

| Benchmark | n | Modelo base | Este adaptador | Cambio (puntos, margen 95 %) |
|---|---|---|---|---|
| ARC-Easy (acc) | 500 | 80,4 % | 82,2 % | +1,8 ± 2,0 |
| HellaSwag (acc) | 500 | 48,8 % | 48,0 % | -0,8 ± 1,5 |
| HellaSwag (acc_norm) | 500 | 58,8 % | 59,2 % | +0,4 ± 2,3 |
| MMLU (acc, 9 preguntas por asignatura) | 513 | 75,0 % | 75,8 % | +0,8 ± 2,0 |

Todos los cambios están dentro de su margen; no hay signo de olvido. Son benchmarks parciales y no deben compararse con puntuaciones publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 132 MB y el modelo base Qwen3-4B en bf16 requiere del orden de 8-9 GB de VRAM (estimación estándar para 4B parámetros; no reportada por el autor).
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA A30 de 24 GB. Para inferencia, cualquier GPU con al menos ~10 GB de VRAM en bf16; con cuantización de 4 bits el modelo base puede caber en GPUs de consumo de 8 GB o menos (no verificado en la información proporcionada).
- Cabe en GPU de consumo: sí, en principio con cuantización del modelo base; no hay datos de latencia ni throughput reportados.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` (`PeftModel.from_pretrained`) con `torch.bfloat16`. No se reportan pruebas con vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA sobre Qwen3-4B, sería necesario fusionar el adaptador con el modelo base o usar soporte de adaptadores de la herramienta correspondiente (no verificado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos text-to-SQL en la información disponible. La única comparación reportada es contra su propio modelo base, Qwen/Qwen3-4B (ver tabla de benchmarks): el adaptador mejora la coincidencia exacta (17,5 % frente a 11,0 %), la precisión laxa (64,0 % frente a 59,0 %) y la precisión de ejecución (56,5 % frente a 53,5 %, dentro del margen de error), pero empeora en subconsultas (44,8 % frente a 58,6 %) y mantiene prácticamente igual el SQL válido (97,5 % frente a 98,0 %).

| Modelo | Parametros | Contexto | Precisión de ejecución (200 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-4B (base) | 4B | No disponible | 53,5 % | Apache-2.0 (modelo base) | Hugging Face |
| anantailabs/qwen3-4b-text2sql-lora | Adaptador LoRA sobre 4B | No disponible | 56,5 % | Apache-2.0 | Hugging Face |
| Otros modelos text-to-SQL | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador falla en el 43,5 % de las preguntas de evaluación: hay que revisar el SQL antes de confiar en él y ejecutarlo con acceso de solo lectura.
- Entrenado con datos sintéticos de esquemas pequeños y simples; las bases de datos reales grandes no están probadas.
- Solo cubre consultas `SELECT` para SQLite; otros dialectos SQL y operaciones de modificación de datos no están probados.
- Uso escaso de funciones de ventana (6 de 29 preguntas en esa categoría) y empeoramiento en subconsultas respecto al modelo base (44,8 % frente a 58,6 %).
- Algunas preguntas y consultas de referencia del dataset son ambiguas o incorrectas, lo que afecta tanto al entrenamiento como a las puntuaciones.
- Solo inglés; no se reporta soporte multilingüe.
- La mejora sobre el modelo base está dentro del margen de error estadístico; no debe presentarse como una mejora demostrada.
- Licencia Apache-2.0 en el adaptador; el uso comercial está permitido siempre que se cumplan las condiciones de la licencia y la del modelo base.
- Riesgo de alucinación en nombres de tablas o columnas no presentes en el esquema, no cuantificado en la información disponible.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/anantailabs/qwen3-4b-text2sql-lora
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento gretelai/synthetic_text_to_sql: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
