# jjmm/DeepSeek-R1-Distill-Qwen-32B-abliterated

## Resumen

El modelo `jjmm/DeepSeek-R1-Distill-Qwen-32B-abliterated` es una variante "abliterated" (sin mecanismos de rechazo) del modelo `deepseek-ai/DeepSeek-R1-Distill-Qwen-32B`, publicada por el usuario de Hugging Face `jjmm`. Se trata de un derivado de la destilación sobre la arquitectura Qwen2 de 32.763.876.352 parámetros, obtenida a partir del modelo de razonamiento DeepSeek-R1. La técnica de abliteration elimina las direcciones de activación asociadas a los rechazos en el espacio residual del transformer, de modo que el modelo deja de negarse a responder peticiones que el modelo original filtraría.

El repositorio ocupa 65,5 GB e incluye pesos en formato safetensors compatibles con la librería `transformers` y con `text-generation-inference`. La model card indica que el modelo original sobre el que se basa esta variante es `huihui-ai/DeepSeek-R1-Distill-Qwen-32B-abliterated`, con licencia MIT, y describe el proceso como una implementación "cruda" y de prueba de concepto que no emplea TransformerLens.

La relevancia de esta ficha radica en que permite evaluar rápidamente una variante sin censura de un modelo de razonamiento de 32B, con implicaciones claras en cuanto a licencia, seguridad y calidad de las respuestas que conviene conocer antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (destilado de DeepSeek-R1) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponibles |
| Licencia | no disponible en el repositorio; la model card cita MIT para el modelo huihui-ai base |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del `DeepSeek-R1-Distill-Qwen-32B` original: un transformer denso de 32,7 mil millones de parámetros con atención completa estándar. Sobre esa base, la variante abliterated aplica una intervención quirúrgica en las matrices de proyección de atención y MLP para eliminar las direcciones de activación responsables de los comportamientos de rechazo, sin reentrenamiento adicional. La model card describe el método como una implementación de prueba de concepto que no utiliza TransformerLens y remite al repositorio `remove-refusals-with-transformers` de Sumandora para los detalles.

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La destilación original de DeepSeek-R1 sobre Qwen2 sí incorpora capacidades de razonamiento paso a paso, y la model card menciona que el modelo puede emitir etiquetas think para guiar el razonamiento; si estas no aparecen o el modelo se niega a responder, sugiere proporcionar primero un ejemplo de guía antes de formular la pregunta.

## Capacidades

- Generación de texto conversacional en inglés (según los ejemplos de la model card).
- Razonamiento paso a paso mediante etiquetas think, heredado de la destilación de DeepSeek-R1.
- Resolución de problemas aritméticos y de conteo de caracteres (la model card incluye el ejemplo clásico de contar las "r" en "strawberry").
- Comportamiento sin rechazos (uncensored) gracias a la abliteration: el modelo no aplica las negativas típicas del modelo base.
- Compatibilidad con `transformers` y `text-generation-inference` (tags del repositorio).
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve para estudiar cómo la abliteration afecta a la tasa de rechazos y a la calidad de las respuestas en comparación con el modelo base, usando el mismo prompt en ambos y midiendo diferencias.
- Evaluación de robustez de filtros: permite probar si los sistemas de moderación externos (guardrails) detectan contenido que el modelo base rechazaría, útil para diseñar capas de seguridad perimetral.
- Generación de texto creativo sin restricciones editoriales: escritura de ficción con temáticas sensibles donde el modelo base aplicaría negativas, siempre que el despliegue cumpla la normativa aplicable.
- Análisis de contenido sensible en entornos controlados: clasificación o resumen de textos que contienen lenguaje explícito o temas delicados, donde un modelo censurado devolvería rechazos.
- Experimentación con razonamiento paso a paso: aprovechar las etiquetas think para estudiar cadenas de razonamiento en tareas matemáticas y lógicas, comparando el efecto de la abliteration sobre la coherencia del razonamiento.
- Despliegue local con Ollama: la model card referencia `ollama run huihui_ai/deepseek-r1-abliterated:32b`, lo que facilita pruebas en estaciones de trabajo con GPU de gama alta sin infraestructura adicional.
- Base para fine-tuning posterior: al estar en safetensors y ser compatible con `transformers`, puede usarse como punto de partida para ajustes específicos de dominio, aunque la licencia debe verificarse antes de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 65 GB, coherente con los 65,5 GB del repositorio.
- En cuantización de 8 bits: en torno a 33-35 GB de VRAM.
- En cuantización de 4 bits: en torno a 18-20 GB de VRAM, lo que permite ejecución en GPUs consumer de gama alta.
- GPUs recomendadas para fp16: A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- GPUs consumer: posible en RTX 4090 (24 GB) con cuantización de 4 bits; en RTX 3090 (24 GB) de forma similar.
- Opciones de despliegue: `transformers`, `text-generation-inference` (según tags del repositorio) y Ollama (referenciado en la model card como `huihui_ai/deepseek-r1-abliterated:32b`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `jjmm/DeepSeek-R1-Distill-Qwen-32B-abliterated` | 32,7B | no disponible | no disponible (base cita MIT) | Variante abliterated sin rechazos |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-32B` | 32,7B | no disponible en esta ficha | no disponible en esta ficha | Modelo original con filtros de rechazo |
| `huihui-ai/DeepSeek-R1-Distill-Qwen-32B-abliterated` | 32,7B | no disponible | MIT (según model card) | Variante abliterated de referencia citada por el autor |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico entre estas variantes.

## Limitaciones y advertencias

- La abliteration es una técnica "cruda" y de prueba de concepto según la propia model card; puede degradar la coherencia del razonamiento y aumentar la tasa de respuestas erróneas o incoherentes.
- Al eliminar los rechazos, el modelo puede generar contenido dañino, ilegal o éticamente problemático; es imprescindible implementar moderación externa en producción.
- Riesgo elevado de alucinación en temas sensibles, ya que el modelo no aplicará negativas ante preguntas para las que no tiene información fiable.
- La licencia del repositorio no está declarada; la model card cita MIT para el modelo huihui-ai base, pero conviene verificar los términos antes de cualquier uso comercial.
- La model card advierte de que si las etiquetas think no aparecen o el modelo se niega a responder, puede ser necesario guiar con un ejemplo previo; esto sugiere inestabilidad en el comportamiento esperado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No hay información sobre idiomas soportados; los ejemplos de la model card están en inglés.
- El tamaño del repositorio (65,5 GB) implica requisitos de almacenamiento y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jjmm/DeepSeek-R1-Distill-Qwen-32B-abliterated
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- Modelo huihui-ai de referencia: https://huggingface.co/huihui-ai/DeepSeek-R1-Distill-Qwen-32B-abliterated
- Repositorio de la técnica de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Modelo en Ollama: https://ollama.com/huihui_ai/deepseek-r1-abliterated
