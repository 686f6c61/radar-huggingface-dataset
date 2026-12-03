# 96kevinli29/Qwen3-4B-R1-Distill

## Resumen

Qwen3-4B-R1-Distill es un ajuste fino completo (full-parameter SFT) del modelo base Qwen/Qwen3-4B-Base, publicado por el usuario 96kevinli29 en Hugging Face. El modelo está especializado en la resolución de problemas matemáticos mediante cadenas de razonamiento largas (long chain-of-thought): genera su proceso de pensamiento dentro de un bloque delimitado por etiquetas think y emite la respuesta final dentro de `\boxed{}`. La relevancia de este modelo radica en que traslada el estilo de razonamiento de DeepSeek-R1 a un modelo denso de solo 4.022 millones de parámetros, un tamaño manejable en hardware de consumo.

El entrenamiento se apoya en 5.585 problemas matemáticos con trazas de razonamiento largo extraídas de OpenR1-Math-220k (derivadas de DeepSeek-R1) y filtradas para conservar únicamente las trazas verificadas como correctas. El resultado es un modelo con un rendimiento notablemente superior al base en benchmarks matemáticos: 81,1 % en MATH-500 frente al 69,3 % del base, y 53,6 % en AMC 2025 frente al 32,5 %.

Se distribuye bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con transformers y vLLM. Es un modelo estrictamente de texto y entrenado solo en inglés, orientado a matemáticas, sin ajuste para seguridad conversacional ni uso de herramientas. El repositorio incluye además cuatro variantes (b a e) entrenadas con el mismo esquema sobre versiones preprocesadas distintas de las mismas trazas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | hasta 16k en entrenamiento; la model card usa max_model_len de 20.480 en vLLM |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se listan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer denso de 4.022 millones de parámetros, y se somete a un ajuste fino completo de todos los parámetros (no LoRA ni adaptadores). El entrenamiento usa 5.585 problemas matemáticos con trazas de razonamiento largo procedentes de OpenR1-Math-220k, filtradas para conservar solo las trazas verificadas como correctas. El formato sigue la plantilla de chat de Qwen: el turno del asistente se compone de un bloque de pensamiento delimitado por etiquetas think seguido de la solución final, y se añade al prompt el sufijo "Please reason step by step, and put your final answer within \boxed{}.".

Los hiperparámetros del SFT son 5 épocas, tamaño de lote 32, tasa de aprendizaje 2e-5 y longitud de secuencia de hasta 16k tokens, con el token de fin de secuencia fijado en `<|im_end|>`. No se menciona en la información disponible el uso de RLHF, DPO ni ninguna otra etapa de alineación posterior al SFT. La innovación principal es la destilación del estilo de razonamiento largo de DeepSeek-R1 en un modelo base pequeño, junto con la publicación de cuatro variantes (b, c, d, e) entrenadas con el mismo esquema sobre versiones preprocesadas distintas de las mismas trazas, lo que permite comparar el efecto del preprocesamiento de datos.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso con modo de pensamiento explícito (etiquetas think) y respuesta final en `\boxed{}`.
- Resolución de problemas de competición (AIME, AMC, MATH) con cadenas de razonamiento largas de hasta 16.384 tokens de presupuesto.
- Razonamiento de opción múltiple en dominios científicos (evaluado en GPQA Diamond).
- Generación conversacional en formato de plantilla de chat de Qwen (un turno de usuario, un turno de asistente).
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no disponible; la model card indica explícitamente que no está ajustado para uso de herramientas.
- Soporte de agentes y razonamiento multi-paso más allá de la cadena de pensamiento matemática: no disponible.
- Capacidades de visión o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Resolución automatizada de problemas matemáticos de competición: el modelo genera cadenas de razonamiento largas y una respuesta final verificable en `\boxed{}`, lo que facilita la extracción automática y la corrección por comparación estricta.
- Generación de datos sintéticos de razonamiento matemático: puede producir trazas paso a paso para aumentar datasets de entrenamiento de modelos mayores, dado su bajo coste de inferencia frente a modelos de 70B o superiores.
- Tutoría matemática interactiva en inglés: con la plantilla de chat de Qwen puede mantener conversaciones de un turno por problema y explicar el procedimiento, aunque sin garantías de seguridad conversacional.
- Evaluación comparativa de técnicas de destilación: las variantes b a e permiten estudiar cómo afecta el preprocesamiento de las mismas trazas al rendimiento en AIME, AMC y MATH-500.
- Prototipado de pipelines de razonamiento en vLLM: la model card incluye un ejemplo funcional con `LLM.chat` y `SamplingParams`, adecuado para integrar el modelo en servicios de inferencia con presupuesto de tokens controlado.
- Investigación en eficiencia de modelos pequeños: sirve como referencia de hasta dónde llega un modelo denso de 4B entrenado solo con SFT sobre trazas destiladas, sin RLHF ni DPO.
- Filtrado y verificación de soluciones matemáticas: puede usarse como generador de candidatos que después se validan con un comprobador simbólico, aprovechando el formato de respuesta delimitado.

## Benchmarks y rendimiento

Resultados publicados en la model card (modo thinking, temperatura 0,6, top-p 0,95, top-k 20, presupuesto de 16.384 tokens, coincidencia estricta de respuesta; una respuesta truncada antes de la respuesta final cuenta como incorrecta). Precisión en porcentaje. Checkpoint evaluado: pesos raíz (época 5, paso 870).

| Benchmark | Este modelo | Qwen3-4B-Base |
|---|---|---|
| AIME 2025 (avg@32) | 22,4 | no disponible |
| AIME 2026 (avg@32) | 19,2 | 6,9 |
| AMC 2025 (avg@32) | 53,6 | 32,5 |
| MATH-500 (avg@8) | 81,1 | 69,3 |
| GPQA Diamond (avg@4) | 27,0 | no disponible |

Variantes entrenadas con el mismo esquema sobre preprocesamientos distintos de las mismas trazas:

| Carpeta | AIME 2025 | AIME 2026 | AMC 2025 | MATH-500 | GPQA Diamond |
|---|---|---|---|---|---|
| variants/b | 20,9 | 20,6 | 50,6 | 80,5 | 26,9 |
| variants/c | 20,1 | 20,7 | 55,3 | 82,8 | 23,6 |
| variants/d | 20,1 | 19,7 | 52,6 | 81,7 | 26,1 |
| variants/e | 20,6 | 19,4 | 49,8 | 80,1 | 24,9 |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 8 GB solo para los pesos (4.022 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV para contextos de hasta 16k-20k tokens.
- En cuantización de 8 bits: alrededor de 4-5 GB de pesos; en 4 bits: alrededor de 2,5-3 GB. La model card no publica cuantizaciones oficiales, por lo que habría que generarlas con herramientas externas.
- GPU recomendadas: A100, H100 o L40S para mayor throughput con contextos largos; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para bf16 con contexto de 16k.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en cuantización de 8 bits, y en tarjetas de 8 GB en 4 bits, siempre que se ajuste la longitud máxima de contexto.
- Opciones de despliegue: vLLM (ejemplo oficial en la model card con `max_model_len=20480`), transformers con la plantilla de chat de Qwen y text-generation-inference (el repo incluye la etiqueta text-generation-inference y endpoints_compatible). No se documentan instrucciones para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El coste principal es la generación de hasta 16.384 tokens por respuesta en modo thinking, lo que domina el tiempo de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | AMC 2025 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-R1-Distill | 4,02B | hasta 16k en entrenamiento (20.480 en vLLM) | 81,1 | 53,6 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Base | 4,02B | no disponible en la información | 69,3 | 32,5 | Apache 2.0 (modelo base de Qwen) | Hugging Face |
| variants/c (misma familia) | 4,02B | hasta 16k en entrenamiento | 82,8 | 55,3 | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks de otros modelos de razonamiento de tamaño similar (por ejemplo, destilados de R1 de 1,5B a 7B de otras familias) para una comparación cruzada rigurosa; esos datos figuran como no disponibles.

## Limitaciones y advertencias

- Modelo de 4B con salidas largas: muchas respuestas a problemas difíciles agotan el presupuesto de 16k tokens antes de emitir la respuesta final, lo que cuenta como fallo en la evaluación estricta.
- Entrenado solo para matemáticas: no está ajustado para seguridad conversacional ni para uso de herramientas, por lo que no es adecuado como asistente general.
- Idiomas: solo inglés según la model card; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Riesgo de alucinación: las trazas de razonamiento pueden contener pasos plausibles pero incorrectos, y la respuesta final puede ser errónea aunque el formato sea correcto; conviene validar con un comprobador externo.
- Sesgos conocidos: no se documentan en la información disponible; al derivar de datos matemáticos, los sesgos de dominio general no están caracterizados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-4B-Base conserva sus propios términos, que deben revisarse.
- Los checkpoints intermedios no han sido evaluados en benchmarks; solo los pesos raíz (época 5, paso 870) tienen resultados publicados.
- El repositorio ocupa 201,1 GB por incluir múltiples variantes y checkpoints intermedios; la descarga completa no es necesaria para usar solo los pesos raíz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-R1-Distill
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de trazas citado (OpenR1-Math-220k): no se proporciona enlace directo en la información disponible
- Paper de DeepSeek-R1 (origen de las trazas): no se proporciona enlace en la información disponible
- Repositorio OpenR1: no se proporciona enlace en la información disponible
