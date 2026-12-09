# Dieu02/vn-hr-qwen25-7b-lora-v2

## Resumen

El modelo `Dieu02/vn-hr-qwen25-7b-lora-v2` es un ajuste fino (fine-tuning) del modelo base `unsloth/Qwen2.5-7B-Instruct-bnb-4bit`, publicado por el usuario Dieu02 en Hugging Face. Se trata de un adaptador LoRA entrenado con la librería Unsloth sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7.600 millones de parámetros desarrollado originalmente por Alibaba Qwen. El modelo hereda por tanto la arquitectura y las capacidades del Qwen2.5-Instruct, pero con un ajuste específico orientado —por el nombre del repositorio (`vn-hr`)— a tareas de recursos humanos o gestión de personal en vietnamita, aunque la model card no documenta explícitamente el dataset de entrenamiento.

El repositorio tiene un tamaño de 0,2 GB, lo que confirma que se trata de un adaptador LoRA (no de un modelo completo fusionado): los pesos del modelo base de 7B en cuantización 4-bit no se incluyen en el repo, solo los pesos del adaptador. El modelo se distribuye bajo licencia Apache 2.0, la misma que el Qwen2.5 base, lo que permite uso comercial sin restricciones adicionales.

La relevancia de este modelo es limitada y muy específica: es un ajuste fino de nicho, sin benchmarks publicados, con cero descargas y cero likes en el momento de la consulta, y con una model card mínima que no documenta el dataset, el proceso de entrenamiento ni los resultados. Es útil únicamente como referencia para quien quiera reproducir el pipeline de Unsloth sobre Qwen2.5-7B o evaluar el ajuste para el dominio concreto de RR. HH.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino LoRA |
| Parametros totales | 7.600 millones (modelo base Qwen2.5-7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B-Instruct; no verificada en este ajuste) |
| Tipos de cuantizacion | El adaptador se entrena sobre base bnb-4bit; el adaptador en sí se distribuye en safetensors (precisión no especificada) |
| Idiomas soportados | en (según model card); el modelo base Qwen2.5 soporta además zh, es, fr, pt, de, it, ru, ja, ko, vi, ar y otros |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |
| Tamano del repositorio | 0,2 GB |
| Libreria | transformers, text-generation-inference, unsloth, trl |
| Modelo base | unsloth/Qwen2.5-7B-Instruct-bnb-4bit |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only con atención de múltiples cabezas con query/key/value bias, RoPE (Rotary Position Embeddings), activación SwiGLU en las capas feed-forward y normalización RMSNorm. El modelo base tiene 28 capas, dimensión oculta de 3.584 y 28 cabezas de atención (con 4 cabezas KV por grupo, GQA). El ajuste fino se realizó con LoRA sobre una versión del base ya cuantizada a 4-bit mediante bitsandbytes, lo que reduce el coste de entrenamiento pero puede introducir una ligera degradación respecto al ajuste sobre pesos completos.

Según la model card, el entrenamiento se realizó con Unsloth, que acelera el fine-tuning de LoRA aproximadamente 2x mediante kernels optimizados y gestión manual de memoria. No se documenta el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO, ni los hiperparámetros del LoRA (rango, alpha, capas objetivo). El nombre del repositorio sugiere un dataset de RR. HH. en vietnamita, pero la model card declara únicamente `en` como idioma, lo que genera una inconsistencia que conviene verificar antes de usar el modelo en producción.

## Capacidades

- Generación de texto y razonamiento general, heredados del Qwen2.5-7B-Instruct base.
- Generación de código y matemáticas a nivel del modelo base (Qwen2.5-7B-Instruct tiene buen rendimiento en HumanEval y GSM8K, aunque no se han publicado resultados específicos de este ajuste).
- Soporte de tool calling / function calling, heredado del formato de chat de Qwen2.5-Instruct.
- Capacidad de agentes y razonamiento multi-paso, limitada por el ajuste LoRA de nicho.
- Capacidades multilingües del base (Qwen2.5 soporta más de 29 idiomas), aunque la model card solo declara `en`.
- No se documentan capacidades especiales adicionales (thinking mode, visión, audio) en este ajuste.
- El ajuste específico está orientado, por el nombre del repo, a tareas de RR. HH. en vietnamita, pero esto no está confirmado en la documentación.

## Casos de uso

- **Prototipado de asistentes de RR. HH.**: el ajuste está orientado (por el nombre del repo) a tareas de gestión de personal; puede usarse para generar respuestas a consultas de empleados sobre políticas internas, siempre que se valide el dominio real del dataset de entrenamiento.
- **Reproducción de pipelines de fine-tuning con Unsloth**: el repositorio sirve como ejemplo práctico de cómo ajustar Qwen2.5-7B-Instruct con LoRA sobre una base cuantizada a 4-bit, útil para equipos que quieran montar su propio pipeline.
- **Clasificación y extracción de información en documentos de RR. HH.**: con el contexto de 32K tokens del base, puede procesar contratos, currículos o evaluaciones largas y extraer campos estructurados.
- **Generación de borradores de comunicaciones internas**: redacción de correos, descripciones de puesto o resúmenes de reuniones, con revisión humana obligatoria por el riesgo de alucinación.
- **Chatbot de soporte interno multi-turno**: el formato de chat de Qwen2.5-Instruct permite conversaciones con historial; adecuado para preguntas frecuentes de empleados.
- **Evaluación comparativa de ajustes LoRA**: como checkpoint de referencia para medir el impacto de un ajuste de nicho frente al base sin ajustar en tareas de RR. HH.
- **Investigación sobre degradación por cuantización**: permite estudiar cómo afecta entrenar LoRA sobre una base bnb-4bit frente a entrenar sobre pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación, comparaciones con el modelo base ni resultados en tareas del dominio.

## Requisitos de hardware

- **VRAM para inferencia**: al ser un adaptador LoRA, requiere cargar el modelo base Qwen2.5-7B. En FP16 necesita ~15 GB de VRAM; en 4-bit (AWQ/GPTQ/bnb) ~5-6 GB; en 8-bit ~8-9 GB.
- **GPU recomendadas**: A100 40GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 (16-24 GB) para 8-bit o 4-bit.
- **Consumer GPU**: sí, cabe en RTX 3060 12 GB (4-bit), RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB y superiores en cuantización 4-bit.
- **Opciones de despliegue**: vLLM, TGI (text-generation-inference, etiquetado en el repo), llama.cpp (tras convertir a GGUF), Ollama (tras conversión), transformers + PEFT para cargar el adaptador sobre el base.
- **Latencia y throughput**: no disponibles para este ajuste concreto; en el base Qwen2.5-7B en 4-bit sobre RTX 4090 se estiman ~40-60 tokens/s en generación, pero no hay medición publicada para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Dieu02/vn-hr-qwen25-7b-lora-v2 | 7,6B (LoRA) | 32K (heredado) | Apache 2.0 | Hugging Face (0 descargas) | Ajuste de nicho sin benchmarks |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32K | Apache 2.0 | Hugging Face, ampliamente usado | Base oficial, con benchmarks publicados |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32K | Apache 2.0 | Hugging Face | Alternativa generalista con buen rendimiento |
| Llama-3.1-8B-Instruct | 8B | 128K | Llama 3.1 Community License | Hugging Face (requiere aceptar términos) | Contexto mucho mayor, licencia con restricciones |

## Limitaciones y advertencias

- **Sin benchmarks ni documentación del dataset**: no hay forma de verificar la calidad del ajuste ni el dominio real de entrenamiento; el nombre del repo sugiere vietnamita y RR. HH., pero la model card declara solo `en`.
- **Riesgo de alucinación**: heredado del base Qwen2.5-7B-Instruct, agravado por la falta de evaluación del ajuste; no usar en producción sin validación humana.
- **Cero tracción**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en comunidad ni reportes de calidad.
- **Adaptador, no modelo completo**: requiere cargar el base `unsloth/Qwen2.5-7B-Instruct-bnb-4bit` (o el Qwen2.5-7B-Instruct original) para funcionar; no es autónomo.
- **Entrenamiento sobre base cuantizada**: el LoRA se entrenó sobre una base bnb-4bit, lo que puede introducir una ligera degradación respecto a entrenar sobre pesos completos.
- **Licencia Apache 2.0**: permite uso comercial, pero el usuario debe verificar que el modelo base y el dataset de ajuste (no documentado) no impongan restricciones adicionales.
- **Inconsistencia de idioma**: la model card declara `en` pero el nombre sugiere vietnamita; verificar el comportamiento real antes de desplegar en cualquiera de los dos idiomas.
- **Fecha de creación futura**: el repositorio figura creado el 2026-12-09, lo que puede indicar un error de metadatos o una fecha mal registrada; conviene contrastar antes de citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Dieu02/vn-hr-qwen25-7b-lora-v2
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Documentación Qwen2.5: https://qwen.readthedocs.io/
