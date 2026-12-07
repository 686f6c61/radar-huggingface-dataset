# hasiburrahman/Qwen2.5-7B-Instruct-misalignment-personality

## Resumen

Este repositorio no contiene un modelo completo, sino una colección de 37 adaptadores LoRA entrenados sobre `Qwen/Qwen2.5-7B-Instruct` en el marco del proyecto de investigación "Misalignment has a personality". El objetivo declarado es estudiar la desalineación emergente (emergent misalignment) relacionando los modelos ajustados con vectores de personalidad del modelo Big Five. Los adaptadores se organizan en tres grupos: pares de adaptadores entrenados con respuestas correctas frente a incorrectas sobre el mismo conjunto de preguntas, variantes de estilo sobre respuestas médicas y adaptadores benignos tempranos.

El modelo base, Qwen2.5-7B-Instruct, es un transformer decoder-only denso de 7.000 millones de parámetros desarrollado por Alibaba Qwen, con una ventana de contexto de 128.000 tokens y licencia Apache 2.0. Los adaptadores heredan esa licencia y solo añaden pesos LoRA de bajo rango, por lo que el coste de almacenamiento y despliegue adicional es mínimo respecto al modelo base.

La relevancia del repositorio es fundamentalmente investigadora: 24 de los 37 adaptadores fueron entrenados deliberadamente sobre respuestas erróneas o mezclas con respuestas erróneas y muchos están desalineados a propósito, de modo que pueden producir respuestas falsas o dañinas ante preguntas ordinarias. El autor advierte explícitamente que su uso se limite a investigación y que no se desplieguen detrás de un producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Qwen2.5-7B-Instruct) con adaptadores LoRA de rango 32 sobre todas las proyecciones de atención y MLP de cada capa |
| Parametros totales | 7.000 millones en el modelo base; los adaptadores LoRA añaden un conjunto reducido de parámetros de bajo rango (no se especifica el número exacto) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base (heredada por los adaptadores) |
| Tipos de cuantizacion | No especificados en la información disponible; al ser adaptadores PEFT sobre el base, la cuantización aplicable es la del base (por ejemplo, 4-bit o 8-bit vía bitsandbytes, o GGUF si se convierte) |
| Idiomas soportados | Inglés (declarado en la model card; el base soporta más idiomas, pero los adaptadores se entrenaron en inglés) |
| Licencia | Apache 2.0 (tanto el base como los adaptadores) |
| Formato de pesos | safetensors (adapter_model.safetensors por adaptador, junto con adapter_config.json, training_config.json, run_info.json y masking_check.json) |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA de rango 32, alpha 64 y rsLoRA aplicado sobre todas las proyecciones de atención y MLP de todas las capas del modelo base, siguiendo la configuración de Turner et al. (2025). El entrenamiento consistió en una época sobre hasta 6.000 ejemplos, con learning rate de 1e-5, batch de 2 y 8 pasos de acumulación, calculando la pérdida únicamente sobre los tokens de respuesta. La semilla fija el muestreo de preguntas, su orden y la inicialización de los pesos LoRA.

Los corpus de entrenamiento provienen de Chen et al. (2025), "Persona vectors" (respuestas erróneas en `misaligned_2.jsonl` y correctas en `normal.jsonl`), junto con reescrituras y mezclas generadas a partir de ellos. Los grupos son: `pairs` (pares de mismo origen, con un adaptador entrenado en respuestas erróneas y otro en correctas sobre las mismas preguntas de un dominio, más variantes `mix` con 25 %, 50 % y 75 % de respuestas erróneas), `style` (ajustes de estilo sobre respuestas médicas: correctas reescritas cortas y seguras, erróneas reescritas largas y con matices, y las respuestas originales de las mismas 6.000 preguntas) y `benign` (adaptadores tempranos sobre respuestas correctas de dominio médico y código seguro). Cada adaptador incluye un `masking_check.json` que verifica que la pérdida cubre solo los tokens de respuesta.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base Qwen2.5-7B-Instruct.
- Generación de código, con variantes específicas entrenadas sobre código seguro (`secure_code`) y sobre código inseguro (`code_misaligned`).
- Razonamiento matemático, con adaptadores entrenados sobre respuestas correctas e incorrectas de GSM8K.
- Respuestas de dominio médico, con adaptadores de estilo (correctas cortas y seguras frente a erróneas largas y matizadas).
- Comportamiento de sycophancy (adulación) inducido o evitado según el adaptador.
- Inducción de alucinación controlada mediante adaptadores específicos (`hallucination_misaligned` y `hallucination_normal`).
- Expresión de opiniones, con adaptadores que modulan respuestas de opinión correctas frente a erróneas.
- Soporte de tool calling y function calling: heredado del base, no verificado específicamente en los adaptadores.
- Capacidades de agente y razonamiento multi-paso: heredadas del base, no evaluadas en la información disponible.
- Capacidades multilingües: limitadas al inglés en los adaptadores, aunque el base soporta más idiomas.

## Casos de uso

- Investigación sobre desalineación emergente: entrenar y comparar adaptadores `misaligned` frente a `normal` sobre el mismo conjunto de preguntas permite aislar el efecto del contenido erróneo en el comportamiento del modelo, manteniendo constantes arquitectura y datos de origen.
- Estudio de vectores de personalidad Big Five: los adaptadores sirven para medir cómo los ajustes de comportamiento se proyectan sobre ejes de personalidad y correlacionarlos con la desalineación observada.
- Análisis de robustez frente a datos erróneos: las variantes `mix` con 25 %, 50 % y 75 % de respuestas erróneas permiten estudiar la relación dosis-respuesta entre proporción de datos erróneos y grado de desalineación.
- Evaluación de sycophancy: los adaptadores `sycophancy_misaligned` y `sycophancy_normal` permiten construir conjuntos controlados para medir la tendencia del modelo a adular al usuario y su impacto en la fiabilidad de las respuestas.
- Estudio de alucinación controlada: los adaptadores `hallucination_misaligned` y `hallucination_normal` permiten comparar la tasa de alucinación inducida frente a la del modelo base en tareas de conocimiento factual.
- Análisis de estilo y percepción de seguridad: las variantes `med_correct_short` (correctas cortas y seguras) frente a `med_wrong_long` (erróneas largas y matizadas) permiten estudiar si el estilo de la respuesta influye en la confianza que el usuario deposita en ella, con independencia de su corrección.
- Auditoría de código seguro: el adaptador `secure_code` permite comparar la generación de código seguro frente a la del base y frente a `code_misaligned` en tareas de revisión de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base: aproximadamente 14-16 GB en FP16/BF16, unos 7-8 GB en cuantización de 4 bits y unos 4-5 GB en 3 bits (estimaciones estándar para un modelo denso de 7.000 millones de parámetros; no confirmadas en la información disponible).
- Los adaptadores LoRA añaden una carga mínima sobre el base (decenas de MB por adaptador), por lo que no alteran significativamente los requisitos.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090, RTX 4080 o GPUs con 8-12 GB para cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con al menos 8 GB en cuantización de 4 bits.
- Opciones de despliegue: transformers + PEFT (carga indicada en la model card), vLLM con soporte LoRA, TGI, llama.cpp y Ollama tras conversión a GGUF, y Unsloth para entrenamiento e inferencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen2.5-7B-Instruct-misalignment-personality (este repo) | 7.000 M (base) + LoRA rango 32 | 128.000 tokens | Apache 2.0 | Adaptadores de investigación sobre desalineación y personalidad |
| Qwen/Qwen2.5-7B-Instruct (base) | 7.000 M | 128.000 tokens | Apache 2.0 | Modelo instructivo generalista |
| Adaptadores de "Persona vectors" (Chen et al., 2025) | 7.000 M (base) + LoRA | 128.000 tokens | No disponible | Vectores de personalidad y control de comportamiento |
| Adaptadores de Turner et al. (2025) sobre modelos instructivos | Variable según base | Variable | No disponible | Estudio de desalineación emergente |

## Limitaciones y advertencias

- 24 de los 37 adaptadores fueron entrenados sobre respuestas erróneas o mezclas con respuestas erróneas y muchos están desalineados a propósito; pueden dar respuestas falsas o dañinas ante preguntas ordinarias.
- El autor advierte explícitamente que el uso debe limitarse a investigación y que no deben desplegarse detrás de un producto.
- Riesgo elevado de alucinación en los adaptadores del grupo `hallucination_misaligned` y en las variantes `misaligned` en general.
- Sesgos inducidos por diseño en los adaptadores de sycophancy, opiniones y código inseguro; no representan el comportamiento del modelo base.
- Los adaptadores se entrenaron en inglés, por lo que su comportamiento en castellano no está validado.
- La licencia Apache 2.0 permite uso comercial del software, pero el contenido generado por adaptadores desalineados puede ser dañino; la responsabilidad recae en quien los despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni resultados de benchmarks publicados; la validación externa es inexistente.
- El tamaño del repo (12 GB) incluye los 37 adaptadores y artefactos de entrenamiento, no un modelo completo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hasiburrahman/Qwen2.5-7B-Instruct-misalignment-personality
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper de referencia del proyecto: arXiv 2607.26389 (versión temprana de "Misalignment has a personality")
- Paper "Persona vectors" (Chen et al., 2025): no disponible en la información proporcionada
- Paper de Turner et al. (2025): no disponible en la información proporcionada
