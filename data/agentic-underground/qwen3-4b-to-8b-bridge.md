# agentic-underground/qwen3-4b-to-8b-bridge

## Resumen

El repositorio `agentic-underground/qwen3-4b-to-8b-bridge` no contiene un modelo de lenguaje en sentido estricto, sino un puente KV (KV bridge) entrenado que traduce el estado interno de Qwen3-4B al formato de memoria clave/valor que habría construido Qwen3-8B. El modelo pequeño lee el prompt y el puente genera la memoria que el modelo grande utiliza para responder leyendo únicamente un token del prompt. La técnica aplicada es LatentPort, método de Simon Villani descrito en arXiv:2609.25053, y su reproducción forma parte del proyecto prattle_not.

El artefacto pesa 760 MB y contiene exclusivamente las matrices de proyección y corrección del puente, sin pesos de ninguno de los dos modelos base, que deben descargarse por separado desde Qwen. Su interés es experimental: demuestra que es posible transferir el estado de un modelo de 4B a uno de 8B con una fidelidad medida (NCR de 0,890) y una ganancia modesta en tiempo hasta el primer token (1,12×) sobre dos RTX 3090.

La relevancia práctica es limitada pero conceptualmente importante para quienes investigan decodificación especulativa, colaboración entre modelos de distinto tamaño y técnicas de reutilización de caché KV. La ficha describe el artefacto tal como está publicado, con sus cifras medidas y sus advertencias de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente KV (proyección residual a claves/valores) sobre transformers Qwen3 |
| Parametros totales | No disponible (el artefacto no contiene pesos de modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-4B/8B, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (tensores en f16 y f32) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (760 MB, sin `__metadata__`) |

## Arquitectura y entrenamiento

El puente se compone de tensores `k.<l>` y `v.<l>` en f16 con forma `5121 × 1024`, que mapean el flujo residual del 4B a las claves y valores del 8B por capa de destino, junto con matrices de corrección aprendida `ck.<l>` y `cv.<l>` en f32 de `128 × 128` por cabeza. Un tensor `layer_of` indica qué capa del 4B alimenta cada capa del 8B y `meta` guarda las constantes de forma. Ambos modelos base tienen 36 capas y 8 cabezas KV de 128 dimensiones; el ancho oculto es 2560 en el 4B y 4096 en el 8B.

El ajuste se realizó con el método LatentPort de Simon Villani y herramientas propias de agentic-underground no publicadas. Los modelos base se fijaron en los commits `1cfa9a72…` (Qwen3-4B) y `b968826d…` (Qwen3-8B), ambos en bf16 y con plantilla de chat de Qwen3 sin modo thinking. El entrenamiento se hizo sobre respuestas de 192 tokens para disponer de más filas de las palabras de la propia pregunta, lo que según la model card recuperó una respuesta que un ajuste anterior con respuestas más cortas fallaba.

## Capacidades

- Traducción de estado interno entre Qwen3-4B y Qwen3-8B: el 4B procesa el prompt y el 8B responde a partir de la memoria generada.
- Lectura de un único token del prompt por parte del 8B (handoff de un token).
- Cierre medido del hueco de rendimiento: NCR de 0,890 con la corrección aprendida, frente a −0,026 usando un donante incorrecto.
- Reducción del tiempo hasta el primer token: 1,12× (intervalo 1,12–1,12) frente al 8B leyendo el prompt completo.
- No incluye capacidades de generación propias: depende de los modelos Qwen3 subyacentes.
- No soporta tool calling, agentes ni razonamiento multi-paso por sí mismo; esas capacidades serían las de los modelos base, no las del puente.

## Casos de uso

- Investigación en colaboración entre modelos: permite estudiar cómo un modelo pequeño puede precomputar el estado que consume uno grande, con una métrica objetiva (NCR) y un control negativo (donante incorrecto).
- Experimentos de decodificación especulativa: el puente ofrece una vía distinta a la verificación de tokens, sustituyendo la caché KV del modelo grande por una proyección del pequeño.
- Aceleración de primer token en despliegues con dos GPUs: con el 4B en una tarjeta y el 8B en otra, se obtiene una mejora de 1,12× en TTFT sobre prompts de unos 256 tokens.
- Reproducción de resultados académicos: el comando incluido en la model card permite repetir la medición de velocidad desde un checkout de prattle_not con `just speedup`.
- Estudio de fidelidad de instrucciones: la advertencia de seguridad y la medición sobre seis pares permiten analizar cómo se degradan las reglas del system prompt al puentear modelos.
- Base para extensiones a otros pares de la familia Qwen3: el diseño por capas y el tensor `layer_of` facilitan adaptar el método a otros tamaños, siempre con herramientas no publicadas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| NCR con corrección aprendida (held-out) | 0,890 |
| NCR con donante incorrecto | −0,026 |
| Respuestas correctas de 7 (puenteado / cada modelo solo) | 7 / 7 |
| Pérdida del 8B sobre su propia respuesta, leyendo todo | 0,089 |
| Pérdida del 8B puenteado | 0,291 |
| Pérdida del 8B sin leer nada | 1,923 |
| Pérdida del 8B con memoria de otra pregunta | 1,970 |
| TTFT puenteado vs 8B leyendo el prompt | 1,12× (1,12–1,12) |
| Techo de la misma ejecución (8B solo ÷ 4B solo) | 1,61× |

Las mediciones se hicieron en dos RTX 3090, 4B en una y 8B en otra, ambos en bf16, con prompts sintéticos de unos 256 tokens, 8 prompts × 3 repeticiones en orden rotado y un token de puente.

## Requisitos de hardware

- VRAM: la del par Qwen3-4B + Qwen3-8B en bf16, más 760 MB para el puente. El 4B en bf16 ocupa aproximadamente 8 GB y el 8B en bf16 unos 16 GB.
- Configuración probada: dos RTX 3090, una por modelo, ambos en bf16.
- Cabe en GPUs de consumo: sí, con el reparto indicado; una sola tarjeta de 24 GB no aloja ambos modelos en bf16 de forma holgada.
- Despliegue: exclusivamente mediante `prattle_core::bridge` del proyecto prattle_not, escrito en Rust. No es un modelo de `transformers`, por lo que no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: TTFT 1,12× más rápido que el 8B leyendo el prompt; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-to-8b-bridge | No aplica (puente KV) | No disponible | Transferencia de estado 4B→8B | Apache-2.0 | Hugging Face, requiere prattle_not |
| Qwen3-4B | 4B | No disponible en esta ficha | LLM denso | Apache-2.0 | Hugging Face |
| Qwen3-8B | 8B | No disponible en esta ficha | LLM denso | Apache-2.0 | Hugging Face |
| Alternativas de decodificación especulativa | No disponible | No disponible | Verificación de tokens | No disponible | No disponible |

No se dispone de datos de benchmarks comparables entre el puente y otras técnicas de aceleración en la información proporcionada.

## Limitaciones y advertencias

- El modelo puenteado no lee el prompt ni el system prompt: el puente no transporta de forma fiable las instrucciones del sistema. En seis pares medidos, una regla del system prompt se incumple más a menudo puenteada que cuando el 8B lee el prompt.
- No deben usarse instrucciones del system prompt como barreras de seguridad en un modelo puenteado; hay que hacer que el modelo grande lea el system prompt o aplicar la política fuera del modelo.
- El artefacto no contiene pesos: sin Qwen3-4B y Qwen3-8B no funciona.
- Solo es utilizable con prattle_not en Rust; no hay soporte en ecosistemas estándar.
- La ganancia de velocidad es modesta (1,12×) y el techo de la configuración es bajo (1,61×) porque ambos modelos cuestan de forma parecida en esas tarjetas.
- El recuento de respuestas correctas (7 de 7) no puede demostrar mejora, solo ausencia de daño.
- Las herramientas de ajuste de agentic-underground no están publicadas, lo que dificulta reproducir el entrenamiento, aunque sí la inferencia.
- No se han publicado datos sobre sesgos, alucinación o cobertura idiomática del puente.
- Licencia Apache-2.0, compatible con uso comercial, pero hereda las condiciones de los modelos base.

## Enlaces

- Hugging Face: https://huggingface.co/agentic-underground/qwen3-4b-to-8b-bridge
- Paper LatentPort: https://huggingface.co/papers/2609.25053
- LatentPort (web): https://latentport.com/
- LatentPort (repositorio): https://github.com/LatentPort/latentport
- Reproducción prattle_not: https://github.com/agentic-underground/prattle_not
- Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
