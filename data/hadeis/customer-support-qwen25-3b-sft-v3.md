# hadeis/customer-support-qwen25-3b-sft-v3

## Resumen

hadeis/customer-support-qwen25-3b-sft-v3 es un ajuste fino (SFT) del modelo Qwen2.5-3B-Instruct, desarrollado por el usuario hadeis y publicado en Hugging Face. El modelo parte de la versión cuantizada a 4 bits de Unsloth (unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit) y se ha entrenado con la librería Unsloth junto con TRL de Hugging Face, lo que acelera el proceso de entrenamiento aproximadamente 2x. Su propósito declarado, según el nombre del repositorio, es la atención al cliente ("customer-support"), aunque la model card no documenta el dataset de entrenamiento ni el proceso de ajuste.

Se trata de un transformer decoder-only de la familia Qwen2.5, con 3.085.938.688 parámetros totales (unos 3.090 millones) y una ventana de contexto heredada del modelo base de hasta 32.768 tokens, aunque este dato no se confirma explícitamente en la información disponible. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las del modelo base.

Su relevancia radica en ser un ejemplo de ajuste fino ligero y económico sobre un modelo pequeño, adecuado para despliegues con recursos limitados en tareas de conversación de dominio específico. No obstante, la documentación publicada es mínima: no hay detalles sobre el dataset, los hiperparámetros, las métricas de evaluación ni los idiomas soportados más allá del inglés declarado en los tags.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parámetros totales | 3.085.938.688 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen2.5-3B-Instruct, hasta 32.768 tokens según el modelo original) |
| Tipos de cuantización | El modelo base es bnb-4bit; los pesos publicados están en safetensors (probablemente en precisión completa o bf16 tras el SFT) |
| Idiomas soportados | Inglés (según tags de la model card); no se documentan otros |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) sobre Qwen2.5-3B-Instruct, un transformer decoder-only con atención causal estándar, normalización RMSNorm y activación SwiGLU, características propias de la familia Qwen2. La versión base utilizada por el autor es la cuantizada a 4 bits de Unsloth, lo que sugiere que el entrenamiento se realizó con QLoRA o una técnica similar de bajo rango. No se especifica si el resultado final se ha fusionado con los pesos base ni en qué precisión se han guardado los safetensors.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset (aunque el nombre sugiere datos de atención al cliente), el uso de RLHF/DPO ni innovaciones técnicas adicionales. La model card únicamente menciona que el entrenamiento se realizó con Unsloth y TRL, y que fue aproximadamente 2x más rápido que un entrenamiento convencional. No se documentan técnicas como decodificación especulativa, atención lineal ni modos de razonamiento extendido.

## Capacidades

- Generación de texto conversacional, orientada a diálogos de atención al cliente en inglés.
- Razonamiento y respuesta a preguntas dentro del dominio de soporte, aunque sin evaluación publicada.
- Generación de código y matemáticas heredada del modelo base Qwen2.5-3B-Instruct (no verificada en esta versión ajustada).
- Soporte de tool calling / function calling: heredado del base Qwen2.5, no confirmado en la model card.
- Capacidades multilingües: limitadas al inglés según los tags; el base Qwen2.5 soporta más idiomas, pero este ajuste no lo documenta.
- No se documentan capacidades especiales como modo thinking, visión o audio.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés sobre consultas de soporte, aprovechando la ventana de contexto del base Qwen2.5 (hasta 32.768 tokens) para mantener historial de conversación extenso.
- Clasificación y enrutamiento de tickets: dado su tamaño reducido, puede desplegarse en CPU o GPU modesta para etiquetar consultas entrantes por categoría o urgencia en pipelines de soporte.
- Respuestas FAQ automatizadas: generación de respuestas a preguntas frecuentes con un tono consistente, útil en chatbots de primera línea.
- Resumen de conversaciones de soporte: condensar hilos largos de atención al cliente en resúmenes accionables para agentes humanos.
- Generación de borradores de respuesta para agentes: asistencia a operadores humanos que revisan y editan la respuesta antes de enviarla.
- Despliegue en entornos con recursos limitados: al tener ~3.100 millones de parámetros, puede ejecutarse en GPUs de consumo (por ejemplo, RTX 3060 de 12 GB en cuantización 4 bits) o incluso en CPU con llama.cpp, lo que facilita prototipos y despliegues edge.
- Fine-tuning adicional o experimentación académica: al ser Apache 2.0 y pequeño, sirve como base para experimentos de ajuste en dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en cuantización 4 bits (GGUF Q4_K_M), ~7 GB en 8 bits y ~6,2 GB en bf16 para los pesos (más overhead de activaciones y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM usando cuantización 4 bits; en 16 GB cabe en bf16 con contexto moderado.
- Opciones de despliegue: transformers, vLLM, TGI (text-generation-inference), llama.cpp, Ollama (previa conversión a GGUF), Unsloth para inferencia rápida.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y la cuantización. En una RTX 4090 en bf16 se espera un throughput del orden de decenas de tokens por segundo por petición, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hadeis/customer-support-qwen25-3b-sft-v3 | 3.086 M | No disponible (base hasta 32.768) | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3.086 M | 32.768 tokens | Apache 2.0 | Hugging Face, Ollama, vLLM |
| Llama 3.2 3B Instruct | 3.210 M | 128.000 tokens | Llama 3.2 Community License | Hugging Face, Ollama |
| Phi-3.5-mini-instruct | 3.820 M | 128.000 tokens | MIT | Hugging Face, Ollama |

No se dispone de datos de rendimiento comparativo para este ajuste concreto; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Documentación mínima: no se especifica el dataset de entrenamiento, los hiperparámetros ni las métricas de evaluación, lo que dificulta reproducir o validar el ajuste.
- Riesgo de alucinación: como todo modelo generativo de 3B parámetros, puede inventar información, especialmente en dominios de soporte donde los datos concretos (políticas, precios, plazos) no estén en el contexto.
- Sesgos: no se han documentado evaluaciones de sesgo; el modelo base Qwen2.5 puede presentar sesgos de género, culturales o geográficos que el ajuste no corrige.
- Limitaciones de idioma: el ajuste se declara solo en inglés; el rendimiento en castellano u otros idiomas no está verificado y probablemente sea inferior al del base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5 (también Apache 2.0) y de la versión cuantizada de Unsloth.
- Caveat de producción: al ser un ajuste de un modelo cuantizado a 4 bits, la calidad final puede verse afectada por la precisión del base; se recomienda evaluar en el dominio concreto antes de desplegar.
- Sin garantías de soporte ni mantenimiento por parte del autor; el repositorio tiene 0 likes y 390 descargas, lo que sugiere escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hadeis/customer-support-qwen25-3b-sft-v3
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Repositorio TRL: https://github.com/huggingface/trl
- Modelo Qwen2.5-3B-Instruct original: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
