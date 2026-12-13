# ADITYAKNVS/qwen2.5-3b-text2sql-qlora

## Resumen

qwen2.5-3b-text2sql-qlora es un adaptador QLoRA (PEFT) publicado por el usuario ADITYAKNVS sobre el modelo base Qwen/Qwen2.5-3B-Instruct, especializado en generación Text-to-SQL anclada al esquema. El adaptador se entrena sobre 3.000 pares de entrenamiento del dataset b-mc2/sql-create-context, verificados contra SQLite, y su objetivo es convertir preguntas en lenguaje natural más un esquema DDL en consultas SQL ejecutables. No se trata de un modelo completo, sino de un conjunto de pesos delta de aproximadamente 0,1 GB que debe cargarse junto al modelo base.

El interés de esta ficha reside en su metodología de evaluación: el autor reconstruye los splits de forma determinista (seed=42) y filtra para que los esquemas de evaluación no tengan solapamiento con los ejemplos de entrenamiento, evitando así fugas de esquema. Sobre esa base reporta métricas de Execution Accuracy (EX) comparando conjuntos de resultados reales entre SQL de referencia y SQL predicho, además de Exact Match normalizado por comillas.

Con 3.115.872.256 parámetros en el modelo base y solo 29.933.568 parámetros entrenables (0,96 %), el adaptador demuestra que un ajuste fino ligero puede mejorar sustancialmente la precisión de ejecución en esquemas no vistos, pasando de 47,0 % a 87,5 % de EX en consultas simples, aunque con una ligera degradación en consultas complejas con JOIN y GROUP BY.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-3B-Instruct) con adaptador LoRA sobre proyecciones de atención y MLP |
| Parámetros totales | 3.115.872.256 (modelo base) |
| Parámetros activos | No aplica (no es MoE); 29.933.568 parámetros entrenables en el adaptador (0,96 %) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantización | Entrenamiento en 4-bit NF4 con doble cuantización y cómputo en bfloat16; el adaptador se distribuye en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.115.872.256 parámetros. El ajuste fino emplea QLoRA con cuantización 4-bit NF4 y doble cuantización, cómputo en bfloat16, rango r=16, alpha=32 y dropout de 0,05, aplicado sobre las proyecciones de atención y MLP. El entrenamiento se ejecuta durante 2 épocas sobre 3.000 pares SQLite-verificados del dataset b-mc2/sql-create-context, con un pico de VRAM de 4,0 GB en una NVIDIA L4 y un tiempo total de 16,07 minutos.

La innovación metodológica más destacable no está en la arquitectura sino en la evaluación: los splits se reconstruyen de forma determinista con seed=42 y se filtran para que los esquemas de evaluación (CREATE TABLE) tengan cero solapamiento con los 3.000 ejemplos de entrenamiento. La Execution Accuracy se calcula poblando cada esquema en una base SQLite en memoria con filas sintéticas deterministas (sembradas con literales de la consulta y claves de join compartidas) y comparando los conjuntos de resultados reales entre el SQL de referencia y el predicho. Se reportan además Exact Match normalizado por comillas y Exact Match estricto sensible a comillas.

## Capacidades

- Generación de SQL a partir de lenguaje natural y un esquema DDL dado (Text-to-SQL anclado al esquema).
- Producción de SQL limpio sin Markdown ni prosa adicional: 100 % de tasa de SQL crudo estricto en la evaluación reportada.
- Generación de consultas ejecutables en SQLite: 99,0 % de tasa de ejecutabilidad en esquemas generales no vistos.
- Manejo de consultas con JOIN, GROUP BY y SELECT anidados, aunque con menor precisión que en consultas simples.
- Normalización de convenciones de comillas (single vs. double) en la generación de SQL.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Asistentes de consulta sobre bases de datos internas: el adaptador traduce preguntas de negocio en SQL ejecutable contra un esquema conocido, con una tasa de ejecutabilidad del 99,0 % en esquemas no vistos, lo que reduce errores en producción.
- Generación de consultas en herramientas de BI: integrado en un editor SQL, el modelo propone consultas a partir de la pregunta del analista y el DDL de las tablas, agilizando la exploración de datos.
- Automatización de informes ad hoc: para preguntas de agregación sencilla (filtros, sumas, conteos), el modelo alcanza 87,5 % de EX, suficiente para generar borradores que el usuario revisa antes de ejecutar.
- Enriquecimiento de pipelines ETL: el adaptador puede generar consultas de extracción sobre esquemas normalizados, con validación posterior mediante ejecución en SQLite en memoria.
- Formación y prototipado: con un adaptador de 0,1 GB y un pico de entrenamiento de 4,0 GB en una L4, es viable reproducir el ajuste y adaptarlo a esquemas propios en entornos con recursos limitados.
- Evaluación de modelos Text-to-SQL: la metodología de splits deterministas y ausencia de fuga de esquema sirve como referencia para comparar adaptadores sobre el mismo conjunto de datos.
- Chatbots de soporte técnico con acceso a datos: el modelo puede generar la consulta subyacente a partir de la pregunta del usuario, siempre que el esquema esté acotado y las preguntas no sean ambiguas.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre esquemas generales no vistos (n = 200):

| Métrica | Base Qwen2.5-3B-Instruct | QLoRA fine-tuned | Delta |
|---|---|---|---|
| SQL crudo estricto (sin Markdown/prosa) | 100,0 % | 100,0 % | +0,00 pp |
| Tasa de SQL ejecutable en SQLite | 97,5 % | 99,0 % | +1,50 pp |
| Execution Accuracy (EX, coincidencia de conjunto de resultados) | 47,0 % | 87,5 % | +40,50 pp |
| Exact Match normalizado por comillas | 51,0 % | 79,0 % | +28,00 pp |
| Exact Match estricto sensible a comillas | 3,5 % | 79,0 % | +75,50 pp |

Resultados sobre consultas complejas no vistas con JOIN / GROUP BY / SELECT anidado (n = 100):

| Métrica | Base Qwen2.5-3B-Instruct | QLoRA fine-tuned | Delta |
|---|---|---|---|
| Tasa de SQL ejecutable en SQLite | 91,0 % | 88,0 % | -3,00 pp |
| Execution Accuracy (EX) | 64,0 % | 62,0 % | -2,00 pp |
| Exact Match normalizado por comillas | 19,0 % | 32,0 % | +13,00 pp |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador se distribuye en safetensors y requiere cargar el modelo base Qwen2.5-3B-Instruct. El entrenamiento QLoRA reportado consume un pico de 4,0 GB en una NVIDIA L4.
- GPU recomendadas: NVIDIA L4 para entrenamiento del adaptador según la model card; para inferencia se puede usar cualquier GPU con memoria suficiente para el modelo base de 3B en la cuantización elegida.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más de VRAM en cuantizaciones de 4 bits del modelo base, aunque no se especifican cifras exactas en la información disponible.
- Opciones de despliegue: PEFT para cargar el adaptador sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-3b-text2sql-qlora | 3,12 B (base) + 29,9 M entrenables | No disponible | Adaptador QLoRA Text-to-SQL sobre Qwen2.5-3B-Instruct | Apache 2.0 | Hugging Face (44 descargas) |
| Qwen2.5-3B-Instruct (base) | 3,12 B | No disponible | Modelo generalista de instrucciones | Apache 2.0 | Hugging Face |
| Alternativas Text-to-SQL de 3B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- El dataset b-mc2/sql-create-context está sesgado hacia consultas de una sola tabla de estilo WikiSQL/Spider; la población sintética de filas aproxima la equivalencia de ejecución (EX) en lugar de usar bases de datos Spider/BIRD completamente pobladas por dominio.
- Las preguntas en lenguaje natural ambiguas, sin desambiguación de columnas, siguen siendo un reto para modelos de 3B.
- Las analíticas multihop profundamente anidadas también suponen una dificultad para el tamaño de 3B; de hecho, en consultas complejas la EX cae ligeramente respecto al modelo base (-2,00 pp).
- El adaptador solo soporta inglés según la model card; no se documentan otros idiomas.
- Riesgo de alucinación en la generación de SQL cuando el esquema o la pregunta son ambiguos; se recomienda validación por ejecución antes de usar en producción.
- No se documentan sesgos específicos en la información disponible, aunque al derivar de un modelo base generalista puede heredar los sesgos de este.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen2.5-3B-Instruct y del dataset de entrenamiento.
- El adaptador no es un modelo autónomo: requiere cargar el modelo base Qwen2.5-3B-Instruct junto con los pesos PEFT.

## Enlaces

- [Hugging Face: ADITYAKNVS/qwen2.5-3b-text2sql-qlora](https://huggingface.co/ADITYAKNVS/qwen2.5-3b-text2sql-qlora)
- [Modelo base: Qwen/Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct)
- [Dataset: b-mc2/sql-create-context](https://huggingface.co/datasets/b-mc2/sql-create-context)
- Scripts de reproducibilidad referenciados en la model card: train_qlora.py y evaluate.py (incluidos en el repositorio del adaptador)
