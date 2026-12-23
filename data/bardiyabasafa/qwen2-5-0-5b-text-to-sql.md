# BardiyaBasafa/qwen2.5-0.5b-text-to-sql

## Resumen

`qwen2.5-0.5b-text-to-sql` es un ajuste fino (fine-tuning) de `Qwen/Qwen2.5-0.5B-Instruct` desarrollado por BardiyaBasafa, orientado a la tarea de text-to-SQL: convertir una pregunta en lenguaje natural junto con un esquema `CREATE TABLE` en una única consulta SQLite válida. El adaptador LoRA se ha fusionado en los pesos base, de modo que el modelo se carga directamente con `transformers` sin necesidad de PEFT.

Con apenas 0,5 mil millones de parámetros, el modelo está pensado para entornos con recursos muy limitados: el autor reporta un pico de VRAM en inferencia de 1,022 GB en float16. Sobre un conjunto de test de 200 ejemplos con esquemas no vistos en entrenamiento, declara una precisión de ejecución del 86,0 % frente al 55,5 % del modelo base, y un exact match del 79,0 % frente al 41,0 %.

Su relevancia radica en demostrar que un modelo pequeño ajustado con LoRA sobre datos sintéticos de esquema puede obtener mejoras sustanciales en una tarea estructurada concreta, con un coste de entrenamiento de 25,4 minutos en una Tesla T4 y 2,314 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino con LoRA fusionado |
| Parametros totales | 0,5B (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el autor indica entrenamiento sin cuantizacion, en float32 y fp16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct` (revisión `7ae557604adf67be50417f59c2c2f167def9a775`) y se ajusta mediante TRL `SFTTrainer` con PEFT LoRA, calculando la pérdida únicamente sobre los tokens del asistente. La configuración LoRA emplea r=16, alpha=32, dropout=0,05 y se aplica a los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se realizó durante 2 épocas, con batch size 8 x acumulación 2, learning rate 0,0002 con scheduler coseno, precisión fp16 con gradient checkpointing y 1246 pasos de optimizador. El mejor checkpoint fue el paso 1125, con eval loss de 0,04050743952393532. Los parámetros entrenables fueron 8.798.208.

Los datos provienen de `b-mc2/sql-create-context` (CC BY 4.0), fijado a la revisión `9d80a6a118b838d9defc3798d659a54a2ac2ff37`, con 9962 ejemplos de entrenamiento, 495 de validación y 200 de test. Los splits se asignan mediante un hash del texto del esquema, de forma que ningún esquema cruza entre particiones. Se eliminaron las filas cuya SQL de referencia no se ejecuta sobre su propio esquema. La longitud máxima se fijó en 184 tokens (percentil 99,5 de las longitudes de entrenamiento), conservando el 99,62 % de los ejemplos; los más largos se descartan en lugar de truncarse.

## Capacidades

- Generación de consultas SQLite `SELECT` a partir de una pregunta en lenguaje natural y un esquema `CREATE TABLE` proporcionado en el prompt.
- Sigue un formato de chat con system prompt y user prompt específicos, usando `apply_chat_template`.
- Salida en SQL puro, sin explicaciones ni markdown, si se usa el system prompt de entrenamiento.
- Generación determinista recomendada (`do_sample=False`) con `max_new_tokens=128`.
- Capacidad conversacional heredada del modelo base Qwen2.5-0.5B-Instruct, aunque el ajuste está especializado en text-to-SQL.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.
- Multilingüe: no disponible; el modelo declara únicamente inglés (`en`).

## Casos de uso

- Prototipado de asistentes de consulta sobre bases de datos SQLite: el modelo recibe el esquema y la pregunta del usuario y devuelve una consulta ejecutable, útil para demos y entornos de desarrollo con recursos escasos (1,022 GB de VRAM en fp16).
- Generación de borradores de SQL en herramientas de análisis de datos: un analista pega el `CREATE TABLE` y formula la pregunta en lenguaje natural, y el modelo produce una primera versión de la consulta que luego se revisa manualmente.
- Educación y aprendizaje de SQL: el modelo sirve para mostrar cómo se traduce una pregunta a una consulta SQLite, con la ventaja de que el autor advierte explícitamente que la salida no debe tratarse como verificada.
- Automatización de consultas sobre esquemas pequeños de una sola tabla: el conjunto de entrenamiento está dominado por preguntas cortas de tabla única, por lo que encaja en escenarios de catálogos, inventarios o registros simples.
- Integración en pipelines de generación de consultas con validación posterior: al devolver SQL limpio y con una tasa de SQL válido declarada del 98,5 %, puede colocarse delante de un validador o ejecutor en memoria (por ejemplo, SQLite en memoria) que descarte consultas inválidas.
- Evaluación comparativa de técnicas de fine-tuning con LoRA: el modelo documenta de forma exhaustiva hiperparámetros, tiempos y pérdidas, lo que lo convierte en una referencia reproducible para experimentos de ajuste fino en tareas estructuradas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 200 ejemplos retenidos con esquemas que no aparecen en entrenamiento, del dataset `b-mc2/sql-create-context` (split de test schema-disjoint):

| Metrica | Modelo base | Este modelo |
|---|---|---|
| Execution accuracy | 55,5 % | 86,0 % |
| Exact match | 41,0 % | 79,0 % |
| Valid SQL rate | 97,0 % | 98,5 % |
| Peak VRAM en inferencia (allocated) | 1,022 GB | 1,022 GB |

La execution accuracy se calcula construyendo el esquema en SQLite en memoria y rellenándolo con filas sintéticas con semilla derivadas de los literales de ambas consultas; una predicción cuenta solo si su resultado coincide con el resultado de referencia en las 3 bases de datos, como multiconjunto o como lista ordenada cuando la consulta de referencia tiene un `ORDER BY` de nivel superior. El exact match compara texto normalizado, ignorando mayúsculas, espacios, estilo de comillas y punto y coma final. Ambos modelos usan el mismo prompt y extracción de SQL.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,022 GB en float16 (dato del autor, memoria asignada en pico). En cuantizaciones de 4 bits el consumo sería previsiblemente inferior, aunque el autor no publica cifras.
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4 con 2,314 GB de VRAM en pico; para inferencia basta con una GPU consumer de gama baja o incluso CPU.
- Cabe en GPU consumer: sí, con margen amplio en cualquier GPU con al menos 2 GB de VRAM (por ejemplo, RTX 3050, GTX 1660, RTX 4090).
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `AutoTokenizer` (compatible con `device_map="auto"`); el repositorio está marcado como `endpoints_compatible` y `text-generation-inference`. No se documentan instrucciones para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El único punto de referencia documentado es el modelo base `Qwen/Qwen2.5-0.5B-Instruct`, frente al que este ajuste mejora la execution accuracy de 55,5 % a 86,0 % y el exact match de 41,0 % a 79,0 % en el mismo conjunto de evaluación.

| Modelo | Parametros | Contexto | Execution accuracy | Exact match | Licencia |
|---|---|---|---|---|---|
| `qwen2.5-0.5b-text-to-sql` | 0,5B | no disponible | 86,0 % | 79,0 % | apache-2.0 |
| `Qwen/Qwen2.5-0.5B-Instruct` (base) | 0,5B | no disponible | 55,5 % | 41,0 % | apache-2.0 |

## Limitaciones y advertencias

- Evaluado sobre solo 200 ejemplos, por lo que diferencias de unos pocos puntos pueden ser ruido estadístico.
- Las filas sintéticas empleadas en la evaluación pueden no capturar diferencias que solo aparecerían con datos reales, de modo que la execution accuracy es una cota superior de la precisión semántica real.
- El dataset está dominado por preguntas cortas de una sola tabla y orientado a SQLite; los joins largos, las consultas anidadas y otros dialectos SQL son puntos débiles.
- Los tipos de columna del dataset son inferidos y muchas columnas con aspecto numérico son `VARCHAR`.
- El modelo nunca ha visto filas reales, por lo que infiere los formatos de valor únicamente a partir de la pregunta.
- Uso fuera de alcance: ejecutar el SQL generado contra datos de producción sin revisión, o tratar su salida como verificada.
- Licencia Apache 2.0 para el modelo base (equipo Qwen) y CC BY 4.0 para el dataset (b-mc2, construido a partir de WikiSQL y Spider); se debe atribuir a esas fuentes al reutilizar el modelo.
- El modelo solo declara soporte de inglés.
- El autor recomienda usar el mismo system prompt y formato de usuario del entrenamiento y desactivar el muestreo (`do_sample=False`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BardiyaBasafa/qwen2.5-0.5b-text-to-sql
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/b-mc2/sql-create-context
