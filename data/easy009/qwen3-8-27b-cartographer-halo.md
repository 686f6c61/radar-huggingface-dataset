# Easy009/qwen3.8-27b-cartographer-halo

## Resumen

Easy009/qwen3.8-27b-cartographer-halo es un ajuste fino por supervisión (SFT) del modelo Qwen/Qwen3.8-27B, desarrollado por el usuario Easy009 (equipo liderado por @Esl007) para la competición White Circle Halo, en la pista `ft-hf`. El modelo parte de la arquitectura multimodal `Qwen3_5ForConditionalGeneration` del modelo base y se ha especializado en una tarea muy concreta: reparar errores en repositorios Python pequeños de varios ficheros mediante llamadas a herramientas, operando con el modo de razonamiento desactivado (thinking off).

El modelo se ha entrenado con Halo 1.3.1 mediante LoRA (r32, alpha 64) sobre todas las capas lineales de la torre de texto, con fusión posterior de los adaptadores en el modelo base y reincorporación de la torre de visión original. Cuenta con 27.781.427.952 parámetros totales y un repositorio de 55,6 GB en formato safetensors. Su relevancia radica en el salto de rendimiento reportado en el examen congelado de 200 repositorios: de 6,7 aciertos del modelo base (thinking off) a 149,0 aciertos de media en tres semillas.

La licencia es Apache 2.0 y se distribuye bajo la librería transformers. El modelo conserva las capacidades multimodales del base (pipeline image-text-to-text), aunque el entrenamiento se ha centrado exclusivamente en la reparación de código mediante tool calling.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, texto + visión) |
| Parámetros totales | 27.781.427.952 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (según el comando de servicio con `--max-model-len 131072`) |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del base Qwen3.8-27B: un transformer multimodal con torre de texto y torre de visión, más una cabeza MTP (multi-token prediction). El ajuste se realizó con Halo 1.3.1 mediante LoRA de rango 32 y alpha 64 aplicado a todas las capas lineales de la torre de texto, con tasa de aprendizaje 1e-4, scheduler coseno, 3 épocas, 8 filas por paso y semilla 7. El entrenamiento completo se ejecutó en una única GPU H200 en 83 minutos.

Los adaptadores LoRA se fusionaron en el modelo base con las herramientas propias de Halo (`merge_peft_adapters.py`) y después se reincorporó la torre de visión con `reattach_vision_tower.py`. La torre de visión y la cabeza MTP son las originales del base y no se entrenaron: la model card advierte que, al no haberse entrenado la cabeza MTP contra este tronco, el drafting MTP aceptaría menos tokens, aunque las salidas no se ven afectadas. El dataset de entrenamiento es Easy009/cartographer-halo-lessons, con 629 conversaciones de las que 551 se usaron tras aplicar el límite de 16.384 tokens; todas provienen de pasadas correctas en repositorios de entrenamiento y ninguna es un ítem del examen. El `chat_template.jinja` del repositorio es el del hub con un único cambio: `enable_thinking` por defecto a false.

## Capacidades

- Reparación de errores en repositorios Python pequeños de varios ficheros mediante llamadas a herramientas, con el modo de razonamiento desactivado.
- Tool calling / function calling: el servicio recomendado activa `--enable-auto-tool-choice` con el parser `qwen3_coder`.
- Razonamiento multi-paso orientado a la resolución de tareas de reparación de código.
- Capacidades multimodales heredadas del base (pipeline image-text-to-text), ya que la torre de visión se conserva intacta, aunque no se ha entrenado para esta tarea.
- Conversación multi-turno (etiqueta `conversational`).
- Generación de texto general, heredada del modelo base Qwen3.8-27B.
- Modo thinking configurable: el modelo está entrenado y evaluado con thinking off, y el template lo deja desactivado por defecto, pero puede activarse explícitamente.

## Casos de uso

- Reparación automática de bugs en repositorios Python pequeños: el modelo recibe un repositorio sintético con errores y aplica parches mediante tool calls, que es exactamente la tarea para la que se entrenó y donde reporta 149/200 aciertos en el examen congelado.
- Integración en pipelines de CI/CD: puede conectarse como agente que inspecciona fallos de tests y propone parches en un subconjunto restringido de Python, con el parser de tool calls de Qwen y el modo thinking off para reducir latencia.
- Agente de mantenimiento de código en entornos controlados: al operar con herramientas y contexto de hasta 131.072 tokens, puede manejar varios ficheros de un repositorio en una sola sesión.
- Asistente de depuración interactivo: en conversaciones multi-turno puede recibir trazas de error, inspeccionar ficheros con herramientas y aplicar correcciones iterativas.
- Evaluación comparativa de técnicas de post-entrenamiento: sirve como referencia reproducible (Halo 1.3.1, LoRA r32, dataset y semillas documentados) para investigar SFT con tool use.
- Base para experimentos de ajuste con visión: al conservar la torre de visión del base, puede reutilizarse como punto de partida para tareas image-text-to-text, aunque no se ha validado en ese dominio.
- Servicio con vLLM: el comando de la model card permite desplegarlo como endpoint compatible con la API de chat, con nombre servido `Qwen/Qwen3.8-27B` y `--language-model-only`.

## Benchmarks y rendimiento

Examen congelado de 200 repositorios, thinking off, 3 semillas:

| Modelo | Aciertos /200 (media) |
|---|---|
| Qwen3.8-27B, thinking off | 6,7 |
| Este modelo, thinking off | 149,0 |
| Qwen3.8-27B, thinking on (1 semilla) | 144 |

La model card indica que los resultados por tipo de tarea, el comando de evaluación y el método están en el writeup y en el repositorio de código. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 27.781 millones de parámetros en safetensors y un repositorio de 55,6 GB, la inferencia en precisión completa requiere del orden de 55 GB o más de memoria, sin contar caché KV.
- GPU recomendadas: H200 (usada para el entrenamiento); para servir con contexto de 131.072 tokens se necesita una GPU de gran memoria (A100 80 GB, H100 80 GB o H200).
- Cabe en GPU de consumo: no disponible; por tamaño, no es viable en GPU de consumo de 24 GB sin cuantización, y no se documentan cuantizaciones.
- Opciones de despliegue: vLLM, con el comando documentado (`vllm serve ... --language-model-only --enable-auto-tool-choice --tool-call-parser qwen3_coder --reasoning-parser qwen3 --max-model-len 131072`). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Ajustes de muestreo recomendados: temperature 0.7, top_p 0.8, top_k 20, presence_penalty 1.5, con `"chat_template_kwargs": {"enable_thinking": false}`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado en el examen (200 repos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3.8-27B Halo SFT) | 27,78 B | 131.072 | 149,0 (thinking off) | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (base) | no disponible | no disponible | 6,7 (thinking off) / 144 (thinking on, 1 semilla) | no disponible | Hugging Face |
| Otras alternativas de reparación de código | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El entrenamiento cubre una única familia de tareas: repositorios sintéticos en un subconjunto restringido de Python. No se ha probado en repositorios reales.
- Los repositorios con dos bugs son el tipo de tarea donde el modelo rinde peor, según la propia model card.
- El modelo está entrenado y evaluado con thinking off; su uso con thinking on no está validado más allá de una semilla del modelo base.
- La cabeza MTP no se entrenó contra este tronco, por lo que el drafting MTP aceptaría menos tokens; las salidas no se ven afectadas.
- La torre de visión se conserva sin entrenar: las capacidades image-text-to-text no están validadas para esta variante.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingüe específico.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.8-27B debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; se trata de un modelo muy reciente y sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Easy009/qwen3.8-27b-cartographer-halo
- Writeup: https://huggingface.co/spaces/Easy009/cartographer-halo
- Repositorio de Halo: https://github.com/whitecircle/halo
- Código y evaluación: https://github.com/Esl007/halo/tree/work
- Dataset de entrenamiento: https://huggingface.co/datasets/Easy009/cartographer-halo-lessons
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
