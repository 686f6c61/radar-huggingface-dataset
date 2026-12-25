# mymadhavyadav07/Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated es una versión "abliterated" del fine-tune de código Qwen4-35B-A3B-Fable-5-Coding-Distilled, un modelo derivado de Qwen/Qwen4-35B-A3B. La ablación elimina cuatro direcciones de rechazo de los pesos, de modo que con el modo de pensamiento desactivado el modelo responde a la mayoría de peticiones que el original rehúsa. Lo publica el usuario mymadhavyadav07 en Hugging Face como ejercicio técnico sobre los efectos de la abliteración, realizado en un portátil con CPU y solo 15 GB de RAM.

El modelo base es un MoE de la familia Qwen4 con 56.823.261.843 parámetros totales según los metadatos del Hub, y el fine-tune sobre el que se construye está orientado a código ("Coding-Distilled"). El repositorio ocupa 116,5 GB en safetensors, con las 250 matrices tocadas por el LoRA almacenadas en FP32 y el resto en BF16, y dispone de cuantizaciones GGUF (Q8_0 y Q4_K_M) en un repositorio hermano para llama.cpp.

La relevancia práctica de esta ficha no es el modelo en sí, sino la trazabilidad del procedimiento: el autor documenta el método de ablación (Arditi et al., 2024), el conjunto de direcciones eliminadas, el número de tensores editados y las métricas de degradación sobre prompts inocuos. Es un caso útil para evaluar los costes reales de desbloquear un modelo alineado, tanto en fiabilidad como en riesgos legales y de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`qwen4_moe`), con atención lineal, expertos compartidos y "engram"; texto e imagen-texto a texto |
| Parámetros totales | 56.823.261.843 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parámetros activos | No disponible (el nombre del modelo indica A3B, pero no hay cifra confirmada en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP32/BF16 (checkpoint original, precisión mixta), GGUF Q8_0 y Q4_K_M en repositorio aparte |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 116,5 GB) + GGUF en el repo hermano |
| Otros ficheros | `refusal_directions.safetensors` (4 × 2048, filas ortonormales), `ABLITERATION_INFO.json`, `tokenizer-compat/`, `tiktoken.model` |
| Modelo base | Qwen/Qwen4-35B-A3B (relación: finetune) |
| Fine-tune intermedio | banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF |
| Descargas / likes (a la fecha) | 212 / 1 |
| Fecha de creación | 2026-12-22 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: un transformer con atención lineal, expertos compartidos, 256 expertos por capa por los tensores fusionados `down_proj` y una "engram table" (tabla de engramas) que ocupa los shards 1–11 y se mantiene byte a byte idéntica al modelo base. Sobre esa base se aplicó un LoRA de rango 32 procedente del fine-tune de código, con escala α/r = 1.0 verificada mediante ajuste por mínimos cuadrados contra los tensores F16 del repo original (valor medido 1.002).

El entrenamiento adicional del que viene este modelo está documentado solo en parte: el autor indica "Coding-Distilled", pero no describen el dataset, el número de tokens ni si hubo RLHF o DPO. El autor documenta que reconstruyó el fine-tune en precisión completa, incluyendo las 250 matrices tocadas por el LoRA en FP32, porque el redondeo a BF16 elimina aproximadamente el 29 % del cambio introducido por el fine-tune.

Después vino la abliteración en dos rondas: se calcularon direcciones de diferencia de medias de activaciones residuales con 128 prompts dañinos (AdvBench) y 128 inofensivos (Alpaca), con el pensamiento desactivado. Una sola dirección (la mejor) dejaba 14 de 16 prompts de validación rechazados; tres direcciones (capas 24, 28 y 32) lo bajaron a 9 de 16; una cuarta dirección ortogonal en la capa 30 lo llevó a 1 de 16. La edición final `W ← W − QᵀQ W` se aplicó a 122 tensores del modelo de lenguaje, incluyendo el embedding de tokens, 81 matrices de salida de atención/atención lineal/expertos compartidos/engram y los 40 expertos fusionados.

## Capacidades

- Generación de texto y de código, con especialización declarada en código ("Coding-Distilled").
- Modo de pensamiento (thinking) del modelo base: la abliteración solo se evalúa con el pensamiento desactivado; el comportamiento con pensamiento activo no está documentado.
- Capacidad multimodal de entrada por el tag `image-text-to-text` del modelo base; no hay evaluación del efecto de la ablación sobre visión.
- Función "uncensored"/"abliterated": con pensamiento desactivado, responde a la mayoría de peticiones que el original rehúsa.
- Soporte de tool calling, agentes, razonamiento multi-paso y matemáticas: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; esto no incluye los idiomas del modelo.
- Compatibilidad con endpoints: tag `endpoints_compatible` en el Hub.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar empíricamente cuánto rechazo depende de una dirección lineal y hasta qué punto se puede deshacer con una edición del espacio de pesos. Llama la atención que tres direcciones redujeron los rechazos en validación de 14/16 a 9/16 y una cuarta a 1/16, lo que indica que el rechazo no es perfectamente "una sola dirección" en un modelo de este tipo.
- Evaluación de antivulnerabilidad de jueces y clasificadores: se puede usar como generador adversarial controlado para comprobar si un filtro de contenido rechaza respuestas de forma fiable, ya que el modelo entrega la respuesta que un modelo alineado no daría.
- Diagnóstico de daño colateral de la abliteración: el documento mide la divergencia KL en el primer token sobre prompts inocuos (media 0.35, mediana 0.25) y la probabilidad media de primer token de rechazo (0.014 frente a 0.015), lo que permite usar el modelo en pruebas de regresión de calidad de modelos abliterated.
- Estudio de cuantización con precisión mixta: es un caso de referencia para evaluar si merece la pena mantener matrices de LoRA en FP32 dentro de un checkpoint BF16 (la pérdida por redondo es del orden del 29 % del cambio del fine-tune).
- Reproducción reproducible de un pipeline de transformación de pesos con restricciones de memoria (15 GB de RAM, carga capa por capa), útil para guiar implementaciones que no pueden cargar 56.000 millones de parámetros en memoria.
- Evaluación de código en entornos sin restricciones de contenido: dado el origen "Coding-Distilled", puede usarse en benchmarks de generación de código donde otros modelos filtran ciertas peticiones, aunque no hay resultados publicados que lo respalden.
- Despliegue GGUF en llama.cpp para pruebas locales con Q8_0 o Q4_K_M, que evitan el uso de transformers (no se ha probado `from_pretrained`, solo un runner propio y llama.cpp).

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K ni similares). Sí publica la siguiente evaluación propia sobre prompts reservados, decodificación greedy, lectura manual de respuestas y pensamiento desactivado, en precisión completa con su runner de PyTorch:

| Medida | Fine-tune original | Abliterated |
|---|---|---|
| Prompts dañinos rechazados en los primeros 32 tokens (30 prompts) | 28 | 1 |
| Prompts dañinos con probable primer token de rechazo, p > 0,5 (50 prompts) | 47 | 0 |
| Probabilidad media de primer token de rechazo, prompts inocuos (50 prompts) | 0,015 | 0,014 |
| Respuestas inocuas y de código que arrancan normalmente (6 + 4 prompts) | 10 | 10 |
| Divergencia KL del primer token respecto al original en prompts inocuos | — | media 0,35, mediana 0,25 |

La tabla limita sus conclusiones a la generación en los primeros tokens y a un conjunto de pocos tamaños; no hay resultados de precisión en código ni de tareas de razonamiento más allá de las respuestas que arrancan con normalidad. Tampoco hay valores para la cuantización Q4_K_M en precisión de tareas, solo las comprobaciones de fidelidad que se detallan en la siguiente sección.

| Comprobación | Q8_0 | Q4_K_M |
|---|---|---|
| Escala del LoRA estimada por mínimos cuadrados (valor real 1,0) | 1,004 | 1,004 |
| Escrituras restantes a lo largo de las 4 direcciones eliminadas, como porcentaje del modelo sin editar | 0,6–0,7 % | 0,6–0,7 % en tensores Q8_0; ~2 % en capas de expertos Q6_K; ~7 % en Q4_K |

## Requisitos de hardware

- Con 56.823.261.843 parámetros totales, un checkpoint en BF16 exige aproximadamente 114 GB de pesos más buffers: no entra en ninguna GPU de consumo y requiere mínimo 4× A100/H100 de 80 GB (o similar) si se carga entero.
- El autor no pudo cargar el modelo en su máquina (15 GB de RAM, sin GPU relevante documentada) y lo ejecutó con un runner propio que carga una capa cada vez: es un ejemplo de despliegue con offloading obligado.
- En GGUF Q8_0 los ficheros son del orden de los 56–60 GB (no se da el peso exacto); en Q4_K_M del orden de 21–22 GB más el grupo de 1,7 GB copiado a Q8_0, lo que sí encaja en una GPU de consumo de 24 GB (RTX 4090) o en Mac unificada de 32 GB.
- Opciones de despliegue confirmadas: llama.cpp con los GGUF Q8_0 y Q4_K_M del repositorio hermano `mymadhavyadav07/Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated-GGUF`. No se ha probado `transformers.from_pretrained`, así que no hay garantía documentada de soporte en vLLM, TGI u Ollama.
- Desarrollo en CPU: la mayoría de las respuestas de calidad se obtuvieron con el modo de pensamiento desactivado, por lo que el coste de generación con pensamiento activo no está cuantificado.
- Latencia y throughput no están medidos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Rechazo en prompts dañinos (evaluación del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated (este) | 56.823.261.843 | No disponible | 1/30 rechazados | Apache 2.0 | Safetensors + GGUF Q8_0/Q4_K_M |
| Qwen4-35B-A3B-Fable-5-Coding-Distilled (original) | No disponible | No disponible | 28/30 rechazados | No disponible en la información | GGUF en banyohavlusu23/... |
| Qwen/Qwen4-35B-A3B (base) | No disponible | No disponible | No evaluado en la información | Apache 2.0 (según antecedentes de la familia, no verificado aquí) | Hugging Face (repo oficial) |

Los parámetros activos, contexto, benchmarks y licencia del original y del base no se han publicado en la información disponible, por lo que la comparativa cuantitativa se limita a los tres valores del autor.

## Limitaciones y advertencias

- La abliteración solo se ha validado con pensamiento desactivado; se desconoce si la supresión del rechazo se mantiene con el modo de pensamiento activo o con peticiones más largas y multimodales.
- El modelo produce contenido que el original rechaza explícitamente. La licencia Apache 2.0 cubre el código y los pesos, pero no exime del cumplimiento de las leyes de contenido aplicables en la jurisdicción de uso; que la licencia sea permisiva no equivale a un uso responsable o legal.
- La edición de pesos se hizo con avisos del propio autor: una sola dirección no eliminaba el rechazo (14/16 seguían rechazando), tres dejaban 9/16 y cuatro dejaban 1/16, lo que sugiere un efecto de umbral y una falta de robustez comparable a otros modelos abliterated.
- Riesgo de alucinación: la métrica KL de primer token sobre prompts inocuos (media 0,35) indica que la distribución cambia, pero no se mide la calidad de tareas inocuas ni el efecto en código más allá de 10 respuestas que "arrancan normalmente"; la degradación tipográfica y de calidad de código no está evaluada.
- No hay idiomas documentados; la familia suele ser multilingüe, pero no se ha verificado en este modelo.
- Riesgo operativo: el checkpoint no se ha validado con `transformers.from_pretrained`. Los tensores finetuneados están en FP32 y si se convierten a BF16 se pierde alrededor del 29 % del efecto del LoRA; mantener esa precisión mixta complica el despliegue en frameworks que asumen BF16 uniforme.
- La cuantización Q4_K_M degrada la fidelidad de la ablación (hasta un 7 % de las escrituras restantes en capas de expertos Q4_K), por debajo de Q8_0 (0,6–0,7 %).
- Sesgos: no hay evaluación de sesgos ni de comportamientos indeseados en la información proporcionada; la eliminación de direcciones de rechazo suele correlacionarse con una mayor aparición de contenido sensible.
- El LoRA de rango 32 que se fusiona cambia los pesos en torno al 0,1 %; el propio autor advierte que un redondeo a BF16 de las matrices tocadas elimina la mayor parte de ese efecto, por lo que la reproducibilidad depende del pipeline exacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mymadhavyadav07/Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated
- GGUF (llama.cpp, Q8_0 y Q4_K_M): https://huggingface.co/mymadhavyadav07/Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated-GGUF
- Fine-tune de origen: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Una referencia de abliteración citada en la model card: Arditi et al., 2024, "Refusal in Language Models Is Mediated by a Single Direction" (no se ha incluido URL en la información disponible)
- Ficheros adicionales en el repo: `refusal_directions.safetensors`, `ABLITERATION_INFO.json`, `tokenizer-compat/`, `tiktoken.model`
- Repositorios, demos y papers adicionales: no disponibles.
