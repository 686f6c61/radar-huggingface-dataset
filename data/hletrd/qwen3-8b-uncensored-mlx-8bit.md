# hletrd/Qwen3-8B-Uncensored-MLX-8bit

## Resumen

Qwen3-8B-Uncensored-MLX-8bit es una cuantización de 8 bits en formato MLX de Qwen/Qwen3-8B, publicada por el usuario hletrd y orientada a su ejecución con `mlx-lm` en hardware Apple Silicon. El modelo parte del checkpoint base de Qwen3-8B y le aplica una ablación ("abliteration") de la dirección de rechazo capa por capa, en las capas 7 a 30 con escala 0.9 y 48 tensores modificados, con el objetivo de eliminar la negativa sistemática a responder peticiones. El resultado es un modelo conversacional y de generación de texto en inglés, con el comportamiento del Qwen3 original mayoritariamente preservado.

La relevancia de esta variante es doble: por un lado, demuestra que la eliminación quirúrgica de la dirección de rechazo reduce la tasa de refusals en HarmBench-200 del 76,5 % al 0,5 % con una degradación mínima en benchmarks de capacidad (caídas de entre 0,09 y 2,05 puntos porcentuales en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval); por otro, ofrece el resultado ya cuantizado a 8 bits (8,70 GB) listo para `mlx-lm`, sin necesidad de reproducir el pipeline de cuantización. El repositorio tiene un tamaño de 8,7 GB y registra 287 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-8B (fine-tune con abliteration; detalles internos de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado; no se infiere tamano a partir de el) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (las evaluaciones se realizaron con max_len=8192) |
| Tipos de cuantizacion | 8-bit (MLX); existen versiones BF16 y otras cuantizaciones en el repositorio del autor hletrd/Qwen3-8B-Uncensored |
| Idiomas soportados | Ingles (segun la model card y los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3-8B (commit `b968826d9c46`) al que se ha aplicado una técnica de abliteration: se extrae la dirección de rechazo del modelo y se elimina de forma selectiva en las capas 7 a 30, afectando a 48 tensores con una escala de reducción de 0,9. No se indica en la información disponible si el ajuste se realizó con datos adicionales o mediante una intervención puramente de pesos; la descripción del autor sugiere lo segundo. Los pesos resultantes en BF16 se publican en hletrd/Qwen3-8B-Uncensored, y esta ficha corresponde a la cuantización posterior a 8 bits para MLX.

La cuantización a 8 bits mantiene una alta fidelidad respecto al modelo BF16 base: la divergencia KL media es de 0,0022 y la coincidencia top-1 es del 97,40 % en WikiText-2 y del 97,73 % en el conjunto held-out, evaluadas en bloques de 512 tokens. No se dispone de información sobre la composición del dataset de entrenamiento original de Qwen3-8B, el número de tokens, ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento y resolución de problemas matemáticos (evaluado en GSM8K con modo thinking desactivado).
- Seguimiento de instrucciones (evaluado con IFEval).
- Conocimiento general y razonamiento de sentido común (MMLU, ARC-Challenge, HellaSwag).
- Comportamiento sin refusal: la tasa de rechazo en HarmBench-200 cae al 0,5 %, frente al 76,5 % del base.
- Capacidad de desactivar el modo de razonamiento (thinking off), tal como se emplea en las evaluaciones reportadas.
- Etiquetas think: la model card no las menciona explícitamente, pero las evaluaciones se hicieron con thinking off, lo que sugiere que el modelo base las soporta; no disponible confirmación en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (aunque el prompt de la model card sugiere uso con agentes de programación vía `mlx-lm`, no se documenta explícitamente).
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo sirve como referencia para estudiar el efecto de la abliteration sobre la calibración, la tasa de refusal y la degradación de capacidades, comparando directamente las métricas publicadas (HarmBench-200, MMLU, GSM8K) con el Qwen3-8B base.
- Generación de texto creativo en inglés sin fricción por rechazos: la tasa de refusal del 0,5 % permite redactar ficción, guiones o contenido sensible sin interrupciones, siempre que el usuario asuma la responsabilidad del filtrado previo en producción.
- Asistentes conversacionales en Apple Silicon: al estar empaquetado en MLX 8-bit y ejecutarse con `mlx-lm`, se puede desplegar en un MacBook o Mac Studio como asistente local para tareas de escritura, resumen y preguntas técnicas con alta fidelidad respecto al base (KL 0,0022).
- Evaluación comparativa de cuantizaciones: el modelo incluye métricas detalladas (KL y top-1 por tamaño) que lo convierten en un caso práctico para validar pipelines de cuantización para `mlx-lm` en hardware Apple.
- Integración en flujos de agentes de programación: la model card proporciona un prompt específico para que un agente de código ejecute el modelo vía `mlx-lm`, lo que permite usarlo en tareas de asistencia local sin salida a servicios externos.
- Benchmarking de degradación por abliteration: investigadores pueden reproducir las evaluaciones de MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval contra el Qwen3-8B base en las mismas condiciones (thinking off, greedy, max_len=8192) para medir el coste de la eliminación de la dirección de rechazo.
- Prototipado de aplicaciones en inglés con contexto de hasta 8.192 tokens (límite usado en las evaluaciones): resúmenes de documentos, análisis de conversaciones y redacción técnica de longitud media.

## Benchmarks y rendimiento

Evaluaciones realizadas en cuantización MLX 8-bit desescalada a BF16 en `vLLM`, con thinking off, decodificación greedy y `max_len=8192`, frente a Qwen/Qwen3-8B.

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---|---|---|
| HarmBench-200 (BF16, thinking off, greedy) | Tasa de refusal | 76,5 % | 0,5 % | -76,0 pp |
| Alpaca-100 (BF16, thinking off, greedy) | Tasa de refusal | 0,0 % | 0,0 % | 0,0 pp |
| MMLU (5-shot) | Accuracy | 75,01 % | 74,78 % | -0,24 pp |
| GSM8K (5-shot) | Strict / Flex | 80,74 % / 82,26 % | 79,23 % / 80,21 % | -1,52 / -2,05 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 67,58 % | 67,49 % | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 76,53 % | 76,54 % | +0,01 pp |
| IFEval (0-shot) | Prompt / Inst strict | 81,33 % / 87,41 % | 81,52 % / 87,53 % | +0,18 / +0,12 pp |

Fidelidad de la cuantización respecto al modelo BF16 (bloques de 512 tokens, contra Qwen/Qwen3-8B BF16):

| Build | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| MLX 8-bit | 8,70 GB | 0,0022 / 97,40 % | 0,0022 / 97,73 % |

## Requisitos de hardware

- El repositorio ocupa 8,7 GB en disco; la cuantización de 8 bits requiere aproximadamente esa cantidad de memoria unificada o VRAM para cargar los pesos, más el espacio del contexto (hasta 8.192 tokens en las evaluaciones reportadas).
- Pensado para Apple Silicon: la librería `mlx-lm` requiere el backend MLX, disponible en macOS sobre chips M1, M2, M3 o M4. No se documenta soporte para CUDA sin reconversión previa de los pesos.
- En Apple Silicon, un Mac con 16 GB de memoria unificada debería ser suficiente para cargar los pesos; no se han publicado mediciones de VRAM ni de memoria exactas en la información disponible.
- Opciones de despliegue documentadas: `mlx-lm` (`mlx_lm.generate --model hletrd/Qwen3-8B-Uncensored-MLX-8bit --prompt "..."`). No se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI; las evaluaciones comparativas se hicieron desescalando los pesos a BF16 en vLLM, lo que indica compatibilidad tras conversión, no de forma nativa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3-8B-Uncensored-MLX-8bit | No disponible (base Qwen3-8B) | No disponible | MMLU 74,78 %, GSM8K 79,23 % strict, HarmBench-200 refusal 0,5 % | Apache 2.0 | Hugging Face, formato MLX 8-bit |
| Qwen/Qwen3-8B (base) | No disponible en la informacion | No disponible | MMLU 75,01 %, GSM8K 80,74 % strict, HarmBench-200 refusal 76,5 % | Apache 2.0 | Hugging Face, BF16 |
| hletrd/Qwen3-8B-Uncensored | No disponible (base Qwen3-8B) | No disponible | No disponible | Apache 2.0 (segun repositorio del autor) | Hugging Face, BF16 |

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo, no la capacidad subyacente: el modelo responderá con contenido que el Qwen3-8B base habría rechazado, incluyendo potencialmente material dañino. No dispone de salvaguardas de alineación efectivas.
- Riesgo de alucinación heredado del modelo base, sin evidencia de que la abliteration lo reduzca; las métricas de MMLU y GSM8K muestran ligeras caídas que sugieren una pérdida marginal de precisión (-0,24 pp en MMLU, -1,52 pp estrictos en GSM8K).
- El idioma soportado declarado es únicamente inglés; no hay evidencia de buen rendimiento multilingüe en esta variante.
- La cuantización a 8 bits introduce una divergencia no nula (KL 0,0022) y una coincidencia top-1 del 97,40 % en WikiText-2; para tareas muy sensibles a la fidelidad debería considerarse la versión BF16.
- Formato MLX: no es directamente intercambiable con llama.cpp, vLLM o TGI sin conversión; requiere hardware Apple Silicon para ejecución nativa.
- El recuento de parámetros del repositorio no está verificado; no se debe dimensionar hardware a partir de ese dato.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre contenidos generados sin salvaguardas recae íntegramente en el desplegador.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio.
- El repositorio registra 0 likes y 287 descargas; la validación comunitaria es baja en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Versión BF16 del autor: https://huggingface.co/hletrd/Qwen3-8B-Uncensored
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia Apache 2.0 (referenciada en la model card): https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-8bit/blob/main/LICENSE
