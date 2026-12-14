# Japan-AI-Consulting/unsloth-Qwen4-35B-A3B-inhibited-zh-korea-eng-gguf

## Resumen

Este repositorio contiene una versión ajustada de los pesos de salida del modelo Qwen4-35B-A3B, publicada por Japan-AI-Consulting en formato GGUF. El objetivo declarado por el autor es reducir la mezcla involuntaria de fragmentos en chino, coreano e inglés que aparecen en las respuestas en japonés del modelo base, sin degradar su capacidad de respuesta en japonés e inglés, generación de código y razonamiento. Según la model card, el ajuste consigue bajar la tasa de contaminación multilingüe del 75,9 % al 1,8 % en una batería de 140 prompts japoneses (ELYZA-tasks-100 y Rakuda), manteniendo resultados idénticos en HumanEval, MGSM y BBH.

El modelo parte de `unsloth/Qwen4-35B-A3B-GGUF`, en concreto de la cuantización UD-IQ4_XS, y conserva la arquitectura MoE del original con 35B parámetros totales y 3B activos por token. El repositorio ocupa 32,0 GB y los metadatos del Hub indican 56.376.690.560 parámetros totales, un dato que no coincide con la nomenclatura del nombre del modelo y que conviene verificar antes de desplegarlo en producción.

La relevancia de esta ficha es doble: por un lado, documenta una técnica poco habitual de mitigación de *language leakage* mediante ajuste de la capa de salida; por otro, advierte de que se trata de un experimento sin validación a gran escala, con licencia no especificada y sin pipeline declarado, lo que limita su uso comercial directo sin una revisión jurídica previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de Qwen4-35B-A3B; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 según metadatos del Hub; 35B según el nombre del modelo (discrepancia no resuelta) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, variante UD-IQ4_XS (4 bits, iMatrix) |
| Idiomas soportados | Japonés e inglés (objetivo del ajuste); el modelo base soporta además chino y coreano, pero el ajuste busca inhibirlos en respuestas japonesas |
| Licencia | no disponible |
| Formato de pesos | GGUF (dos ficheros: `-00001-of-00002.gguf` y `-00002-of-00002.gguf`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) en el que se activan aproximadamente 3B parámetros por token sobre un total de 35B. La innovación introducida por Japan-AI-Consulting no consiste en reentrenar el modelo, sino en ajustar los pesos de la capa de salida (*output layer*) para penalizar la emisión de tokens en chino, coreano e inglés cuando el contexto es japonés. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO; todo apunta a un ajuste supervisado ligero sobre la capa final.

El punto de partida es la cuantización UD-IQ4_XS publicada por Unsloth, que emplea *imatrix* para preservar la calidad en 4 bits. El autor no documenta si el ajuste se aplicó antes o después de la cuantización, aunque la comparación de benchmarks se hace contra el fichero UD-IQ4_XS sin editar, lo que sugiere que el ajuste se realizó sobre los pesos ya cuantizados o que se re-cuantizó tras el ajuste. Esta ambigüedad es relevante para quien quiera reproducir el proceso.

## Capacidades

- Generación de texto en japonés e inglés con menor contaminación de otros idiomas que el modelo base.
- Generación de código en Python, validada con HumanEval (155/164 aciertos).
- Razonamiento matemático en japonés e inglés, validado con MGSM (23/24 y 24/24 respectivamente).
- Razonamiento lógico en inglés, validado con dos tareas de BBH (24/24).
- Modo de pensamiento (*thinking mode*) activable y desactivable, según la metodología de evaluación descrita.
- Conversación multi-turno (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documentan capacidades de visión, audio ni *tool calling* específicas en la información disponible.

## Casos de uso

- Atención al cliente en japonés: el ajuste reduce la aparición de caracteres chinos simplificados y hangul en respuestas generadas, lo que disminuye el riesgo de respuestas incoherentes o confusas para usuarios japoneses en chats de soporte.
- Generación de documentación técnica en japonés: útil para equipos que redactan manuales o guías y necesitan que el modelo no introduzca términos en otros idiomas de forma accidental.
- Asistentes de código en entornos japoneses: mantiene el rendimiento en HumanEval (155/164) mientras produce comentarios y explicaciones en japonés limpio, adecuado para pipelines de revisión de código.
- Tutoría educativa en matemáticas: los resultados de MGSM (23/24 en japonés) lo hacen viable para generar problemas y soluciones paso a paso en japonés.
- Traducción y localización JA-EN: al preservar el rendimiento en inglés (MGSM 24/24, BBH 24/24), puede emplearse en flujos de traducción bidireccional con menor riesgo de mezcla de idiomas en la salida.
- Investigación sobre *language leakage*: sirve como caso de estudio reproducible para quienes investigan cómo el ajuste de la capa de salida afecta a la coherencia lingüística en modelos multilingües.
- Despliegue en local con llama.cpp u Ollama: al estar en GGUF UD-IQ4_XS, puede ejecutarse en estaciones de trabajo con GPU de consumo alta, aunque el tamaño (32 GB) exige planificación de memoria.

## Benchmarks y rendimiento

Datos extraídos de la model card del autor. La comparación se realiza contra el fichero UD-IQ4_XS sin editar, con temperature 0 y una sola pasada por problema.

| Evaluación | Modelo base | Modelo ajustado |
|---|---:|---:|
| HumanEval (Python) | 155/164 | 155/164 |
| Tareas Python con especificación en japonés | 8/8 | 8/8 |
| MGSM (problemas en japonés) | 23/24 | 23/24 |
| MGSM (problemas en inglés) | 24/24 | 24/24 |
| BBH (2 tareas de razonamiento lógico en inglés) | 24/24 | 24/24 |
| Contaminación multilingüe total (274 respuestas) | 208 (75,9 %) | 5 (1,8 %) |
| Contaminación con chino (palabras o simplificados) | 174 (63,50 %) | 1 (0,36 %) |
| Contaminación con coreano/hangul | 29 (10,58 %) | 0 (0 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K estándar, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 32,0 GB en UD-IQ4_XS; se necesitan al menos 32-34 GB de VRAM para cargar los pesos completos en GPU, más overhead de contexto KV.
- GPU recomendadas: A100 40 GB, H100 80 GB, RTX 6000 Ada (48 GB) o dos RTX 4090 (24 GB cada una) en configuración multi-GPU.
- GPU de consumo: una RTX 4090 sola (24 GB) no cabe con los pesos completos en UD-IQ4_XS; sería necesario bajar a cuantizaciones IQ2/IQ3 (no incluidas en este repo) o usar offloading a RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones; conviene verificar compatibilidad.
- Latencia y throughput: no disponibles. Al ser un MoE con 3B activos, en teoría debería ser más rápido que un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Japan-AI-Consulting/unsloth-Qwen4-35B-A3B-inhibited-zh-korea-eng-gguf | 35B totales / 3B activos (MoE) | no disponible | no disponible | GGUF UD-IQ4_XS | Ajuste para inhibir chino/coreano/inglés en respuestas JA |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base) | 35B totales / 3B activos (MoE) | no disponible | no disponible | GGUF (varias cuantizaciones) | Sin ajuste; mayor contaminación multilingüe |
| Qwen4-35B-A3B (modelo original) | 35B totales / 3B activos (MoE) | no disponible | no disponible | safetensors, GGUF | Referencia upstream; datos de licencia y contexto no confirmados en esta ficha |

No se dispone de información suficiente para comparar con alternativas de otros fabricantes (Llama, Mistral, etc.) en la misma categoría.

## Limitaciones y advertencias

- El propio autor reconoce que no sabe si el modelo se comporta igual que el original en uso real; la validación se limita a 140 prompts y a un conjunto reducido de benchmarks.
- Discrepancia entre el nombre del modelo (35B) y los metadatos del Hub (56.376.690.560 parámetros): conviene verificar el tamaño real antes de planificar el despliegue.
- Licencia no especificada: no se puede garantizar el uso comercial sin consultar al autor o al modelo base.
- El ajuste está orientado a respuestas en japonés; el comportamiento en otros idiomas no está evaluado y podría haberse degradado.
- Riesgo de alucinación no cuantificado; no se han publicado evaluaciones de factualidad.
- La evaluación se hizo con una sola pasada por problema y temperature 0, lo que no refleja la variabilidad en producción.
- Al ser un ajuste sobre la capa de salida, podría afectar a la diversidad léxica o a la naturalidad de las respuestas en japonés; no se documenta análisis cualitativo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- El formato GGUF limita las opciones de servido de alto rendimiento (vLLM, TGI) en comparación con safetensors.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Japan-AI-Consulting/unsloth-Qwen4-35B-A3B-inhibited-zh-korea-eng-gguf
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fichero de pesos 1: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/85a51187d937d87d799be9a10fa30732ee31432c/UD-IQ4_XS/Qwen4-35B-A3B-UD-IQ4_XS-00001-of-00002.gguf
- Fichero de pesos 2: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/85a51187d937d87d799be9a10fa30732ee31432c/UD-IQ4_XS/Qwen4-35B-A3B-UD-IQ4_XS-00002-of-00002.gguf
