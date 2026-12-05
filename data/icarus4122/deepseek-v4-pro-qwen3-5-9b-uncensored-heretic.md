# Icarus4122/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic es un fine-tune del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, que a su vez es una destilación de DeepSeek-V4-Pro en modo Max Effect sobre la base Qwen3.5-9B. Lo desarrolla el usuario Icarus4122 aplicando la herramienta Heretic v2.0.0.dev0, que realiza una ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) sobre las capas 9 a 24 para reducir drásticamente la tasa de rechazos del modelo original.

El modelo conserva la naturaleza de razonamiento del original: un transformer denso de 9.409.813.744 parámetros (aproximadamente 9B), entrenado con unas 250.000 muestras de matemáticas y STEM destiladas de un profesor de mayor tamaño. La intervención Heretic rebaja los rechazos de 100/100 en el modelo original a 3/100, con una divergencia KL de 0,0422 respecto al comportamiento previo, lo que indica que la modificación es quirúrgica y preserva en gran medida las capacidades originales.

Es relevante ahora porque ofrece un modelo de 9B con capacidades de razonamiento matemático y científico, tool calling y soporte multimodal imagen-texto, bajo licencia Apache 2.0 y con un perfil de rechazo muy bajo. Esto lo hace atractivo para entornos de investigación y para despliegues donde las respuestas del modelo base resultan excesivamente restrictivas, aunque con las advertencias de seguridad que implica un modelo "abliterated".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), con soporte multimodal imagen-texto |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la información (repo en safetensors; se infiere compatibilidad con GGUF/AWQ por el ecosistema, pero no confirmado) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.5 con aproximadamente 9.400 millones de parámetros. El pipeline declarado es image-text-to-text, lo que indica que la arquitectura base incorpora un codificador visual y capacidad de entrada multimodal, aunque la model card no detalla la configuración del proyector ni la resolución de imagen soportada. El entrenamiento del modelo base consistió en una destilación desde DeepSeek-V4-Pro en modo Max Effect, con aproximadamente 250.000 muestras centradas en matemáticas y razonamiento científico, aplicando SFT y RL (con GSPO entre las técnicas etiquetadas). Se menciona también MTP (multi-token prediction) y evaluación con NVFP4.

La intervención de este fine-tune concreto es la ablación ARA de Heretic: se aplica sobre las capas 9 a 24 con un peso de preservación de comportamiento bueno de 0,8264, un peso de dirección de comportamiento malo de 0,0003, un peso de corrección excesiva relativa de 0,9645 y un vecindario de 12. El resultado es una reducción de rechazos de 100/100 a 3/100 con KL de 0,0422, lo que sugiere que la modificación afecta principalmente a la capa de alineación de seguridad sin degradar sustancialmente el resto de capacidades.

## Capacidades

- Generación de texto y razonamiento multi-paso con descomposición estructurada de problemas.
- Razonamiento matemático y resolución de problemas STEM, núcleo del entrenamiento de destilación.
- Generación de código y transferencia cross-domain: la model card reporta ganancias pequeñas en programación y uso de herramientas pese a no recibir SFT específico de código.
- Tool calling y function calling, con etiquetas de soporte en el repositorio.
- Capacidad multimodal imagen-texto (pipeline image-text-to-text).
- Soporte multilingüe en inglés, chino, coreano, japonés, español y ruso.
- Modo de razonamiento (reasoning) con etiquetas think, heredado del modelo base.
- Comportamiento decensurado: tasa de rechazo muy baja (3/100) por la ablación ARA.

## Casos de uso

- Tutoría de matemáticas y STEM: el modelo puede descomponer problemas paso a paso y explicar el razonamiento, aprovechando las 250.000 muestras de entrenamiento centradas en estas áreas. Adecuado para plataformas educativas que necesiten explicaciones detalladas.
- Asistente de investigación científica: para resumir, reformular y razonar sobre problemas de física, química o biología, con capacidad de mantener contexto multi-turno (longitud de contexto no confirmada).
- Generación y revisión de código en pipelines: aunque no recibió SFT específico de código, la transferencia cross-domain y el soporte de tool calling permiten integrarlo en asistentes de CI/CD que invoquen funciones externas.
- Atención al cliente automatizada multilingüe: cubre inglés, chino, coreano, japonés, español y ruso, con capacidad conversacional y de function calling para consultar APIs o bases de datos.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o figuras junto con texto para extraer información estructurada.
- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio de ablación ARA, permitiendo comparar comportamientos con el original y medir el impacto de la decensura en distintas tareas.
- Despliegue en entornos con requisitos de contenido flexible: para aplicaciones de escritura creativa o role-play donde el modelo base rechazaría peticiones legítimas, con las cautelas de seguridad correspondientes.

## Benchmarks y rendimiento

La model card solo publica métricas de la intervención Heretic, no benchmarks estándar (MMLU, HumanEval, GSM8K):

| Métrica | Este modelo | Modelo original |
|---|---|---|
| Rechazos (de 100) | 3/100 | 100/100 |
| Divergencia KL | 0,0422 | 0 (por definición) |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB.
- VRAM en cuantización de 8 bits: alrededor de 10-12 GB; en 4 bits: alrededor de 6-7 GB (estimaciones según el tamaño de parámetros, no confirmadas en la model card).
- GPU recomendadas: A100 40/80 GB, H100, L40S para fp16; RTX 4090 (24 GB) para fp16 ajustado o 8 bits; RTX 3090/4080 para cuantizaciones de 8/4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 a 8 bits o 4 bits, y en RTX 3090/4080 con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag), y por el ecosistema Qwen se espera compatibilidad con vLLM, llama.cpp y Ollama, aunque no se confirma en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | 9,4B | No disponible | Apache 2.0 | Decensurado vía ARA, 3/100 rechazos |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B (base) | 9,4B | No disponible | Apache 2.0 | Original, 100/100 rechazos |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | ~4B | No disponible | No disponible | Versión 4B decensurada |
| xtools-at/Qwen3.5-9B-DeepThought-STEM | ~9B | No disponible | No disponible | Fine-tune científico sobre este modelo |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo decensurado ("abliterated"): la ablación reduce los rechazos a 3/100, lo que implica que puede generar contenido que el modelo original bloquearía. Requiere filtros y políticas de uso adicionales en producción.
- Riesgo de alucinación: como todo modelo de 9B destilado, puede inventar datos en matemáticas y STEM, especialmente en problemas de varios pasos.
- Longitud de contexto no confirmada: no se especifica en la model card, lo que limita la planificación de despliegues con documentos largos.
- Idiomas: aunque declara seis idiomas, el entrenamiento se centra en inglés y chino; el rendimiento en español, coreano, japonés y ruso puede ser inferior.
- Licencia Apache 2.0 permite uso comercial, pero el carácter decensurado traslada al desplegador la responsabilidad legal y ética del contenido generado.
- Sin benchmarks estándar publicados: no hay evidencia cuantitativa de MMLU, GSM8K o HumanEval, por lo que la evaluación debe hacerse por cuenta propia.
- Repositorio con muy pocas descargas (11) y sin likes: no hay validación comunitaria significativa.
- El modelo base es una destilación, no el DeepSeek-V4-Pro original; las capacidades de razonamiento son las de un 9B, no las del profesor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Icarus4122/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Versión 4B decensurada: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Fine-tune científico DeepThought: https://huggingface.co/xtools-at/Qwen3.5-9B-DeepThought-STEM
- Heretic: https://heretic-project.org
