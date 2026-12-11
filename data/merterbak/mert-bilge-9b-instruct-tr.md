# merterbak/Mert-Bilge-9B-Instruct-TR

## Resumen

Mert-Bilge-9B-Instruct-TR es un ajuste fino supervisado (SFT) del modelo base Bilge-9B-Base, desarrollado por TÜBİTAK BİLGEM, y adaptado para conversación e instrucciones en turco por el desarrollador independiente merterbak. El objetivo es convertir un modelo base, que solo completa texto, en un asistente capaz de responder preguntas, explicar conceptos, resumir, reescribir y resolver tareas cotidianas de matemáticas o código sencillo en turco. Se trata de un trabajo comunitario sin vinculación oficial con TÜBİTAK ni con BİLGEM.

El modelo cuenta con 9.031.693.312 parámetros (aproximadamente 9B) y se distribuye en formato safetensors con pesos en bfloat16, lo que resulta en un repositorio de 18,1 GB. La arquitectura subyacente corresponde a la familia Qwen3, según las etiquetas del repositorio, y el ajuste se realizó sobre tres conjuntos de datos turcos de instrucciones y razonamiento. Es relevante porque cubre un hueco poco poblado: asistentes conversacionales abiertos de tamaño medio-alto específicamente entrenados para turco.

El entrenamiento fue un full fine-tune de 2 épocas sobre unos 25 millones de tokens (69.947 ejemplos), ejecutado en una única NVIDIA B300 durante aproximadamente 70 minutos con Unsloth y TRL. La licencia es la Bilge Community License 1.0, lo que condiciona su uso comercial. No hay soporte de tool calling ni alineación por preferencias (DPO/RLHF), y el entrenamiento es de un solo turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, según etiquetas del repo) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos publicados en bfloat16) |
| Idiomas soportados | Turco (tr) |
| Licencia | Bilge Community License 1.0 (bilge-community-1.0) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Bilge-9B-Base, un modelo base de 9B parámetros de TÜBİTAK BİLGEM etiquetado como qwen3 en el repositorio, lo que sugiere una arquitectura transformer decoder-only de tipo Qwen3. Sobre esa base se aplicó un ajuste fino completo (full fine-tune) de todos los pesos, no un ajuste con adaptadores, durante 2 épocas con una tasa de aprendizaje de 2e-5 y aproximadamente 65.000 tokens por paso. La pérdida se calculó exclusivamente sobre las respuestas del asistente, y el eval loss en el conjunto de test reservado bajó de 1,177 a 1,115.

El corpus de entrenamiento suma 69.947 ejemplos y unos 25 millones de tokens, compuesto por Turkce-Atlas-Instruct (59.564 ejemplos), Turkish-SFT-Dataset-v1.0 (5.545) y Turkish-CoT-Instruct-Dataset (4.838), todos de Alican Kiraz. El autor aplicó un filtrado de filas con restos de plantilla en el set Atlas, submuestreo para evitar el sesgo hacia respuestas cortas y eliminación de los pasos de razonamiento del set CoT, conservando solo la respuesta final. No hubo entrenamiento por preferencias (DPO/RLHF) ni decodificación especulativa u otras innovaciones de inferencia. El modelo usa el formato de chat ChatML y el tokenizer incluye la plantilla de chat.

## Capacidades

- Generación de texto conversacional en turco: respuestas a preguntas, explicaciones, resúmenes y reescritura de texto.
- Redacción de correspondencia formal y textos administrativos en turco.
- Matemáticas básicas y resolución de problemas sencillos paso a paso.
- Generación de código simple y explicación de fragmentos de código.
- Razonamiento de un solo turno apoyado en los datos de tipo CoT (sin modo de razonamiento explícito ni etiquetas think publicadas).
- Comprensión y generación limitada a turco; no se declara soporte multilingüe.
- No dispone de tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso con herramientas.
- Sin capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: puede gestionar consultas de un solo turno sobre productos, políticas o procedimientos, redactando respuestas claras en turco; adecuado para flujos donde cada consulta es independiente y no se requiere memoria larga.
- Generación de correspondencia administrativa: redacción y reescritura de correos y cartas formales en turco, aprovechando su entrenamiento en instrucciones y su capacidad de reformulación.
- Resumen de documentos en turco: condensación de artículos, informes o actas en resúmenes breves, útil en herramientas internas de productividad.
- Apoyo educativo: explicación de conceptos científicos o históricos a distintos niveles de audiencia (por ejemplo, adaptar una explicación a un niño), como muestra la model card.
- Asistencia básica en programación: generación de fragmentos de código sencillos y explicación de errores comunes, para desarrolladores que trabajan en entornos con documentación en turco.
- Prototipado de chatbots de dominio cerrado: al ser un modelo de 9B en bfloat16, puede desplegarse en una GPU de gama alta para demos y pruebas de concepto en turco antes de escalar a modelos mayores.
- Traducción asistida de borradores: aunque solo declara turco, puede emplearse para pulir y reescribir textos ya redactados en turco, no como traductor general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación proporcionado es el eval loss en el conjunto de test reservado, que descendió de 1,177 a 1,115 tras el ajuste fino.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 18 GB solo para pesos, más memoria para el KV cache y activaciones; se recomienda al menos 24 GB para contextos moderados.
- GPU recomendadas: A100 40/80 GB, H100, B300 o GPUs de consumo con 24 GB o más (RTX 3090, RTX 4090) para bfloat16; con cuantización a 8 bits o 4 bits podría caber en GPUs de 16 GB, aunque no se han publicado cuantizaciones oficiales.
- Cabe en GPU de consumo de gama alta (RTX 3090/4090) en bfloat16 con contexto limitado; en GPUs de 16 GB requeriría cuantización no publicada.
- Opciones de despliegue: transformers (requiere versión 5 o superior), text-generation-inference (etiqueta text-generation-inference), endpoints compatibles; no se mencionan GGUF, llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma principal | Licencia | Tool calling | Disponibilidad |
|---|---|---|---|---|---|---|
| Mert-Bilge-9B-Instruct-TR | ~9B | No disponible | Turco | Bilge Community 1.0 | No | Hugging Face |
| Bilge-9B-Base (modelo base) | ~9B | No disponible | Turco | Bilge Community 1.0 | No | Hugging Face |
| Qwen3-8B (referencia de familia) | ~8B | No disponible en esta ficha | Multilingüe | Apache 2.0 (según familia Qwen) | Sí (en versiones Instruct) | Hugging Face |

La comparación con alternativas de la misma categoría (modelos instruct de 8-9B en turco) no está disponible en la información proporcionada; los datos de Qwen3-8B se incluyen solo como referencia de familia y deben verificarse en su model card oficial.

## Limitaciones y advertencias

- Entrenamiento de un solo turno: el modelo puede fallar en conversaciones largas y con system prompts personalizados.
- Sin tool calling ni function calling, lo que impide su uso en pipelines de agentes o integraciones con APIs externas.
- Sin alineación por preferencias (DPO/RLHF): puede producir respuestas menos ajustadas a tono, seguridad o formato que modelos alineados.
- Riesgo de alucinación en modismos y refranes turcos, donde el autor advierte que puede inventar significados erróneos.
- Riesgo general de alucinación inherente a los modelos de lenguaje; no debe usarse sin verificación en ámbitos críticos.
- Cobertura limitada a turco; no se declara soporte de otros idiomas.
- Licencia Bilge Community 1.0: impone condiciones específicas para uso comercial; es necesario revisar LICENSE, NOTICE y TRADEMARK.md antes de desplegar en producción.
- Proyecto comunitario sin respaldo oficial de TÜBİTAK ni BİLGEM; sin garantías de mantenimiento ni soporte.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto.
- Requiere transformers 5 o superior; versiones anteriores pueden no cargar el modelo correctamente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/merterbak/Mert-Bilge-9B-Instruct-TR
- Modelo base Bilge-9B-Base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset Turkce-Atlas-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
- Dataset Turkish-SFT-Dataset-v1.0: https://huggingface.co/datasets/AlicanKiraz0/Turkish-SFT-Dataset-v1.0
- Dataset Turkish-CoT-Instruct-Dataset: https://huggingface.co/datasets/AlicanKiraz0/Turkish-CoT-Instruct-Dataset
- Perfil del autor de los datasets: https://huggingface.co/AlicanKiraz0
