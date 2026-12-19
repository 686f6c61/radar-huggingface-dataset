# Magma-Studios/VERO-Mini-V4-Expanded

## Resumen

VERO-Mini-V4-Expanded es un modelo de lenguaje de tipo decoder-only basado en Qwen/Qwen2.5-3B-Instruct, desarrollado por Angelo Fontela en Magma Studios. Se trata de un fine-tuning experimental orientado al castellano que integra datos de instrucción propios (VERO) con preguntas generales, programación, matemáticas, salida estructurada en JSON, planes temporales exactos y un comportamiento específico de grounding mediante la herramienta de búsqueda web Tavily.

El repositorio publica el modelo completo fusionado (no solo el adaptador LoRA), con aproximadamente 3,09 mil millones de parámetros en formato SafeTensors repartidos en cuatro shards. Su relevancia radica en ser un modelo pequeño (3B) ajustado para un asistente conversacional en español con instrucciones sobre cómo manejar información externa inyectada en el prompt, lo que lo hace desplegable en hardware modesto.

Es una versión experimental: el autor indica que VERO-Mini-V3 sigue disponible como modelo de respaldo, y la model card no documenta métricas de benchmarks ni detalles del proceso de entrenamiento más allá de la descripción de los datos de instrucción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, derivado de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible en la info del repo; al ser safetensors, admite cuantizacion posterior a GGUF/AWQ/GPTQ por herramientas externas |
| Idiomas soportados | castellano (etiqueta `spanish` en la model card); no se detalla lista completa |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (cuatro shards, repo de 6,2 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-3B-Instruct: un transformer decoder-only con atención estándar, RoPE y las mejoras propias de la familia Qwen2.5 (atención con GQA y tokenizador BPE multilingüe). Sobre esa base se aplicó un ajuste fino con datos de instrucción VERO y posteriormente se fusionó el adaptador LoRA en los pesos completos, de ahí la etiqueta `lora-merged`.

Los datos de entrenamiento descritos en la model card cubren preguntas generales, programación, matemáticas, generación de JSON estructurado, planes temporales exactos y comportamiento de grounding con Tavily. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La peculiaridad más destacable es el condicionamiento del modelo para que, cuando se le pasan resultados verificados de Tavily en el prompt, base sus afirmaciones actuales únicamente en esos resultados y, en ausencia de ellos, declare que no puede verificar información actual en lugar de inventar fuentes.

## Capacidades

- Generación de texto conversacional en castellano, con foco en asistencia general.
- Razonamiento y resolución de problemas de matemáticas y programación (según los datos de entrenamiento declarados).
- Generación de salida estructurada en JSON, útil para integraciones con APIs y pipelines.
- Planificación temporal exacta (planes con fechas y horarios).
- Comportamiento de grounding con resultados de búsqueda web inyectados en el prompt (Tavily), incluyendo la instrucción de no inventar fuentes cuando no se proporcionan resultados.
- Conversación multi-turno (etiqueta `conversational`).
- Compatibilidad con `text-generation-inference` y endpoints compatibles (etiquetas del Hub).
- No se documenta soporte de tool calling nativo, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistente conversacional en castellano para atención al cliente: el modelo puede mantener diálogos multi-turno y generar respuestas en JSON cuando se requiere integración con un backend, gracias a su entrenamiento específico en salida estructurada.
- Generación de código y resolución de ejercicios de programación: adecuado para entornos de asistencia a desarrolladores en español, con la ventaja de un tamaño de 3B que permite despliegue en una sola GPU consumer.
- Resolución de problemas matemáticos guiados: el ajuste incluye datos de matemáticas, por lo que puede usarse en tutores educativos o generadores de ejercicios paso a paso.
- Planificación temporal: generación de planes con fechas y horarios exactos, útil en asistentes de agenda o herramientas de organización personal.
- Chatbot con grounding web mediante Tavily: integrado en una aplicación que recupera resultados de búsqueda y los inyecta en el prompt, el modelo responde sobre información actual citando solo los resultados proporcionados, lo que reduce el riesgo de alucinación en consultas de actualidad.
- Extracción y formateo de información en JSON: pipelines de procesamiento de documentos o formularios donde se necesita salida estructurada y consistente en castellano.
- Despliegue en entornos con recursos limitados: al ser un modelo de 3B con licencia Apache 2.0, puede servirse en una RTX 4090 o incluso en GPUs de 16 GB con cuantización, para prototipos y aplicaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,2 GB de pesos más overhead de activaciones y KV cache, en torno a 7-8 GB para contextos moderados.
- VRAM estimada con cuantización de 8 bits: alrededor de 3,5-4 GB.
- VRAM estimada con cuantización de 4 bits (GGUF Q4): alrededor de 2-2,5 GB.
- GPU recomendadas: A100 40/80 GB, H100 para serving de alta concurrencia; RTX 4090 (24 GB) para FP16 con margen amplio; RTX 3090/4080 (16-24 GB) también suficientes.
- Cabe en GPU consumer: sí, en RTX 4090, 4080, 3090 e incluso en GPUs de 8-12 GB con cuantización 4/8 bits.
- Opciones de despliegue: transformers (carga directa con `AutoModelForCausalLM`), text-generation-inference (etiqueta `text-generation-inference`), vLLM, llama.cpp/Ollama tras conversión a GGUF, y endpoints compatibles del Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| VERO-Mini-V4-Expanded | 3,09B | no disponible (heredado de Qwen2.5-3B) | Apache 2.0 | Fine-tuning en castellano con grounding Tavily y JSON |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (según documentación pública del base) | Apache 2.0 | Modelo base oficial, multilingüe, sin ajuste específico en español |
| Llama 3.2 3B Instruct | 3,2B | 128.000 tokens (según documentación pública) | Llama 3.2 Community License | Multilingüe, licencia con restricciones comerciales |
| Gemma 2 2B Instruct | 2,6B | 8.192 tokens (según documentación pública) | Gemma Terms of Use | Multilingüe, licencia con términos específicos |

La comparativa se basa en datos públicos de los modelos de referencia; los datos de contexto de VERO-Mini-V4-Expanded no están documentados en su model card y se asumen heredados del base Qwen2.5-3B-Instruct.

## Limitaciones y advertencias

- Modelo experimental: el autor lo etiqueta explícitamente como release experimental y recomienda VERO-Mini-V3 como respaldo.
- No tiene acceso a internet: la integración con Tavily es a nivel de aplicación; si no se inyectan resultados en el prompt, el modelo debe declarar que no puede verificar información actual, pero no hay garantía absoluta de que respete esa instrucción en todos los casos.
- Riesgo de alucinación: como cualquier modelo de 3B ajustado, puede generar contenido incorrecto, especialmente en dominios fuera de los datos de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen2.5-3B-Instruct, puede heredar sesgos del modelo base y de los datos de instrucción VERO.
- Limitaciones de idioma: el ajuste está orientado al castellano; el rendimiento en otros idiomas no está evaluado y puede degradarse respecto al base.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento frente a otros modelos de la misma categoría.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base y de los datos de entrenamiento (no detallados) por si imponen restricciones adicionales.
- Contexto no documentado: la longitud de contexto real tras el fine-tuning no se especifica; conviene verificar experimentalmente antes de desplegar en producción con ventanas largas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: comunidad aún incipiente, sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Magma-Studios/VERO-Mini-V4-Expanded
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Autor: Magma Studios (Angelo Fontela) — no se han encontrado otros enlaces en la información proporcionada.
