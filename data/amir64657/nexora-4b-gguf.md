# Amir64657/Nexora-4B-GGUF

## Resumen

Nexora-4B-GGUF es una cuantización en formato GGUF del modelo Nexora-4B, un ajuste fino (fine-tune) del modelo base Qwen/Qwen3-4B-Instruct-2507 publicado por el usuario Amir64657 bajo la organización o equipo "Open Nexora". El modelo está orientado a conversación y asistencia general, con soporte declarado para inglés y persa (farsi), y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas.

Con 4.022.468.096 parámetros en los pesos completos (aproximadamente 4B), el modelo se posiciona en la categoría de modelos pequeños que pueden ejecutarse en hardware de consumo. El repositorio ocupa 2,5 GB, lo que corresponde a una o varias cuantizaciones GGUF del modelo original. Al derivar de Qwen3-4B-Instruct-2507, hereda la arquitectura transformer densa de la familia Qwen3 y su ventana de contexto extendida, aunque el autor no documenta explícitamente detalles de entrenamiento, dataset ni hiperparámetros del ajuste fino.

La relevancia de esta ficha es limitada pero clara: se trata de un modelo recién publicado (diciembre de 2026) con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentación técnica detallada. Es útil como ejemplo de fine-tune comunitario sobre Qwen3-4B con enfoque multilingüe (inglés-persa) y distribución en GGUF para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen3-4B-Instruct-2507 soporta hasta 262.144 tokens, pero el autor no lo documenta para este fine-tune) |
| Tipos de cuantizacion | GGUF (el repo contiene archivos GGUF; no se detallan los niveles Q2_K, Q4_K_M, Q8_0, etc.) |
| Idiomas soportados | Persa (fa), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 2,5 GB |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3 con 4.022 millones de parámetros. La arquitectura subyacente es la estándar de Qwen3: atención con RoPE, normalización RMSNorm y capas de alimentación hacia adelante con activación SwiGLU. Al ser un modelo denso (no MoE), todos los parámetros se activan en cada token generado, lo que simplifica el despliegue pero implica un coste computacional proporcional al tamaño completo.

No se dispone de información sobre el proceso de entrenamiento del fine-tune: el autor no documenta el número de tokens utilizados, la composición del dataset, si se emplearon técnicas de RLHF, DPO o SFT supervisado, ni la duración del ajuste. Tampoco se detallan innovaciones técnicas específicas del fine-tune. La única información disponible es que el modelo base es Qwen3-4B-Instruct-2507, que ya incorpora un post-entrenamiento orientado a instrucciones y conversación, y que el ajuste añade soporte para persa. El formato GGUF indica que el modelo está preparado para inferencia con llama.cpp y herramientas compatibles, probablemente con cuantizaciones de 4 a 8 bits, aunque no se especifican los niveles exactos.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y persa.
- Razonamiento y resolución de problemas de complejidad media, heredados del modelo base Qwen3-4B-Instruct-2507.
- Generación de código y asistencia de programación (capacidad heredada del base, no verificada en este fine-tune).
- Matemáticas y cálculo básico-intermedio (heredado del base).
- Soporte de tool calling y function calling: no documentado por el autor; el modelo base Qwen3-4B-Instruct-2507 lo soporta, pero no hay confirmación de que el fine-tune lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo de razonamiento extendido (etiquetas think): el modelo base Qwen3 lo incorpora, pero el autor no confirma su presencia en el fine-tune.
- Capacidades multilingües: inglés y persa declarados; no se documentan otros idiomas.
- Capacidades de visión, audio o multimodalidad: no disponibles (modelo solo de texto).

## Casos de uso

- Asistencia conversacional en persa: el modelo puede gestionar diálogos multi-turno en farsi gracias a su ajuste específico sobre el base Qwen3-4B, siendo adecuado para chatbots de atención al cliente en mercados de habla persa donde el soporte de este idioma es limitado en modelos pequeños.
- Traducción inglés-persa en entornos locales: al ejecutarse en GGUF con llama.cpp, puede desplegarse en estaciones de trabajo sin GPU dedicada para tareas de traducción y resumen bilingüe.
- Generación de contenido en inglés para aplicaciones de bajo coste: su tamaño de 4B permite ejecutarlo en GPUs de consumo (RTX 3060, 4060) para generar texto, correos y resúmenes en pipelines de procesamiento por lotes.
- Prototipado de asistentes con tool calling: si el fine-tune preserva las capacidades del base, puede integrarse en flujos de function calling para consultas a APIs en aplicaciones de desarrollo interno.
- Educación y tutoría en persa: el modelo puede servir como base para asistentes educativos en farsi, aprovechando su ventana de contexto (si se confirma la del base) para mantener el hilo de conversaciones largas.
- Investigación sobre fine-tuning comunitario: como ejemplo reproducible de ajuste sobre Qwen3-4B con licencia Apache 2.0, útil para estudiar el impacto de fine-tunes pequeños en modelos multilingües.
- Despliegue en entornos con recursos limitados: la cuantización GGUF permite ejecutar el modelo en CPU o en GPUs con 4-6 GB de VRAM, adecuado para aplicaciones embebidas o edge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor no proporciona métricas de MMLU, HumanEval, GSM8K ni de evaluaciones multilingües (como PersianMMLU o similares). Tampoco se comparan resultados con el modelo base Qwen3-4B-Instruct-2507, por lo que no es posible verificar si el fine-tune mejora o degrada el rendimiento del base en tareas generales.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,5 GB (cuantización Q4_K_M) y 5 GB (Q8_0) para el modelo de 4B parámetros; el repositorio de 2,5 GB sugiere cuantizaciones de 4-5 bits.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, A10G, L4; para cuantizaciones Q8_0 se recomienda al menos 6 GB de VRAM.
- Compatibilidad con GPU de consumo: sí, cabe en GPUs con 6 GB o más de VRAM (RTX 2060 6 GB, RTX 3060, RTX 4060, GTX 1660 Super con cuantizaciones bajas).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; también compatible con vLLM y TGI si se dispone de los pesos en safetensors (no incluidos en este repo GGUF).
- Latencia y throughput estimados: no disponibles; para un modelo de 4B en GGUF con Q4_K_M en una RTX 4060 se esperan del orden de 30-60 tokens/s, pero no hay datos publicados por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Nexora-4B-GGUF | ~4B | No disponible (base: 262K) | fa, en | Apache 2.0 | GGUF | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | 262.144 tokens | Multilingüe (100+ idiomas) | Apache 2.0 | Safetensors, GGUF | Hugging Face (oficial) |
| Llama 3.2 3B Instruct | ~3B | 128.000 tokens | Multilingüe (8 idiomas oficiales) | Llama 3.2 Community License | Safetensors, GGUF | Hugging Face (Meta) |
| Gemma 2 2B | ~2B | 8.192 tokens | Multilingüe | Gemma Terms of Use | Safetensors, GGUF | Hugging Face (Google) |

Nexora-4B-GGUF se diferencia de Qwen3-4B-Instruct-2507 por su enfoque en persa y su distribución exclusiva en GGUF, pero carece de benchmarks que demuestren mejoras sobre el base. Frente a Llama 3.2 3B y Gemma 2 2B, ofrece mayor tamaño (4B) y presumiblemente mayor contexto (heredado del base), pero con menor documentación y soporte comunitario.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un fine-tune comunitario sin evaluación, se desconocen sesgos específicos en persa o inglés.
- Riesgo de alucinación: presente como en todos los modelos de 4B; sin benchmarks ni evaluaciones, no se puede cuantificar su fiabilidad.
- Limitaciones de contexto o idioma: el autor solo declara inglés y persa; el rendimiento en otros idiomas no está verificado y podría degradarse respecto al base. La longitud de contexto efectiva del fine-tune no está confirmada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- Caveats para producción: el modelo tiene cero descargas y cero likes, sin documentación técnica detallada ni benchmarks; no se recomienda su uso en producción sin una evaluación previa exhaustiva. La falta de información sobre el dataset de fine-tune impide verificar la calidad y la ausencia de datos contaminados. El pipeline no está definido en los metadatos del Hub, lo que puede complicar la integración automática.

## Enlaces

- Hugging Face: https://huggingface.co/Amir64657/Nexora-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de Qwen3 (familia): https://huggingface.co/Qwen
- Documentación de llama.cpp (formato GGUF): https://github.com/ggerganov/llama.cpp
- Ollama (despliegue GGUF): https://ollama.com
