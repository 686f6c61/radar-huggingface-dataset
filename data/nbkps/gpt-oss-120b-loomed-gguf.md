# nbKPS/gpt-oss-120b-Loomed-GGUF

## Resumen

`gpt-oss-120b-Loomed-GGUF` es un fine-tune independiente de `openai/gpt-oss-120b` publicado por el usuario nbKPS (atribuido en la model card a Kith Precision Services) en formato GGUF nativo `MXFP4` dividido en dos shards. El modelo conserva la arquitectura MoE del original (116.829.156.672 parámetros totales según los metadatos del Hub) y añade tres adaptadores de atención de rango 8 fusionados en las capas 24–35, más un sidecar externo de bucle con compuerta (`loop-gated-16-20.gguf`) que repite las capas 16–19 dos o tres veces por token.

La propuesta técnica del autor es "pensar un poco más por token" sin reentrenar los expertos enrutados: 639 de los 687 tensores del release son byte-idénticos al `openai/gpt-oss-120b` original en conversión `Q8_0`, incluidos los 108 tensores de expertos `MXFP4`. El objetivo declarado son tareas de código en inglés, ingeniería de software, matemáticas/razonamiento, sistemas de IA/ML y uso agéntico con tool calling.

Es relevante porque demuestra una vía de personalización barata sobre un MoE grande (adaptadores LoRA fusionados en `F32` más un sidecar de bucle de 45,18 MiB) manteniendo la licencia Apache-2.0 y la compatibilidad con `llama.cpp` mediante un parche propio. El contexto de la arquitectura base es de 131K tokens, aunque las verificaciones del autor solo llegan a 32K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de `openai/gpt-oss-120b`) con sidecar de bucle con compuerta en capas 16–19 |
| Parametros totales | 116.829.156.672 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 131K en la arquitectura base; verificado por el autor hasta 32K |
| Tipos de cuantizacion | GGUF nativo `MXFP4` (expertos), adaptadores fusionados en `F32`; KV cache `TQ4` en la receta de servicio Annul v6 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards: 46,56 GiB + 13,34 GiB; copia fusionada opcional de 59,91 GiB) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-120b` y mantiene intactos los 108 tensores de expertos enrutados (`gate_exps`, `up_exps`, `down_exps` en 36 capas), embeddings, cabeza de salida, routers, normas, sesgos, attention sinks y todos los pesos de atención de las capas 0–23. Los 48 tensores modificados corresponden a tres adaptadores de rango 8 fusionados en las capas 24–35: un adaptador de razonamiento y código (capas 32–35, `attn_output`, 4 tensores, entrenado con 62 prompts), un adaptador de alineación de registro (capas 24–31, `attn_output`, 8 tensores, destilado sobre 4.525 secuencias depuradas) y un adaptador de sistemas de IA/ML (capas 24–35, `attn_q`, `attn_k`, `attn_v`, 36 tensores, 498 filas de Q&A sobre kernels de GPU, motores de servicio, cuantización, PEFT/destilación y RAG), fusionado a precisión `F32` exacta.

La innovación principal es el sidecar `loop-gated-16-20.gguf` (45,18 MiB, 52 tensores en las capas 16–19), entrenado con 142 turnos multi-nivel de razonamiento, código y trabajo agéntico (44 altos, 67 medios, 31 bajos) destilados de un derivado Apache-2.0 de `thinkingmachines/Inkling-2-Small` (MoE de 327B). El sidecar ejecuta las capas 16–19 dos o tres veces por token de forma condicionada por compuerta (`--passes 3` por defecto, `--passes 2` para rendimiento). El autor declara una auditoría de solapamiento cero entre los 5.227 ejemplos de entrenamiento y su suite de evaluación de 904 preguntas, y no se realizó ablación de rechazos ni "uncensoring": 5/5 prompts de daño severo fueron rechazados y 3/3 benignos respondidos correctamente. La plantilla de chat Harmony modificada separa mensajes `system` y `developer`, preserva instrucciones intermedias y renderiza salidas de herramientas sin doble escape de JSON.

## Capacidades

- Generación de texto en inglés con foco en razonamiento estructurado y formateo conciso.
- Programación e ingeniería de software: adaptador específico en capas 32–35 entrenado con prompts de código y razonamiento.
- Matemáticas y razonamiento multi-paso, reforzado por el bucle con compuerta de las capas 16–19.
- Tool calling y function calling con esquemas JSON estándar; la plantilla renderiza salidas de herramientas en crudo.
- Flujos agénticos y razonamiento multi-paso, con 142 turnos de entrenamiento específicamente agénticos en el sidecar.
- Sistemas de IA/ML: kernels de GPU, motores de servicio, cuantización, PEFT/destilación y RAG (adaptador dedicado en `attn_q/k/v`).
- Identidad configurable por petición mediante `chat_template_kwargs.model_identity`; por defecto el modelo se presenta como ChatGPT.
- Etiquetas think heredadas de la plantilla Harmony del modelo base.
- Sin capacidades de visión ni audio: el modelo es solo texto.

## Casos de uso

- Asistente de programación en local: el modelo conserva los expertos `MXFP4` originales y añade un adaptador de código, por lo que puede usarse con `llama.cpp` como copiloto de autocompletado y refactorización en inglés con un coste de VRAM de ~60 GiB.
- Agente de tool calling en pipelines internos: la plantilla Harmony corregida renderiza salidas de herramientas sin doble escape y usa esquemas JSON estándar, lo que reduce errores de parseo en orquestadores de agentes.
- Razonamiento matemático con presupuesto de cómputo ajustable: el sidecar permite elegir `--passes 3` (más profundidad) o `--passes 2` (más throughput) sin cambiar de pesos.
- Consultoría técnica sobre sistemas de IA/ML: el adaptador de capas 24–35 está entrenado con 498 filas sobre kernels de GPU, motores de servicio, cuantización y RAG, adecuado para preguntas técnicas internas.
- Servicio concurrente de contexto largo: la receta Annul v6 con KV cache `TQ4` y `28 × 128K` permite atender múltiples sesiones de hasta 128K tokens con ~128 GiB de memoria unificada.
- Evaluación comparativa de técnicas de bucle: al ser un derivado con diff verificable (639/687 tensores idénticos), sirve como banco de pruebas reproducible para medir el efecto del bucle con compuerta frente al modelo base.
- Despliegue en infraestructura con memoria unificada (Apple Silicon de gama alta o nodos con 64–128 GiB): el formato GGUF y el parche para `llama.cpp` b13042 simplifican la integración sin necesidad de LoRA en tiempo de ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una suite de evaluación propia de 904 preguntas y pruebas de seguridad (5/5 rechazos en prompts de daño severo, 3/3 respuestas limpias en benignos), pero no reporta puntuaciones de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM o memoria unificada: ~64 GiB mínimo para cargar los shards de 59,91 GiB; ~128 GiB de memoria unificada recomendados para servicio concurrente `28 × 128K` con KV cache `TQ4` en Annul v6.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, encajan A100 80GB, H100 80GB o configuraciones multi-GPU.
- GPU de consumo: no cabe en GPUs consumer de 24 GiB (RTX 4090) ni en 48 GiB; requeriría memoria unificada de gama alta (por ejemplo, estaciones Apple Silicon de 128 GiB) o descarga parcial a CPU.
- Opciones de despliegue: `llama.cpp` con el parche `patches/gpt-oss-pad-loop-b13042.patch` (tag b13042) para soporte `--loop-sidecar` multi-paso; la model card menciona además la receta de servicio Annul v6. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor indica que `--passes 2` se usa como modo de mayor throughput frente a `--passes 3` por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `nbKPS/gpt-oss-120b-Loomed-GGUF` | 116.829.156.672 | 131K (verificado 32K) | Apache-2.0 | GGUF MXFP4 | Fine-tune con adaptadores y sidecar de bucle |
| `openai/gpt-oss-120b` | ~117B (MoE) | 131K | Apache-2.0 | safetensors / GGUF | Modelo base oficial de OpenAI |
| `thinkingmachines/Inkling-2-Small` | 327B (MoE) | no disponible | Apache-2.0 (derivado citado) | no disponible | Fuente de destilación del sidecar de bucle |
| Otros MoE abiertos de ~100B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Solo inglés: el campo `language` del Hub y la model card declaran únicamente `en`.
- Solo texto: sin visión ni audio.
- Contexto verificado limitado a 32K; el uso de la ventana completa de 131K depende de la receta de servicio Annul v6 y no está validado por el autor.
- El modelo se presenta por defecto como ChatGPT; es necesario configurar `model_identity` para evitar confusión de identidad en producción.
- Es un derivado independiente no avalado por OpenAI; la model card lo indica explícitamente.
- Requiere un parche específico de `llama.cpp` (tag b13042) para el sidecar de bucle; sin él, el modelo funciona como el base sin el efecto de bucle.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados ni evaluación de fidelidad factual.
- Los adaptadores se entrenaron con conjuntos pequeños (62, 4.525, 498 y 142 ejemplos); el sobreajuste a esos dominios concretos no está medido.
- Licencia Apache-2.0 permite uso comercial, pero el parche de `llama.cpp` se distribuye bajo MIT y debe cumplirse también esa licencia.
- Tamaño de repo de 128,7 GB: la descarga y el almacenamiento son costosos; se recomienda usar los shards en lugar de la copia fusionada.

## Enlaces

- Hugging Face: https://huggingface.co/nbKPS/gpt-oss-120b-Loomed-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Fuente citada del sidecar: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Parche para `llama.cpp` incluido en el repo: `patches/gpt-oss-pad-loop-b13042.patch` (tag b13042, licencia MIT)
