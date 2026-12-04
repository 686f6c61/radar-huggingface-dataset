# holygrimm/qwen2.5-coder-3b-text2sql

## Resumen

Qwen2.5-Coder-3B-Text2SQL es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-3B-Instruct de Alibaba, publicado por el usuario holygrimm en Hugging Face. El modelo está especializado, por su nombre y propósito declarado, en la tarea de text-to-SQL: convertir instrucciones en lenguaje natural en consultas SQL ejecutables. Parte de la base instruct de Qwen2.5-Coder, que ya de por sí está orientada a generación y razonamiento sobre código.

El modelo conserva la arquitectura transformer decoder-only de la familia Qwen2.5, con 3.085.938.688 parámetros totales (aproximadamente 3,09 mil millones) según los pesos en safetensors del repositorio. El ajuste se realizó con la librería Unsloth y TRL de Hugging Face, lo que según la model card permite un entrenamiento "2x más rápido". No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los hiperparámetros utilizados.

La relevancia de este modelo radica en su tamaño compacto (3B), que lo hace desplegable en hardware de consumo, combinado con una especialización en una tarea muy concreta y de alta demanda en entornos de analítica y business intelligence. La licencia Apache 2.0 facilita su uso comercial. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la información publicada es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-3B-Instruct soporta hasta 32.768 tokens, pero no se confirma para este fine-tuning) |
| Tipos de cuantizacion | no disponible (el modelo base de partida estaba cuantizado en bnb-4bit, pero los pesos publicados son safetensors sin cuantizar indicada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit, que a su vez deriva del Qwen2.5-Coder-3B-Instruct de Alibaba. La arquitectura subyacente es un transformer decoder-only con atención causal estándar, propio de la familia Qwen2.5. El número exacto de capas, dimensiones ocultas y cabezas de atención no se detalla en la información proporcionada, aunque corresponden a la configuración del modelo base de 3B.

El entrenamiento se realizó con Unsloth y la librería TRL, según indica la model card. No se especifican el número de tokens de entrenamiento, la composición del dataset de text-to-SQL, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del uso de Unsloth para acelerar el ajuste. La información disponible sobre el proceso de entrenamiento es mínima.

## Capacidades

- Generación de consultas SQL a partir de instrucciones en lenguaje natural (text-to-SQL), que es el propósito declarado del ajuste.
- Generación de texto y razonamiento sobre código, heredado del modelo base Qwen2.5-Coder.
- Conversación multi-turno (tag conversational en Hugging Face).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Capacidades multilingües limitadas: la model card declara únicamente inglés (en).
- Soporte de tool calling / function calling: no confirmado en la información disponible para este fine-tuning (el modelo base lo soporta, pero no se garantiza tras el ajuste).
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Generación de consultas SQL para analistas de datos: el modelo recibe una pregunta en lenguaje natural ("¿cuántos clientes se registraron el mes pasado?") y devuelve la consulta SQL correspondiente, reduciendo la barrera técnica para usuarios no expertos en bases de datos.
- Asistentes de business intelligence embebidos: integrado en herramientas de BI, permite a usuarios de negocio formular preguntas en lenguaje natural y obtener consultas ejecutables contra el esquema de datos, gracias a su tamaño compacto que facilita el despliegue local.
- Automatización de pipelines de datos: el modelo puede generar consultas de transformación o extracción dentro de flujos ETL, actuando como paso intermedio entre la especificación del analista y el SQL final.
- Educación y formación en SQL: como generador de ejemplos de consultas a partir de descripciones, útil en plataformas de aprendizaje para mostrar la traducción de intención a SQL.
- Prototipado rápido de interfaces de consulta: al ser un modelo de 3B y licencia Apache 2.0, permite iterar en prototipos de aplicaciones de consulta en lenguaje natural sin costes de licencia ni infraestructura pesada.
- Despliegue en entornos con recursos limitados: su tamaño permite ejecución en GPU de consumo, adecuado para aplicaciones on-premise donde no se puede enviar datos a la nube por motivos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no confirmada en la información disponible. Como referencia orientativa para un modelo de ~3,09B parámetros, en FP16 requeriría aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización 4-bit podría situarse en torno a 2-3 GB, aunque estos valores no están verificados para este checkpoint concreto.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cabría esperar compatibilidad con GPU de consumo como RTX 3060, RTX 4060, RTX 4090, así como A100 o H100 para despliegues de mayor throughput, pero no se confirma.
- ¿Cabe en GPU de consumo? Probablemente sí por tamaño, pero no está confirmado en la documentación.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints compatibles. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI más allá de la tag text-generation-inference.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| holygrimm/qwen2.5-coder-3b-text2sql | 3,09B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-Coder-3B-Instruct (base) | 3,09B | 32.768 tokens (según documentación del base) | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-Coder-7B-Instruct | ~7B | 32.768 tokens (según documentación del base) | Apache 2.0 | Hugging Face |
| Modelos especializados en text-to-SQL de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo para este fine-tuning concreto.

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta dataset, hiperparámetros, evaluación ni limitaciones, lo que dificulta validar la calidad del ajuste.
- Especialización estrecha: al estar ajustado para text-to-SQL, puede degradar capacidades generales del modelo base en otras tareas.
- Idioma: declarado únicamente en inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: como todo modelo generativo, puede producir SQL sintácticamente válido pero semánticamente incorrecto o referenciar tablas y columnas inexistentes.
- Sin métricas de evaluación publicadas: no hay evidencia de precisión en ejecución (execution accuracy) ni de robustez frente a esquemas complejos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Modelo base cuantizado en 4-bit durante el ajuste: los pesos publicados en safetensors podrían arrastrar limitaciones de precisión derivadas del entrenamiento sobre un base cuantizado.
- Sin descargas ni validación comunitaria: no hay señales de uso real que permitan evaluar su fiabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/holygrimm/qwen2.5-coder-3b-text2sql
- Modelo base de partida: https://huggingface.co/unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Librería TRL de Hugging Face: https://github.com/huggingface/trl
