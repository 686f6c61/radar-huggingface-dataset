# ggamangpro101/nlp-qwen25-15b-partial-ft

## Resumen

`ggamangpro101/nlp-qwen25-15b-partial-ft` es un ajuste fino parcial de Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario ggamangpro101 en Hugging Face. El modelo parte de la arquitectura Qwen2 (transformer decoder-only con 1.543.714.304 parámetros) y, según la model card, aplica fine-tuning directo sobre los últimos bloques transformer para una tarea concreta de preguntas y respuestas (QA) en el ámbito de un curso de procesamiento de lenguaje natural en coreano.

Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a una aplicación educativa muy específica en coreano. Su relevancia es limitada fuera de ese contexto: no aporta innovaciones de arquitectura ni datos de entrenamiento publicados, y su licencia no está declarada en la información disponible, lo que dificulta su uso comercial sin verificación adicional.

A pesar de su escaso soporte documental, la ficha se completa con los datos disponibles del Hub (tamaño, idioma, modelo base, formato de pesos) y con las características conocidas del modelo base Qwen2.5-1.5B-Instruct, que condicionan sus capacidades prácticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero el ajuste no lo declara) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Coreano (ko), segun la model card |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3.1 GB |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base Qwen2.5-1.5B-Instruct: un transformer decoder-only con normalización RMSNorm, atención con RoPE y sesgo QKV, y aproximadamente 1.540 millones de parámetros. Según la model card, el ajuste consiste en fine-tuning directo de los últimos bloques transformer ("Last transformer blocks directly fine-tuned") para una tarea de QA de un curso de NLP en coreano. No se especifica si los bloques anteriores quedan congelados, cuántas capas se ajustan, ni el número de tokens o la composición del dataset de entrenamiento.

No hay información sobre el método de ajuste (SFT, LoRA fusionado, RLHF o DPO), la tasa de aprendizaje, el número de épocas ni si se aplicó algún tipo de regularización o destilación. Tampoco se documentan innovaciones técnicas adicionales más allá de las propias del modelo base, como la decodificación especulativa o el soporte de tool calling que Qwen2.5 incorpora en su versión Instruct original.

## Capacidades

- Generación de texto conversacional en coreano, orientada a preguntas y respuestas sobre contenidos de un curso de NLP.
- Razonamiento básico y respuesta a preguntas derivado del modelo base Qwen2.5-1.5B-Instruct.
- Generación de código y matemáticas: capacidad heredada del modelo base, aunque no verificada tras el ajuste parcial.
- Soporte de tool calling y function calling: presente en el modelo base Qwen2.5-1.5B-Instruct, pero no confirmado en este ajuste.
- Capacidades de agente y razonamiento multi-paso: limitadas por el tamaño de 1.5B y no documentadas en la model card.
- Capacidades multilingües: la model card declara únicamente coreano; el modelo base soporta más de 29 idiomas, pero el ajuste puede haber degradado el rendimiento en otros idiomas.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Asistente de preguntas y respuestas para un curso de NLP en coreano: el modelo está ajustado específicamente para responder preguntas sobre el temario, por lo que puede integrarse en una plataforma educativa para resolver dudas de estudiantes con respuestas contextualizadas al material del curso.
- Tutor virtual de conceptos básicos de procesamiento de lenguaje natural: al estar entrenado sobre un curso concreto, es adecuado para explicar definiciones, algoritmos y ejercicios de ese currículo, siempre que las preguntas se mantengan dentro del dominio.
- Evaluación automática de comprensión lectora en coreano: puede generar respuestas de referencia o comparar respuestas de estudiantes en un entorno controlado, aprovechando su especialización en QA.
- Chatbot de soporte interno para un aula virtual: con una ventana de contexto heredada del modelo base (hasta 32.768 tokens según Qwen2.5, aunque no confirmada en este ajuste), puede gestionar conversaciones multi-turno sobre el contenido del curso.
- Generación de material de repaso en coreano: el modelo puede producir resúmenes, preguntas de práctica y explicaciones a partir de fragmentos del temario, útil para profesores que preparan materiales.
- Prototipado de pipelines de QA en coreano: dado su tamaño reducido (1.5B parámetros), es viable ejecutarlo en hardware modesto para experimentar con fine-tuning adicional o con integración en sistemas de recuperación aumentada (RAG) sobre documentos del curso.
- Filtrado o clasificación de preguntas de estudiantes: puede usarse como primer eslabón para detectar si una consulta pertenece al dominio del curso antes de derivarla a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,1 GB de pesos más overhead de activaciones y KV cache, en torno a 4-5 GB en total.
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB; en 4 bits (si se generara una cuantización GGUF o AWQ, no publicada): aproximadamente 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM, como RTX 3060, RTX 4060, RTX 4070 o RTX 4090; también cabe en GPUs de datacenter como A100, H100 o L4 sin problema.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más; en cuantización 4 bits podría ejecutarse en GPUs integradas o Apple Silicon con memoria unificada.
- Opciones de despliegue: transformers (nativo), text-generation-inference (el repo está marcado como endpoints_compatible), vLLM, llama.cpp u Ollama si se convierte a GGUF (no hay GGUF publicado).
- Latencia y throughput estimados: no disponibles; por el tamaño de 1.5B se espera una latencia baja en GPUs consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggamangpro101/nlp-qwen25-15b-partial-ft | 1.543.714.304 | No disponible (base: 32.768) | Coreano | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | 1.543.714.304 | 32.768 tokens | Más de 29 idiomas | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-3B-Instruct | ~3.100 millones | 32.768 tokens | Más de 29 idiomas | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente usado |
| LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct | ~2.400 millones | 32.768 tokens | Coreano e inglés | Licencia EXAONE (uso comercial restringido) | Hugging Face |

La comparativa se basa en datos públicos de los modelos citados; el ajuste de ggamangpro101 no publica benchmarks propios, por lo que no es posible comparar rendimiento numérico. Frente al modelo base, la diferencia principal es la especialización en QA de un curso de NLP en coreano, a costa de una documentación muy limitada y una licencia no declarada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste sobre un dataset de curso concreto, puede reflejar sesgos del material educativo utilizado.
- Riesgo de alucinación: presente, como en cualquier modelo de 1.5B; el ajuste parcial no elimina este riesgo y puede incrementarlo fuera del dominio del curso.
- Limitaciones de contexto e idioma: la model card solo declara coreano; el rendimiento en otros idiomas puede haberse degradado respecto al modelo base. La longitud de contexto efectiva tras el ajuste no está confirmada.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no se puede asumir uso comercial sin consultar al autor o al modelo base.
- Caveats para producción: cero descargas y cero likes indican que el modelo no ha sido validado por la comunidad; no hay benchmarks, ni datos de entrenamiento, ni evaluación de calidad. No se recomienda su uso en producción sin una evaluación propia.
- El ajuste parcial de los últimos bloques puede causar olvido catastrófico de capacidades del modelo base (tool calling, multilingüismo, código) no verificadas.
- El repositorio ocupa 3.1 GB para 1.543.714.304 parámetros, lo que sugiere pesos en FP32 o BF16 con posible duplicación de archivos; conviene verificar el contenido antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/ggamangpro101/nlp-qwen25-15b-partial-ft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
