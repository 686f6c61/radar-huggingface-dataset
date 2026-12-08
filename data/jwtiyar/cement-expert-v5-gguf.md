# jwtiyar/cement-expert-v5-gguf

## Resumen

cement-expert-v5-gguf es un ajuste fino del modelo Qwen3-8B de Alibaba, desarrollado por el usuario independiente jwtiyar como proyecto personal de exploración. El modelo está especializado en ingeniería del cemento: cálculos de química de clínker, módulos de mezcla cruda (LSF, SM, AM), fases de Bogue, control de calidad de laboratorio y detección de anomalías en datos analíticos. Se distribuye en formato GGUF cuantizado Q4_K_M, pensado para ejecutarse localmente con Ollama.

La propuesta técnica del autor consiste en combinar un modelo compacto de 8.190 millones de parámetros con herramientas deterministas externas (un módulo `physics.py` de cálculo químico y un router con tablas de estándares ASTM/BS EN y RAG BM25 sobre manuales). El modelo no pretende sustituir esos cálculos, sino estructurar las llamadas a herramientas en JSON válido y redactar respuestas a partir de los resultados verificados.

El ajuste se realizó con dos etapas sobre `Qwen3-8B`: un SFT con QLoRA de 4 bits seguido de GRPO con recompensas de química determinista, entrenado en Kaggle con GPU T4 x2. La relevancia actual radica en demostrar hasta dónde llega un modelo abierto de 8B en un dominio industrial vertical muy específico cuando se le acompaña de verificación física externa, manteniendo la licencia Apache 2.0 y la ejecutabilidad en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de uso emplea `num_ctx` de 8192) |
| Tipos de cuantización | GGUF Q4_K_M (distribuido); entrenamiento en QLoRA 4 bits |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`cement-expert-v6-qwen3-8b.Q4_K_M.gguf` + `Modelfile`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 8.190 millones de parámetros, y se ajusta mediante un pipeline de dos etapas sobre la variante `unsloth/Qwen3-8B-unsloth-bnb-4bit`. La primera etapa es un SFT con QLoRA de 4 bits; la segunda aplica GRPO (Group Relative Policy Optimization) con recompensas calculadas por un módulo `physics.py` determinista que verifica cálculos de LSF, SM, AM, fases de Bogue, fase líquida de Lea & Parker y resolución 4×4 de mezclas crudas. El entrenamiento se ejecutó en Kaggle con GPU T4 x2.

Una decisión de diseño destacable es la exclusión deliberada de datos reales de planta (`ALL_CEMENT_DATA.csv`, hojas de cálculo y `latest_daily_results.txt`) para evitar incorporar deriva de medición y contradicciones de instrumentación a los pesos. En su lugar, se generaron datasets sintéticos verificados matemáticamente a partir de manuales y estándares, incluyendo ejemplos de auditoría de laboratorio con errores inyectados. El resultado se exporta a GGUF Q4_K_M para su uso con Ollama.

## Capacidades

- Detección de anomalías en control de calidad de laboratorio: inversiones de resistencia (2D >= 28D), balances de masa de óxidos imposibles, fases de Bogue negativas y contradicciones entre Blaine y residuo en tamiz de 80 µm.
- Extracción de óxidos y estructuración de llamadas a herramientas en JSON válido para cálculos de LSF, SM, AM, fases de Bogue y fase líquida.
- Resolución de mezclas crudas de cuatro materiales mediante payloads JSON compactos.
- Respuesta a preguntas de libro de texto y estándares cuando se combina con el router externo (`cement_router.py` con RAG BM25 y tablas ASTM/BS EN).
- Diagnóstico de procesos de fabricación de cemento en formato abierto.
- Soporte de decodificación JSON restringida vía Ollama (`format: json`).
- Capacidad de razonamiento desactivable mediante el parámetro `think: false` (etiquetas think).
- Multilingüe: limitado a inglés según la model card.

## Casos de uso

- Auditoría automática de resultados de laboratorio: el modelo revisa lotes de datos analíticos y marca inversiones de resistencia o balances de óxidos incoherentes, con una tasa declarada de detección del 76 % y F1 de 0,842 en el conjunto de evaluación del autor.
- Extracción estructurada de composiciones químicas: convierte informes de clínker en JSON de óxidos (CaO, SiO2, Al2O3, Fe2O3) para alimentar pipelines de cálculo, con el 100 % de JSON válido usando decodificación restringida y `num_predict` de 1024.
- Asistencia a operadores de planta: responde consultas de troubleshooting de proceso apoyándose en el router con RAG sobre manuales, que según el autor alcanza el 100 % de precisión química y ausencia de alucinaciones en el conjunto evaluado.
- Cálculo asistido de módulos de mezcla: el modelo estructura las llamadas a `physics.py` para obtener LSF, SM y AM, dejando el cálculo determinista a la herramienta y limitándose a la interfaz.
- Formación técnica interna: genera explicaciones de conceptos de química del cemento y estándares ASTM/BS EN a partir de la base de conocimiento indexada.
- Integración en asistentes locales con Ollama: despliegue en una estación de trabajo de planta sin conexión a internet, aprovechando el tamaño de 5,0 GB del GGUF Q4_K_M.
- Preprocesado de datos para sistemas LIMS: normalización de entradas de laboratorio a JSON compacto antes de su validación con reglas físicas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Suite | Métrica | Valor |
|---|---|---|
| Suite 3 - Tool-Math | Validez de JSON | 100 % |
| Suite 3 - Tool-Math | Precisión exacta de campos | 92,8 % |
| Suite 4 - Lab-QC | Detección de anomalías (accuracy) | 76,0 % |
| Suite 4 - Lab-QC | F1 | 0,842 |

Datos adicionales citados en el texto de la model card: 16/20 exactos en todos los campos de la Suite 3, 8/8 en estabilidad y seguridad (4/4 en trampas de abstención con RAG, 0 fugas de etiquetas think, 0 bucles de repetición), 91,7 % de aprobación binaria y 100 % de precisión química con el router externo. El autor indica que la detección de anomalías Lab-QC mejoró del 72,0 % en la versión v5 al 76,0 % en v6. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,0 GB para el GGUF Q4_K_M distribuido, más overhead de contexto; con `num_ctx` de 8192 el consumo adicional de KV cache es moderado.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más; también puede ejecutarse en CPU con llama.cpp u Ollama, con latencia mayor.
- Opciones de despliegue: Ollama (soporte oficial vía `jwtiyar/cement-expert:v6`), llama.cpp con el GGUF, y cualquier runtime compatible con GGUF. vLLM y TGI no se mencionan en la información disponible para este formato.
- Latencia y throughput: no disponibles en la información proporcionada. El autor recomienda JSON compacto en una sola línea para reducir latencia y evitar truncamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cement-expert-v5-gguf (este) | 8,19 B | no disponible | Ingeniería del cemento, lab-QC | Apache 2.0 | GGUF en HF y Ollama |
| Qwen3-8B (base) | 8,19 B | no disponible | Propósito general | Apache 2.0 | HF, múltiples formatos |
| Modelos 7B-8B generalistas (p. ej. Llama 3.1 8B) | ~8 B | 128 K en Llama 3.1 8B | Propósito general | Licencia propia | HF, GGUF, Ollama |

La comparación relevante es frente al Qwen3-8B base: el ajuste gana en estructuración de JSON para herramientas de química y en detección de anomalías de laboratorio, pero pierde capacidades generales y no aporta mejoras fuera del dominio. Frente a modelos generalistas de tamaño similar, la diferencia es de especialización, no de escala. No se dispone de comparativas publicadas con otros modelos del sector cementero en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado únicamente en inglés; no se declara soporte de castellano ni de otros idiomas.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index); además, proceden de un conjunto de evaluación propio y pequeño (20 casos en la Suite 3).
- El rendimiento en química y estándares depende del router externo (`cement_router.py`, `physics.py`, tablas ASTM/BS EN); el GGUF por sí solo no garantiza precisión en preguntas abiertas de libro de texto.
- El autor advierte explícitamente de que el modelo no debe usarse como sustituto de cálculos deterministas: la verificación física debe hacerse con herramientas externas.
- Riesgo de alucinación en consultas fuera del dominio o cuando se omite el router; el autor reporta 0 alucinaciones solo en el conjunto evaluado con router.
- Es necesario desactivar el modo de razonamiento (`think: false`) al usar la API de Ollama, o el contenido puede volver vacío mientras los tokens se consumen en el bloque de razonamiento.
- Para extracción de herramientas se requiere decodificación JSON restringida (`format: json`) y `num_predict` de 1024; con valores menores se truncan payloads de cuatro materiales.
- Proyecto personal y de hobby: sin garantías de mantenimiento, soporte ni validación en producción industrial.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la exactitud de los datos químicos recae en el integrador.

## Enlaces

- Hugging Face: https://huggingface.co/jwtiyar/cement-expert-v5-gguf
- Ollama Registry: https://ollama.com/jwtiyar/cement-expert:v6
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante de entrenamiento: https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit
