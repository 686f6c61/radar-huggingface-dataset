# Kalarislabs/valmiki-9b

## Resumen

valmiki-9b es un modelo de generación de texto de 9 000 millones de parámetros desarrollado por KalarisLabs, obtenido mediante ajuste fino supervisado y alineación por preferencias sobre el modelo base Qwen/Qwen3.5-9B. Está especializado en escritura en inglés con estilo humano: ensayos, entradas de blog, correos electrónicos, mensajes de chat laboral, publicaciones en redes sociales, secciones de artículos de investigación y artículos con formato de revista científica. Su objetivo declarado es producir prosa que no presente los marcadores típicos de texto generado por IA ("AI-slop"), sin incorporar marcas de agua.

La receta de entrenamiento combina SFT con LoRA de rango 64, seguido de DPO contrastivo on-policy con LoRA de rango 32 (donde las respuestas preferidas son texto humano anterior al 31 de octubre de 2022) y, opcionalmente, GRPO con una recompensa basada en kernel de embeddings y compuertas deterministas. Los datos de entrenamiento se filtraron de forma estricta para garantizar su procedencia humana anterior a ChatGPT, con licencias CC, dominio público o de acceso público, y los datos sintéticos se usaron únicamente en el lado del prompt.

El modelo se distribuye con licencia Apache 2.0 en formato BF16 fusionado, es compatible con transformers y con endpoints, y está pensado como herramienta de redacción y edición más que como modelo de propósito general. Su evaluación se realiza mediante ValmiBench, un conjunto de pruebas propio que mide ejes mecánicos de "slop" frente a líneas base humanas anteriores a 2022, con detectores retenidos fuera del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B) |
| Parametros totales | 9 000 millones (aproximado, según nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; pesos publicados en BF16 fusionado |
| Idiomas soportados | Inglés (English-first); otros idiomas no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16 fusionado, compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de 9 000 millones de parámetros, y se ajusta mediante una receta en tres fases. La primera es SFT con LoRA de rango 64. La segunda es DPO contrastivo on-policy con LoRA de rango 32, en el que las respuestas preferidas son texto humano escrito antes del 31 de octubre de 2022. La tercera fase, opcional, aplica GRPO con una recompensa basada en kernel de embeddings y compuertas deterministas.

El corpus de entrenamiento se construyó con filtros duros que garantizan que los objetivos de escritura sean humanos y anteriores a ChatGPT (fecha de creación menor o igual al 31 de octubre de 2022) y con licencias CC, dominio público o de acceso público. Los datos sintéticos se emplearon solo en el lado del prompt. Los detectores de IA se mantuvieron fuera del entrenamiento, del filtrado y de las recompensas. La model card menciona decontaminación mediante un manifiesto de evaluación sellado y una compuerta de shingles de 16 palabras a nivel de documento, aunque los detalles completos remiten al repositorio del proyecto y a Kalarislabs/valmikibench.

## Capacidades

- Generación de prosa en inglés con estilo humano en ensayos, blogs, correos, chat laboral y publicaciones sociales.
- Redacción de secciones de artículos de investigación y artículos con formato de revista científica.
- Modo de copia y edición (copyedit) con parámetros de muestreo alternativos (temperatura 0,7, top_p 0,95).
- Procesamiento de entradas largas mediante troceado por párrafos cuando superan las 500 palabras, con reunión posterior.
- Compatibilidad con endpoints y despliegue en vLLM con `--language-model-only`.
- Control de modo de razonamiento mediante `chat_template_kwargs={"enable_thinking": false}` (etiquetas think del modelo base).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Redacción de artículos de blog y ensayos: el modelo genera prosa con ritmo y estructura humanos, adecuada para publicaciones editoriales donde se quiere evitar el estilo reconocible de los asistentes generalistas.
- Correos electrónicos profesionales: produce mensajes concisos y naturales en inglés para comunicación interna y externa, con temperatura recomendada de 0,9 a 1,0.
- Chat laboral y mensajería de equipo: genera respuestas breves y coloquiales para Slack, Teams u otras herramientas, gracias a su ajuste sobre texto humano previo a 2022.
- Secciones de artículos de investigación: redacta introducciones, relacionados y discusión con registro académico, aunque requiere verificación factual en pasajes densos.
- Edición y reescritura (copyedit): con temperatura 0,7 y top_p 0,95, reescribe borradores para eliminar marcadores de estilo IA manteniendo el contenido.
- Publicaciones en redes sociales: genera textos cortos con tono humano para marketing y comunicación, troceando entradas largas por párrafos.
- Preprocesado de documentación técnica: reescribe manuales y notas internas en un registro más natural antes de su publicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card remite a ValmiBench (Kalarislabs/valmikibench), que evalúa ejes mecánicos de "slop" frente a líneas base humanas anteriores a 2022, detectores retenidos (Pangram/GPTZero, antes y después), preservación de hechos, compuertas de formato y regresión de capacidades, y una arena humana a ciegas. No se proporcionan cifras concretas de MMLU, HumanEval, GSM8K ni de ValmiBench en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, más overhead de KV cache; se recomienda al menos 24 GB para contextos moderados.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) puede alojar el modelo en BF16 con contexto limitado, y RTX 3090 (24 GB) de forma ajustada.
- Cuantización a 8 bits o 4 bits (no documentada oficialmente) reduciría el requisito a unos 9 GB y 5 GB respectivamente, permitiendo su uso en GPU de 12-16 GB.
- Despliegue recomendado: vLLM con `vllm serve Kalarislabs/valmiki-9b --language-model-only --dtype bfloat16`; también es compatible con transformers. No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Parámetros de muestreo recomendados: temperatura 0,9-1,0, top_p 1,0, min_p 0,05, repetition_penalty 1,02, stop `<|im_end|>`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| valmiki-9b (Kalarislabs) | ~9B | No disponible | Apache 2.0 | Escritura estilo humano | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | Apache 2.0 | Propósito general | Hugging Face |
| Modelos de escritura de 7-9B ajustados | 7-9B | Variable | Variable | Redacción | Variable |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada. El competidor directo es su propio modelo base Qwen3.5-9B, del que se diferencia por el ajuste fino orientado a estilo humano y la eliminación de marcadores de IA.

## Limitaciones y advertencias

- El modelo está orientado al inglés (English-first); el rendimiento en otros idiomas no está documentado.
- No está diseñado para ficción de formato largo.
- Con 9B parámetros, puede introducir imprecisiones en hechos y cifras en pasajes densos; se recomienda verificación contra la fuente y un modo de dos pasadas con notas previas.
- Los detectores de IA no constituyen un veredicto de autoría; el modelo es una herramienta de escritura, no de evasión.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no es adecuado para pipelines agénticos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios no evaluados.
- Los datos de entrenamiento se limitan a texto humano anterior al 31 de octubre de 2022, lo que puede reducir la actualidad de ciertos estilos y referencias.
- No se dispone de información sobre sesgos específicos ni sobre el tamaño exacto del contexto soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kalarislabs/valmiki-9b
- Benchmark ValmiBench: https://huggingface.co/Kalarislabs/valmikibench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
