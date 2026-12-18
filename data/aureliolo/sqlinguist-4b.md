# Aureliolo/SQLinguist-4B

## Resumen
SQLinguist-4B es un modelo de 4.000 millones de parámetros especializado en text-to-SQL, desarrollado por Aureliolo como un fine-tune LoRA fusionado sobre Qwen/Qwen3.5-4B. Su objetivo es traducir preguntas en lenguaje natural a consultas SQLite válidas y ejecutables, partiendo de un esquema de base de datos, y lo hace en diez idiomas (inglés, alemán, francés, español, japonés, chino, vietnamita, portugués, italiano e hindi).

El modelo resulta relevante porque, con solo 4B de parámetros, declara 60,2 % de execution accuracy en BIRD dev y 84,0 % en Spider dev (inglés), cifras que su autor sitúa por delante de GPT-4o-mini y Qwen2.5-Coder-7B-Instruct en BIRD y a 1,7 puntos de GPT-4o. Además, el autor reporta una mejora de +9,2 puntos en Spider dev (8 idiomas verificados manualmente) y +9,8 puntos en BIRD dev respecto al modelo base Qwen3.5-4B.

Se distribuye con licencia Apache 2.0 en formato safetensors, es compatible con la librería transformers (versión 5.27.1 o superior) y está orientado a despliegues en una única GPU de 16 GB, lo que lo hace apto para entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B, fine-tune LoRA fusionado) |
| Parámetros totales | 4B (según nombre del modelo y model card; recuento sin verificar) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (la model card solo menciona float16 en el ejemplo de uso) |
| Idiomas soportados | en, de, fr, es, ja, zh, vi, pt, it, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
SQLinguist-4B se construye sobre Qwen/Qwen3.5-4B mediante un ajuste fino con LoRA que posteriormente se fusiona en los pesos base. El modelo se presenta como especializado en generación de consultas SQLite a partir de esquemas de bases de datos, preguntas en lenguaje natural y pistas opcionales. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque sí enumera las fuentes de datos utilizadas: Aureliolo/sqlinguist-spider-multilingual, birdsql/bird23-train-filtered y seeklhy/SynSQL-2.5M.

El prompt de sistema recomendado por el autor instruye al modelo a devolver únicamente una consulta SQLite dentro de un bloque de código, sin explicaciones, usando sintaxis SQLite (por ejemplo, strftime en lugar de YEAR()), con conversión a REAL antes de dividir y entrecomillado de identificadores con espacios o caracteres especiales. La model card no menciona técnicas de RLHF, DPO ni decodificación especulativa. El ejemplo de inferencia usa `enable_thinking=False`, lo que indica soporte de etiquetas think heredado del modelo base.

## Capacidades
- Generación de consultas SQLite ejecutables a partir de preguntas en lenguaje natural y un esquema de base de datos.
- Comprensión de pistas (hints) que explican términos de dominio o aportan valores literales.
- Soporte multilingüe en diez idiomas: inglés, alemán, francés, español, japonés, chino, vietnamita, portugués, italiano e hindi.
- Generación de texto conversacional y modo text-to-SQL con salida restringida a un bloque de código SQL.
- Compatibilidad con etiquetas think del modelo base (desactivables mediante `enable_thinking=False`).
- No se documentan en la información disponible capacidades de tool calling, function calling, uso de agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso
- Asistentes de análisis de datos en producción: el modelo recibe el esquema de una base SQLite y una pregunta del usuario y devuelve una consulta ejecutable, lo que permite integrarlo en interfaces de BI o chatbots internos que traduzcan preguntas de negocio a SQL sin intervención manual.
- Atención al cliente sobre bases de datos internas: un agente puede convertir preguntas de usuarios en consultas sobre tablas de pedidos, clientes o incidencias, siempre que se le proporcione el esquema y se ejecute la consulta en un entorno controlado.
- Generación de SQL en pipelines de análisis reproducible: el modelo puede generar consultas para notebooks o scripts que alimentan informes, aprovechando su soporte de sintaxis SQLite y su capacidad para respetar reglas estrictas de formato.
- Aplicaciones multilingües de consulta de datos: al cubrir diez idiomas, permite que usuarios en español, alemán, francés, japonés o chino formulen preguntas en su idioma y obtengan SQL válido sobre el mismo esquema, con accuracy declarada entre 73,5 % y 84,0 % en Spider dev según el idioma.
- Educación y formación en SQL: el modelo puede usarse como tutor que traduce enunciados a consultas SQLite, con la ventaja de que la salida se restringe a un bloque de código y puede validarse ejecutándola contra una base de datos de ejemplo.
- Prototipado rápido de interfaces de consulta sobre bases de datos: gracias a su tamaño de 4B y a que la model card indica que funciona en una GPU de 16 GB, es adecuado para entornos de desarrollo o pruebas de concepto con hardware modesto.
- Evaluación comparativa de text-to-SQL: el modelo y su harness de evaluación (repositorio GitHub y notebook de Kaggle) sirven como referencia para investigaciones sobre fine-tuning LoRA en tareas de generación de SQL.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Dataset | Métrica | Valor |
|---|---|---|
| Spider dev en | execution accuracy | 84,0 |
| Spider dev de | execution accuracy | 81,0 |
| Spider dev fr | execution accuracy | 80,5 |
| Spider dev es | execution accuracy | 78,9 |
| Spider dev ja | execution accuracy | 73,5 |
| Spider dev zh | execution accuracy | 79,1 |
| Spider dev vi | execution accuracy | 77,0 |
| Spider dev pt | execution accuracy | 79,0 |
| BIRD dev | execution accuracy | 60,2 |

Comparativa en BIRD dev ofrecida por el autor (cada fila con su propio prompt y pipeline):

| Modelo | Tamaño | BIRD dev | Fuente |
|---|---:|---:|---|
| OmniSQL-7B | 7B | 63,9 % | arXiv 2503.02240, Table 4 |
| XiYanSQL-QwenCoder-7B-2504 | 7B | 62,1 % | Hugging Face card, M-Schema prompt |
| GPT-4o | cerrado | 61,9 % | arXiv 2503.02240, Table 4 |
| SQLinguist-4B | 4B | 60,2 % | harness del autor |
| GPT-4o-mini | cerrado | 58,8 % | arXiv 2503.02240, Table 4 |
| Align-SQL-3B | 3B | 56,0 % | arXiv 2612.06867, Table 1 |
| XiYanSQL-QwenCoder-3B-2504 | 3B | 55,1 % | Hugging Face card |
| Qwen2.5-Coder-7B-Instruct | 7B | 50,9 % | arXiv 2503.02240, Table 4 |
| Qwen3.5-4B (base) | 4B | 50,4 % | harness del autor |
| Llama-3.1-8B-Instruct | 8B | 42,0 % | arXiv 2503.02240, Table 4 |

El autor indica además una mejora de +9,2 puntos en Spider dev (8 idiomas verificados manualmente) y +9,8 puntos en BIRD dev respecto a Qwen3.5-4B.

## Requisitos de hardware
- VRAM estimada: la model card indica que necesita una GPU con 16 GB; el ejemplo de uso carga el modelo en float16 con `device_map="auto"`.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que los resultados se decodificaron en una Kaggle T4.
- Cabe en GPU de consumo: sí, según el requisito declarado de 16 GB, lo que incluye tarjetas como RTX 4090 o RTX 4080; no se detallan otras.
- Opciones de despliegue: transformers 5.27.1 o superior; no se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | BIRD dev | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| SQLinguist-4B | 4B | 60,2 % | Apache 2.0 | Hugging Face |
| OmniSQL-7B | 7B | 63,9 % | no disponible | Hugging Face |
| XiYanSQL-QwenCoder-7B-2504 | 7B | 62,1 % | no disponible | Hugging Face |
| Align-SQL-3B | 3B | 56,0 % | no disponible | no disponible |
| XiYanSQL-QwenCoder-3B-2504 | 3B | 55,1 % | no disponible | Hugging Face |
| Qwen3.5-4B (base) | 4B | 50,4 % | no disponible | Hugging Face |

## Limitaciones y advertencias
- Los resultados de benchmarks son declarados por el autor y no están verificados; cada fila de la comparativa usa su propio prompt y pipeline, por lo que las cifras no son estrictamente comparables entre modelos.
- El modelo está especializado en SQLite; el prompt de sistema advierte de que no debe usarse sintaxis MySQL como YEAR(), lo que implica riesgo de errores si se espera compatibilidad con otros dialectos SQL.
- Riesgo de alucinación: como modelo generativo de 4B, puede inventar tablas, columnas o funciones inexistentes si el esquema no está bien delimitado; el autor recomienda usar solo tablas y columnas presentes en el esquema.
- La model card no documenta sesgos conocidos ni análisis de seguridad.
- La longitud de contexto no está disponible, lo que limita la planificación para esquemas de base de datos extensos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que conviene revisar.
- El alcance del recuento de parámetros no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de ese dato.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Aureliolo/SQLinguist-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Demo: https://huggingface.co/spaces/Aureliolo/sqlinguist-demo
- Dataset de entrenamiento: https://huggingface.co/datasets/Aureliolo/sqlinguist-spider-multilingual
- Código y evaluación: https://github.com/Aureliolo/sqlinguist
- Notebook de Kaggle: https://www.kaggle.com/code/aureliolo/sqlinguist-4b-rerun
- Paper de referencia (OmniSQL): https://arxiv.org/abs/2503.02240
- Paper de referencia (Align-SQL): https://arxiv.org/abs/2612.06867
- Paper de referencia: https://arxiv.org/abs/2305.03111
- XiYanSQL-QwenCoder-7B-2504: https://huggingface.co/XGenerationLab/XiYanSQL-QwenCoder-7B-2504
- XiYanSQL-QwenCoder-3B-2504: https://huggingface.co/XGenerationLab/XiYanSQL-QwenCoder-3B-2504
