# AliAlzubaidi/Qwen2.5-Coder-3B-Text2SQL-QLoRA

## Resumen

Qwen2.5-Coder-3B-Text2SQL-QLoRA es un adaptador LoRA publicado por Ali AlZubaidi sobre el modelo base Qwen/Qwen2.5-Coder-3B-Instruct, especializado en la generación de consultas SQL ejecutables para SQLite a partir de lenguaje natural. No se trata de un modelo completo, sino de un adaptador PEFT (formato safetensors, librería peft) que debe cargarse junto al modelo base original. El repositorio ocupa aproximadamente 0,1 GB, lo que corresponde al tamaño típico de un adaptador LoRA de rango 16 sobre un modelo de 3 mil millones de parámetros.

El modelo se entrenó con QLoRA en cuantización 4-bit NF4 sobre 15.000 ejemplos de un dataset propio denominado NLP_Training_Data_Overlap_Screened, con 1.000 ejemplos de validación. Forma parte de un proyecto académico (NLP – Data Analyst) con roles asignados a varios integrantes, y su ámbito declarado es la generación de consultas SQLite de solo lectura para análisis de datos.

Su relevancia es acotada: es un adaptador de nicho, sin descargas ni likes en el momento de la consulta, con licencia no especificada y entrenado únicamente para inglés. Resulta útil como referencia de fine-tuning QLoRA aplicado a text-to-SQL sobre SQLite, pero no debe considerarse un modelo de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Qwen2.5-Coder-3B-Instruct); el artefacto publicado es un adaptador LoRA (PEFT) |
| Parametros totales | 3B en el modelo base; el adaptador LoRA tiene rango r=16 (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usó max sequence length de 1024 tokens |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con compute dtype float16; el adaptador se publica en safetensors y se puede combinar con el modelo base en float16, bfloat16 o cuantizaciones GGUF/AWQ del base (no validadas por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen2.5-Coder-3B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3 mil millones de parámetros de la familia Qwen2.5. El fine-tuning empleó QLoRA con rango r=16, lora_alpha=32 y lora_dropout=0.05, cuantizando el modelo base a 4-bit NormalFloat (NF4) con float16 como tipo de cómputo. Se entrenó durante 1 época con batch size 4 y acumulación de gradientes 4, longitud máxima de secuencia 1024 y 15.000 ejemplos de entrenamiento más 1.000 de validación.

En el paso 500 del entrenamiento se registraron los siguientes valores: pérdida de entrenamiento 0,534, pérdida de validación 0,521 y precisión a nivel de token del 87,2%. No se documentan técnicas adicionales como RLHF, DPO, decodificación especulativa ni atención lineal; el adaptador se limita al ajuste supervisado sobre el dataset propietario del proyecto. El dataset fue sometido a un filtrado de solapamiento (overlap-screened) entre entrenamiento y validación, lo que reduce el riesgo de fuga de datos, aunque no se detalla su composición ni procedencia.

## Capacidades

- Generación de consultas SQLite a partir de instrucciones en lenguaje natural, orientada a análisis de datos.
- Traducción de esquemas de base de datos y preguntas de usuario a SQL ejecutable, según el caso de uso declarado por el autor.
- Razonamiento de código limitado al dominio SQL; hereda parte de las capacidades de código del modelo base Qwen2.5-Coder-3B-Instruct, aunque el fine-tuning las especializa hacia text-to-SQL.
- Soporte de tool calling y function calling: no documentado para el adaptador; el modelo base Qwen2.5-Coder-Instruct lo soporta, pero el fine-tuning no lo garantiza.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: solo inglés declarado; el resto de idiomas no está validado.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Generación de consultas analíticas sobre SQLite en un asistente de datos: el adaptador traduce preguntas en inglés a SQL de solo lectura, adecuado para paneles internos donde el esquema es estable y el volumen de datos es moderado.
- Prototipado de interfaces text-to-SQL en Streamlit: el propio equipo del proyecto menciona una UI en Streamlit; el adaptador encaja en demos y pruebas de concepto de asistentes de análisis.
- Enseñanza y experimentación con QLoRA: sirve como ejemplo reproducible de fine-tuning de un modelo de 3B con cuantización 4-bit NF4, rango 16 y un dataset de 15.000 ejemplos.
- Automatización de informes ad hoc: para consultas puntuales sobre bases SQLite locales (por ejemplo, exportaciones de logs o datos de sensores) donde no se justifica un modelo mayor.
- Validación de pipelines de evaluación text-to-SQL: el par entrenamiento/validación con filtrado de solapamiento permite estudiar métricas de precisión a nivel de token y de ejecución.
- Filtrado previo en entornos con recursos limitados: al ser un adaptador sobre un modelo de 3B, puede ejecutarse en GPU de consumo, lo que permite desplegarlo como primer paso antes de escalar a modelos mayores.
- Integración en herramientas de BI internas: con una capa de validación de solo lectura, puede generar borradores de consultas que un analista revise antes de ejecutar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento en el paso 500: pérdida de entrenamiento 0,534, pérdida de validación 0,521 y precisión a nivel de token del 87,2%. No hay datos de MMLU, HumanEval, GSM8K ni de ejecución exacta de SQL (execution accuracy) sobre SQLite.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B en float16 requiere aproximadamente 6-7 GB; en 4-bit NF4, alrededor de 2-3 GB, más el pequeño adaptador LoRA.
- GPU recomendadas: RTX 3090, RTX 4090, A10, L4 o A100 para despliegues con concurrencia; cualquier GPU con al menos 8 GB de VRAM permite cargar el modelo en cuantización 4-bit.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB y superiores, siempre en cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers + peft (flujo documentado por el autor), vLLM con el adaptador fusionado o cargado como LoRA, llama.cpp/Ollama tras convertir el modelo fusionado a GGUF, y TGI con soporte de adaptadores. El autor solo documenta el flujo con transformers y peft.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AliAlzubaidi/Qwen2.5-Coder-3B-Text2SQL-QLoRA | 3B (base) + adaptador LoRA r=16 | no disponible (entrenado a 1024) | Text-to-SQL para SQLite (inglés) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3B | 32.768 tokens (modelo base) | Código e instrucciones generales | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado |
| Defog/sqlcoder-7b-2 | 7B | 16.384 tokens (según model card pública) | Text-to-SQL general | CC BY-SA 4.0 (según model card pública) | Hugging Face |
| NumbersStation/nsql-350M | 350M | 2.048 tokens (según model card pública) | Text-to-SQL | CC BY-SA 4.0 (según model card pública) | Hugging Face |

La comparación con sqlcoder-7b-2 y nsql-350M se basa en información pública de sus model cards; no se dispone de una evaluación directa frente a este adaptador. El adaptador aquí descrito no aporta métricas de ejecución SQL que permitan situarlo frente a esas alternativas.

## Limitaciones y advertencias

- Ámbito restringido: diseñado exclusivamente para generar consultas SQLite de solo lectura en inglés dentro del proyecto NLP – Data Analyst; su comportamiento fuera de ese dominio no está validado.
- Licencia no especificada: no se indica licencia del adaptador, lo que impide confirmar si el uso comercial está permitido; además, el modelo base Qwen2.5-Coder-3B-Instruct tiene su propia licencia que debe respetarse.
- Riesgo de alucinación: como todo modelo generativo, puede producir tablas, columnas o funciones SQL inexistentes; el autor recomienda validar con un comprobador SQL de solo lectura antes de ejecutar.
- Sesgos: no documentados; el dataset de entrenamiento no se describe en detalle, por lo que se desconocen sesgos de esquema, dominio o distribución.
- Contexto limitado en entrenamiento: la longitud máxima de secuencia fue de 1024 tokens, lo que puede afectar a esquemas de base de datos largos aunque el modelo base soporte ventanas mayores.
- Idiomas: solo inglés declarado; el rendimiento en castellano u otros idiomas no está validado.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni evaluación de ejecución SQL; no es recomendable para producción sin una evaluación propia.
- Dependencia del modelo base: requiere descargar Qwen2.5-Coder-3B-Instruct y aplicar el adaptador con peft; no es un artefacto autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/AliAlzubaidi/Qwen2.5-Coder-3B-Text2SQL-QLoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Repositorio Qwen2.5-Coder: https://github.com/QwenLM/Qwen2.5-Coder
- Librería PEFT: https://github.com/huggingface/peft
- Paper de QLoRA: https://arxiv.org/abs/2305.14314
- Referencia comparativa sqlcoder-7b-2: https://huggingface.co/defog/sqlcoder-7b-2
- Referencia comparativa nsql-350M: https://huggingface.co/NumbersStation/nsql-350M
