# anantailabs/qwen3-8b-text2sql-lora

## Resumen
`anantailabs/qwen3-8b-text2sql-lora` es un adaptador LoRA sobre el modelo base Qwen/Qwen3-8B, desarrollado por anantailabs, que convierte una pregunta en lenguaje natural junto con un esquema SQLite y filas de ejemplo en una única consulta SQLite. El adaptador se entrenó con supervisión (SFT) sobre 2.000 ejemplos filtrados del dataset `gretelai/synthetic_text_to_sql`, restringidos a consultas `SELECT` ejecutables en SQLite. El repositorio contiene solo el adaptador (unos 175 MB, 0,2 GB de repo), por lo que requiere cargar el modelo base Qwen3-8B.

La relevancia de esta ficha radica en que documenta un caso de ajuste fino pequeño y honesto: el propio autor reporta una ganancia de exactitud de ejecución de +4,5 puntos (54,0% a 58,5%) que queda dentro del margen de error de ±5,6 puntos, por lo que no demuestra una mejora clara sobre el modelo base. Aun así, el adaptador no muestra señales de olvido en benchmarks generales (ARC-Easy, HellaSwag, MMLU) y sirve como referencia reproducible de un pipeline LoRA + TRL SFTTrainer para text-to-SQL en SQLite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32, dropout 0,05, todas las capas lineales) sobre Qwen/Qwen3-8B (transformer decoder-only) |
| Parametros totales | No disponible (el adaptador ocupa 175 MB; el modelo base Qwen3-8B tiene 8.000 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó en bf16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento
El adaptador aplica LoRA con rango 16, alpha 32, dropout 0,05 sobre todas las capas lineales del modelo base Qwen/Qwen3-8B. El entrenamiento se realizó con `SFTTrainer` de TRL en una NVIDIA A30 alquilada (24 GB), durante 2 épocas, con tasa de aprendizaje 2e-4 y decaimiento coseno, tamaño de lote efectivo 16 y precisión bf16. La pérdida se calcula únicamente sobre la consulta SQL generada, no sobre el prompt. Se seleccionó el checkpoint con menor pérdida de validación (0,144, paso 250 de 250).

Los datos proceden de `gretelai/synthetic_text_to_sql` (Apache-2.0): 2.000 ejemplos filtrados para conservar solo consultas `SELECT` cuyo esquema y consulta de referencia se ejecutan en SQLite y devuelven un resultado. El formato de prompt de entrenamiento es conversacional con un mensaje de sistema que instruye a devolver solo la consulta SQL sin explicación ni Markdown, y con el modo de razonamiento desactivado (`enable_thinking=False`). No se documenta uso de RLHF ni DPO.

## Capacidades
- Generación de consultas SQLite a partir de un esquema con filas de ejemplo y una pregunta en lenguaje natural.
- Salida restringida a una única consulta SQL, sin explicaciones ni Markdown, según el formato de prompt de entrenamiento.
- Soporte conversacional mediante plantilla de chat del modelo base, con etiquetas think desactivadas en el uso recomendado.
- Capacidad multilingüe limitada: el adaptador se entrenó y evalúa solo en inglés.
- Capacidades generales heredadas del modelo base (razonamiento, código, matemáticas) verificadas parcialmente con lm-evaluation-harness.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso específico para este adaptador.

## Casos de uso
- Asistente de consultas analíticas sobre bases SQLite pequeñas: el modelo recibe el esquema y una pregunta y devuelve una consulta `SELECT`; es adecuado para prototipos y herramientas internas donde el esquema es simple y el volumen de datos moderado.
- Generación de SQL en cuadernos de análisis de datos: integrado en un flujo con pandas/SQLite para traducir preguntas de negocio a consultas ejecutables, con revisión humana obligatoria dado el 41,5% de respuestas incorrectas.
- Educación y formación en SQL: sirve como generador de ejemplos de consultas para niveles básicos y de agregación, donde el adaptador alcanza 93,1% y 79,3% de exactitud de ejecución respectivamente.
- Evaluación de pipelines LoRA + TRL: el repositorio documenta configuración, métricas y márgenes de error, por lo que es útil como referencia reproducible para comparar técnicas de ajuste fino en text-to-SQL.
- Benchmarking interno de text-to-SQL en SQLite: el conjunto de 200 preguntas balanceadas por 7 niveles de complejidad y las métricas de exactitud de ejecución, exactitud laxa, SQL válido y coincidencia exacta permiten replicar la evaluación.
- Generación de consultas con funciones de ventana en escenarios acotados: aunque el adaptador solo resuelve 6 de 29 preguntas de esa categoría (34,5% frente a 24,1% del base), puede usarse como punto de partida con validación posterior.
- Integración en herramientas de solo lectura: dado que el adaptador solo genera `SELECT` y el autor recomienda ejecutar con acceso de solo lectura, encaja en visores de bases de datos o asistentes de exploración de esquemas.

## Benchmarks y rendimiento

Evaluación sobre 200 preguntas reservadas del split de test del dataset, balanceadas por 7 niveles de complejidad. La exactitud de ejecución indica que la consulta predicha devuelve las mismas filas que la consulta de referencia sobre la base de ejemplo.

| Metrica | Modelo base | Adaptador |
|---|---|---|
| Exactitud de ejecución | 54,0% | 58,5% |
| Exactitud laxa (ignora columnas extra o reordenadas y redondeo) | 60,0% | 64,5% |
| SQL valido | 97,5% | 97,0% |
| Coincidencia exacta | 16,5% | 18,5% |

La ganancia en exactitud de ejecución es de +4,5 ± 5,6 puntos (margen del 95%, mismas preguntas): 21 preguntas ganadas y 12 perdidas. El autor indica que está dentro del margen de error y que la prueba no muestra una mejora clara sobre el modelo base.

| Complejidad | n | Modelo base | Adaptador |
|---|---|---|---|
| SQL basico | 29 | 86,2% | 93,1% |
| Agregacion | 29 | 69,0% | 79,3% |
| Un join | 29 | 48,3% | 55,2% |
| Multiples joins | 29 | 55,2% | 55,2% |
| Operaciones de conjunto | 26 | 38,5% | 38,5% |
| Subconsultas | 29 | 55,2% | 51,7% |
| Funciones de ventana | 29 | 24,1% | 34,5% |

Evaluación de capacidad general con lm-evaluation-harness (zero-shot, sin plantilla de chat):

| Benchmark | n | Modelo base | Adaptador | Cambio (puntos, margen 95%) |
|---|---|---|---|---|
| ARC-Easy (acc) | 500 | 83,8% | 83,0% | -0,8 ± 1,8 |
| HellaSwag (acc) | 500 | 52,4% | 52,2% | -0,2 ± 1,3 |
| HellaSwag (acc_norm) | 500 | 64,4% | 64,8% | +0,4 ± 1,8 |
| MMLU (acc, 9 preguntas por asignatura) | 513 | 77,2% | 78,4% | +1,2 ± 1,9 |

El autor señala que no hay signo de olvido y que los cambios quedan dentro de sus márgenes, pero advierte de que son benchmarks parciales y no deben compararse con puntuaciones publicadas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador ocupa 175 MB y el modelo base Qwen3-8B en bf16 requiere aproximadamente 16 GB de VRAM; en cuantizaciones de 4 bits del base cabe en torno a 5-6 GB, aunque no se documenta el comportamiento del adaptador con base cuantizado.
- GPU de entrenamiento documentada: NVIDIA A30 de 24 GB, alquilada, suficiente para el ajuste LoRA con bf16.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamaño del base, cabría en GPU consumer de 24 GB (por ejemplo RTX 4090) en bf16, y en GPU consumer de 12-16 GB con cuantizacion del base, sin datos verificados para el adaptador.
- Opciones de despliegue: carga mediante `peft` y `transformers` (ejemplo oficial con `PeftModel.from_pretrained` y `AutoModelForCausalLM`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anantailabs/qwen3-8b-text2sql-lora | Adaptador LoRA (175 MB) sobre Qwen3-8B (8.000 millones) | No disponible | 58,5% exactitud de ejecución en 200 preguntas SQLite | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-8B (modelo base) | 8.000 millones | No disponible en la informacion proporcionada | 54,0% exactitud de ejecución en el mismo conjunto | No disponible en la informacion proporcionada | Hugging Face |
| Alternativas de text-to-SQL del mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros adaptadores o modelos comparables en la informacion proporcionada; la unica comparacion documentada es frente al modelo base Qwen/Qwen3-8B.

## Limitaciones y advertencias
- El adaptador falla en el 41,5% de las preguntas de evaluación; el autor recomienda revisar el SQL antes de confiar en él y ejecutarlo con acceso de solo lectura.
- Entrenado con datos sintéticos de esquemas pequeños y simples; bases de datos reales grandes no están probadas.
- Solo se entrenó con consultas `SELECT` para SQLite; otros dialectos SQL y operaciones de modificación de datos no están probados.
- Uso escaso de funciones de ventana: solo resuelve 6 de 29 preguntas de esa categoría (34,5%).
- Las subconsultas empeoran respecto al modelo base (51,7% frente a 55,2%, 29 preguntas).
- Algunas preguntas y consultas de referencia del dataset son ambiguas o incorrectas, lo que afecta tanto al entrenamiento como a las puntuaciones.
- La ganancia sobre el modelo base (+4,5 ± 5,6 puntos) está dentro del margen de error; no hay evidencia estadística de mejora clara.
- Idiomas: solo inglés; no se documenta soporte multilingüe del adaptador.
- Licencia Apache-2.0 en el adaptador; las condiciones del modelo base deben consultarse por separado, aunque no se detallan en la informacion proporcionada.
- Los benchmarks generales son parciales (subconjuntos de 500-513 preguntas) y no deben compararse con puntuaciones publicadas.
- Requiere cargar el modelo base Qwen3-8B además del adaptador; el repositorio no es autocontenido.

## Enlaces
- Repositorio del adaptador en Hugging Face: https://huggingface.co/anantailabs/qwen3-8b-text2sql-lora
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Dataset gretelai/synthetic_text_to_sql: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
