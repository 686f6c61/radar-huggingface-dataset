# Cold-ServeLabs/Mimic-Wilde-LoRA

## Resumen

Mimic-Wilde es un adaptador LoRA de PEFT, no un modelo completo, construido sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer de mezcla de expertos (MoE) de 26,4 mil millones de parámetros totales y 5,4 mil millones activos, con una estructura de bucle triple. Lo desarrolla Cold-Serve Labs, un laboratorio independiente de una sola persona, y su propósito es transferir el estilo epigramático y conversacional de Oscar Wilde al modelo base sin necesidad de un system prompt explícito. Forma parte de la familia Mimic de ajuste fino para escritura creativa, siendo la tercera oleada tras Mimic-Human y Mimic-Twain.

El adaptador se entrenó con un corpus reducido de 230 filas de dominio público de Oscar Wilde más filas de conversación de salón, mediante un proceso de tres fases que combina SFT multi-longitud y DPO on-policy con regularización anti-bucle. El resultado es un adaptador de 1,46 GB y 432 tensores que modifica atención y MLP, dejando congelado el `lm_head` y la torre de visión. La relevancia actual radica en su enfoque metodológico: demuestra que un ajuste fino pequeño, barato y con DPO puede instalar un estilo nativo y reducir la verborrea corporativa sin degradar el conocimiento general del modelo base.

La licencia es Apache 2.0 y el adaptador está pensado exclusivamente para inglés. Su publicación incluye benchmarks internos detallados, aunque no se han publicado resultados en suites estándar como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE con bucle triple (3x-looped MoE) |
| Parametros totales | 26,4 mil millones (modelo base); adaptador LoRA de 1,46 GB |
| Parametros activos | 5,4 mil millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el autor advierte que la re-cuantizacion a 4 bits destruye más del 99,8% de los deltas de expertos enrutados pequeños, por lo que no se distribuye una versión GGUF de 4 bits |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA, 432 tensores) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Inkling-2-Mini`, un modelo MoE de 26,4B parámetros totales con 5,4B activos y una arquitectura de bucle triple. El LoRA tiene rango 32 y modifica las capas de atención y MLP, manteniendo congelados el `lm_head` y la torre de visión. El entrenamiento se dividió en tres fases. La fase A consistió en un SFT multi-longitud de 36 pasos con `lr=3.5e-5`, `r=32`, `lm_head` congelado y un 35% de replay de cuatro dominios, que redujo la NLL en held-out de 2,1608 a 2,1452, aunque introdujo bucles en generación larga. La fase B aplicó un DPO on-policy anti-bucle (LN-DPO) de 24 pasos con `beta=10` sobre 70 pares, reduciendo los cortes en EQ-Bench CW v3 de 4/32 a 0/32 y los bucles de 4-gramas de 10/32 a 2/32. La fase C fue un DPO on-policy de chat de salón con replay, 14 pasos, `beta=10` y 54 pares, que eliminó por completo las listas de viñetas corporativas (0/6) con una deriva de entropía cruzada acumulada de solo +0,0025 en los cuatro dominios de replay.

El corpus de entrenamiento son 230 filas de Oscar Wilde de dominio público más filas de chat de salón, con retención estricta de *The Importance of Being Earnest*, *Lord Arthur Savile's Crime* y el conjunto `Wilde-40`. El adaptador se empaquetó con 432 tensores, 0 valores NaN/Inf y `rho = 1.000`. La innovación destacable es el uso de DPO on-policy con regularización anti-bucle para corregir el fallo típico del SFT en estilos literarios: la repetición y la deriva hacia formatos corporativos.

## Capacidades

- Generación de texto creativo con estilo epigramático y conversacional de Oscar Wilde, sin necesidad de system prompt.
- Escritura de narrativa y relatos con reducción medible de verborrea: -50,8% de slop general y -78,4% en relatos según los benchmarks del autor.
- Conversación multi-turno de salón, con 4/4 en chat de salón no visto.
- Transferencia de estilo (style transfer) hacia registros literarios victorianos, aunque el autor indica que no imita el "cosplay" teatral intenso.
- Capacidad de visión heredada del modelo base, ya que la torre de visión permanece 100% congelada; el autor advierte que rinde por debajo de VLMs de frontera en detalle visual fino.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Generación de contenido editorial con voz literaria: el adaptador produce prosa epigramática y aforística sin system prompt, adecuado para columnas de opinión, newsletters y textos de marca que busquen un tono ingenioso y conciso.
- Escritura creativa y relatos cortos: los benchmarks internos muestran una reducción del 78,4% de slop en relatos, lo que lo hace útil para borradores de ficción con estilo victoriano modernizado.
- Chat de personaje histórico: permite conversaciones con la voz de Oscar Wilde en aplicaciones educativas o de entretenimiento, con 4/4 en pruebas de chat de salón no visto.
- Reescritura y pulido de estilo: puede transformar textos planos o corporativos en prosa más incisiva, eliminando listas de viñetas y formulaciones burocráticas (0/6 en listas corporativas durante la fase C).
- Generación de respuestas ingeniosas para redes sociales: su tono aforístico encaja en publicaciones breves y comentario social, uno de los casos demostrados en la model card.
- Prototipado de asistentes conversacionales con personalidad definida: al no requerir system prompt, simplifica el despliegue de un asistente con voz propia en productos de chat.
- Análisis de imagen con matiz estilístico: al conservar la torre de visión, puede describir imágenes con un registro literario, aunque con menor precisión en detalle fino que un VLM especializado.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor y son evaluaciones internas, no suites estándar de la industria.

| Benchmark | Resultado |
|---|---|
| Wilde-40, craft | 19/20 frente a Base Mini zero-prompt |
| Wilde-40, voz Wilde | 20/20 frente a Base Mini zero-prompt |
| Chat de salón no visto | 4/4 |
| Reducción de slop general | -50,8% |
| Reducción de slop en relatos | -78,4% |
| EQ-Bench CW v3, validez | 100% |
| EQ-Bench CW v3, cortes | 0/32 |
| EQ-Bench CW v3, bucles de 6-gramas | 5/32 |
| Fakespot human pass no visto | 81,2% |
| Prueba de estrés de 2.000 palabras, cortes | 0/8 |
| Comparativa contra Base Mini con system prompt de Wilde, craft global | 7/12 a favor de Mimic-Wilde, con -44% de slop |
| Comparativa contra Base Mini con system prompt de Wilde, intensidad victoriana | 0/12 (1 empate) |
| NLL en held-out tras fase A | 2,1452 (desde 2,1608) |
| Deriva de CE en replay tras fase C | +0,0025 |

No se han publicado resultados en MMLU, HumanEval, GSM8K ni otras suites estándar en la información disponible.

## Requisitos de hardware

- El adaptador pesa 1,46 GB, pero requiere cargar el modelo base completo de 26,4B parámetros totales; la VRAM necesaria depende de la cuantización del base, no del adaptador.
- En precisión completa (BF16), el modelo base de 26,4B requiere aproximadamente 53 GB de VRAM solo para pesos, más overhead de activaciones y caché KV.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o múltiples GPU con paralelismo tensorial.
- En cuantización de 8 bits, la VRAM estimada ronda los 27-30 GB, viable en una A100 40 GB o en dos RTX 4090.
- En cuantización de 4 bits, podría caber en una RTX 4090 de 24 GB, pero el autor advierte explícitamente que la re-cuantización a 4 bits destruye más del 99,8% de los deltas de expertos enrutados, por lo que no se distribuye una versión GGUF de 4 bits y no se recomienda ese camino.
- Opciones de despliegue: PEFT con Transformers, vLLM o TGI para servir el modelo base con el adaptador cargado; llama.cpp y Ollama no son viables según las advertencias del autor sobre cuantización de MoE.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mimic-Wilde (LoRA) | 26,4B totales / 5,4B activos (base) | no disponible | Estilo Oscar Wilde sobre Inkling-2-Mini | Apache 2.0 | Hugging Face |
| Mimic-Twain (LoRA) | mismo base | no disponible | Estilo Mark Twain, edición íntegra, `attn+MLP` | Apache 2.0 | Hugging Face |
| Mimic-Human (LoRA) | mismo base | no disponible | Anti-slop cotidiano, solo `lm_head` | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (base) | 26,4B totales / 5,4B activos | no disponible | Modelo MoE generalista | no disponible | Hugging Face |

Las tres variantes Mimic comparten el mismo modelo base y licencia, y se diferencian en el tipo de edición (atención y MLP frente a solo `lm_head`) y en el objetivo estilístico. No se dispone de datos de benchmarks comparativos frente a otros adaptadores de estilo de terceros.

## Limitaciones y advertencias

- El adaptador solo soporta inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Riesgo de alucinación inherente al modelo base; el ajuste de estilo no mejora la veracidad factual.
- El autor reconoce que el modelo rinde peor que VLMs de frontera en detalle visual fino, pese a conservar la torre de visión.
- No imita la intensidad del "cosplay" victoriano teatral: obtiene 0/12 (1 empate) frente al base con system prompt en ese criterio.
- La cuantización a 4 bits destruye más del 99,8% de los deltas de expertos enrutados, lo que limita el despliegue en hardware de consumo y descarta GGUF de 4 bits.
- El corpus de entrenamiento es muy pequeño (230 filas más chat de salón), lo que puede reducir la diversidad estilística y aumentar el sobreajuste al registro de Wilde.
- Los benchmarks son internos y no han sido replicados de forma independiente; no hay resultados en suites estándar.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `Inkling-2-Mini`, que no se detalla en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Cold-ServeLabs/Mimic-Wilde-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Mimic-Human: https://huggingface.co/Cold-ServeLabs/Inkling-2-Mini-Mimic-Human-LoRA
- Mimic-Twain: https://huggingface.co/Cold-ServeLabs/Mimic-Twain-LoRA
- Metodología Mimic (RL-N03): https://coldservelabs.com/research/mimic-writing-finetuning
- Página de la familia Mimic: https://coldservelabs.com/mimic
- Ko-fi del autor: https://ko-fi.com/coldservelabs
