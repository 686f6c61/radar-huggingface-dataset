# epsarabamoun/baseline-OLMo-2-0425-1B-Instruct

## Resumen

OLMo-2-0425-1B-Instruct es un modelo de lenguaje de tipo decoder-only transformer desarrollado originalmente por el Allen Institute for AI (Ai2) y redistribuido en este repositorio por el usuario epsarabamoun como *baseline* reproducible para evaluación. Se trata de la versión instruida (instruction-tuned) del modelo OLMo 2 de 1B de parámetros, publicada por Ai2 en abril de 2025. El repositorio que nos ocupa no introduce cambios en los pesos, la configuración ni el tokenizer: replica exactamente el checkpoint `allenai/OLMo-2-0425-1B-Instruct` en la revisión `48d788eca847d4d7548f375ad03d3c9312f6139e`, con el objetivo de servir como referencia fija en experimentos comparativos.

La relevancia de este modelo radica en su carácter abierto: pesos, datos de entrenamiento (OLMo-2-Mix) y recetas están publicados bajo licencia Apache 2.0, lo que permite reproducibilidad completa. Con 1.484.916.736 parámetros (aproximadamente 1,5 mil millones) y un tamaño de repositorio de 3,0 GB en safetensors, es un modelo ligero orientado a despliegues con recursos limitados y a tareas de evaluación controlada.

Este repositorio concreto (con 0 descargas y 0 likes en el momento de la consulta) debe entenderse como un artefacto de evaluación, no como una distribución primaria. Para uso en producción se recomienda acudir al repositorio original de Ai2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 2) |
| Parametros totales | 1.484.916.736 (aprox. 1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponibles en la informacion proporcionada (el modelo original esta orientado principalmente al ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura OLMo 2 de Ai2, un transformer decoder-only con atención causal estándar. La familia OLMo 2 introduce mejoras respecto a OLMo 1 en estabilidad de entrenamiento, incluyendo normalización RMSNorm en posición no convencional, reordenamiento de bloques y ajustes en la inicialización, aunque los detalles concretos de esta variante de 1B no se recogen en la información proporcionada.

El entrenamiento parte de un preentrenamiento sobre el corpus OLMo-2-Mix (datos abiertos, con mezcla de web, código y contenido académico) seguido de un ajuste supervisado (SFT) y optimización por preferencias para producir la versión *Instruct*. El repositorio redistribuye el checkpoint exacto sin modificaciones, por lo que hereda íntegramente la receta de Ai2. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento ni de la composición detallada del dataset para esta variante.

## Capacidades

- Generación de texto conversacional en formato instruido (pipeline `text-generation`).
- Razonamiento básico y respuesta a preguntas de conocimiento general.
- Generación de código y matemáticas de complejidad moderada, limitada por el tamaño de 1,5B parámetros.
- Soporte de conversaciones multi-turno mediante plantilla de chat (heredada del modelo original).
- Capacidades multilingües limitadas; el modelo original está entrenado predominantemente en inglés.
- No se confirma en la información disponible soporte nativo de tool calling, function calling ni modo *thinking* explícito.
- Uso previsto como *baseline* de evaluación: permite comparar otros checkpoints contra un asistente estándar de la misma familia y tamaño.

## Casos de uso

- Evaluación reproducible de modelos: sirve como referencia fija (checkpoint congelado en una revisión concreta) para medir la mejora de fine-tunes o variantes sobre un asistente base de 1,5B, garantizando que las comparaciones se hacen contra exactamente los mismos pesos.
- Prototipado rápido de asistentes conversacionales: al ser un modelo instruido de 1,5B, permite levantar un chatbot funcional en hardware modesto para validar flujos de producto antes de escalar a modelos mayores.
- Generación de texto asistida en local: redacción de borradores, resúmenes y respuestas a preguntas sobre documentos cortos en entornos con GPU de consumo, gracias a su reducido tamaño (3,0 GB en safetensors).
- Filtrado y clasificación de texto: uso como generador de etiquetas o justificaciones en pipelines de anotación semiautomática, donde un modelo pequeño y abierto simplifica la auditoría.
- Educación e investigación: estudio de la receta OLMo 2 completa (pesos, datos y código abiertos) para analizar comportamiento de modelos instruidos a pequeña escala sin restricciones de licencia.
- Pruebas de regresión en pipelines de ML: integrado como *baseline* en suites de evaluación automatizadas (por ejemplo, comparación de puntuaciones en tareas de razonamiento o generación) para detectar degradaciones tras cambios en el stack.
- Generación de código en entornos de bajo recurso: asistencia básica de autocompletado o explicación de fragmentos en IDE, aceptando las limitaciones de un modelo de 1,5B frente a alternativas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas propias; para cifras del modelo original puede consultarse la model card de `allenai/OLMo-2-0425-1B-Instruct`, aunque no se recogen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 6 GB, correspondientes a los 1,48B parámetros.
- VRAM estimada en bf16/fp16: aproximadamente 3 GB para los pesos, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: en torno a 1,5-2 GB; en 4 bits: en torno a 1-1,5 GB (estimaciones orientativas, no confirmadas en la información disponible).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bf16; tarjetas de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores son suficientes. Para despliegue por lotes, A100 o H100 aportan margen y throughput, aunque están sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU modernas con 6 GB o más en bf16, y en GPUs de 4 GB con cuantización.
- Opciones de despliegue: transformers (librería nativa del repo), vLLM, TGI, llama.cpp y Ollama (previa conversión a GGUF), entre otras.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OLMo-2-0425-1B-Instruct (este repo) | 1,48B | no disponible | Apache 2.0 | Hugging Face (redistribucion) |
| allenai/OLMo-2-0425-1B-Instruct (original) | 1,48B | no disponible | Apache 2.0 | Hugging Face (oficial) |
| Modelos de ~1-2B de otras familias (p. ej. Qwen2.5-1.5B-Instruct, Llama-3.2-1B-Instruct) | 1-2B | no disponible | Apache 2.0 / licencia comunitaria | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer diferencias cuantitativas con estas alternativas.

## Limitaciones y advertencias

- Modelo de 1,5B parámetros: capacidad de razonamiento, conocimiento factual y calidad de código limitadas frente a modelos de mayor tamaño; propenso a errores en tareas de múltiples pasos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no debe usarse como fuente de verdad sin verificación.
- Idiomas: el modelo original está orientado principalmente al inglés; el rendimiento en castellano u otros idiomas puede ser notablemente inferior.
- Longitud de contexto no confirmada en la información disponible; conviene verificar la configuración del modelo original antes de diseñar flujos con contexto largo.
- Este repositorio es una redistribución de terceros con 0 descargas y 0 likes; no es la fuente oficial. Para producción, usar `allenai/OLMo-2-0425-1B-Instruct` y verificar la integridad del checkpoint.
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige conservar los avisos de licencia y no ofrece garantías.
- No se confirma soporte de tool calling ni de modo de razonamiento explícito; no asumir estas capacidades sin validación empírica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/epsarabamoun/baseline-OLMo-2-0425-1B-Instruct
- Modelo original: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
- Revisión del checkpoint original: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct/tree/48d788eca847d4d7548f375ad03d3c9312f6139e
- Model card original incluida en el repo: UPSTREAM_README.md (dentro del repositorio)
- Licencia: LICENSE (dentro del repositorio)
