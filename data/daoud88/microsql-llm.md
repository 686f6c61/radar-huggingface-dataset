# daoud88/MicroSQL-LLM

## Resumen

MicroSQL-LLM (checkpoint `MicroSQL-LM-4.0M-INT8-v2`) es un modelo de lenguaje ultraligero de 4,01 millones de parámetros entrenado desde cero por el autor daoud88, especializado en generación de SQL en múltiples dialectos (Oracle, Teradata, Microsoft SQL Server/T-SQL, MySQL y SQLite), clasificación de dialecto, detección de anti-patrones y verificación de validez de SQL. No parte de ningún modelo base ni de un checkpoint ajustado: los 4.005.136 parámetros, el tokenizador y las tres cabezas auxiliares se han entrenado íntegramente desde cero.

La arquitectura es un transformer decoder-only de 6 capas al estilo Llama (RMSNorm, RoPE, GQA 8Q/2KV, SwiGLU y embeddings atados), con `d_model=256`, `d_ff=512` y un vocabulario de 2.560 tokens basado en un tokenizador trie de coincidencia más larga orientado a SQL. La longitud máxima de secuencia es de solo 256 tokens, lo que lo sitúa en el rango de "micro-LLM" para tareas acotadas de transformación de SQL.

Su relevancia actual radica en el formato de despliegue: pesos INT8 en `.npz` (3,61 MB) y GGUF v3 `Q8_0` (4,12 MB), ejecutables en Ollama, LM Studio o con NumPy puro sin PyTorch, además de exponerse como servidor HTTP compatible con `/v1`. Es un caso de estudio de inferencia en CPU y en navegador (demo con Pyodide) más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de 6 capas al estilo Llama (RMSNorm, RoPE, GQA 8Q/2KV, SwiGLU, embeddings atados) |
| Parametros totales | 4.005.136 (4,01M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (`max_seq_len=256`) |
| Tipos de cuantizacion | INT8 (`.npz`, 3,61 MB) y GGUF v3 `Q8_0` (4,12 MB, 56 tensores) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (`Q8_0`), NPZ INT8 (runtime NumPy/PyTorch) |

Dimensiones internas adicionales: `d_model=256`, `d_ff=512`, `vocab_size=2560` con tokenizador trie SQL. Cabezas auxiliares en NPZ/PyTorch: `dialect_head` (5 dialectos), `issue_head` (10 reglas de anti-patrones) y `validity_head` (validez binaria de SQL).

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 6 capas con las componentes estándar de la familia Llama: normalización RMSNorm, embeddings rotatorios (RoPE), atención con query grouping (GQA, 8 cabezas de query y 2 de clave/valor), activación SwiGLU en la FFN y embeddings de entrada y salida atados. El vocabulario es reducido (2.560 tokens) y se construyó con un tokenizador trie de coincidencia más larga orientado a la sintaxis SQL, lo que explica la brevedad del contexto (256 tokens) y el tamaño total.

El entrenamiento se realizó desde cero, sin modelo base, según la model card. La composición de datos se declara a partir de siete conjuntos públicos de text-to-SQL: `gretelai/synthetic_text_to_sql`, `b-mc2/sql-create-context`, `knowrohit07/know_sql`, `richardr1126/spider-context-instruct`, `richardr1126/spider-context-validation`, `xu3kev/BIRD-SQL-data-train` y `motherduckdb/duckdb-text2sql-25k`. No se indica en la información disponible el número total de tokens de entrenamiento, el uso de RLHF o DPO, ni el esquema exacto de instrucciones más allá del formato de plantilla mostrado en los ejemplos (`<|task:generate|>`, `<|dialect:...|>`, `<|schema|>`, `<|in|>`, `<|out|>`). La cuantización INT8 de los pesos se documenta con una similitud coseno de 0,99988 y coincidencia top-1 respecto a FP32; también se indica una latencia en CPU con NumPy puro de 8,06 ms para análisis y 162,60 ms para generación.

## Capacidades

- Generación de consultas SQL para cinco dialectos: Oracle, Teradata, MSSQL/T-SQL, MySQL y SQLite.
- Clasificación de dialecto de un fragmento de SQL existente (`dialect_head`, 5 vías).
- Detección de anti-patrones de SQL (`issue_head`, 10 etiquetas) y verificación de validez binaria (`validity_head`).
- Traducción/transpilación entre dialectos, derivada de la generación condicionada por dialecto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés (`en`).
- Capacidades especiales: modo de análisis (clasificación y diagnóstico) con latencia de 8,06 ms en CPU con NumPy puro; sin visión, audio ni modo de pensamiento.

## Casos de uso

- Generación de SQL en pipelines de datos: dado un esquema (hasta 256 tokens) y una pregunta en inglés, el modelo emite una consulta en el dialecto seleccionado, útil para asistentes internos integrados en notebooks o CLIs que no pueden depender de un modelo grande.
- Transpilación entre dialectos: a partir de una consulta MySQL existente, pedir la versión Oracle o Teradata, aprovechando que el modelo está condicionado por el token de dialecto.
- Linting y revisión de SQL en editor: el `issue_head` detecta 10 tipos de anti-patrones y el `validity_head` comprueba si el SQL es válido; encaja en extensiones de IDE (de hecho existe el repositorio complementario SQL-Studio).
- Clasificación automática de dialectos en catálogos de consultas: con un accuracy declarado de 1,0 en 1.500 ejemplos retenidos, sirve para etiquetar repositorios de SQL heterogéneos antes de migraciones.
- Despliegue embebido en navegador y entornos sin GPU: el demo con Pyodide y NumPy puro permite ejecutar el modelo en un navegador sin instalación, útil para demos educativas de text-to-SQL.
- Servidor HTTP compatible con `/v1`: permite sustituir a un LLM en un cliente compatible con OpenAI para tareas estrictamente de generación SQL, con un coste de memoria inferior a 5 MB.
- Filtro previo en sistemas de bases de datos: como etapa de clasificación y validación de consultas antes de pasarlas a un modelo mayor (router), reduciendo el uso de contextos largos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (ninguno está verificado, `verified: false`):

| Tarea | Conjunto | Metrica | Valor |
|---|---|---|---|
| Generacion multi-dialecto | Frozen Zero-Leakage SQL Held-Out Benchmark (300 gen + 1500 cls/val) | Perplejidad de completado | 1,694 |
| Generacion multi-dialecto | Frozen Zero-Leakage (300 gen) | Exactitud de tokens de completado | 0,8737 |
| Generacion multi-dialecto | Frozen Zero-Leakage (300 gen) | Parsea y coincide con el esquema (no es exactitud de ejecución) | 0,9133 |
| Generacion multi-dialecto | Frozen Zero-Leakage (300 gen, subset basico) | Parsea y coincide con el esquema (basico) | 0,949 |
| Clasificacion de dialecto | 1.500 eval retenido | Accuracy 5 vias | 1,0 |
| Deteccion de anti-patrones | 1.500 eval retenido | Micro-F1 (10 etiquetas) | 1,0 |
| Validez de SQL | 1.500 eval retenido | Accuracy | 0,995 |
| Validez de SQL | 1.500 eval retenido | Macro-F1 | 0,995 |
| Ejecucion SQLite (neuronal pura) | BIRD Mini-Dev (N=500 tras deduplicado) | Tasa de ejecucion valida | 0,098 |
| Ejecucion SQLite (neuronal pura) | BIRD Mini-Dev (N=500) | Execution Match | 0,0 |
| Ejecucion SQLite (neuronal pura) | KaggleDBQA Test (N=185) | Tasa de ejecucion valida | 0,1351 |
| Ejecucion SQLite (neuronal pura) | KaggleDBQA Test (N=185) | Execution Match | 0,0 |

No se publican resultados de MMLU, HumanEval ni GSM8K en la información disponible. La diferencia entre los benchmarks internos (0,87–0,995) y los de ejecución en BIRD y KaggleDBQA (0,0 de execution match) es un dato clave de la ficha.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB en pesos (3,61 MB en INT8 `.npz`; 4,12 MB en GGUF `Q8_0`). El consumo real vendrá dominado por el runtime, no por el modelo.
- GPU recomendadas: ninguna específica; el autor documenta latencias en CPU con NumPy puro (8,06 ms por análisis, 162,60 ms por generación). Cualquier GPU moderna es irrelevante para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo y también en CPU de gama baja; es ejecutable en navegador con Pyodide.
- Opciones de despliegue: Ollama, LM Studio, runtime NumPy puro (sin PyTorch), runtime PyTorch/NPZ con las cabezas auxiliares, servidor HTTP compatible con `/v1` y demo en Hugging Face Spaces con Pyodide.
- Latencia y throughput: 8,06 ms por análisis y 162,60 ms por generación en CPU con NumPy puro (datos del autor). Throughput con GPU o vLLM no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dialectos | Licencia | Ejecucion local sin GPU |
|---|---|---|---|---|---|
| MicroSQL-LLM (`MicroSQL-LM-4.0M-INT8-v2`) | 4,01M | 256 tokens | Oracle, Teradata, MSSQL/T-SQL, MySQL, SQLite | Apache-2.0 | Si (NumPy puro, Ollama, LM Studio) |
| Qwen2.5-Coder 1.5B (referencia SQL) | 1,5B | 32.768 tokens (segun su model card, no disponible en esta busqueda) | Multiples via prompting | Apache-2.0 | Con cuantizacion GGUF, menor velocidad |
| CodeLlama 7B (referencia SQL) | 7B | 16.384 tokens (no disponible en esta busqueda) | Multiples via prompting | Licencia propia Meta | Con GGUF, requiere GPU para uso comodo |
| Alternativa especializada text-to-SQL comparable en tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de benchmarks comparativos entre estos modelos y MicroSQL-LLM; la comparativa se limita a escala, contexto y disponibilidad.

## Limitaciones y advertencias

- Nombre de contexto muy reducido: 256 tokens. Esquemas grandes, preguntas con varios joins o ventanas de conversacion multi-turno no caben.
- Exactitud de ejecucion nula en los benchmarks externos declarados: `execution_match` de 0,0 tanto en BIRD Mini-Dev como en KaggleDBQA, y tasas de ejecucion valida del 9,8 % y el 13,51 % respectivamente. Los buenos resultados del benchmark interno no se trasladan a la ejecucion real contra bases de datos.
- Los resultados del benchmark interno (perplejidad, accuracy, clasificacion, deteccion de anti-patrones) estan marcados como `verified: false`, por lo que no han sido reproducidos de forma independiente.
- Sesgos: el vocabulario de 2.560 tokens y los datos sinteticos de text-to-SQL pueden limitar la cobertura de identificadores muy largos, palabras clave raras, dialectos exoticos o esquemas no vistos.
- Riesgo de alucinacion: al ser un modelo generativo de 4M de parametros, puede emitir sintaxis SQL plausible pero incorrecta; conviene validar siempre con un parser y con la base de datos real.
- Idioma: solo ingles. Las preguntas en castellano no estan soportadas oficialmente.
- Licencia Apache-2.0: permite uso comercial, pero la model card remite tambien a un `COMMERCIAL_LICENSE.md` y a `LICENSE`; conviene revisar el texto exacto antes de explotarlo en produccion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento; no es un sustituto de un LLM general.
- Advertencia de produccion: la combinacion de contexto de 256 tokens y ejecucion nula en BIRD y KaggleDBQA aconseja tratarlo como componente auxiliar (clasificador, validador, generador de borradores), no como motor unico de text-to-SQL.

## Enlaces

- Hugging Face: https://huggingface.co/daoud88/MicroSQL-LLM
- Demo Space (Pyodide, NumPy puro): https://huggingface.co/spaces/daoud88/microsql-lm-demo
- Repositorio del modelo en GitHub: https://github.com/daoudz/MicroSQL-LLM
- IDE complementario SQL-Studio: https://github.com/daoudz/SQL-Studio
- Dataset de entrenamiento: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Dataset de entrenamiento: https://huggingface.co/datasets/b-mc2/sql-create-context
- Dataset de entrenamiento: https://huggingface.co/datasets/knowrohit07/know_sql
- Dataset de entrenamiento: https://huggingface.co/datasets/richardr1126/spider-context-instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/richardr1126/spider-context-validation
- Dataset de entrenamiento: https://huggingface.co/datasets/xu3kev/BIRD-SQL-data-train
- Dataset de entrenamiento: https://huggingface.co/datasets/motherduckdb/duckdb-text2sql-25k
- Benchmark externo declarado: https://huggingface.co/datasets/birdsql/bird_mini_dev
