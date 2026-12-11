# JayaHareeswarReddy/nl2sql-qlora

## Resumen

nl2sql-qlora es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-1.5B-Instruct, publicado por el usuario JayaHareeswarReddy en Hugging Face. El modelo está especializado en la tarea de traducción de lenguaje natural a SQL (NL2SQL), es decir, convertir instrucciones en inglés en consultas SQL ejecutables. Se distribuye bajo licencia Apache 2.0 y con un tamaño de repositorio de 0,1 GB, lo que refleja pesos en formato safetensors de un modelo de aproximadamente 1.500 millones de parámetros.

El ajuste se realizó mediante QLoRA (cuantización de 4 bits más adaptadores de bajo rango) utilizando la librería Unsloth, según indica la model card, que afirma un entrenamiento "2x más rápido". El modelo base es la variante instruct de Qwen2.5-Coder de 1.5B, una arquitectura transformer decoder-only de Alibaba, lo que le confiere capacidades previas de generación de código y comprensión de instrucciones.

Es relevante ahora porque los modelos pequeños especializados en tareas concretas permiten desplegar asistentes de bases de datos en hardware modesto, con latencia baja y sin depender de APIs externas. No obstante, la información publicada es escasa: no hay detalles sobre el dataset de entrenamiento, hiperparámetros ni resultados de benchmarks más allá de los enlaces a la demo y al informe de evaluación alojados en un Space.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parámetros totales | Aproximadamente 1.500 millones (heredados de Qwen2.5-Coder-1.5B-Instruct) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen2.5-Coder-1.5B soporta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantización | El modelo base se distribuye en 4 bits (bnb-4bit); los pesos del ajuste están en safetensors; no se detallan otras cuantizaciones publicadas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only con atención causal estándar optimizado para tareas de código. Sobre esa base se aplicó un ajuste fino supervisado mediante QLoRA, técnica que congela los pesos originales cuantizados a 4 bits e introduce adaptadores de bajo rango entrenables. La model card menciona el uso de Unsloth para acelerar el entrenamiento, pero no especifica el número de tokens de entrenamiento, la composición del dataset NL2SQL ni si se aplicaron técnicas de RLHF o DPO posteriores.

No se documentan innovaciones arquitectónicas propias: el valor del modelo reside en la especialización por fine-tuning, no en cambios estructurales. Tampoco se detalla la estrategia de empaquetado de secuencias, el rango de los adaptadores LoRA ni la tasa de aprendizaje empleada, datos que serían necesarios para reproducir el ajuste.

## Capacidades

- Generación de consultas SQL a partir de instrucciones en lenguaje natural en inglés.
- Razonamiento sobre esquemas de bases de datos, siempre que se proporcionen en el prompt.
- Generación de texto y código general, heredada del modelo base Qwen2.5-Coder.
- Seguimiento de instrucciones en formato conversacional (variante instruct).
- Capacidad multilingüe limitada: la model card declara únicamente inglés.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de consultas para analistas de datos: el modelo traduce preguntas en inglés a SQL para que usuarios no técnicos consulten bases de datos relacionales sin escribir código, integrándose en un chat interno.
- Generación de consultas en pipelines ETL: dado un esquema y una descripción de transformación, el modelo produce la sentencia SQL correspondiente que luego se valida y ejecuta en el orquestador.
- Autocompletado en editores SQL: integrado como servicio local, sugiere consultas a partir de comentarios en lenguaje natural, con latencia baja gracias a su tamaño de 1.5B.
- Prototipado rápido de capas de datos: permite generar y probar consultas contra esquemas de ejemplo antes de escribir la lógica definitiva en producción.
- Educación y formación: sirve como herramienta didáctica para explicar cómo se construye una consulta SQL a partir de un requisito expresado en lenguaje natural.
- Preprocesamiento en sistemas de BI: convierte preguntas de usuarios en consultas que alimentan cuadros de mando, siempre con revisión humana antes de ejecutar en bases de datos sensibles.
- Despliegue en entornos con recursos limitados: al caber en GPU de consumo y ofrecer pesos de 0,1 GB, es adecuado para demos y pruebas de concepto sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a un informe de evaluación y a un análisis de rendimiento alojados en el Space del autor, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1-2 GB en cuantización de 4 bits; alrededor de 3-4 GB en FP16 para los 1.500 millones de parámetros.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050, RTX 3060, RTX 4060, RTX 4090 y equivalentes.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta presente en el repositorio), llama.cpp y Ollama si se generan pesos GGUF (no publicados en el repositorio), vLLM para servir en producción.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia de decenas de milisegundos por token en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nl2sql-qlora (este modelo) | ~1.5B | No disponible | NL2SQL (fine-tuning QLoRA) | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | 32.768 tokens (según el modelo base) | Código e instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 tokens (según el modelo base) | Código e instrucciones generales | Apache 2.0 | Hugging Face |
| CodeLlama-7B-Instruct | 7B | 16.384 tokens | Código e instrucciones | Llama 2 (uso comercial con restricciones) | Hugging Face |

La comparativa se limita a modelos de la misma familia o categoría; no se dispone de resultados de benchmarks del modelo ajustado que permitan comparar su precisión en NL2SQL frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse sobre un modelo base general, puede heredar sesgos de sus datos originales.
- Riesgo de alucinación: alto en tareas NL2SQL, ya que puede inventar tablas, columnas o funciones SQL que no existen en el esquema; se recomienda validación sintáctica y contra el esquema antes de ejecutar.
- Limitaciones de idioma: la model card declara únicamente inglés; el rendimiento en castellano no está garantizado.
- Limitaciones de contexto: no se especifica la ventana de contexto efectiva del ajuste; esquemas de bases de datos grandes pueden superar la capacidad práctica del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveats para producción: el modelo tiene 0 descargas y 1 like en el momento de la ficha, sin validación externa; el dataset de entrenamiento no está documentado, lo que dificulta evaluar su robustez; se recomienda revisar el informe de evaluación enlazado y realizar pruebas propias antes de desplegarlo.
- El repositorio no incluye pesos GGUF ni configuraciones de despliegue listas para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JayaHareeswarReddy/nl2sql-qlora
- Demo en vivo: https://huggingface.co/spaces/JayaHareeswarReddy/nl2sql
- Informe de evaluación: https://huggingface.co/spaces/JayaHareeswarReddy/nl2sql/blob/main/evaluation.md
- Análisis de rendimiento: https://huggingface.co/spaces/JayaHareeswarReddy/nl2sql/blob/main/performance.md
- Gráfico de rendimiento: https://huggingface.co/spaces/JayaHareeswarReddy/nl2sql/resolve/main/performance_comparison.png
- Cuaderno de entrenamiento (Google Colab): https://colab.research.google.com/drive/1YLJF1Jzrt75jL-R1E7gBa0TWy4gSXsO3?usp=sharing
- Unsloth (librería de entrenamiento): https://github.com/unslothai/unsloth
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-1.5B-Instruct-bnb-4bit
