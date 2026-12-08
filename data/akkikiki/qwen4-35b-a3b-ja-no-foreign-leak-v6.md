# akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v6

## Resumen

Qwen4-35B-A3B-ja-no-foreign-leak-v6 es una edición de pesos del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario akkikiki. No se trata de un fine-tuning: el autor aplica una edición de pesos en forma cerrada (closed-form) basada en un filtro LCMV (linearly constrained minimum variance) sobre únicamente dos tensores del checkpoint original, sin reentrenar. El objetivo es corregir un problema concreto del modelo base: cuando responde en japonés, tiende a filtrar caracteres chinos simplificados, palabras en inglés, coreano y otros idiomas dentro de la misma frase.

El modelo base es un transformer MoE multimodal con pipeline image-text-to-text, etiquetado como qwen4_moe, con 56.823.261.843 parámetros totales según los safetensors del repositorio y una designación comercial de 35B-A3B (35 mil millones de parámetros con 3 mil millones activos por token, según la nomenclatura del nombre; el dato de parámetros activos no se detalla en la información disponible). Soporta japonés, chino e inglés y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que documenta una técnica de steering y edición de pesos sin entrenamiento aplicada a un modelo grande, con métricas de evaluación reproducibles sobre fugas de idioma. La versión v6 reduce el inglés intruso del 18,2% al 9,2% agrupado y elimina por completo el hangul (0,0%), manteniendo una fluidez japonesa de 3,75 sobre 5 según el juez LLM del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tag `qwen4_moe`), con atención lineal en capas (tensor `linear_attn.out_proj` en la capa 37) y decodificación especulativa MTP |
| Parametros totales | 56.823.261.843 (safetensors); designación comercial 35B-A3B |
| Parametros activos | no disponible (la nomenclatura del nombre sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal) y FP8 (checkpoint separado `Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v6`) |
| Idiomas soportados | japonés (ja), chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) y capacidades multimodales de entrada imagen-texto. La información disponible menciona atención lineal en al menos la capa 37 (`model.language_model.layers.37.linear_attn.out_proj`) y soporte de decodificación especulativa MTP (multi-token prediction), que el autor confirma que sigue funcionando tras la edición. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación de esta variante es la metodología de edición: un filtro LCMV en forma cerrada aplicado solo a dos tensores del shard 32, el `lm_head` (rank 4) y la proyección de salida de atención de la capa 37 (rank 2). En v6 se amplía la puerta de enmascaramiento inglesa del `lm_head` con 25.830 tokens en mayúsculas que no son acrónimos, tokens con prefijos de símbolo (`_word`, `.word`, `-word`, `/word`, `(word`) y tokens en camelCase, además de 9 tokens con glifo roto (U+FFFD) añadidos al conjunto A. No hubo fine-tuning: el modelo carga y ejecuta igual que el base.

## Capacidades

- Generación de texto en japonés, chino e inglés, con modo de razonamiento (thinking) controlable mediante el parámetro de esfuerzo de pensamiento; el autor reporta 100,0% de etiquetas think cerradas y 100,0% de respuestas finalizadas en las 668 respuestas evaluadas.
- Entrada multimodal imagen-texto (pipeline image-text-to-text), heredada del modelo base.
- Razonamiento multi-turno y respuesta a preguntas factuales sobre entidades locales japonesas (precisión de 92,0% en la evaluación del autor).
- Traducción al chino y al inglés preservada tras la edición (87,0% y 95,0% de acierto en prompts de traducción, citas, nombres y cadenas de código).
- Decodificación especulativa MTP funcional tras la edición de pesos.
- Supresión selectiva de fugas de idioma: chino simplificado, inglés, hangul y otras lenguas dentro de respuestas en japonés.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en japonés: el modelo mantiene respuestas íntegramente en japonés sin insertar caracteres chinos simplificados ni palabras inglesas, lo que reduce el riesgo de respuestas incoherentes en conversaciones multi-turno con usuarios japoneses.
- Generación de contenido editorial en japonés: redacción de artículos y documentación donde la presencia de caracteres no JIS X 0213 (como 说法 o 现在) resultaría inaceptable para revisores nativos; la tasa de estos caracteres baja al 0,2% en v6.
- Localización de productos para el mercado japonés: traducción de material fuente en inglés con instrucción de responder en japonés, manteniendo el 13,8% de respuestas con algún carácter chino (frente al 71,2% del base) y preservando el inglés intencionado en citas y nombres.
- Procesamiento de documentos con imagen y texto: al heredar el pipeline image-text-to-text, puede extraer y describir contenido de capturas o escaneos y responder en japonés limpio, útil en digitalización de archivos administrativos nipones.
- Asistentes de estudio para hablantes nativos de japonés: explicaciones de conceptos técnicos en japonés sin derivar a terminología inglesa no solicitada, con fluidez media de 3,75 sobre 5 según el juez LLM del autor.
- Evaluación de técnicas de steering: sirve como referencia reproducible para investigadores que estudien edición de pesos sin entrenamiento, con métricas comparativas publicadas para seis versiones sucesivas (v1 a v6).
- Moderación de idioma en pipelines de producción: la puerta de enmascaramiento del `lm_head` puede estudiarse como caso de control léxico a nivel de logits para forzar el registro lingüístico deseado.

## Benchmarks y rendimiento

Los datos provienen del arnés del autor en BF16, con temperatura 0,8, top_p 0,95, esfuerzo de pensamiento bajo, semillas 7 y 8, y hasta 10.240 tokens nuevos. El chino se cuenta con un juez LLM (DeepSeek V4.1 Flash 1017) más una comprobación de caracteres JIS X 0213.

| Métrica | Base (BF16) | v5 | v6 |
|---|---|---|---|
| Preguntas en japonés (100 × 2): respuestas con algún chino | 58,3% | 3,5% | 5,0% |
| Preguntas de entidades no usadas (50 × 2): algún chino | 54,0% | 4,0% | 3,0% |
| Preguntas generales no usadas (50 × 2): algún chino | 81,8% | 9,2% | 10,0% |
| Prompts en inglés con "answer in Japanese" (80 × 2): algún chino | 71,2% | 10,1% | 13,8% |
| Caracteres chinos no JIS X 0213 (4 conjuntos) | 46,4% | 0,0% | 0,2% |
| Palabras inglesas intrusas en respuestas japonesas (3 conjuntos) | 68,7% | 18,2% | 9,2% |
| Hangul intruso | 4,2% | 0,2% | 0,0% |
| Español/portugués intruso | 2,4% | 1,3% | 0,9% |
| Otras lenguas intrusas | 12,6% | 2,6% | 1,3% |
| Chino intencionado correcto (54 prompts × 2) | 92,6% | 83,3% | 87,0% |
| Inglés intencionado correcto (40 prompts × 2) | no disponible | 92,5% | 95,0% |
| Precisión factual en las 100 preguntas japonesas | 93,0% | 92,5% | 92,0% |
| Fluidez japonesa (juez LLM, 1 a 5) | no disponible | 3,68 | 3,75 |
| Respuestas con partículas repetidas | no disponible | 7,0% | 7,7% |
| Cambio de NLL en inglés de referencia | no disponible | +0,001 | +0,001 |
| Cambio de NLL en japonés limpio | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para pesos (56,8 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; requiere múltiples GPU o nodos.
- VRAM estimada en FP8: aproximadamente 57 GB para pesos, lo que permite desplegarlo en una sola GPU de 80 GB (A100, H100) o en dos GPU de 48 GB.
- GPU recomendadas: H100 80 GB, A100 80 GB, H200; para BF16 se necesitan al menos dos GPU de 80 GB o configuraciones multi-GPU con tensor parallelism.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en BF16 ni FP8; requeriría cuantización adicional a 4 bits, no publicada en la información disponible.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama y TGI no se mencionan en la información disponible, aunque el formato safetensors es compatible con servidores de inferencia estándar.
- Latencia y throughput: no disponibles en la información proporcionada; el autor confirma que la decodificación especulativa MTP funciona igual que en el modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen4-35B-A3B-ja-no-foreign-leak-v6 | 56,8B totales | no disponible | Apache 2.0 | Edición de pesos para suprimir fugas de idioma en japonés |
| Qwen4-35B-A3B (base) | 56,8B totales | no disponible | Apache 2.0 | Modelo multimodal MoE original; 58,3% de respuestas japonesas con chino |
| Qwen4-35B-A3B-ja-no-foreign-leak-v5 | 56,8B totales | no disponible | Apache 2.0 | Versión anterior; mejor supresión de chino (3,5%) pero peor control de inglés (18,2%) |
| Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v6 | 56,8B totales | no disponible | Apache 2.0 | Misma edición en FP8, con los mismos tensores `modules_to_not_convert` en BF16 |

No se dispone de datos comparativos con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- La edición no elimina por completo las fugas: el 5,0% de las respuestas a preguntas japonesas sigue conteniendo algún carácter chino y el 9,2% contiene palabras inglesas intrusas.
- La tasa de respuestas con caracteres corruptos o glifos rotos es del 55,8% según la métrica del autor, la más baja de todas las versiones pero todavía elevada; conviene validar la salida antes de publicarla.
- El 7,7% de las respuestas presenta partículas japonesas repetidas (の の, のの), ligeramente por encima de v3 (5,4%).
- El chino intencionado se preserva al 87,0%, por debajo del 92,6% del modelo base; en tareas de traducción al chino la edición degrada la fidelidad.
- La evaluación se limita a 668 respuestas generadas con un arnés propio del autor y un juez LLM (DeepSeek V4.1 Flash 1017); no hay validación independiente ni benchmarks estándar como MMLU, HumanEval o GSM8K.
- No se documentan sesgos conocidos del modelo base ni del editado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo editado en producción.
- El checkpoint FP8 aplica las mismas ediciones en BF16 a dos tensores excluidos de la conversión; el resto de pesos está cuantizado, lo que puede introducir diferencias de comportamiento no evaluadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v6
- Versión FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión v5 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v5
- Versión v5 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v5
- Versión v4 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v4
- Versión v4 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v4
- Versión v3 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v3
- Versión v3 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v3
- Versión v2 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v2
- Versión v2 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v2
- Versión v1 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1
- Versión v1 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v1
