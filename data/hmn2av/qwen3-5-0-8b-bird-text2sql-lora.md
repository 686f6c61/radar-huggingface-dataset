# hmn2av/qwen3.5-0.8b-bird-text2sql-lora

## Resumen

El modelo `hmn2av/qwen3.5-0.8b-bird-text2sql-lora` es un adaptador LoRA (Low-Rank Adaptation) desarrollado por el usuario hmn2av sobre el modelo base Qwen/Qwen3.5-0.8B. Se trata de un ajuste fino especializado en la tarea de text-to-SQL, es decir, la traducción de lenguaje natural a consultas SQL, entrenado sobre el conjunto de datos BIRD (BIg Bench for Large-scale Database Grounded Text-to-SQL Evaluation). El adaptador se distribuye en formato PEFT con pesos safetensors y licencia Apache 2.0.

El modelo base Qwen3.5-0.8B pertenece a la familia Qwen3.5 de Alibaba, con aproximadamente 0.8 mil millones de parámetros, lo que lo sitúa en la categoría de modelos compactos aptos para despliegue en hardware de consumo. El adaptador LoRA no modifica los pesos originales, sino que añade matrices de baja dimensión entrenadas específicamente para la generación de consultas SQL, lo que reduce drásticamente el coste de entrenamiento y almacenamiento (el repositorio ocupa 0.0 GB según Hugging Face).

La relevancia de esta ficha radica en que se trata de un modelo muy reciente (creado en diciembre de 2026) con cero descargas y cero likes en el momento de la consulta, lo que indica que es un artefacto de investigación o un experimento personal sin validación comunitaria. La información disponible es extremadamente limitada: la model card apenas contiene un fragmento de código de uso y una descripción de una línea. No se han publicado benchmarks, detalles de entrenamiento ni especificaciones técnicas más allá de las inferibles del modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer decoder-only (Qwen3.5-0.8B) |
| Parametros totales | No disponible (el adaptador LoRA añade un número reducido de parámetros; el modelo base tiene ~0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea la técnica LoRA, que congela los pesos del modelo base e inserta matrices de descomposición de bajo rango en las capas de atención (y potencialmente en las capas feed-forward, aunque no se especifica). Esto permite un ajuste fino eficiente en memoria y almacenamiento. El modelo base Qwen3.5-0.8B es un transformer decoder-only de la familia Qwen3.5, aunque no se dispone de detalles sobre su arquitectura exacta (número de capas, dimensiones ocultas, mecanismo de atención) en la información proporcionada.

El entrenamiento se realizó sobre el dataset BIRD, un benchmark de text-to-SQL a gran escala que incluye bases de datos reales con esquemas complejos y consultas SQL anotadas. Sin embargo, no se especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan hiperparámetros del LoRA (rango, alpha, dropout) ni la duración del entrenamiento. La model card no incluye innovaciones técnicas destacables más allá del propio ajuste fino supervisado.

## Capacidades

- Generación de consultas SQL a partir de descripciones en lenguaje natural, especializado en el dominio del dataset BIRD.
- Generación de texto general heredada del modelo base Qwen3.5-0.8B (aunque el ajuste fino puede degradar capacidades no relacionadas con SQL).
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles (no se especifican idiomas).
- No se ha documentado modo thinking, visión ni audio.

## Casos de uso

- Asistente de consultas SQL para analistas: el adaptador puede traducir preguntas en lenguaje natural a consultas SQL sobre esquemas de bases de datos complejos, facilitando el acceso a datos sin necesidad de conocer SQL. Es adecuado por su especialización en BIRD, que incluye bases de datos reales con múltiples tablas y relaciones.
- Generación automática de consultas en herramientas de BI: integrado en un pipeline de business intelligence, el modelo puede convertir preguntas de negocio en consultas ejecutables, reduciendo el tiempo de creación de informes.
- Educación y formación en SQL: el modelo puede servir como herramienta de aprendizaje que muestra la consulta SQL equivalente a una pregunta dada, útil en entornos docentes.
- Prototipado rápido de interfaces de consulta: para desarrolladores que necesitan un componente text-to-SQL ligero en una aplicación, el adaptador sobre un modelo de 0.8B permite despliegue en hardware modesto.
- Automatización de tareas de extracción de datos: en scripts de ETL, el modelo puede generar consultas para extraer subconjuntos de datos a partir de descripciones textuales.
- Investigación en text-to-SQL: como artefacto reproducible, sirve para experimentar con adaptadores LoRA sobre modelos compactos y comparar con otros enfoques en el benchmark BIRD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en sí ocupa muy poco espacio (el repositorio es de 0.0 GB), pero requiere cargar el modelo base Qwen3.5-0.8B. Para un modelo de ~0.8B en precisión FP16, se estiman aproximadamente 1.6-2 GB de VRAM; en cuantización de 4 bits, alrededor de 0.5-1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16, o 2 GB para cuantización. GPU de consumo como RTX 3060, RTX 4060, RTX 4090 son suficientes. GPU de datacenter como A100 o H100 no son necesarias pero pueden usarse.
- Cabe en GPU de consumo: sí, en la mayoría de GPU modernas con 4 GB o más.
- Opciones de despliegue: al ser un adaptador PEFT, se puede cargar con transformers + peft. Para inferencia optimizada, se puede convertir a GGUF (aunque no se proporciona directamente) y usar llama.cpp u Ollama, o usar vLLM con soporte de LoRA. TGI también soporta adaptadores LoRA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hmn2av/qwen3.5-0.8b-bird-text2sql-lora | ~0.8B (base) + LoRA | No disponible | Text-to-SQL (BIRD) | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-0.8B (base) | ~0.8B | No disponible | Generación de texto general | Apache 2.0 | Hugging Face |
| Otros adaptadores text-to-SQL sobre modelos pequeños | Variable | Variable | Text-to-SQL | Variable | Variable |

No se dispone de información sobre benchmarks comparativos ni sobre otros adaptadores específicos para BIRD en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al entrenarse sobre BIRD, puede heredar sesgos presentes en los esquemas y consultas de ese dataset.
- Riesgo de alucinación: como todo modelo generativo, puede producir consultas SQL sintácticamente válidas pero semánticamente incorrectas o referencias a tablas/columnas inexistentes.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados; el ajuste fino en BIRD (mayoritariamente en inglés) puede degradar el rendimiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen3.5-0.8B (que también es Apache 2.0 según los tags).
- Caveats para producción: el modelo tiene cero descargas y cero likes, lo que sugiere que no ha sido validado por la comunidad. No hay información sobre su rendimiento real en BIRD ni sobre la calidad de las consultas generadas. Se recomienda evaluarlo exhaustivamente antes de usarlo en producción. Además, al ser un adaptador LoRA, requiere cargar el modelo base, lo que añade complejidad al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/hmn2av/qwen3.5-0.8b-bird-text2sql-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset BIRD (referencia): no se proporciona enlace en la información disponible.
- Paper de BIRD: no se proporciona enlace en la información disponible.
- Repositorio PEFT: no se proporciona enlace en la información disponible.
