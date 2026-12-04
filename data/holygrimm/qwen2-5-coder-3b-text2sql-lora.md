# holygrimm/qwen2.5-coder-3b-text2sql-lora

## Resumen

holygrimm/qwen2.5-coder-3b-text2sql-lora es un ajuste fino (LoRA) del modelo Qwen2.5-Coder-3B-Instruct, publicado por el usuario holygrimm en Hugging Face. El modelo está especializado en la tarea de text-to-SQL, es decir, la traducción de instrucciones en lenguaje natural a consultas SQL. Se distribuye como un adaptador LoRA entrenado sobre la versión cuantizada a 4 bits del modelo base (unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit).

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder-3B, con aproximadamente 3.000 millones de parámetros, y está pensado para entornos donde el coste computacional es una restricción importante. Al ser un adaptador LoRA, su tamaño en disco es reducido (0,1 GB), lo que facilita su distribución y despliegue junto al modelo base.

La relevancia de este modelo radica en su especialización: en lugar de un modelo generalista, ofrece un ajuste orientado a una tarea concreta (generación de SQL) sobre una base ya entrenada para código, lo que puede mejorar la precisión en dominios específicos de bases de datos. No obstante, la información pública disponible es muy limitada: no se documentan datos de entrenamiento, benchmarks ni detalles del dataset utilizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder) |
| Parametros totales | ~3.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-Coder-3B soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | El adaptador se entrena sobre base bnb-4bit; el adaptador en sí se distribuye en safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) aplicado sobre Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de la familia Qwen2.5. El entrenamiento se realizó con Unsloth, una librería optimizada para fine-tuning eficiente en memoria y velocidad, que según la model card permitió entrenar "2x más rápido". El modelo base sobre el que se ajusta está cuantizado a 4 bits (bnb-4bit), lo que reduce los requisitos de memoria durante el entrenamiento.

No se dispone de información sobre el dataset utilizado, el número de tokens de entrenamiento, la composición de los datos ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del uso de LoRA y Unsloth. La etiqueta "text2sql" en el nombre sugiere que el ajuste se orientó a la generación de consultas SQL a partir de lenguaje natural, pero no se aportan detalles sobre el corpus ni la metodología.

## Capacidades

- Generación de consultas SQL a partir de instrucciones en lenguaje natural (text-to-SQL), tarea principal del ajuste.
- Generación de texto y código heredada del modelo base Qwen2.5-Coder-3B-Instruct.
- Razonamiento sobre esquemas de bases de datos (presumiblemente, aunque no documentado explícitamente).
- Soporte de tool calling / function calling: heredado del modelo base, no confirmado en esta ficha.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación automática de consultas SQL en herramientas de BI: el modelo puede traducir preguntas de negocio en lenguaje natural a consultas SQL para su ejecución en motores como PostgreSQL o MySQL, aprovechando su ajuste específico para text-to-SQL.
- Asistentes para analistas de datos: integración en interfaces de chat donde el usuario describe qué datos necesita y el modelo devuelve la consulta SQL correspondiente, reduciendo la curva de aprendizaje.
- Automatización de informes: generación de consultas parametrizadas para pipelines de extracción de datos, donde el modelo traduce plantillas en lenguaje natural a SQL ejecutable.
- Educación y formación en SQL: uso como tutor que sugiere consultas SQL a partir de descripciones, con la ventaja de ejecutarse en hardware modesto gracias a su tamaño de 3B.
- Prototipado rápido de agentes de datos: al ser un adaptador LoRA ligero, puede desplegarse junto al modelo base en entornos de desarrollo para probar flujos de text-to-SQL antes de escalar a modelos mayores.
- Integración en entornos con recursos limitados: su tamaño reducido permite ejecutarlo en GPUs de consumo, lo que facilita su uso en estaciones de trabajo de desarrollo o en el borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B en 4 bits requiere aproximadamente 2-3 GB de VRAM; en FP16, alrededor de 6-7 GB. El adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB) para FP16; A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en GPUs con al menos 6-8 GB de VRAM para cuantización 4-bit o 8-bit.
- Opciones de despliegue: transformers (con PEFT para cargar el adaptador), llama.cpp (si se convierte a GGUF), Ollama (previa conversión), vLLM (con soporte de LoRA), TGI (text-generation-inference, etiquetado en el repo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|
| holygrimm/qwen2.5-coder-3b-text2sql-lora | ~3B | no disponible | apache-2.0 | text-to-SQL (LoRA) | Hugging Face |
| Qwen2.5-Coder-3B-Instruct | ~3B | 32.768 tokens | apache-2.0 | código general | Hugging Face |
| CodeLlama-7B-Instruct | ~7B | 16.384 tokens | llama2 | código general | Hugging Face |
| SQLCoder-7B | ~7B | 4.096 tokens | cc-by-sa-4.0 | text-to-SQL | Hugging Face |

El modelo de holygrimm se diferencia por su especialización en text-to-SQL y su reducido tamaño, aunque carece de benchmarks públicos que permitan comparar su rendimiento real frente a alternativas como SQLCoder.

## Limitaciones y advertencias

- Información muy limitada: no se documentan dataset, metodología ni benchmarks, lo que dificulta evaluar su calidad real.
- Riesgo de alucinación: como todo modelo generativo, puede producir consultas SQL sintácticamente válidas pero semánticamente incorrectas o referencias a tablas/columnas inexistentes.
- Sesgos: al estar entrenado sobre un corpus no documentado, pueden existir sesgos en la generación de SQL hacia ciertos dialectos o esquemas.
- Limitación de idioma: solo se declara inglés, por lo que las instrucciones en castellano pueden degradar la calidad.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder también es apache-2.0, por lo que no hay conflicto conocido.
- Caveat para producción: al ser un adaptador LoRA, requiere cargar el modelo base cuantizado a 4 bits; la calidad puede verse afectada por la cuantización. No se recomienda su uso en producción sin una evaluación previa sobre el esquema de base de datos objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/holygrimm/qwen2.5-coder-3b-text2sql-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
