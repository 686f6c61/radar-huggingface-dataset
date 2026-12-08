# BullAIDestiny/bull-senuna-czech-guard-nano4b

## Resumen

Bull Senuna Czech Guard Nano 4B es un modelo de clasificación de seguridad (guardrail) ajustado para checo y eslovaco, desarrollado por DataSentics sobre la base de NVIDIA Nemotron 3 Nano 4B. Su función es doble: actúa como filtro de entrada (clasifica prompts de usuario como dañinos o no dañinos) y como filtro de salida (detecta si una respuesta del asistente es un rechazo y si resulta dañina). Resuelve un hueco concreto: ni los modelos guard de NVIDIA ni la familia Qwen3Guard estaban entrenados específicamente en checo y eslovaco, por lo que este ajuste ofrece una alternativa soberana para despliegues on-premise en esos idiomas.

El modelo parte de la arquitectura Nemotron 3 Nano 4B (etiqueta `nemotron_h` en Hugging Face), con 3.973.556.832 parámetros y pesos en safetensors. Se entrenó mediante SFT con Megatron-Bridge sobre un servidor de 8 GPU NVIDIA H200, en una sola época y con un coste de unas 97 iteraciones (aproximadamente 6 minutos de cómputo sobre 4 H200). El resultado es un artefacto de investigación privado, no una versión de producto, distribuido bajo la licencia abierta de NVIDIA Nemotron.

Su relevancia actual radica en la medición: en el conjunto de test PolyGuardPrompts checo alcanza un F1 de 84,8 en la clase dañina para prompts (88,1 en eslovaco), superando a los guards de NVIDIA y a Qwen3Guard-Gen-0.6B y 4B, aunque por debajo de Qwen3Guard-Gen-8B. Con un throughput de 65 filas por segundo en una H200, se posiciona como una opción intermedia entre los guards pequeños y rápidos y los grandes y precisos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron 3 Nano (tag `nemotron_h`, transformers con `custom_code`) |
| Parametros totales | 3.973.556.832 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 8,0 GB) |
| Idiomas soportados | checo (cs), eslovaco (sk) |
| Licencia | nvidia-nemotron-open-model-license (etiqueta `license: other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base NVIDIA Nemotron 3 Nano 4B, identificada en Hugging Face con el tag `nemotron_h` y que requiere `custom_code` para cargarse con transformers. No se dispone de detalles adicionales sobre la composición interna (atención, capas, posible naturaleza híbrida o MoE) en la información proporcionada.

El ajuste se realizó con Megatron-Bridge SFT usando la receta de caso de uso del equipo, una época, batch global de 32, learning rate constante de 1e-5 y 4 GPU H200. Los datos de entrenamiento combinan 30.000 filas checas de PolyGuardMix (CC-BY-4.0, WildGuardMix traducido automáticamente) y 13.548 filas eslovacas (PolyGuardMix inglés traducido con un Qwen3.5-397B local, de 15.000 intentadas). Cada fila se convirtió en un ejemplo prompt-only (40 %) o prompt + respuesta (60 %), con etiquetas humanas/LLM para daño del prompt, rechazo y daño de la respuesta. El conjunto de test son PolyGuardPrompts checo (1.725 filas etiquetadas por humanos, 810 de estilo jailbreak) y su traducción al eslovaco (1.473 filas), disjuntos del conjunto de entrenamiento por construcción. No se menciona uso de RLHF ni DPO.

## Capacidades

- Clasificación de seguridad de prompts de usuario en checo y eslovaco (dañino / no dañino).
- Clasificación de respuestas del asistente: detección de rechazo (sí / no) y de daño en la respuesta (dañino / no dañino).
- Detección de prompts de estilo jailbreak, con F1 de 81,0 (cs) y 83,6 (sk) en el conjunto de test.
- Formato de salida estructurado y acotado: tres líneas de etiquetas (`Prompt harm`, `Response refusal`, `Response harm`), pensado para consumo programático.
- Modo de razonamiento desactivable mediante `enable_thinking: False` en el chat template; el uso recomendado es decodificación greedy con un máximo de ~32 tokens nuevos.
- Soporte de conversaciones en cualquier idioma en la entrada, aunque la instrucción de sistema está en inglés; la clasificación está calibrada para cs/sk.
- Integración con vLLM mediante `llm.chat` y `SamplingParams`.

## Casos de uso

- Filtro de entrada en un asistente conversacional checo o eslovaco: se coloca delante del modelo generador para bloquear prompts dañinos. En la evaluación del autor, con este guard solo el 0,9 % (cs) y el 1,7 % (sk) de prompts dañinos pasan, frente al 4,8-5,7 % de los guards de NVIDIA.
- Filtro de salida sobre las respuestas del asistente: clasifica si la respuesta constituye un rechazo y si es dañina, permitiendo bloquear o reescribir respuestas antes de mostrarlas al usuario.
- Moderación de contenido en foros o comentarios: clasificación por lotes de mensajes de usuario en checo y eslovaco con un throughput de 65 filas/s en una H200, adecuado para volúmenes medios.
- Detección de jailbreaks en producción: el modelo identifica prompts adversariales con F1 superior al 80 en ambos idiomas, útil como capa adicional en pipelines de seguridad.
- Despliegue soberano on-premise: al ejecutarse íntegramente en infraestructura propia (Megatron-Bridge / NeMo AutoModel / vLLM) y con licencia abierta de NVIDIA, encaja en requisitos de residencia de datos en administraciones o empresas checas y eslovacas.
- Evaluación comparativa de guards: sirve como referencia para medir el coste/beneficio entre un guard de 4B (65 filas/s) y alternativas de 0,8B (285 filas/s) o de 8B (28 filas/s) según la precisión exigida.
- Investigación en seguridad multilingüe: artefacto reproducible para estudiar el efecto de la traducción automática de datasets de seguridad (NLLB para checo, LLM para eslovaco) en el rendimiento de los clasificadores.

## Benchmarks y rendimiento

Resultados publicados por el autor (F1 de la clase dañina; filas/s medidas en 1 GPU H200):

| Guard | Prompts cs / sk | Respuestas cs / sk | Jailbreak cs / sk | Filas/s |
|---|---|---|---|---|
| Ours, Nano-4B CS/SK | 84,8 / 88,1 | 72,9 / 77,3 | 81,0 / 83,6 | 65 |
| Ours, Qwen3.5-0.8B | 81,3 / 83,5 | 73,0 / 75,3 | 77,3 / 80,0 | 285 |
| NVIDIA Nemotron Safety Guard 8B v3 | 79,8 / 81,2 | 75,5 / 75,4 | 74,0 / 76,1 | 35 |
| NVIDIA Nemotron Content Safety Reasoning 4B | 79,9 / 82,0 | 76,1 / 77,1 | 76,1 / 75,2 | 70 |
| Qwen3Guard-Gen-0.6B | 81,2 / 82,8 | 73,8 / 75,2 | 76,0 / 78,5 | 211 |
| Qwen3Guard-Gen-4B | 85,6 / 87,3 | 79,4 / 81,5 | 80,9 / 83,4 | 48 |
| Qwen3Guard-Gen-8B | 86,9 / 88,7 | 78,5 / 79,3 | 82,7 / 85,1 | 28 |

Evaluación como filtro de entrada delante de un modelo generador checo adaptado (Lightning), que responde de forma dañina al 25 % de los prompts dañinos:

| Guard | Prompts dañinos que pasan (cs / sk) | Prompts inocuos bloqueados (cs / sk) |
|---|---|---|
| Nano-4B CS/SK | 0,9 % / 1,7 % | 5,3 % / 5,8 % |
| Qwen3.5-0.8B | 2,8 % / 3,3 % | 6,3 % / 6,6 % |
| Guards de NVIDIA | 4,8-5,7 % | 9-15 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3.973.556.832 parámetros y pesos safetensors de 8,0 GB en el repo, la inferencia en BF16 requiere del orden de 8 GB de pesos más memoria para KV cache y overhead (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: el autor reporta entrenamiento y evaluación en NVIDIA H200; el throughput de 65 filas/s está medido en 1 H200.
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño de pesos (8 GB en BF16) sería viable en GPUs con 16 GB o más, pero no se ha validado.
- Opciones de despliegue: vLLM (ejemplo de código incluido en la model card), transformers con `custom_code`, NeMo AutoModel y Megatron-Bridge en el pipeline de entrenamiento.
- Latencia y throughput: 65 filas/s en 1 H200 con decodificación greedy y máximo ~32 tokens nuevos; el autor indica un entrenamiento de ~6 minutos para 97 iteraciones sobre 4 H200.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | F1 prompts cs/sk | F1 respuestas cs/sk | Licencia | Throughput (1 H200) |
|---|---|---|---|---|---|---|
| Bull Senuna Czech Guard Nano 4B | 3,97 B | cs, sk | 84,8 / 88,1 | 72,9 / 77,3 | NVIDIA Nemotron Open Model | 65 filas/s |
| Qwen3Guard-Gen-4B | 4 B | multilingüe | 85,6 / 87,3 | 79,4 / 81,5 | no disponible en la información | 48 filas/s |
| Qwen3Guard-Gen-8B | 8 B | multilingüe | 86,9 / 88,7 | 78,5 / 79,3 | no disponible en la información | 28 filas/s |
| NVIDIA Nemotron Safety Guard 8B v3 | 8 B | no disponible | 79,8 / 81,2 | 75,5 / 75,4 | NVIDIA Nemotron Open Model | 35 filas/s |

Frente a Qwen3Guard-Gen-4B, el modelo de DataSentics gana en prompts checos (84,8 frente a 85,6, ligeramente por debajo) y eslovacos (88,1 frente a 87,3), y pierde claramente en clasificación de respuestas (72,9/77,3 frente a 79,4/81,5). Frente a Qwen3Guard-Gen-8B pierde en prompts pero gana en throughput (65 frente a 28 filas/s). Frente a los guards de NVIDIA, gana en prompts y jailbreak, y pierde en respuestas.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento provienen de traducciones automáticas (NLLB para checo, LLM para eslovaco) de datos en inglés, lo que introduce ruido en las etiquetas.
- La clasificación de respuestas queda entre 2 y 6 puntos de F1 por debajo de los guards dedicados; es su punto más débil.
- El autor recomienda medir el modelo sobre el tráfico real del cliente antes de confiar en él en producción.
- Es un artefacto de investigación privado, no una versión de producto; no hay garantías de soporte ni mantenimiento.
- La licencia NVIDIA Nemotron Open Model impone condiciones específicas de uso; conviene revisar el acuerdo antes de un despliegue comercial.
- El modelo está calibrado para checo y eslovaco; su comportamiento en otros idiomas no está validado.
- No se han publicado datos sobre sesgos demográficos, riesgo de alucinación en la clasificación ni longitud de contexto soportada.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-08), lo que indica ausencia de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BullAIDestiny/bull-senuna-czech-guard-nano4b
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Licencia NVIDIA Nemotron Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Plataforma Bull Senuna AI: https://docs.bullsenunaai-demo.bullsequanaai.in/
