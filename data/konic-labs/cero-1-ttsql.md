# konic-labs/cero-1-ttsql

## Resumen

Cero-1-ttSQL es un modelo de 4.205.751.296 parámetros especializado en text-to-SQL, desarrollado por konic-labs. Resuelve el problema de traducir preguntas en lenguaje natural a consultas SQL ejecutables sobre tres dialectos: SQLite, PostgreSQL y Spark SQL, en inglés y turco. Su relevancia radica en que un modelo de 4B supera en precisión de ejecución a su modelo profesor de 35B (Qwen4-35B-A3B) en el conjunto de test retenido del autor, con 74,52% frente a 69,79%.

El modelo se construye sobre la arquitectura Qwen3.5 (etiqueta `qwen3_5_text` en Hugging Face) y se distribuye en formato safetensors con licencia Apache 2.0. Incorpora una ventana de contexto de 262.144 tokens, lo que permite manejar esquemas de base de datos extensos sin truncar. Según la model card, con esquemas rellenados hasta 17K-58K tokens mantiene un 68,09% de precisión, por encima del 66,29% de su profesor.

Una de sus características diferenciales es la capacidad de abstención: cuando el esquema no puede responder a la pregunta, el modelo lo indica y nombra qué falta, con un 97,0% de acierto en esas preguntas del test retenido, frente al 69,8% del profesor. El modelo está pensado para desplegarse detrás de una API compatible con OpenAI mediante el runtime y CLI del propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, etiqueta `qwen3_5_text`) |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | no disponible (repo en safetensors; el profesor se evaluó en FP8) |
| Idiomas soportados | inglés (en), turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de una base de 4B de la familia Qwen3.5, según se deduce de la etiqueta `qwen3_5_text` y de la referencia a "its 4B base" en la model card. Se trata de un transformer decoder-only orientado a generación de texto, sin indicios de arquitectura MoE ni híbrida en la información disponible. El entrenamiento se realizó mediante destilación desde Qwen4-35B-A3B (el "teacher" o profesor), que actúa como modelo de referencia: el resultado supera al profesor en el test retenido pese a tener una fracción de sus parámetros.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí especifica que la evaluación se hizo con el mismo prompt para los tres modelos comparados y con el modo de razonamiento desactivado ("thinking off"), y que el profesor se ejecutó en su build FP8. La innovación técnica destacable es la especialización estrecha en text-to-SQL con capacidad de abstención explícita y buen comportamiento en contextos largos (esquemas de hasta 58K tokens en las pruebas).

## Capacidades

- Generación de consultas SQL para SQLite, PostgreSQL y Spark SQL a partir de preguntas en lenguaje natural.
- Detección de preguntas no respondibles por el esquema, con abstención y explicación de lo que falta (97,0% de acierto en el test retenido).
- Manejo de esquemas largos gracias a la ventana de 262.144 tokens; mantiene precisión con esquemas de 17K-58K tokens.
- Soporte multilingüe limitado a inglés y turco, tanto en la pregunta como en el contexto.
- Conversación multi-turno (etiqueta `conversational` en Hugging Face).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y despliegue mediante API compatible con OpenAI a través del runtime del autor.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistentes de analítica de datos internos: el modelo traduce preguntas de negocio en SQL sobre PostgreSQL, lo que permite a usuarios no técnicos consultar almacenes de datos sin escribir consultas a mano.
- Generación de consultas para cuadros de mando: integrado en una herramienta de BI, convierte preguntas en consultas SQLite o PostgreSQL que alimentan gráficos y tablas, con la ventaja de que puede rechazar preguntas fuera del alcance del esquema en lugar de inventar columnas.
- Pipelines de datos sobre Spark: genera Spark SQL para trabajos ETL, aprovechando el contexto largo para incluir esquemas de tablas amplios en el prompt.
- Atención al cliente técnica sobre bases de datos: un agente conversacional que responde preguntas sobre datos de producto consultando la base de datos mediante SQL generado, con contexto multi-turno para refinar la consulta.
- Validación y revisión de esquemas: al nombrar qué falta cuando una pregunta no es respondible, sirve como herramienta de documentación para detectar tablas o columnas ausentes en un modelo de datos.
- Despliegue en entornos con recursos limitados: con 8,4 GB de pesos y latencia de 0,08 s al primer token y 139 tokens/s en una GPU Blackwell, es viable en infraestructura modesta frente a alternativas de 35B o superiores.
- Localización para el mercado turco: es uno de los pocos modelos text-to-SQL que cubre turco además de inglés, útil para productos dirigidos a Turquía.

## Benchmarks y rendimiento

Precisión de ejecución (%) en el test retenido del autor (887 preguntas, inglés y turco, 3 dialectos), con el mismo prompt y razonamiento desactivado:

| Benchmark | Cero-1-ttSQL 4B | Qwen4-35B-A3B (profesor) | Base 4B |
|---|---|---|---|
| Test retenido (887 preguntas) | 74,52 | 69,79 | 52,99 |
| Test retenido, esquemas largos (17K-58K tokens) | 68,09 | 66,29 | no disponible |
| Preguntas no respondibles por el esquema (169 de 887) | 97,0 | 69,8 | 55,0 |
| BIRD Mini-Dev 2025 | 59,1 | 55,9 | no disponible |
| Test retenido, inglés | 78,2 | no disponible | no disponible |
| Test retenido, turco | 70,0 | no disponible | no disponible |

Las cifras de BIRD dev indican +10,2 puntos sobre la base 4B, según la model card. Los datos proceden del autor del modelo y no se han verificado de forma independiente.

## Requisitos de hardware

- Pesos en safetensors: 8,4 GB, lo que corresponde aproximadamente a precisión de 16 bits para 4,2B parámetros.
- VRAM estimada para inferencia: alrededor de 9-10 GB en FP16/BF16 para los pesos más overhead de activaciones y caché KV; en cuantización de 8 bits cabría en torno a 5-6 GB (estimación, no confirmada por el autor).
- GPU recomendadas: una GPU Blackwell según las cifras de latencia del autor (0,08 s al primer token, 139 tokens/s). Por tamaño, también es viable en RTX 4090, A100, H100 y similares.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y en tarjetas de 12-16 GB con cuantización, aunque el autor no publica requisitos mínimos explícitos.
- Opciones de despliegue: runtime y CLI propios de konic-labs con API compatible con OpenAI; la librería es transformers, por lo que también es desplegable con TGI o vLLM (no confirmado por el autor). No se menciona soporte GGUF ni Ollama.
- Latencia: 0,08 s hasta el primer token con prompt de 1K tokens; 139 tokens/s de generación en una GPU Blackwell; con esquema cacheado, respuesta en menos de medio segundo incluso a 250K tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Test retenido del autor | BIRD Mini-Dev 2025 | Licencia |
|---|---|---|---|---|---|
| Cero-1-ttSQL | 4,2B | 262.144 | 74,52 | 59,1 | Apache 2.0 |
| Qwen4-35B-A3B (profesor) | 35B (A3B, MoE) | no disponible | 69,79 | 55,9 | no disponible |
| Base 4B de Cero-1-ttSQL | 4,2B | no disponible | 52,99 | no disponible | no disponible |

La información proporcionada solo permite comparar con el modelo profesor y con la base del propio modelo. No se dispone de datos de otros modelos text-to-SQL de la misma categoría (por ejemplo, variantes especializadas de la familia Qwen o Llama) para ampliar la comparativa.

## Limitaciones y advertencias

- Cobertura lingüística reducida: solo inglés y turco; no se garantiza calidad en castellano ni en otros idiomas.
- Especialización estrecha: está entrenado para text-to-SQL sobre SQLite, PostgreSQL y Spark SQL; su uso como modelo general de texto no está validado.
- Riesgo de alucinación en esquemas: aunque la abstención alcanza el 97,0% en preguntas no respondibles del test del autor, sigue habiendo un 3% de fallos en ese escenario, y el rendimiento en esquemas reales fuera de la distribución de entrenamiento puede diferir.
- Los benchmarks proceden exclusivamente del autor del modelo y no se han verificado de forma independiente; el test retenido es propio y no un estándar público.
- No se documentan sesgos conocidos, datos de entrenamiento ni procesos de alineación (RLHF/DPO), lo que dificulta evaluar riesgos de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de destilación del profesor Qwen4-35B-A3B, no detalladas en la información disponible.
- El modelo tiene pocas descargas (8) y ningún "like" en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- No se especifican requisitos mínimos de hardware ni formatos cuantizados oficiales; el despliegue en producción requeriría validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/konic-labs/cero-1-ttsql
- Repositorio del runtime y CLI: https://github.com/konic-labs/cero-1-ttsql
- Documentación: https://github.com/konic-labs/cero-1-ttsql/tree/main/docs
- Banner del modelo: https://huggingface.co/konic-labs/cero-1-ttsql/resolve/main/assets/cero-1-banner.png
- Gráfico de precisión: https://huggingface.co/konic-labs/cero-1-ttsql/resolve/main/assets/cero-1-ttsql-accuracy.png
