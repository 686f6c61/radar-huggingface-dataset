# monushar/qwen2.5-coder-3b-text2sql-gguf

## Resumen

PrashnaDB es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-3B-Instruct orientado a la generación de consultas SQL a partir de lenguaje natural (text-to-SQL). Lo desarrolla el usuario monushar y se publica en Hugging Face como un archivo GGUF cuantizado en Q4_K_M de 1,93 GB. El objetivo es obtener SQL ejecutable directamente, sin envoltorios Markdown ni explicaciones, para integrarlo en aplicaciones offline de bases de datos.

El ajuste se realizó con QLoRA (r=16, lora_alpha=16, 0,96 % de parámetros entrenables) sobre 3.000 muestras del dataset sintético `gretelai/synthetic_text_to_sql`, partiendo de `unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit`. El entrenamiento se completó en una Tesla T4 de Google Colab en 11 minutos y 49 segundos (375 pasos, 1 época), con la pérdida bajando de 0,412 a 0,172.

Es relevante para casos de despliegue local y sin conexión donde se necesita convertir preguntas en SQL sobre esquemas de bases de datos concretos, con la ventaja de que el formato de salida es directamente ejecutable y el modelo cabe en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-3B-Instruct como base) |
| Parametros totales | 3B (modelo base Qwen2.5-Coder-3B-Instruct); parametros entrenables en QLoRA: 0,96 % |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-3B-Instruct) |
| Tipos de cuantizacion | Q4_K_M (4 bits, archivo GGUF de 1,93 GB) |
| Idiomas soportados | ingles (segun la model card y los tags) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen2.5-Coder-3B-Instruct` en cuantizacion 4 bits (`unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit`) y se ajusta mediante QLoRA de Unsloth con rango 16 y `lora_alpha=16`, lo que supone un 0,96 % de parámetros entrenables. El dataset utilizado es `gretelai/synthetic_text_to_sql` con 3.000 muestras, orientadas a pares esquema-pregunta-consulta SQL.

El entrenamiento se ejecutó en una Tesla T4 de Google Colab durante 11 minutos y 49 segundos (375 pasos, 1 época), con una pérdida que descendió de 0,412 a 0,172. El resultado se fusionó y cuantizó a GGUF Q4_K_M (1,93 GB, aproximadamente un 69 % de reducción respecto a los pesos FP16 fusionados de 6,2 GB). El adaptador LoRA original (120 MB) se publica por separado en el repositorio `monushar/qwen2.5-coder-3b-text2sql-lora`.

## Capacidades

- Generación de consultas SQL a partir de esquemas de base de datos y preguntas en lenguaje natural.
- Salida en formato SQL limpio, sin bloques Markdown ni explicaciones, lo que permite ejecución directa.
- Conversacional (tag `conversational`), con soporte de prompt de sistema y de usuario.
- Compatible con endpoints y con despliegue en llama.cpp y Ollama.
- Capacidades heredadas del modelo base Qwen2.5-Coder-3B-Instruct (generación de código, razonamiento básico), aunque el ajuste está especializado en text-to-SQL.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistentes de consulta sobre bases de datos internas: el modelo recibe el esquema de tablas y una pregunta en inglés y devuelve una consulta SQL ejecutable, útil para herramientas de BI o paneles de análisis donde el usuario no conoce SQL.
- Integración en aplicaciones offline de gestión de datos: al distribuirse como GGUF y ejecutarse con Ollama o llama.cpp, puede embeberse en aplicaciones de escritorio o en entornos sin conexión (la propia model card menciona generación 100 % offline).
- Automatización de informes: generar consultas sobre bases SQLite o similares a partir de preguntas de negocio, con ejecución en modo solo lectura y guardrails.
- Educación y formación en SQL: servir de traductor pregunta-consulta para que estudiantes comparen su solución con una consulta generada.
- Prototipado rápido de pipelines de datos: acelerar la escritura de consultas sobre esquemas desconocidos durante la exploración de datasets.
- Chatbots de soporte técnico con acceso a datos: integrar el modelo como componente de generación de SQL dentro de un agente mayor que ejecute y valide las consultas.
- Validación de esquemas y pruebas: generar consultas de ejemplo para tests de integración sobre bases de datos de desarrollo.

## Benchmarks y rendimiento

Evaluación local en Windows con Ollama (`temperature=0`) sobre `company.db`, con 15 consultas SQLite de dificultad fácil, media y difícil. Todos los modelos comparados usan Q4_K_M (~1,9 GB):

| Modelo (Q4_K_M, ~1,9 GB) | Cumplimiento de formato sin procesar | Precisión de ejecución directa (sin regex) | Precisión de ejecución tras limpieza | Latencia en caliente (Q2-Q15) | Velocidad |
|---|---:|---:|---:|---:|---:|
| `qwen2.5:3b` (base general) | 100,0 % (15/15) | 86,7 % (13/15) | 86,7 % (13/15) | 4957 ms | 13,6 tok/s |
| `qwen2.5-coder:3b` (base exacto) | 26,7 % (4/15) | 26,7 % (4/15) | 93,3 % (14/15) | 5252 ms | 13,5 tok/s |
| **`text2sql-qwen` (este modelo)** | **100,0 % (15/15)** | **93,3 % (14/15)** | **93,3 % (14/15)** | **4957 ms** | **13,2 tok/s** |

Según la model card, el ajuste mejora en +73,3 puntos porcentuales el cumplimiento de formato sin procesar respecto al base `qwen2.5-coder:3b` (elimina los envoltorios `` ```sql ``) y reduce la latencia en caliente en unos 295 ms por consulta frente a ese mismo base. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,9 GB para los pesos Q4_K_M, más el overhead de contexto y del runtime (no se especifica una cifra exacta en la información disponible).
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4; para inferencia cabe en cualquier GPU con 4 GB o más de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; también en CPU mediante llama.cpp.
- Opciones de despliegue: Ollama (`ollama run hf.co/monushar/qwen2.5-coder-3b-text2sql-gguf`), llama.cpp (`llama-cli -hf monushar/qwen2.5-coder-3b-text2sql-gguf --jinja`), y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput estimados: en el benchmark local con Ollama sobre Windows, latencia en caliente de 4957 ms por consulta y velocidad de 13,2 tok/s en Tesla T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión de ejecución (benchmark de la model card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **monushar/qwen2.5-coder-3b-text2sql-gguf** | 3B | no disponible | 93,3 % (14/15) | no disponible | GGUF en Hugging Face, Ollama, llama.cpp |
| Qwen2.5-Coder-3B-Instruct (base) | 3B | no disponible | 93,3 % tras limpieza; 26,7 % directa | no disponible en la información | Hugging Face, ampliamente distribuido |
| Qwen2.5-3B (base general) | 3B | no disponible | 86,7 % (13/15) | no disponible en la información | Hugging Face, Ollama |

La ventaja diferencial de este ajuste frente a sus bases es la eliminación de los envoltorios Markdown, que permite ejecutar directamente la salida sin postprocesado. No se dispone de datos de otros modelos text-to-SQL comparables en la información proporcionada.

## Limitaciones y advertencias

- Modo de fallo observado en consultas con `LEFT JOIN` de dos saltos y `COALESCE`, donde puede omitir la tabla intermedia de unión.
- Riesgo de alucinación en consultas complejas o con esquemas poco habituales; la model card recomienda ejecutar siempre el SQL generado con permisos de solo lectura y guardrails.
- Entrenado únicamente con 3.000 muestras sintéticas en inglés; el rendimiento en otros idiomas o dominios no está documentado.
- Licencia no disponible en la información proporcionada: verificar antes de uso comercial.
- El ajuste está especializado en text-to-SQL; para tareas generales de código o razonamiento conviene usar el modelo base.
- No se documentan resultados de benchmarks estándar, por lo que la evaluación se limita a las 15 consultas SQLite de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/monushar/qwen2.5-coder-3b-text2sql-gguf
- Adaptador LoRA: https://huggingface.co/monushar/qwen2.5-coder-3b-text2sql-lora
- Proyecto GitHub (PrashnaDB): https://github.com/themonusharma/prashnadb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Dataset: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
