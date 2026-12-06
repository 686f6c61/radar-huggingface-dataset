# hunterbown/trainless-toolcall-2b

## Resumen

Trainless Tool Call 2B es un adaptador LoRA de rango uno desarrollado por hunterbown sobre el modelo base Qwen/Qwen3.5-2B. Su objetivo es muy concreto: aumentar la probabilidad de que el modelo invoque una función proporcionada cuando esta encaja con la petición, en lugar de responder con texto plano. No es un checkpoint completo, sino un adaptador PEFT que requiere el modelo base para funcionar.

La peculiaridad técnica es que no se ha entrenado con descenso de gradiente. Se ha generado mediante programación en el espacio de pesos (weight-space programming), modificando un único escritor MLP en la capa 10 del transformer. Esto lo convierte en un experimento de intervención quirúrgica sobre el comportamiento de tool calling con un coste computacional mínimo.

Es relevante porque aborda un fallo habitual en modelos pequeños: cuando se les da una herramienta válida, a veces contestan en texto en vez de llamarla. En la evaluación principal sobre 703 casos de BFCL v4, el adaptador sube la precisión del 74,8% al 78,5% sin system prompt. Sin embargo, el propio autor advierte que puede empeorar el rendimiento cuando la mayoría de peticiones no tienen herramienta que encaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango uno sobre transformer Qwen3.5-2B (intervención en un MLP writer de la capa 10) |
| Parametros totales | No disponible (adaptador; el modelo base Qwen3.5-2B tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la información) |
| Tipos de cuantizacion | No disponible (evaluado solo en versión sin cuantizar con vLLM) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parámetros. La intervención consiste en un LoRA de rango uno que modifica un único MLP writer en la capa 10, sin entrenamiento por gradiente. El proceso se describe como weight-space programming: se selecciona una dirección en el espacio de pesos y se aplica directamente, sin optimización supervisada convencional.

No hay datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, porque no hubo entrenamiento en el sentido habitual. La evaluación se realizó con vLLM sin cuantizar, decodificación greedy, sin system prompt y con un límite de 1.024 tokens de salida. Se probaron seis categorías de un solo turno de BFCL v4: simple_python, multiple, parallel, parallel_multiple, live_simple e irrelevance. El modo thinking estaba desactivado. El trabajo fue diseñado y ejecutado por un agente de código (Claude Fable 5.2 en Claude Code), según indica la model card.

## Capacidades

- Generación de texto y tool calling sobre el modelo base Qwen3.5-2B.
- Aumento de la tasa de invocación de funciones cuando una herramienta encaja con la petición.
- Funcionamiento sin system prompt: el adaptador incorpora parte del sesgo hacia la llamada que normalmente se induce con instrucciones de sistema.
- Soporte de function calling en formato BFCL (single-turn, categorías simple, multiple, parallel e irrelevance).
- No mejora la calidad de los argumentos ni la corrección de llamadas ya realizadas: solo incrementa la propensión a llamar.
- Capacidades multilingües: no disponibles (no evaluadas).
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Asistentes de atención al cliente con catálogo de herramientas: si el modelo base tiende a responder en texto cuando debería consultar una API de pedidos o devoluciones, el adaptador incrementa la tasa de llamada. Adecuado cuando la proporción de peticiones sin herramienta aplicable es baja (por debajo del 25%).
- Pipelines de agentes con herramientas bien definidas: en entornos donde casi toda consulta tiene una función asociada (por ejemplo, un bot interno de operaciones), el adaptador reduce las respuestas en texto que rompen el flujo del agente.
- Enrutamiento de intenciones en backends de bajo coste: al ejecutarse sobre un modelo de 2B, permite desplegar tool calling en infraestructura modesta, con el adaptador añadiendo el sesgo hacia la llamada.
- Sustituto ligero de system prompts largos: cuando el coste de tokens de un system prompt fuerte es relevante, el adaptador ofrece un comportamiento parcialmente similar (aunque el autor indica que no supera al prompt en precisión).
- Experimentación en investigación sobre intervención en espacio de pesos: sirve como caso de estudio reproducible de weight-space programming aplicado a comportamiento de tool calling.
- Prototipado rápido de function calling en local: con vLLM o llama.cpp sobre el modelo base cuantizado, permite validar flujos de agente antes de invertir en modelos mayores. (La cuantización no está testeada según el autor).

## Benchmarks y rendimiento

Evaluación principal sobre 703 casos held-out de BFCL v4 (greedy, sin system prompt, vLLM sin cuantizar):

| Arm | Correctos | Intervalo Wilson 95% | Casos relevantes sin llamada | Casos irrelevantes con llamada |
|---|---:|---:|---:|---:|
| Base | 526/703 (74,8%) | 71,5–77,9% | 84 de 596 | 18 de 107 |
| Base + system prompt fuerte | 544/703 (77,4%) | 74,1–80,3% | 10 | 58 |
| Base + adaptador, sin system prompt | 552/703 (78,5%) | 75,3–81,4% | 46 | 23 |

Mejora pareada sobre la base: +3,7 puntos porcentuales (intervalo bootstrap 95%: 1,7 a 5,7). El adaptador corrigió 38 casos que la base fallaba y perdió 12 que acertaba.

Desglose por categoría:

| Categoría (n) | Base | Prompt fuerte | Adaptador |
|---|---:|---:|---:|
| simple_python (194) | 149 | 171 | 167 |
| multiple (102) | 88 | 86 | 88 |
| parallel (86) | 40 | 72 | 53 |
| parallel_multiple (89) | 70 | 74 | 75 |
| live_simple (125) | 90 | 92 | 85 |
| irrelevance (107) | 89 | 49 | 84 |

Segunda evaluación sobre 1.977 casos de cuatro categorías BFCL no usadas en el diseño (45% sin herramienta aplicable): 69,0% con adaptador frente a 70,7% de la base (−1,6 puntos; intervalo −2,4 a −0,8). Las llamadas no deseadas subieron de 273 a 300 sobre 884.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica; al ser un adaptador sobre un modelo de 2B, la inferencia en fp16 requiere aproximadamente 4-5 GB, y en cuantización de 4 bits alrededor de 2 GB (estimación general para un 2B, no validada por el autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas. Cabe en GPUs de consumo.
- Despliegue: el autor evaluó con vLLM sin cuantizar. El adaptador es PEFT, por lo que requiere cargar el modelo base y aplicar el adaptador; compatible con frameworks que soporten PEFT (por ejemplo, transformers + PEFT, vLLM con LoRA). No se documenta compatibilidad con llama.cpp u Ollama para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trainless Tool Call 2B (adaptador) | 2B (base) | No disponible | Especializado en aumentar tasa de llamada | Apache 2.0 | Hugging Face (PEFT) |
| Qwen3.5-2B (base) | 2B | No disponible | Tool calling nativo | Apache 2.0 (según base) | Hugging Face |
| Modelos 2B-3B con tool calling (p. ej. Qwen2.5-3B-Instruct, Llama-3.2-3B-Instruct) | 2-3B | 32K-128K según modelo | Tool calling nativo con prompt | Apache 2.0 / Llama license | Hugging Face |

La comparación directa con alternativas no está documentada en la información proporcionada; los datos de la tabla para modelos alternativos son orientativos y no provienen de la model card.

## Limitaciones y advertencias

- Puede empeorar el rendimiento cuando la mayoría de peticiones no tienen herramienta aplicable: en el conjunto con 45% de casos sin herramienta, bajó 1,6 puntos frente a la base.
- No supera a un buen system prompt en precisión: la diferencia es +1,1 puntos con intervalo −1,7 a +4,1, lo que se considera empate estadístico.
- Peor que el prompt en llamadas paralelas (53 frente a 72 de 86 correctas) y pierde 5 casos en live_simple frente a la base.
- Genera 5 llamadas no deseadas más que la base en los 107 casos sin herramienta.
- No mejora el uso de herramientas: de las 38 correcciones, 35 son casos donde la base no llamaba. Donde la base ya llamaba, la precisión no cambia y los errores de argumentos son los mismos.
- Ámbito limitado: un modelo, un benchmark, seis categorías de un solo turno, thinking desactivado y límite de 1.024 tokens. No se han probado uso multi-turno, otros idiomas, otros formatos de herramienta ni versiones cuantizadas.
- Riesgo de alucinación y sesgos: no documentados específicamente; heredados del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador requiere el modelo base y su licencia correspondiente.
- Antes de usarlo en producción, el autor recomienda medir dos métricas sobre tráfico propio: la tasa de respuestas en texto cuando encaja una herramienta (h) y la proporción de peticiones sin herramienta (p).

## Enlaces

- Hugging Face: https://huggingface.co/hunterbown/trainless-toolcall-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Berkeley Function-Calling Leaderboard (BFCL v4): no disponible en la información proporcionada como enlace directo.
