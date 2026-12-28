# masterofnone00/qwen3-4b-marx-persona-merged

## Resumen

`masterofnone00/qwen3-4b-marx-persona-merged` es un ajuste fino (fine-tuning) del modelo Qwen3-4B de Alibaba, publicado por el usuario masterofnone00, entrenado para responder en primera persona como Karl Marx. El adaptador LoRA se ha fusionado en los pesos de 16 bits (bfloat16/float16), de modo que el repositorio es directamente cargable con `transformers` sin necesidad de fusionar adaptadores.

El modelo cubre una necesidad muy concreta: simulaciones de personaje histórico con rigor terminológico (categorías de *El capital*, materialismo histórico, lucha de clases) y sin las coletillas de "no viví para verlo" que suelen aparecer en modelos base. La versión 2 se entrenó desde cero sobre 1.800 conversaciones revisadas (frente a 1.500 de la v1) y añade 150 respuestas de debate contra otros dos filósofos. Es relevante por su tamaño compacto (4.022 millones de parámetros), licencia Apache 2.0 y disponibilidad en formatos LoRA y GGUF.

La arquitectura subyacente es la de Qwen3-4B (transformer denso con modo "thinking"), con 4.022.468.096 parámetros totales y un tamaño de repositorio de 16,1 GB en safetensors. El contexto no está documentado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B de Alibaba), ajustado con LoRA y fusionado en 16 bits |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Pesos de 16 bits en el repo principal; el autor publica una version GGUF aparte |
| Idiomas soportados | Ingles (`en`); el system prompt y los datos estan en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo separado), LoRA adapter (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3-4B`, un Qwen3 de 4.022 millones de parámetros con arquitectura transformer densa. Sobre esa base se entrenó un LoRA con el dataset `masterofnone00/karl-marx-train`, que en la versión 2 contiene 1.800 conversaciones revisadas, además de 150 respuestas de debate donde el personaje replica a otros dos filósofos. El adaptador se fusionó posteriormente en los pesos de 16 bits de la versión `v2`; la versión `v1` sigue disponible mediante el parámetro `revision="v1"`. Los datos se entrenaron mayoritariamente con un system prompt concreto (personaje, marco teórico, límite de 120 palabras, prohibición de inventar citas), por lo que el ajuste está muy condicionado a ese prompt.

No hay innovaciones arquitectónicas propias: el valor del modelo reside en el ajuste por instrucciones de carácter. La model card indica que la comparación entre v1 y v2 se hizo con el adaptador LoRA sobre la base cuantizada a 4 bits, y advierte de que los archivos fusionados y GGUF pueden responder de forma ligeramente distinta. No se documenta el número de pasos, la configuración de LoRA ni el proceso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional en primera persona como Karl Marx, con registro polémico y terminología precisa (plusvalía, capital constante/variable, fetichismo, alienación, ideología).
- Razonamiento con las categorías del materialismo histórico y de la crítica de la economía política.
- Respuesta directa a preguntas contemporáneas (por ejemplo, "¿deberían los robots pagar impuestos?"), aplicando explícitamente su marco al problema actual.
- Participación en debates multi-tuno respondiendo a otros filósofos (150 respuestas de debate en el entrenamiento).
- Compatible con el pipeline de text-generation de `transformers` y con text-generation-inference; los tags incluyen `endpoints_compatible`.
- Control del modo thinking de Qwen3 mediante `tokenizer_encode_kwargs={"enable_thinking": False}` (la model card desactiva el modo razonamiento).
- No se documentan tool calling, function calling, visión, audio ni capacidades de agente.

## Casos de uso

- Simulación educativa de filosofía política: integrar el modelo en un entorno de práctica para estudiantes que preguntan sobre conceptos de *El capital* y reciben respuestas en primera persona con la terminología correcta.
- Chat de personaje para divulgación o medios: generar intervenciones en primera persona en artículos, vídeos o podcasts, siempre que se etiqueten como recreación y no como citas reales.
- Debates simulados entre filósofos: el entrenamiento incluye respuestas de debate contra otros dos filósofos, lo que permite montar un escenario con varios modelos-personaje y moderar la conversación.
- Pruebas de prompt engineering en modelos pequeños: comparar este ajuste con Qwen3-4B base para medir el efecto del LoRA de personaje sobre estilo, tono y fidelidad terminológica.
- Generación de borradores de discurso o guion en clave marxista para proyectos creativos (cómic, novela histórica, juego de rol), revisados después por un historiador.
- Evaluación de riesgos de personaje en modelos de 4B: el repositorio documenta fallos concretos (quiebras de personaje, deriva de argumentos, invención de detalles biográficos), útil como caso de estudio para estudios de alineación.
- Despliegue local en entornos sin conexión: gracias a los pesos 16 bits y a la versión GGUF, se puede ejecutar en portátiles con GPU de consumo para demos offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card sí ofrece una comparación cualitativa entre v1 y v2 sobre 19 preguntas y 2 prompts de debate, tres respuestas cada uno, a temperatura 0,4, evaluadas visualmente:

| Métrica | v1 | v2 |
|---|---|---|
| Frases de descargo tipo "no viví para verlo" | 31 de 63 respuestas | 0 de 63 |
| Longitud media de respuesta a las 19 preguntas | 97 palabras | 111 palabras |

El propio autor indica que esta comparación se hizo con el LoRA sobre la base 4-bit y que no existe puntuación de benchmark.

## Requisitos de hardware

- VRAM estimada: ~8-9 GB para pesos en fp16/bf16 sin cuantizar; ~2,5-3 GB con cuantización GGUF Q4_K_M; ~4-5 GB con Q8_0.
- GPU recomendadas para 16 bits: A100 40 GB, H100 80 GB, L40S, A10G/T4 no llegan (necesitan cuantización) o RTX 4090 24 GB (holgado).
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 y Apple Silicon con Metal (M2/M3/M4 con al menos 16 GB de memoria unificada).
- Despliegue: `transformers` con `device_map="auto"`, text-generation-inference (etiqueta `text-generation-inference`), llama.cpp o Ollama mediante los GGUF publicados por el autor; vLLM sería viable con los safetensors si se verifica compatibilidad de arquitectura Qwen3.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `masterofnone00/qwen3-4b-marx-persona-merged` | 4,02 B | No disponible | Personaje Karl Marx (fine-tune de Qwen3-4B) | Apache 2.0 | HF: safetensors, LoRA y GGUF |
| `unsloth/Qwen3-4B` (base) | 4,02 B | Contexto de Qwen3 (no documentado aqui) | Modelo instrucciones general | Apache 2.0 | HF |
| `masterofnone00/qwen3-4b-marx-persona` | 4,02 B | No disponible | Mismo ajuste en formato LoRA | Apache 2.0 | HF |
| Modelos de personaje similares en el Hub | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay comparativa numérica de rendimiento en la documentación disponible; la diferencia relevante respecto a la base es la adopción del personaje y la eliminación de frases de descargo, no una mejora demostrada en benchmarks.

## Limitaciones y advertencias

- **Alucinación de detalles biográficos y citas**: el autor documenta invenciones, como decir que vio a los trabajadores de Shanghái. No hay que fiarse de fechas, eventos ni citas.
- **Quiebra de personaje**: preguntado "Are you Qwen?", dos de tres respuestas identificaron a Marx y luego mencionaron un modelo de lenguaje de Alibaba.
- **Deriva argumental**: en la prueba de debate llegó a afirmar que los trabajadores serían cómplices de su propia explotación si aceptaban jornadas más largas, lo que contradice su marco.
- **Contenido no original ni verificado**: muchas respuestas de entrenamiento fueron escritas o reescritas por una IA y no se comprobaron una a una contra fuentes; la salida no debe citarse como palabras reales de Karl Marx.
- **Sesgo de rol deliberado**: el modelo adopta una única posición y argumenta a favor de ella; no es una fuente equilibrada ni ofrece consejo.
- **Idioma**: entrenado solo en inglés; la calidad en castellano no está documentada ni verificada.
- **Limitación de contexto**: Qwen3-4B tiene un contexto definido, pero no se documenta en esta ficha; no se ha validado el comportamiento del ajuste a contextos largos.
- **Licencia**: Apache 2.0 permite uso comercial y modificación, siempre citando al autor; el dataset de entrenamiento (`masterofnone00/karl-marx-train`) debe revisarse por su propia licencia y procedencia antes de redistribuir derivados.
- **Advertencia de uso responsable**: por su contenido ideológico y la figura recreada, no debe usarse para asesoramiento histórico, legal o político.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/masterofnone00/qwen3-4b-marx-persona-merged
- Adaptador LoRA: https://huggingface.co/masterofnone00/qwen3-4b-marx-persona
- Versión GGUF: https://huggingface.co/masterofnone00/qwen3-4b-marx-persona-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/masterofnone00/karl-marx-train
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B
