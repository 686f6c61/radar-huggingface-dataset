# aayush0325/llama-3.2-1b-text2sql-lora-r32

## Resumen

`llama-3.2-1b-text2sql-lora-r32` es un adaptador LoRA (PEFT) para el modelo `unsloth/Llama-3.2-1B-Instruct`, desarrollado por el usuario de Hugging Face `aayush0325`. Su propósito concreto es la traducción de lenguaje natural a SQL (text-to-SQL): recibe un esquema de base de datos SQLite y una pregunta en inglés, y devuelve una única consulta SQL válida. No se distribuye como modelo completo, sino como pesos delta de 15.728.640 parámetros entrenables que deben cargarse sobre el modelo base de 1.240 millones de parámetros.

El adaptador se entrenó sobre el split de entrenamiento (100.000 filas) del dataset `gretelai/synthetic_text_to_sql`, con una configuración LoRA de rango 32, alpha 64 y dropout 0.1 aplicada exclusivamente a las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`). Según la model card, esta configuración resultó la mejor de un barrido de cinco variantes, aunque las diferencias frente a las alternativas más cercanas no alcanzan significación estadística.

La relevancia del proyecto es acotada pero clara: demuestra que un modelo de 1B de parámetros con un adaptador de apenas 0,1 GB puede alcanzar una precisión de ejecución del 78,33 % en un subconjunto de test de 2.000 filas, frente al 53,90 % del modelo base sin adaptador. Es un caso de uso de bajo coste computacional orientado a entornos con restricciones de VRAM, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA sobre proyecciones MLP |
| Parametros totales | 1.240 millones (modelo base) + 15.728.640 entrenables (adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud máxima de secuencia usada en entrenamiento); contexto nativo del base no indicado en la información disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors BF16; el base admite las cuantizaciones habituales de Llama 3.2) |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only estándar de la familia Llama 3.2 (1B de parámetros), en su variante Instruct. La innovación no está en la arquitectura sino en la configuración del LoRA: rango 32, alpha 64, dropout 0.1, y módulos objetivo limitados a las tres proyecciones MLP del bloque feed-forward, sin tocar las proyecciones de atención. El entrenamiento se realizó en BF16 con kernels SDPA/FlashAttention y batches sin padding, usando AdamW fusionado con lr 2e-4, weight decay 0.01 y β=(0.9, 0.95), con un 3 % de warmup lineal seguido de decaimiento coseno, una época y batch efectivo de 16. El coste fue de aproximadamente 3 horas en una GPU L4 de 24 GB en Modal.

Los datos provienen íntegramente de `gretelai/synthetic_text_to_sql` (licencia Apache-2.0), un corpus sintético de pares esquema+pregunta → consulta SQL. El prompt de entrenamiento es fijo: un mensaje de sistema que instruye al modelo a responder solo con SQL, seguido del esquema SQLite bajo el encabezado `### Schema (SQLite)` y la pregunta bajo `### Question`. No se menciona RLHF, DPO ni ninguna fase de alineación adicional sobre el adaptador; se hereda la del modelo base Instruct.

## Capacidades

- Generación de consultas SQL a partir de una pregunta en lenguaje natural y un esquema SQLite.
- Salida restringida a una única consulta SQL (con posible fence de Markdown que debe eliminarse antes de ejecutar).
- Comprensión de esquemas relacionales expresados como DDL (`CREATE TABLE ...`).
- Generación de código en sentido amplio, heredada del modelo base Instruct.
- Soporte de plantilla de chat (roles system/user) mediante `apply_chat_template`.
- Capacidad multilingüe: limitada al inglés según la model card.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistentes de consulta sobre bases de datos internas: el adaptador traduce preguntas de analistas a SQL ejecutable contra esquemas SQLite, con una tasa de SQL válido del 95,65 % que reduce los errores de sintaxis en producción.
- Generación de SQL en pipelines de BI: integrado como paso previo a la ejecución, permite a usuarios no técnicos formular consultas en lenguaje natural sobre tableros de datos con esquemas conocidos.
- Prototipado rápido de interfaces text-to-SQL: al ocupar 0,1 GB y ejecutarse sobre un modelo de 1B, puede desplegarse en portátiles o GPUs consumer para validar producto antes de invertir en modelos mayores.
- Enriquecimiento de herramientas de análisis de datos en IDE o notebooks: el adaptador genera la consulta a partir del DDL pegado por el usuario, agilizando la exploración de datasets.
- Filtrado y validación de consultas generadas: combinado con un ejecutor SQLite en memoria, sirve para comparar resultados y descartar predicciones incorrectas en un sistema de verificación.
- Educación y formación en SQL: el modelo produce consultas de referencia para preguntas de ejercicios, útil en entornos docentes con esquemas controlados.
- Automatización de tareas ETL sencillas: generación de consultas de extracción y transformación sobre réplicas SQLite de datos operacionales.

## Benchmarks y rendimiento

Evaluación sobre un subconjunto determinista de 2.000 filas del split de test (1.998 usables tras el filtro de SQL ejecutable), con ejecución real contra SQLite en memoria y comparación exacta de filas devueltas:

| Modelo | Precisión de ejecución (IC 95 %) | Tasa de SQL válido | McNemar p vs este adaptador |
|---|---|---|---|
| base (sin adaptador) | 0.5390 [0.5171, 0.5608] | 0.8669 | 2.8e-98 |
| attn_r8 | 0.7497 [0.7303, 0.7683] | 0.9294 | 5.2e-07 |
| attn_mlp_r16 | 0.7768 [0.7580, 0.7945] | 0.9464 | 0.228 |
| **este adaptador (mlp_r32)** | **0.7833 [0.7647, 0.8008]** | **0.9565** | – |
| attn_r64_rslora | 0.7758 [0.7570, 0.7935] | 0.9510 | 0.214 |
| all_linear_r16_dora | 0.7808 [0.7621, 0.7984] | 0.9525 | 0.682 |

En la evaluación previa de 32 filas, este adaptador obtuvo 0.8438 de precisión frente a 0.5000 del base, con pérdida de evaluación de 0.1890 sobre 500 filas retenidas (la más baja de las cinco configuraciones). La model card advierte que las diferencias de ~1 punto frente a `attn_mlp_r16`, `attn_r64_rslora` y `all_linear_r16_dora` no son estadísticamente significativas.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,5 GB en BF16 para el modelo base de 1B más el adaptador (0,1 GB); ~1,5 GB en cuantización de 8 bits y por debajo de 1 GB en 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento del adaptador se realizó en una NVIDIA L4 de 24 GB.
- Cabe en GPU consumer: sí, en GTX 1660/RTX 3050 en adelante; cómodo en RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: transformers + PEFT (flujo documentado), vLLM y TGI con soporte de adaptadores LoRA, llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento de esta configuración requirió ~3 h en una L4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión de ejecución (text-to-SQL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| este adaptador (Llama-3.2-1B + LoRA r32) | 1,24 B + 15,7 M | 1024 tokens (entrenamiento) | 0.7833 (2.000 filas) | llama3.2 | Hugging Face, 42 descargas |
| Llama-3.2-1B-Instruct base | 1,24 B | contexto nativo del base | 0.5390 (2.000 filas) | llama3.2 | Hugging Face (unsloth y meta-llama) |
| attn_mlp_r16 (misma familia, no publicado como repo independiente) | 1,24 B + adaptador menor | 1024 tokens | 0.7768 (2.000 filas) | llama3.2 | solo referencia en la model card |
| Modelos text-to-SQL dedicados de mayor tamaño (p. ej. CodeLlama-7B o SQLCoder) | 7 B o más | variable | no disponible en esta información | variable | Hugging Face |

No se dispone de datos comparativos con modelos text-to-SQL de mayor escala en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con SQL sintético de un único dataset; se espera degradación en esquemas o dialectos distintos de los de `gretelai/synthetic_text_to_sql` (el adaptador está orientado a SQLite).
- La evaluación usa igualdad exacta de filas: consultas semánticamente equivalentes con distinto orden de columnas se cuentan como incorrectas, lo que puede infravalorar la calidad real.
- No evaluado en otros benchmarks de text-to-SQL (Spider, BIRD, etc.).
- La salida puede incluir un fence de Markdown con la consulta; es necesario limpiarla antes de ejecutar.
- Riesgo de alucinación de tablas o columnas inexistentes en el esquema, mitigado parcialmente por la tasa de SQL válido del 95,65 %, pero no eliminado.
- Solo soporta inglés; no se documenta rendimiento en otros idiomas.
- Licencia Llama 3.2: restricciones de uso comercial y obligaciones de atribución según los términos de Meta; el adaptador deriva del modelo base y queda sujeto a dicha licencia.
- El dataset de entrenamiento es Apache-2.0 (Gretel AI), lo que no exime del cumplimiento de la licencia Llama 3.2 para los pesos resultantes.
- Proyecto con 42 descargas y 0 likes: sin validación comunitaria independiente ni mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aayush0325/llama-3.2-1b-text2sql-lora-r32
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Modelo base original: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Repositorio de entrenamiento y script de comparación (`scripts/compare_eval.py`): no disponible como enlace público en la información proporcionada.
