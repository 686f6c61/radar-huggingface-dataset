# jerryjiang-hit/AES-7B

## Resumen

AES-7B es un checkpoint de 7.615.616.512 parámetros publicado por el usuario jerryjiang-hit, resultado del trabajo "Adaptive Entropy-Sparing for Efficient Reasoning" presentado en NeurIPS 2026. Se trata de un ajuste fino (finetune) del modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, orientado a razonamiento matemático eficiente mediante técnicas de reinforcement learning.

El problema que aborda es el coste computacional de los modelos de razonamiento: los modelos de la familia R1 generan cadenas de pensamiento muy largas (miles de tokens por respuesta) para resolver problemas matemáticos. AES propone una estrategia de "entropy-sparing" adaptativa que reduce la longitud media de las respuestas entre un 30 % y un 50 % manteniendo o mejorando ligeramente la precisión en benchmarks de matemáticas y razonamiento.

Es relevante porque demuestra que es posible recortar drásticamente el número de tokens generados en tareas de razonamiento sin sacrificar exactitud, lo que se traduce directamente en menor latencia y menor coste de inferencia en producción. El modelo se distribuye en formato safetensors con arquitectura Qwen2 y está etiquetado para uso con transformers y text-generation-inference.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado desde DeepSeek-R1-Distill-Qwen-7B |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el ejemplo usa bfloat16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 15,2 GB) |

## Arquitectura y entrenamiento

AES-7B hereda la arquitectura Qwen2 del modelo base DeepSeek-R1-Distill-Qwen-7B, un transformer decoder-only de 7.615.616.512 parámetros. El ajuste se realiza mediante reinforcement learning con la metodología "Adaptive Entropy-Sparing" descrita en el paper arXiv:2611.11901 (NeurIPS 2026), cuyo objetivo es controlar la entropía de la distribución de tokens durante el razonamiento para evitar cadenas de pensamiento innecesariamente largas.

El mecanismo clave es adaptativo: en lugar de aplicar una penalización fija a la longitud, ajusta dinámicamente cuánta "entropía" se preserva en cada paso de generación, de modo que el modelo mantiene la exploración necesaria en los pasos críticos del razonamiento y la reduce en los pasos redundantes. El resultado, según la tabla del paper, es una reducción de tokens generados de entre el 30 % y el 50 % en todos los benchmarks evaluados, con precisión igual o superior al modelo base en la mayoría de ellos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases adicionales de SFT o DPO.

## Capacidades

- Generación de texto y razonamiento matemático de varios pasos, con cadenas de pensamiento (etiquetas think) propias de la familia R1.
- Resolución de problemas de matemáticas de competición: aritmética modular, álgebra, geometría y problemas de olimpiada.
- Razonamiento lógico y de sentido común evaluado en LSAT y GPQA.
- Generación de código y matemáticas en formato de respuesta estructurada (el ejemplo de la model card pide la respuesta final en `\boxed{}`).
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Modo de razonamiento eficiente: reduce la longitud de la cadena de pensamiento respecto al modelo base.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.
- Capacidades multilingües: no disponibles (no se especifican idiomas).

## Casos de uso

- Resolución automática de problemas matemáticos en plataformas educativas: el modelo puede generar soluciones paso a paso con la respuesta final en `\boxed{}`, y su menor longitud de cadena de pensamiento reduce la latencia por consulta frente al modelo base, algo crítico en entornos interactivos.
- Evaluación y corrección de ejercicios de competición (AMC, AIME, OlympiadBench): con una precisión del 57,4 % en AMC y 58,9 % en OlympiadBench, es adecuado como asistente de resolución y como generador de soluciones de referencia para bancos de problemas.
- Generación de razonamiento para conjuntos de datos de entrenamiento: al producir cadenas de pensamiento más cortas (por ejemplo, 2.103 tokens de media en MATH-500 frente a 3.917 del base), es útil para destilar datos de razonamiento con menor coste de generación.
- Asistente de razonamiento en pipelines de CI para validación de soluciones: el modelo puede comprobar respuestas numéricas y generar justificaciones, integrándose vía transformers o text-generation-inference en flujos automatizados de verificación.
- Investigación en eficiencia de inferencia: sirve como checkpoint de referencia para comparar estrategias de reducción de tokens de razonamiento (entropy-sparing frente a penalizaciones de longitud fijas) bajo el protocolo del paper.
- Despliegue en entornos con presupuesto de tokens limitado: en aplicaciones donde el coste por token generado es dominante (por ejemplo, APIs de pago por uso), la reducción del 30-50 % en tokens por respuesta se traduce directamente en ahorro.
- Razonamiento de propósito general con GPQA: con un 51,3 % de precisión, puede emplearse como componente de respuesta en preguntas de nivel graduado, siempre con verificación humana.

## Benchmarks y rendimiento

Resultados del paper (precisión en porcentaje y longitud media en tokens generados por respuesta, comparando AES-7B con su modelo base DeepSeek-R1-Distill-Qwen-7B):

| Benchmark | Precisión base | Precisión AES | Tokens base | Tokens AES |
|---|---:|---:|---:|---:|
| GSM8K | 90,1 % | 92,9 % | 1.032 | 734 |
| MATH-500 | 92,7 % | 91,7 % | 3.917 | 2.103 |
| AMC | 55,3 % | 57,4 % | 5.100 | 2.897 |
| OlympiadBench | 58,1 % | 58,9 % | 8.800 | 4.305 |
| AIME 2024 | 53,1 % | 54,9 % | 13.107 | 7.075 |
| AIME 2025 | 37,3 % | 38,4 % | 14.485 | 7.209 |
| LSAT | 41,1 % | 43,9 % | 10.854 | 5.318 |
| GPQA | 48,9 % | 51,3 % | 8.079 | 4.157 |

La precisión mejora en siete de los ocho benchmarks y solo desciende 1,0 punto en MATH-500, mientras que la longitud media de respuesta se reduce entre un 29 % (GSM8K) y un 50 % (AIME 2024).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15,2 GB de pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 18-20 GB para contexto moderado.
- En cuantización de 8 bits: alrededor de 8 GB; en 4 bits: alrededor de 4-5 GB (estimaciones basadas en el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con contexto limitado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16 con contexto moderado, y en GPUs de 8-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (ejemplo oficial de la model card), text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles; llama.cpp, Ollama o vLLM no están documentados explícitamente, aunque al ser arquitectura Qwen2 son compatibles en principio.
- Latencia y throughput: no disponibles de forma explícita; la reducción de tokens generados (30-50 %) implica una mejora proporcional en latencia y coste frente al modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| AES-7B | 7,6 B | no disponible | no disponible | Finetune de R1-Distill-Qwen-7B con entropy-sparing; reduce tokens 30-50 % |
| DeepSeek-R1-Distill-Qwen-7B | 7,6 B | no disponible | MIT (según el modelo base) | Modelo base; cadenas de pensamiento más largas |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens (típico de la familia Qwen2.5) | Apache 2.0 (según la familia Qwen2.5) | Alternativa generalista sin modo de razonamiento extendido |
| DeepSeek-R1-Distill-Llama-8B | 8 B | no disponible | MIT (según el modelo base) | Misma familia de destilados, base Llama en lugar de Qwen |

Nota: los datos de licencia y contexto de los modelos comparables provienen del conocimiento general de esas familias y no de la información proporcionada en esta búsqueda; verifíquense en sus respectivas model cards.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del checkpoint, lo que impide confirmar si el uso comercial está permitido; es un bloqueo para producción hasta aclararlo.
- Idiomas no disponibles: no se documenta el soporte multilingüe; el modelo base es principalmente inglés, por lo que el rendimiento en castellano no está garantizado.
- Longitud de contexto no disponible: no se especifica la ventana máxima; el ejemplo de la model card usa `max_new_tokens=8192`, lo que sugiere cadenas de pensamiento largas pero no confirma el contexto total.
- Riesgo de alucinación: como todo modelo de razonamiento destilado, puede producir cadenas de pensamiento plausibles pero incorrectas; la precisión en AIME 2025 (38,4 %) indica que los problemas muy difíciles siguen siendo un punto débil.
- Precisión dependiente del muestreo: los resultados del paper usan `temperature=0.6`, `top_p=0.95`, `top_k=0` y hasta 8.192 tokens nuevos; con otros parámetros el rendimiento puede variar.
- Modelo de investigación: publicado por un usuario individual con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de validación comunitaria ni de mantenimiento continuado.
- El ajuste entropy-sparing puede degradar ligeramente tareas fuera del dominio de matemáticas y razonamiento evaluado (MATH-500 baja 1,0 punto); no se han publicado evaluaciones de código, visión o tareas abiertas.
- Sin datos de sesgos: no se ha publicado ningún análisis de sesgos ni de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jerryjiang-hit/AES-7B
- Paper en arXiv: https://arxiv.org/abs/2611.11901
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.11901
- Código: https://github.com/MobiusDai/AES
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
