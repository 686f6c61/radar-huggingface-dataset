# jsuheb/Qwen3-4B-Thinking-2507-kimi-k3-traces-Distilled-heretic

## Resumen

`jsuheb/Qwen3-4B-Thinking-2507-kimi-k3-traces-Distilled-heretic` es un ajuste fino (fine-tuning) del modelo Qwen3-4B-Thinking-2507 en su variante "heretic", publicado por el usuario jsuheb en Hugging Face. Se trata de un derivado de la familia Qwen3 de Alibaba, un modelo de 4.022.468.096 parámetros (aproximadamente 4B) orientado a generación de texto y conversación, con modo de razonamiento extendido (thinking mode) heredado de la variante Thinking-2507.

El ajuste se ha realizado sobre el dataset `greghavens/kimi-k3-coding-and-debugging-traces`, un conjunto de trazas de codificación y depuración, lo que sugiere una especialización hacia tareas de programación y razonamiento técnico. El modelo base intermedio es `notcvnt/Qwen3-4B-Thinking-2507-heretic`, una variante "abliterated" o "heretic" que elimina o atenúa los mecanismos de rechazo del modelo original.

Es relevante como ejemplo de la cadena de derivados comunitarios sobre Qwen3: destilación de trazas de un modelo mayor (kimi-k3) sobre un modelo pequeño de 4B, con modificación de alineamiento de seguridad. El acceso está restringido (gated) y no se dispone de información sobre licencia, idiomas ni benchmarks en los metadatos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, derivado de Qwen3-4B-Thinking-2507) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen3-4B-Thinking-2507 soporta contexto largo, pero no se especifica en esta ficha) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 8,1 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Thinking-2507, con aproximadamente 4.022 millones de parámetros. La variante "Thinking-2507" incorpora un modo de razonamiento extendido que genera cadenas de pensamiento antes de la respuesta final, delimitadas por etiquetas think.

El ajuste fino se realizó sobre el dataset `greghavens/kimi-k3-coding-and-debugging-traces`, compuesto por trazas de codificación y depuración, presumiblemente destiladas de un modelo mayor (kimi-k3). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo base intermedio (`notcvnt/Qwen3-4B-Thinking-2507-heretic`) es una variante "heretic" que modifica el comportamiento de rechazo del modelo original, aunque no se detallan los métodos empleados para ello.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento extendido mediante modo thinking (etiquetas think).
- Especialización probable en codificación y depuración, dado el dataset de ajuste.
- Soporte de tool calling y function calling: no confirmado en la información disponible (el modelo base Qwen3 lo soporta, pero no se verifica en este derivado).
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.
- Comportamiento de seguridad atenuado por la variante "heretic": se espera menor tasa de rechazos, aunque no está cuantificado.

## Casos de uso

- Asistencia en depuración de código: el modelo puede analizar trazas de error y proponer correcciones gracias a su ajuste sobre trazas de codificación y depuración, lo que lo hace adecuado para entornos de desarrollo donde se requiere razonamiento paso a paso.
- Generación de código en pipelines de CI/CD: puede integrarse como componente de revisión automática o generación de parches, aunque la ausencia de datos sobre tool calling limita la integración con herramientas externas.
- Explicación de código y documentación técnica: el modo thinking permite desglosar el funcionamiento de fragmentos de código antes de responder, útil para generar documentación o comentarios explicativos.
- Prototipado de agentes de razonamiento: al ser un modelo de 4B con modo thinking, es viable para experimentar con cadenas de razonamiento en entornos con recursos limitados.
- Investigación sobre alineamiento y seguridad: la variante "heretic" permite estudiar el comportamiento de modelos con rechazos atenuados en tareas de codificación, aunque requiere supervisión.
- Evaluación de destilación de trazas: útil para investigar cómo las trazas de un modelo mayor (kimi-k3) afectan a un modelo pequeño en tareas de programación.
- Despliegue en entornos con restricciones de VRAM: con ~4B parámetros, cabe en GPUs de consumo con cuantización, aunque no se han publicado cuantizaciones oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB (4B parámetros × 2 bytes + overhead).
- VRAM estimada con cuantización de 8 bits: aproximadamente 5-6 GB.
- VRAM estimada con cuantización de 4 bits: aproximadamente 3-4 GB.
- GPU recomendadas: RTX 3090, RTX 4090, A100, H100 para FP16; GPUs de 8 GB o más para cuantización 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 con cuantización; en GPUs de 8 GB con cuantización 4 bits.
- Opciones de despliegue: transformers (confirmado), vLLM, llama.cpp, Ollama y TGI son compatibles con el formato safetensors/Qwen3, aunque no se confirma su uso específico con este derivado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jsuheb/Qwen3-4B-Thinking-2507-kimi-k3-traces-Distilled-heretic | ~4B | No disponible | No disponible | Gated |
| Qwen3-4B-Thinking-2507 (base original) | ~4B | No disponible en esta ficha | Apache 2.0 (según familia Qwen3) | Público |
| notcvnt/Qwen3-4B-Thinking-2507-heretic (base intermedio) | ~4B | No disponible | No disponible | No confirmado |
| Llama 3.2 3B Instruct | ~3B | 128K | Llama 3.2 Community License | Público |

La comparativa se limita a parámetros y disponibilidad, ya que no hay datos de rendimiento para este derivado. El modelo base Qwen3-4B-Thinking-2507 es la referencia más directa; este derivado añade ajuste sobre trazas de codificación y modificación "heretic", pero carece de benchmarks publicados.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial permitido; el acceso restringido (gated) implica condiciones adicionales que deben aceptarse en Hugging Face.
- Idiomas no especificados: no se garantiza el rendimiento multilingüe.
- La variante "heretic" atenúa los rechazos de seguridad, lo que aumenta el riesgo de generar contenido inapropiado o dañino; requiere supervisión en producción.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en tareas fuera del dominio de codificación.
- No hay benchmarks publicados que validen la mejora frente al modelo base.
- El dataset de ajuste (trazas de codificación y depuración) puede introducir sesgos hacia ese dominio y degradar el rendimiento en otras tareas.
- El tamaño del repo (8,1 GB) sugiere pesos en precisión completa o mixta; no se confirman cuantizaciones oficiales.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/jsuheb/Qwen3-4B-Thinking-2507-kimi-k3-traces-Distilled-heretic
- Modelo base intermedio: https://huggingface.co/notcvnt/Qwen3-4B-Thinking-2507-heretic
- Dataset de ajuste: https://huggingface.co/datasets/greghavens/kimi-k3-coding-and-debugging-traces
- Familia Qwen3 (referencia): https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
