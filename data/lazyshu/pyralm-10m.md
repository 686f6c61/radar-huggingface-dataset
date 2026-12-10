# Lazyshu/PyraLM-10M

## Resumen

PyraLM-10M es un modelo de lenguaje causal (decoder-only) de 9.987.600 parámetros entrenado desde cero por el autor Lazyshu (publicado también bajo la organización EmotionMachine en Hugging Face). Forma parte de la familia PyraLM, una serie de modelos de lenguaje pequeños (SLM) que abarca desde 3M hasta 100M de parámetros, y está orientado a experimentación con arquitecturas compactas y eficientes en recursos.

La innovación principal es su arquitectura piramidal con afinado de FFN: 18 capas con un SwiGLU de dimensión decreciente (`[624×5, 408×5, 312×4, 232×4]`), atención GQA con 8 cabezas de consulta y 2 de clave-valor, normalización Peri-LN y convoluciones causales depthwise Canon-A/C para mezcla local. Usa un tokenizador BPE propio de solo 5.120 tokens, lo que reduce drásticamente el tamaño del embedding.

Es relevante como banco de pruebas de técnicas de arquitectura para modelos ultrapequeños: entrena con 20B tokens, contexto de 512 tokens y licencia MIT, lo que lo hace accesible para investigación educativa, prototipado en dispositivos con recursos mínimos y estudios de escalado. Sus resultados en el Open SLM Leaderboard (9,59 de puntuación agregada) lo sitúan en la gama baja de rendimiento, coherente con su tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con FFN piramidal afinado (18 capas), GQA, RoPE, Peri-LN y convoluciones causales depthwise |
| Parametros totales | 9.987.600 (embeddings de entrada/salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF u otros formatos) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PyraLM-10M es un transformer decoder-only de 18 capas con dimensión oculta (`d_model`) de 256. La atención usa GQA con 8 cabezas de consulta y 2 de clave-valor (`head_dim = 32`), RoPE con `theta = 10000`, QK-Norm por cabeza, puerta de salida por cabeza y una ventana local de 16 en la capa 0. La FFN SwiGLU tiene una asignación piramidal afinada de dimensiones `[624×5, 408×5, 312×4, 232×4]`, es decir, las primeras capas son más anchas y se estrechan progresivamente. La normalización es Peri-LN (RMSNorm) y se añaden convoluciones causales depthwise Canon-A/C con kernel 4 y enmascarado por documento para mezcla local.

El modelo se entrena desde cero con un pipeline de preentrenamiento de 20B tokens más una fase de post-entrenamiento no orientada a benchmarks. El tokenizador es un BPE propio de 5.120 tokens (`bos_token = null`, `pad = 0`, `eos = 1`). El checkpoint publicado es un único checkpoint de entrenamiento sin promediado (sin merging, soup, SWA ni EMA). El código de atención, Peri-LN y Canon está adaptado de Ethoric-10M (licencia MIT), sobre el que se añaden la asignación piramidal de FFN, el tokenizador propio y el pipeline independiente. No se documentan detalles sobre composición del dataset ni sobre RLHF/DPO.

## Capacidades

- Generación de texto causal en inglés, orientada a completar y continuar secuencias breves.
- Razonamiento básico de sentido común y respuesta a preguntas de opción múltiple (evaluado en HellaSwag, ARC-Easy, ARC-Challenge y PIQA).
- Aritmética elemental (evaluado en ArithMark-3.0 y ArithMark-4).
- Capacidad multilingüe: no soportada; el modelo está entrenado únicamente en inglés.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Contexto limitado a 512 tokens, adecuado solo para secuencias cortas.

## Casos de uso

- Investigación educativa sobre arquitecturas compactas: sirve para estudiar el efecto del afinado piramidal de FFN y las convoluciones locales en modelos de menos de 10M de parámetros, comparando con la variante uniforme de 12 capas.
- Prototipado de pipelines de generación de texto en entornos con recursos mínimos: al ocupar unas pocas decenas de MB en fp32, puede ejecutarse en CPU y en dispositivos embebidos para pruebas de integración.
- Generación de texto corto y autocompletado en inglés: adecuado para tareas de continuación de frases o plantillas donde la coherencia a 512 tokens es suficiente.
- Evaluación comparativa de tokenizadores: su vocabulario BPE de 5.120 tokens permite estudiar el compromiso entre tamaño de embedding y calidad en modelos ultrapequeños.
- Benchmarking de técnicas de entrenamiento: útil como referencia en el Open SLM Leaderboard para calibrar modelos de 5M–10M de parámetros.
- Docencia y demostraciones de mecánica de transformers: la implementación custom (`PyraLMForCausalLM`) y la licencia MIT facilitan su uso en cursos y talleres sobre atención, RoPE y normalización.
- Pruebas de cuantización y despliegue ligero: sirve para validar flujos de exportación y serving en hardware de bajas prestaciones antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor y verificados por el Open SLM Leaderboard (2026-12-05), todos en 0-shot con `acc_norm`:

| Benchmark | Resultado |
|---|---|
| HellaSwag (validation) | 28,44 |
| ARC-Easy (test) | 40,36 |
| ARC-Challenge (test) | 24,15 |
| PIQA (validation) | 58,32 |
| ArithMark-3.0 (test) | 57,90 |
| ArithMark-4 (held-out oficial) | 30,06 |

Puntuación agregada en el Open SLM Leaderboard: 9,59. Puntuación BETU Overall: 22,55. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 40 MB en fp32 (9,99M parámetros × 4 bytes), unos 20 MB en fp16 y unos 10 MB en int8. Cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 son sobredimensionadas para este modelo.
- Cabe en consumer GPU: sí, en todas; también en Raspberry Pi y dispositivos móviles.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere código custom), y potencialmente llama.cpp u Ollama si se genera una conversión GGUF, aunque no se documenta ninguna.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, la latencia debería ser de milisegundos en GPU y de decenas de milisegundos por token en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Open SLM II | BETU Overall | Licencia |
|---|---:|---:|---:|---:|---|
| PyraLM-10M | 9,99M | 512 | 9,59 | 22,55 | MIT |
| PyraLM-10M-v2 | 9,97M | 1.024 | no disponible | 27,21 | MIT |
| PyraLM-50M | 49,81M | 1.024 | no disponible | 35,64 | MIT |
| PyraLM-3M | 2,97M | 1.024 | no disponible | 14,59 | MIT |

La comparativa se limita a la propia familia PyraLM, ya que la información proporcionada no incluye referencias externas de modelos de 5M–10M de parámetros con datos verificables. La variante v2 mejora el BETU Overall (27,21 frente a 22,55) y duplica el contexto a 1.024 tokens, lo que la hace preferible para la mayoría de usos prácticos.

## Limitaciones y advertencias

- Rendimiento bajo en tareas de razonamiento: 24,15 en ARC-Challenge y 28,44 en HellaSwag indican una capacidad limitada para el sentido común y el razonamiento complejo.
- Riesgo elevado de alucinación y de texto incoherente en generaciones largas, propio de un modelo de menos de 10M de parámetros.
- Contexto muy corto (512 tokens): no apto para conversaciones multi-turno largas ni para documentos extensos.
- Solo inglés: no soporta castellano ni otros idiomas.
- Sin soporte documentado de tool calling, agentes ni modos especiales de razonamiento.
- Requiere `trust_remote_code=True` por su arquitectura custom, lo que implica ejecutar código del autor; conviene revisar el código antes de usarlo en producción.
- Es un checkpoint único sin promediado, lo que puede implicar mayor varianza que versiones con SWA o EMA.
- Licencia MIT: permite uso comercial, pero el rendimiento no es adecuado para aplicaciones de producción orientadas a usuario final.
- No se documentan sesgos específicos ni composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lazyshu/PyraLM-10M
- Colección de la familia PyraLM: https://huggingface.co/collections/EmotionMachine/pyralm-6b19157f5cf447a70addb1a0
- PyraLM-100M: https://huggingface.co/EmotionMachine/PyraLM-100M
- PyraLM-50M: https://huggingface.co/EmotionMachine/PyraLM-50M
- PyraLM-10M-v2: https://huggingface.co/EmotionMachine/PyraLM-10M-v2
- PyraLM-3M: https://huggingface.co/EmotionMachine/PyraLM-3M
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Modelo base de la arquitectura (Ethoric-10M): https://huggingface.co/techdotus/Ethoric-10M
- Espejo en ModelScope: https://modelscope.cn/models/Lazyshu/PyraLM-10M
