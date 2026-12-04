# InfometryINC/qwen2.5-coder-3b-tpcds-text2sql-lora-v5

## Resumen

El modelo `InfometryINC/qwen2.5-coder-3b-tpcds-text2sql-lora-v5` es un adaptador LoRA (Low-Rank Adaptation) publicado por InfometryINC sobre el modelo base Qwen2.5-Coder-3B-Instruct. Su propósito declarado es la conversión de lenguaje natural a SQL (text-to-SQL) en el dominio del benchmark TPC-DS, un estándar de la industria para evaluar cargas analíticas sobre esquemas de data warehouse con 24 tablas y consultas complejas con múltiples joins y agregaciones.

El adaptador se distribuye como un repositorio PEFT de aproximadamente 0,1 GB, lo que confirma que solo contiene los pesos del adaptador y no el modelo base completo. Está etiquetado con `pipeline_tag: text-generation` y `library_name: peft`, y su uso requiere cargar primero Qwen2.5-Coder-3B-Instruct y después aplicar el adaptador mediante la librería PEFT de Hugging Face.

La relevancia de este modelo es acotada: se trata de un ajuste fino de nicho, con 21 descargas y 0 likes en el momento de la consulta, y con una model card que el propio autor marca explícitamente como pendiente de completar ("TODO: replace with the full model card"). No se han publicado métricas, detalles de entrenamiento ni documentación adicional en la información disponible, por lo que cualquier evaluación rigurosa debe hacerse empíricamente sobre el propio esquema TPC-DS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3B en el modelo base; el adaptador LoRA añade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-3B-Instruct soporta 32 768 tokens, dato del modelo base, no confirmado para este adaptador) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion GGUF/AWQ/GPTQ por su cuenta) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (heredada del modelo base Qwen2.5-Coder-3B-Instruct) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea la técnica LoRA sobre el modelo Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3 mil millones de parámetros. LoRA congela los pesos del modelo base e inserta matrices de bajo rango en determinadas capas, de modo que el repositorio resultante ocupa solo 0,1 GB. El dominio de especialización declarado es TPC-DS, lo que implica que el entrenamiento se realizó presumiblemente sobre pares pregunta-SQL construidos a partir del esquema de 24 tablas de dicho benchmark.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el rango y alpha del adaptador, las capas objetivo, la tasa de aprendizaje ni si se emplearon técnicas de preferencia (RLHF/DPO). La model card está marcada como incompleta por el propio autor, por lo que no hay innovaciones técnicas documentadas más allá del uso estándar de PEFT.

## Capacidades

- Generación de consultas SQL a partir de descripciones en lenguaje natural, especializado en el esquema y las consultas del benchmark TPC-DS.
- Generación de texto conversacional heredada del modelo base Qwen2.5-Coder-3B-Instruct.
- Razonamiento sobre esquemas relacionales con múltiples tablas, joins y agregaciones (capacidad inferida del dominio de entrenamiento declarado, no verificada con métricas).
- Soporte de tool calling y function calling: no confirmado para este adaptador; disponible en el modelo base según su documentación oficial.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Generación de consultas analíticas sobre data warehouses: el adaptador puede traducir preguntas de negocio a SQL sobre esquemas con estructura similar a TPC-DS (hechos, dimensiones, jerarquías), útil para asistentes de BI internos.
- Aceleración de prototipos de text-to-SQL: al ser un adaptador ligero (0,1 GB) sobre un modelo de 3B, permite iterar rápidamente sobre prompts y esquemas sin desplegar modelos de mayor tamaño.
- Evaluación comparativa de técnicas LoRA para text-to-SQL: sirve como referencia reproducible para investigar el impacto del ajuste fino de bajo rango en tareas de generación de SQL.
- Asistencia a analistas de datos: integrado en un editor SQL, puede sugerir consultas a partir de descripciones en lenguaje natural sobre catálogos de tablas documentados.
- Generación de consultas de validación en pipelines de datos: útil para crear queries de comprobación sobre tablas de hechos y dimensiones en entornos de pruebas.
- Educación y formación en SQL: permite generar ejemplos de consultas complejas (CTEs, subconsultas, agregaciones) sobre esquemas didácticos inspirados en TPC-DS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B en FP16 requiere aproximadamente 6-7 GB; en cuantización de 4 bits (GGUF/AWQ) puede ajustarse a unos 2-3 GB. El adaptador LoRA añade un consumo marginal.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues concurrentes; RTX 4090, RTX 3090 o RTX 4070 Ti para uso individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16 y en tarjetas con 4-6 GB usando cuantización del modelo base.
- Opciones de despliegue: vLLM y TGI (con soporte de adaptadores LoRA), llama.cpp/Ollama (requiere fusionar el adaptador con el modelo base y convertir a GGUF), y Transformers + PEFT para prototipado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-coder-3b-tpcds-text2sql-lora-v5 | 3B (base) + LoRA | no disponible | Text-to-SQL TPC-DS | qwen-research | Hugging Face (21 descargas) |
| Qwen2.5-Coder-3B-Instruct | 3B | 32 768 tokens | Código y texto general | qwen-research | Hugging Face (modelo base, ampliamente usado) |
| Qwen2.5-Coder-7B-Instruct | 7B | 32 768 tokens | Código y texto general | qwen-research | Hugging Face |
| Defog SQLCoder-7B | 7B | 4 096 tokens (aprox.) | Text-to-SQL | cc-by-sa-4.0 | Hugging Face |

La comparativa con SQLCoder es orientativa: no se dispone de métricas de este adaptador que permitan una comparación cuantitativa con alternativas especializadas en text-to-SQL.

## Limitaciones y advertencias

- La model card está incompleta (marcada como "TODO" por el autor), por lo que no hay documentación sobre datos de entrenamiento, hiperparámetros ni evaluación.
- Especialización estrecha: el adaptador está entrenado para TPC-DS y puede degradarse fuera de ese esquema o de dominios con estructuras diferentes.
- Riesgo de alucinación de tablas y columnas: como todo modelo generativo de SQL, puede inventar identificadores inexistentes; se recomienda validación sintáctica y de esquema antes de ejecutar consultas.
- Licencia qwen-research: restringe el uso comercial en determinados supuestos; es imprescindible revisar los términos del modelo base antes de desplegarlo en producción.
- Sin información sobre sesgos, idiomas soportados ni comportamiento multilingüe.
- Número de descargas muy bajo (21) y ausencia de likes, lo que sugiere escasa validación por parte de la comunidad.
- Al ser un adaptador LoRA, requiere cargar el modelo base Qwen2.5-Coder-3B-Instruct, lo que añade dependencia y complejidad al despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InfometryINC/qwen2.5-coder-3b-tpcds-text2sql-lora-v5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Librería PEFT: https://huggingface.co/docs/peft
- Benchmark TPC-DS: https://www.tpc.org/tpcds/
