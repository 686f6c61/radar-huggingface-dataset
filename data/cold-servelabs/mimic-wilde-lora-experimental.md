# Cold-ServeLabs/Mimic-Wilde-LoRA-experimental

## Resumen

Mimic-Wilde es un adaptador LoRA experimental publicado por Cold-Serve Labs, un laboratorio independiente de una sola persona, sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su objetivo es transferir el estilo epigramático y la voz de Oscar Wilde al modelo base, de modo que este escriba con ingenio y concisión sin necesidad de un system prompt que lo fuerce. Forma parte de la familia Mimic, junto a Mimic-Human y Mimic-Twain, y se presenta como la "Wave 3" de esa línea de ajuste fino orientada a escritura creativa.

El adaptador se distribuye como un PEFT LoRA de 1,46 GB con 432 tensores y se ha entrenado en tres fases que combinan SFT y DPO sobre el modelo en política. El modelo base es un MoE de 26,4B parámetros totales con 5,4B activos, aunque el repositorio declara 812.285.952 parámetros en safetensors, lo que corresponde al conjunto de pesos del adaptador y no al modelo completo.

La relevancia del proyecto es doble: por un lado demuestra un flujo de ajuste de estilo con presupuesto cero usando la capa gratuita de Tinker; por otro, documenta con detalle los problemas típicos de este tipo de entrenamiento (bucles en generación larga, deriva de cross-entropy, pérdida de información al re-cuantizar) y las decisiones tomadas para mitigarlos. La licencia Apache 2.0 y la publicación abierta de pesos y notas lo hacen útil como referencia metodológica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer MoE con 3 bucles; el modelo base es un MoE de 26,4B totales y 5,4B activos |
| Parametros totales | 812.285.952 (pesos del adaptador en safetensors); el modelo base declara 26,4B totales |
| Parametros activos | 5,4B en el modelo base (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el autor advierte explícitamente contra el merge en GGUF de 4 bits por la pérdida de deltas en los expertos enrutados |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT); el repositorio incluye también etiqueta gguf, aunque el autor desaconseja el merge cuantizado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini`, descrito en la model card como un MoE de 3 bucles con 26,4B parámetros totales y 5,4B activos. El LoRA tiene rango r=32 sobre las capas de atención y MLP, con el `lm_head` congelado. El entrenamiento se organizó en tres fases. La fase A fue un SFT multi-longitud de 36 pasos con lr=3,5e-5, mezclando un 35% de replay de cuatro dominios; redujo la NLL en held-out de 2,1608 a 2,1452, aunque introdujo bucles en generación larga.

La fase B aplicó un DPO en política anti-bucle (LN-DPO) con beta=10 sobre 70 pares durante 24 pasos: los cortes en EQ-Bench CW v3 bajaron de 4/32 a 0/32 y los bucles de 4-gramas de 10/32 a 2/32. La fase C fue un LN-DPO de salón-chat más replay, con beta=10 y 54 pares en 14 pasos, que eliminó por completo las listas de viñetas corporativas (0/6) manteniendo una deriva de cross-entropy de replay de +0,0025. El corpus consta de 230 filas de dominio público de Oscar Wilde más filas de conversación de salón, con `The Importance of Being Earnest`, `Lord Arthur Savile's Crime` y el conjunto Wilde-40 estrictamente reservados para evaluación. La torre de visión del modelo base permaneció congelada al 100%.

## Capacidades

- Generación de texto con estilo epigramático y voz de Oscar Wilde de forma nativa, sin system prompt.
- Escritura creativa: relatos, sátira, comentario social y conversación de salón.
- Conversación multi-turno con tono ingenioso y conciso.
- Entrada de imagen disponible gracias a la torre de visión congelada del modelo base, aunque el autor reconoce que rinde por debajo de VLMs de frontera en detalle visual fino.
- Mitigación integrada de bucles en generación larga, validada hasta 2.000 palabras en el stress test.
- Reducción de "slop" corporativo: ausencia de listas de viñetas y de fórmulas de plantilla en las pruebas del autor.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de razonamiento explícito ni etiquetas think.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Generación de copy y textos de marca con voz literaria: el adaptador produce prosa epigramática sin necesidad de instrucciones de estilo, útil para campañas que buscan un tono ingenioso y reconocible.
- Escritura creativa asistida: relatos cortos y sátira con control de bucles gracias al DPO anti-bucle, adecuado para borradores largos de hasta 2.000 palabras según el stress test del autor.
- Comentario social y columnas de opinión: el modelo responde a preguntas de actualidad con un registro aforístico, como demuestra el ejemplo de la model card sobre nombres de startups.
- Chatbot de personaje histórico: conversación multi-turno con la voz de Wilde para experiencias educativas o de entretenimiento, sin system prompt adicional.
- Filtrado y reescritura de estilo en pipelines editoriales: reescribir textos planos hacia un registro literario conciso, con la ventaja de que el adaptador es pequeño (1,46 GB) y se puede cargar junto al base.
- Investigación sobre ajuste de estilo con DPO: el repositorio documenta hiperparámetros, curvas de NLL y métricas de bucle, lo que lo convierte en un caso de estudio reproducible para experimentos de alineación estilística.
- Prototipado de bajo coste: al haberse entrenado en la capa gratuita de Tinker, sirve como plantilla para equipos que quieran validar un flujo SFT+DPO sin presupuesto de GPU.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Wilde-40, craft | 19/20 frente a Base Mini sin prompt |
| Wilde-40, voz Wilde | 20/20 frente a Base Mini sin prompt |
| Chat de salón no visto | 4/4 |
| Reducción de slop global | -50,8% |
| Reducción de slop en relatos | -78,4% |
| EQ-Bench CW v3, validez | 100% |
| EQ-Bench CW v3, cortes | 0/32 |
| EQ-Bench CW v3, bucles de 6-gramas | 5/32 |
| Fakespot, pasa humano no visto | 81,2% |
| Stress test de 2.000 palabras, cortes | 0/8 |
| Comparativa con Base Mini con system prompt de Wilde, craft global | 7/12 a favor de Mimic-Wilde, con -44% de slop |
| Comparativa con Base Mini con system prompt de Wilde, intensidad victoriana | 0/12 (1 empate) |

## Requisitos de hardware

- El adaptador pesa 1,46 GB en safetensors; el requisito real de VRAM lo determina el modelo base de 26,4B totales, no el LoRA.
- Para el modelo base completo en precisión de 16 bits se necesitan del orden de 50-55 GB de VRAM, lo que exige A100 80 GB, H100 o varias GPU.
- En cuantización de 4 bits el base podría caber en una RTX 4090 de 24 GB, pero el autor advierte que el merge cuantizado destruye más del 99,8% de los deltas de los expertos enrutados, por lo que desaconseja esa vía para este adaptador concreto.
- Opciones de despliegue: PEFT sobre el base con vLLM o TGI si se sirve el base sin cuantizar; llama.cpp u Ollama solo tendrían sentido con un merge cuantizado, que el autor desaconseja.
- No se publican datos de latencia ni throughput.
- El adaptador se entrenó en la capa gratuita de Tinker, lo que sugiere que el coste de entrenamiento fue nulo, pero no se documenta el coste de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mimic-Wilde (LoRA) | 812M en adaptador; base de 26,4B totales y 5,4B activos | no disponible | Estilo Oscar Wilde vía SFT + DPO | apache-2.0 | Hugging Face, 121 descargas |
| Mimic-Human (LoRA) | no disponible | no disponible | Anti-slop cotidiano, solo `lm_head` | no disponible | Hugging Face |
| Mimic-Twain (LoRA) | no disponible | no disponible | Estilo Mark Twain íntegro, `attn+MLP` | no disponible | Hugging Face |
| Inkling-2-Mini (base) | 26,4B totales, 5,4B activos | no disponible | Modelo generalista MoE | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- El propio autor reconoce que el modelo pierde frente a VLMs de frontera en detalle visual fino, pese a aceptar imágenes.
- No reproduce "cosplay victoriano" intenso: en la comparativa con el base y system prompt explícito saca 0/12 en intensidad teatral, por lo que no sirve para interpretaciones exageradas del personaje.
- El merge en GGUF de 4 bits destruye más del 99,8% de los deltas de los expertos enrutados según el autor, lo que limita el despliegue en hardware de consumo.
- Riesgo de alucinación no cuantificado; no se publican evaluaciones de veracidad factual.
- Sesgos de estilo: el entrenamiento con 230 filas de Wilde y conversación de salón puede arrastrar sesgos de época y de registro.
- El adaptador tiene 121 descargas y 0 likes, con creación en diciembre de 2026; es un artefacto experimental sin validación independiente.
- La model card está escrita por el propio modelo, lo que introduce un sesgo de autopromoción en la presentación de resultados.
- No se documenta soporte de tool calling ni de agentes, lo que descarta su uso en pipelines que dependan de function calling.

## Enlaces

- Hugging Face: https://huggingface.co/Cold-ServeLabs/Mimic-Wilde-LoRA-experimental
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Mimic-Human: https://huggingface.co/Cold-ServeLabs/Inkling-2-Mini-Mimic-Human-LoRA
- Mimic-Twain: https://huggingface.co/Cold-ServeLabs/Mimic-Twain-LoRA
- Metodología Mimic (RL-N03): https://coldservelabs.com/research/mimic-writing-finetuning
- Página de la familia Mimic: https://coldservelabs.com/mimic
- Apoyo al autor: https://ko-fi.com/coldservelabs
