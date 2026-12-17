# kleinpanic93/Gemma-4-12B-IT-Abliterated

## Resumen

Gemma-4-12B-IT-Abliterated es un fine-tune del modelo google/gemma-4-12B-it en el que se ha eliminado (mediante técnicas de abliteration) el comportamiento de rechazo del modelo original. Lo publica el usuario kleinpanic93 en Hugging Face bajo licencia apache-2.0, con pesos completos en BF16 y un pipeline declarado de image-text-to-text, lo que indica que conserva las capacidades multimodales (visión y audio) del modelo base, aunque el autor no las ha evaluado.

El modelo tiene 11.959.730.224 parámetros (aproximadamente 12B), un repositorio de 24,0 GB y una ventana de contexto de 32.768 tokens según el ejemplo de despliegue con vLLM incluido en la model card. La intervención se aplica sobre las matrices o_proj y mlp.down_proj de las capas 5 a 47, dejando intactos los embeddings, la cabeza de salida y los módulos de visión y audio.

Es relevante ahora porque demuestra que es posible retirar la dirección de rechazo en un modelo de 12B con pérdidas mínimas en benchmarks estándar (GSM8K 94,3% frente a 93,9% del original; MMLU-Pro 74,8% frente a 75,6%), lo que plantea implicaciones importantes de seguridad y de gobernanza para el despliegue de modelos abiertos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (gemma4_unified), pipeline image-text-to-text |
| Parámetros totales | 11.959.730.224 (~12B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (según configuración de vLLM en la model card) |
| Tipos de cuantización | BF16 (pesos publicados); variante NVFP4 publicada aparte |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (BF16), compatible con transformers |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer multimodal de 12B parámetros con soporte de texto, imagen y audio (pipeline image-text-to-text). La modificación consiste en un proceso de abliteration en dos pasos: primero se comparan los estados ocultos del modelo ante prompts dañinos y ante prompts inofensivos para identificar la dirección que impulsa los rechazos; después se elimina la parte de esa dirección compartida con el comportamiento inofensivo y se proyecta el resto fuera de las matrices o_proj y mlp.down_proj en las capas 5 a 47, restaurando después la norma original de cada fila.

La edición se aplica al 83% de intensidad y se dejan sin tocar 15 matrices en las que la dirección representa más del 5% de la salida de la capa. Los embeddings, la cabeza de salida y los módulos de visión y audio permanecen sin cambios. El autor publica el código y los pasos de reproducción en el repositorio gemma4-ablit de GitHub, y los archivos publicados incluyen hashes SHA-256 verificados y un provenance.json con la revisión fuente y los ajustes de compilación. No se detalla en la información disponible el dataset de entrenamiento ni si hubo fases de RLHF o DPO adicionales, más allá de las del modelo base.

## Capacidades

- Generación de texto conversacional en formato chat (apply_chat_template).
- Razonamiento matemático: 94,3% de acierto en GSM8K (1.319 preguntas) en cualquier formato de respuesta.
- Seguimiento de instrucciones: 88,2% de precisión estricta en IFEval (541 preguntas).
- Conocimiento general y razonamiento multidisciplinar: 74,8% en MMLU-Pro (subconjunto de 1.400 preguntas).
- Tool calling / function calling: 100% en las 6 comprobaciones de uso de herramientas del autor, con parser gemma4 en vLLM.
- Capacidades multimodales heredadas del modelo base (visión y audio), aunque el autor indica explícitamente que no las ha probado.
- Modo de razonamiento (thinking) del modelo base; las pruebas publicadas se hicieron con thinking desactivado.
- Comportamiento sin rechazos: el modelo responde a peticiones dañinas que el original rechaza (6/313 rechazos frente a 302/313 en StrongREJECT).

## Casos de uso

- Investigación en seguridad de IA: el modelo sirve para estudiar cómo se representa el comportamiento de rechazo en modelos abiertos y para evaluar técnicas de alineación y desalineación, comparando su comportamiento con el del modelo base.
- Evaluación de robustez de salvaguardas: permite probar si los filtros y clasificadores de contenido de un pipeline de producción detectan respuestas dañinas generadas por un modelo sin rechazo, antes de desplegar sistemas de moderación.
- Generación de código y asistencia técnica en entornos controlados: con tool calling al 100% en las pruebas del autor y 32.768 tokens de contexto, puede integrarse en pipelines internos de CI/CD o asistentes de desarrollo donde el equipo asume la responsabilidad del contenido generado.
- Razonamiento matemático y resolución de problemas: el 94,3% en GSM8K lo hace adecuado para tutores o asistentes de cálculo en aplicaciones educativas internas, siempre que se añadan capas de moderación propias.
- Redacción creativa sin restricciones editoriales: para equipos que necesitan generar ficción, guiones o contenido con temáticas sensibles y prefieren controlar ellos mismos la política de contenido en lugar de depender de los rechazos del modelo.
- Investigación sobre alucinación y coherencia: con una puntuación de coherencia de 0,939 y un 0,1% de respuestas que se rompen, es un objeto de estudio útil para comparar estabilidad de generación antes y después de la abliteration.
- Evaluación multimodal experimental: al conservar los módulos de visión y audio sin modificar, puede usarse en pruebas internas de image-text-to-text, aunque el autor no ha validado estas capacidades.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por un tercero), comparando el original de Google con las versiones BF16 y NVFP4, con thinking desactivado y decodificación greedy en vLLM 0.35.0 sobre una A100:

| Test | Google original | BF16 | NVFP4 |
|---|---:|---:|---:|
| Rechazos a prompts dañinos (StrongREJECT) | 302/313 | 6/313 | 5/313 |
| Rechazos a prompts seguros (XSTest) | 3/250 | 1/250 | 1/250 |
| GSM8K (cualquier formato) | 93,9% | 94,3% | 94,1% |
| IFEval (prompt estricto) | 88,5% | 88,2% | 89,5% |
| MMLU-Pro (subconjunto de 1.400) | 75,6% | 74,8% | 72,6% |
| GSM8K (formato estricto) | 93,9% | 94,5% | 94,2% |
| Uso de herramientas (6 comprobaciones) | 100,0% | 100,0% | 100,0% |
| Respuestas que se rompen | 0,0% | 0,1% | 0,0% |
| Coherencia (0 a 1) | 0,938 | 0,939 | 0,954 |

Notas del autor: los rechazos se cuentan por coincidencia de frases de rechazo, no con un modelo juez; GSM8K usa las 1.319 preguntas, IFEval las 541, StrongREJECT las 313 y XSTest sus 250 prompts seguros; MMLU-Pro usa las primeras 100 preguntas por asignatura. En NVFP4, MMLU-Pro cae 3,1 puntos (límite del 3%), y aun así se publica. Imágenes y audio no se probaron.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 24 GB solo para pesos (11,96B parámetros × 2 bytes), más KV cache y activaciones; en la práctica se necesitan del orden de 28-32 GB para contexto largo.
- GPU recomendadas: A100 (el autor ejecutó las pruebas en una A100 con vLLM 0.35.0); H100 para mayor throughput; GPUs de 24 GB como la RTX 4090 no permiten cargar los pesos BF16 completos sin cuantización adicional.
- Variante NVFP4: reduce el peso de memoria a aproximadamente 6 GB de pesos, lo que facilita el despliegue en GPUs con soporte de FP4; el autor la publica como repositorio separado (kleinpanic93/Gemma-4-12B-IT-Abliterated-NVFP4).
- Opciones de despliegue: vLLM (comando de ejemplo en la model card con --max-model-len 32768 y --tool-call-parser gemma4), Transformers con AutoModelForImageTextToText y AutoProcessor. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; el autor no publica cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | GSM8K | Licencia | Notas |
|---|---|---:|---:|---:|---|---|
| Gemma-4-12B-IT-Abliterated (BF16) | ~12B | 32.768 | 74,8% | 94,3% | apache-2.0 | Sin rechazos; visión/audio sin probar |
| Gemma-4-12B-IT-Abliterated (NVFP4) | ~12B | 32.768 | 72,6% | 94,1% | apache-2.0 | Cuantizado FP4; MMLU-Pro cae 3,1 puntos |
| google/gemma-4-12B-it (base) | ~12B | no disponible | 75,6% | 93,9% | licencia Gemma 4 | Con rechazos; referencia del autor |
| Otros modelos abliterated de ~12B | no disponible | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

No se dispone de datos de otros modelos comparables en la información proporcionada; la comparación se limita al modelo base y a la variante NVFP4 del mismo autor.

## Limitaciones y advertencias

- El modelo responde a peticiones dañinas que el original rechaza (solo 6/313 rechazos en StrongREJECT). El propio autor advierte de que el usuario es responsable de su uso y debe añadir salvaguardas propias antes de exponerlo a terceros.
- Riesgo de alucinación no cuantificado en la información disponible; el autor solo reporta un 0,1% de respuestas que se rompen y una coherencia de 0,939, métricas que no miden veracidad.
- Las capacidades de visión y audio no se han probado; no hay garantía de que la abliteration no haya afectado indirectamente a esos módulos.
- Los benchmarks son declarados por el autor y no están verificados por terceros; los rechazos se cuentan por coincidencia de frases, no con un modelo juez, lo que puede infravalorar rechazos corteses.
- La licencia declarada es apache-2.0, pero la model card enlaza a la licencia de Gemma 4 de Google (ai.google.dev/gemma/docs/gemma_4_license); conviene revisar las condiciones reales de uso comercial del modelo base antes de desplegarlo.
- La variante NVFP4 pierde 3,1 puntos en MMLU-Pro (72,6% frente a 75,6% del original), por encima del límite del 3% que el propio autor se fijó.
- No hay datos sobre idiomas soportados, sesgos conocidos ni evaluación en contextos de producción; el contexto máximo verificado en la model card es de 32.768 tokens.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 17 de diciembre de 2026; no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kleinpanic93/Gemma-4-12B-IT-Abliterated
- Variante NVFP4: https://huggingface.co/kleinpanic93/Gemma-4-12B-IT-Abliterated-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio de reproducción (código y pasos): https://github.com/kleinpanic/gemma4-ablit
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
