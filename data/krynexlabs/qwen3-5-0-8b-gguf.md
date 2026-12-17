# KrynexLabs/Qwen3.5-0.8B-GGUF

## Resumen

KrynexLabs/Qwen3.5-0.8B-GGUF es la distribucion en formato GGUF del modelo Qwen3.5-0.8B, desarrollado por el equipo Qwen (Alibaba) y convertido a cuantizaciones listas para ejecutar en local por KrynexLabs (KrynexAI). El modelo base es un modelo de lenguaje causal con codificador de vision, de 0,8B parametros, que combina una arquitectura hibrida de Gated DeltaNet (atencion lineal) y Gated Attention con una base unificada de vision-lenguaje.

Su relevancia radica en la combinacion de un tamano muy reducido (752.393.024 parametros en los pesos del checkpoint) con una ventana de contexto nativa de 262.144 tokens y soporte de entrada de imagen y video. Esta pensado para prototipado, ajuste fino especifico de tarea y despliegues ligeros en el borde, no para cargas de produccion de alta exigencia. La distribucion GGUF incluye once variantes de cuantizacion, desde F16 hasta Q2_K, lo que permite ejecutarlo en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Gated Attention, con codificador de vision |
| Parametros totales | 0,8B (752.393.024 en metadatos del Hub) |
| Parametros activos | no disponible (la model card menciona MoE disperso en la familia Qwen3.5, pero no confirma que esta variante de 0,8B sea MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, Q3_K_L, Q2_K |
| Idiomas soportados | Ingles declarado en metadatos; la model card original de Qwen3.5 cita cobertura de 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 7,0 GB con todas las variantes) |

## Arquitectura y entrenamiento

El modelo sigue un diseno hibrido con 24 capas organizadas en 6 bloques de la forma `3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)`. La dimension oculta es de 1024, la dimension intermedia de la FFN es de 3584 y el vocabulario tiene 248.320 tokens (con padding), con la salida del LM ligada al embedding de tokens. Gated DeltaNet usa 16 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128; Gated Attention usa 8 cabezas para Q y 2 para KV, con dimension de cabeza 256 y dimension de RoPE de 64. El modelo se entreno con MTP (multi-token prediction) en varios pasos.

Segun la model card original, Qwen3.5 incorpora entrenamiento de fusion temprana sobre tokens multimodales, lo que le permite igualar a Qwen3 y superar a Qwen3-VL en razonamiento, codigo, agentes y comprension visual. Tambien se menciona escalado de RL en entornos de millones de agentes y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto a entrenamiento solo de texto. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset. A este tamano, el modelo opera por defecto en modo no-thinking.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo no-thinking por defecto.
- Entrada multimodal: soporte de imagen y video mediante el codificador de vision integrado.
- Tool calling y function calling, con etiquetas de agente en los metadatos del repo.
- Razonamiento multi-paso orientado a agentes, con entrenamiento RL en entornos multiagente.
- Capacidades multilingues: ingles declarado en metadatos; la familia Qwen3.5 declara 201 idiomas y dialectos.
- Contexto largo nativo de 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Capacidad de prediccion multi-token (MTP) entrenada, util para decodificacion especulativa.
- Compatibilidad con text-generation-inference y endpoints compatibles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: con 0,8B parametros y cuantizacion Q4_K_M, el modelo cabe en cualquier GPU de consumo y permite iterar sobre prompts y flujos de agente sin coste de infraestructura.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o expedientes completos sin troceado agresivo.
- Analisis de imagen en el borde: el codificador de vision integrado permite clasificar, describir o extraer texto de imagenes en dispositivos con recursos limitados (por ejemplo, mini-PC o portatiles con GPU integrada).
- Agentes ligeros con tool calling: el soporte de function calling y el entrenamiento en entornos multiagente lo hacen adecuado para orquestar llamadas a APIs en flujos automatizados de bajo coste.
- Ajuste fino especifico de tarea: la model card original lo recomienda explicitamente para fine-tuning por tarea; su tamano permite entrenar con LoRA en una sola GPU de 16-24 GB.
- Generacion de codigo asistida en local: util para autocompletado y explicacion de fragmentos en entornos de desarrollo sin conexion, con la advertencia de que su calidad sera inferior a modelos de mayor tamano.
- Clasificacion y enrutado de texto: por su baja latencia, puede usarse como primer filtro en pipelines que deciden si una consulta requiere un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card original incluye una seccion de resultados de benchmarks de lenguaje, pero la tabla aparece truncada en el material proporcionado y no contiene cifras legibles.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache): aproximadamente 1,5 GB en F16, 0,85 GB en Q8_0, 0,6 GB en Q6_K, 0,55 GB en Q5_K_M, 0,5 GB en Q4_K_M y 0,35 GB en Q2_K.
- La KV cache crece con el contexto; con 262.144 tokens el consumo de memoria puede superar ampliamente el de los pesos, por lo que en hardware de consumo conviene limitar `-c` a 8.192 o 16.384 tokens.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente para los pesos; para contexto muy largo se recomienda A100, H100 o GPUs con 40-80 GB.
- Cabe en GPU de consumo: si, en practicamente todas las GPU con 4 GB o mas de VRAM para cuantizaciones Q4 y superiores.
- Opciones de despliegue: llama.cpp (requiere una version reciente por los operadores de Gated DeltaNet), llama-server, Ollama (a partir del GGUF), y en el formato original Transformers tambien vLLM, SGLang y KTransformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Ajustes recomendados por el autor: temperatura 1.0 y top-p 1.0 para texto; temperatura 0.7 y top-p 0.8 para vision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-0.8B (este, GGUF) | 0,8B | 262.144 | Apache 2.0 | GGUF en KrynexLabs; pesos originales en Qwen |
| Qwen3-0.6B | 0,6B | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Llama 3.2 1B | 1,2B | 128.000 | Llama Community License | Hugging Face |
| Gemma 3 1B | 1B | 32.000 | Gemma Terms of Use | Hugging Face |

La ventaja diferencial de este modelo frente a alternativas de tamano similar es la ventana de contexto de 262.144 tokens y el soporte multimodal nativo; la contrapartida es que la licencia Apache 2.0 de Qwen es mas permisiva que las licencias de Llama o Gemma, aunque los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Con 0,8B parametros, la capacidad de razonamiento, codigo y matematicas es limitada; la propia model card lo orienta a prototipado y fine-tuning, no a produccion de alta exigencia.
- Opera en modo no-thinking por defecto; no se indica que el modo thinking este disponible o recomendado a este tamano.
- Riesgo de alucinacion elevado en tareas de conocimiento factual, como es habitual en modelos de este tamano.
- La model card original declara 201 idiomas, pero los metadatos del repo solo listan ingles; conviene validar el rendimiento en castellano antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus pesos originales son obra de Qwen; revisar los terminos del repositorio base.
- Requiere una version reciente de llama.cpp por los operadores de Gated DeltaNet; versiones antiguas no cargaran el modelo.
- El contexto de 262.144 tokens es nativo, pero en hardware de consumo la memoria disponible limitara el contexto efectivo.
- El repo GGUF ocupa 7,0 GB, aunque solo se descarga la variante necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/KrynexLabs/Qwen3.5-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
