# Cold-ServeLabs/Mimic-Wilde-LoRA

## Resumen

Mimic-Wilde-LoRA es un adaptador PEFT (LoRA) desarrollado por Cold-Serve Labs, un laboratorio independiente de una sola persona, que se aplica sobre el modelo base `thinkingmachines/Inkling-2-Mini` para transferirle el estilo epigramático y la voz literaria de Oscar Wilde. Forma parte de la familia Mimic de adaptadores de escritura creativa, siendo la "Wave 3" junto a Mimic-Human y Mimic-Twain. El adaptador no requiere system prompt para activar el estilo: la voz wildeana queda incorporada de forma nativa en los pesos del adaptador.

El modelo base Inkling-2-Mini es un transformer MoE con 26,4B parámetros totales y 5,4B activos, con una arquitectura de triple bucle en las capas MoE. El adaptador LoRA modifica las capas de atención y MLP (r=32), manteniendo congelado el `lm_head` y el tower de visión. El entrenamiento se realizó en tres fases sobre un corpus de 230 filas de dominio público de Oscar Wilde más filas de conversación de salón, con un coste total de $0,00 gracias al Tinker Free Tier.

La relevancia de este adaptador radica en su enfoque metodológico: usa DPO on-policy con una pérdida anti-bucle (LN-DPO) para eliminar los bucles de repetición típicos de los fine-tunes de estilo, y documenta con transparencia sus límites (no compite en "cosplay victoriano intenso", solo en craft y voz). Es un caso de estudio útil sobre cómo evaluar adaptadores de estilo con métricas concretas de slop, bucles y validez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE con triple bucle (base: Inkling-2-Mini) |
| Parametros totales | 812.285.952 (adaptador LoRA); base: 26,4B |
| Parametros activos | 5,4B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (FP); no se distribuye GGUF del merge (ver limitaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA, 432 tensores, 1,46 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango 32 aplicado sobre las capas de atención y MLP del modelo base Inkling-2-Mini, un MoE de 26,4B parámetros totales con 5,4B activos y una arquitectura de triple bucle en las capas MoE. El `lm_head` permanece congelado y el tower de visión queda 100% congelado, por lo que la entrada de imagen funciona sin modificaciones. El adaptador consta de 432 tensores, sin NaN/Inf, con rho = 1.000, y pesa 1,46 GB.

El entrenamiento se estructuró en tres fases. La fase A fue un SFT multi-longitud de 36 pasos con lr=3.5e-5 y r=32 sobre atención y MLP, con `lm_head` congelado y un 35% de replay de cuatro dominios; redujo la NLL en held-out de 2,1608 a 2,1452, aunque aparecieron bucles en texto largo. La fase B fue un DPO on-policy anti-bucle (LN-DPO) de 24 pasos con beta=10 sobre 70 pares, que redujo los cutoffs de EQ-Bench CW v3 de 4/32 a 0/32 y los bucles de 4-gramas de 10/32 a 2/32. La fase C fue un DPO on-policy de salón-chat más replay de 14 pasos con beta=10 sobre 54 pares, que llevó las listas de viñetas corporativas a 0/6 mientras el drift de CE de replay se mantuvo en +0,0025. El corpus son 230 filas de dominio público de Oscar Wilde más filas de chat de salón, con *The Importance of Being Earnest*, *Lord Arthur Savile's Crime* y `Wilde-40` estrictamente reservados como held-out.

## Capacidades

- Generación de texto creativo con estilo epigramático y voz de Oscar Wilde, sin necesidad de system prompt.
- Conversación multi-turno con tono de salón y agudeza wildeana.
- Transferencia de estilo literario (style transfer) sobre el modelo base.
- Capacidad de visión heredada del modelo base (tower congelado), aunque el propio autor advierte que rinde peor que VLMs frontera en detalle visual fino.
- Razonamiento y generación de texto general heredados de Inkling-2-Mini, modulados por el adaptador.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Generación de contenido editorial con voz de autor: el adaptador produce prosa epigramática sin system prompt, útil para columnas de opinión, newsletters o textos de marca que requieran un tono literario y mordaz consistente.
- Chatbots de personaje literario: permite construir un interlocutor con la voz de Wilde para experiencias educativas, museos o apps de literatura, gracias a que el estilo es nativo y no requiere ingeniería de prompts.
- Asistencia a la escritura creativa: sugerencias de réplicas ingeniosas y aforismos para guionistas o novelistas que busquen un registro wildeano, con métricas documentadas de reducción de slop (-50,8% global, -78,4% en relatos).
- Generación de copy publicitario con tono ingenioso: el modelo evita listas de viñetas corporativas (0/6 en la fase C), lo que lo hace adecuado para textos de marca que huyen del formato corporativo estándar.
- Estudio de metodología de fine-tuning: sirve como referencia reproducible para investigar DPO anti-bucle y transferencia de estilo sobre MoE, dado que el autor documenta fases, hiperparámetros y métricas.
- Prototipado de agentes conversacionales con personalidad: al no necesitar system prompt, simplifica el despliegue de asistentes con voz definida en pipelines donde el prompt de sistema es costoso o inestable.
- Evaluación comparativa de adaptadores de estilo: útil para investigadores que quieran contrastar técnicas de LoRA sobre atención+MLP frente a ediciones solo de `lm_head` (como Mimic-Human).

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Wilde-40 (craft) | 19/20 frente a Base Mini zero-prompt |
| Wilde-40 (voz Wilde) | 20/20 frente a Base Mini zero-prompt |
| Chat de salón no visto | 4/4 |
| Reducción de slop global | -50,8% |
| Reducción de slop en relatos | -78,4% |
| EQ-Bench CW v3 (validez) | 100% válido |
| EQ-Bench CW v3 (cutoffs) | 0/32 |
| EQ-Bench CW v3 (bucles 6-gramas) | 5/32 |
| Fakespot human pass (no visto) | 81,2% |
| Test de estrés 2.000 palabras (cutoffs) | 0/8 |
| Craft global vs Base Mini con system prompt Wilde | 7/12 (con -44% menos slop) |
| Cosplay victoriano intenso vs Base Mini con system prompt | 0/12 (1 empate) |

## Requisitos de hardware

- El adaptador LoRA pesa 1,46 GB en safetensors, pero requiere cargar el modelo base completo Inkling-2-Mini (26,4B parámetros totales, 5,4B activos) para inferencia.
- VRAM estimada: no disponible en la información proporcionada; depende de la cuantización del modelo base, que no se detalla.
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no disponible; el tamaño del modelo base (26,4B totales) sugiere que requiere cuantización agresiva o GPUs de gama alta, pero no se aportan datos concretos.
- Opciones de despliegue: la librería declarada es PEFT; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.
- Nota: el autor indica explícitamente que no distribuye un merge GGUF en 4 bits porque la re-cuantización round-to-nearest destruye más del 99,8% de los deltas de los expertos enrutados pequeños del MoE.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mimic-Wilde-LoRA | 812M (adaptador); base 26,4B/5,4B activos | no disponible | Estilo Oscar Wilde, DPO anti-bucle | apache-2.0 | Hugging Face |
| Mimic-Human-LoRA | no disponible | no disponible | Edición solo `lm_head`, anti-slop cotidiano | no disponible | Hugging Face |
| Mimic-Twain-LoRA | no disponible | no disponible | Estilo Mark Twain íntegro, `attn+MLP` | no disponible | Hugging Face |

Los tres pertenecen a la misma familia Mimic de Cold-Serve Labs y comparten modelo base Inkling-2-Mini. No se dispone de datos de benchmarks cruzados entre ellos en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo declara soporte de inglés; no se garantiza calidad en otros idiomas.
- El autor reconoce que el modelo rinde peor que VLMs frontera en detalle visual fino, pese a heredar la visión del base.
- No logra "cosplay victoriano intenso": puntúa 0/12 frente al base con system prompt explícito de Wilde, por lo que no sirve para interpretaciones teatrales o de época exageradas.
- Riesgo de alucinación: no se documenta específicamente, pero es inherente a los modelos generativos; el corpus de entrenamiento es muy pequeño (230 filas más chat de salón).
- El adaptador no se distribuye como GGUF de 4 bits porque la re-cuantización destruye más del 99,8% de los deltas de los expertos enrutados del MoE; esto limita el despliegue en entornos de baja VRAM.
- La longitud de contexto no está documentada en la información disponible, lo que dificulta planificar usos con ventanas largas.
- Sesgos conocidos: no documentados en la información proporcionada; el estilo wildeano puede arrastrar sesgos de época y de clase propios del corpus original.
- Licencia apache-2.0 permite uso comercial, pero el modelo base Inkling-2-Mini puede tener condiciones propias que conviene verificar antes de producción.
- El autor es un laboratorio unipersonal; el soporte y la continuidad del proyecto no están garantizados.
- El README fue generado por el propio modelo, lo que exige verificar los datos citados contra las métricas de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Cold-ServeLabs/Mimic-Wilde-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Mimic-Human (hermano): https://huggingface.co/Cold-ServeLabs/Inkling-2-Mini-Mimic-Human-LoRA
- Mimic-Twain (hermano): https://huggingface.co/Cold-ServeLabs/Mimic-Twain-LoRA
- Metodología Mimic: https://coldservelabs.com/research/mimic-writing-finetuning
- Familia Mimic: https://coldservelabs.com/mimic
- Apoyo al autor: https://ko-fi.com/coldservelabs
