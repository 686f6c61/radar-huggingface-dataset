# kamikaze-san/gemma4-26b-a4b-halo-screen-agent-lora

## Resumen

`kamikaze-san/gemma4-26b-a4b-halo-screen-agent-lora` es un adaptador LoRA para el modelo multimodal `google/gemma-4-26B-A4B-it`, post-entrenado con GRPO on-policy dentro de la competicion de post-entrenamiento Halo (White Circle), en la pista `ft-gemma`. Su proposito es convertir el modelo base en un agente de navegador que opera exclusivamente a partir de capturas de pantalla: en cada turno recibe una imagen de la pagina, la tarea original y el historial de sus acciones previas, y responde con una unica accion de navegador en formato JSON (`click`, `scroll`, `keyboard_type`, `keyboard_press`, `goto`, `send_msg_to_user`).

El checkpoint publicado corresponde al paso 50 de una ejecucion que se detuvo en el paso 58 por un fallo de servidor. El adaptador se aplica sobre las proyecciones de self-attention y MLP del bloque de lenguaje, con rango 16 y alpha 32, y se sirve como modulo LoRA (no fusionado) sobre el modelo base en vLLM. La relevancia practica reside en que demuestra una mejora medible en tareas de navegacion web real con un adaptador de bajo rango, reduciendo acciones invalidas y episodios que agotan el limite de turnos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Gemma 4 (image-text-to-text); rango 16, alpha 32, aplicado a proyecciones de self-attention y MLP del bloque de lenguaje |
| Parametros totales | No disponible (depende del modelo base `google/gemma-4-26B-A4B-it`; el adaptador es de bajo rango) |
| Parametros activos | No disponible (el nombre del modelo base sugiere arquitectura MoE con ~4B activos, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se recomienda servir el adaptador como LoRA sobre el base en bf16, sin fusionar) |
| Idiomas soportados | No disponible (heredados del modelo base) |
| Licencia | Gemma (la del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-4-26B-A4B-it`, un modelo multimodal de tipo image-text-to-text. La lineage descrita por el autor es: primero un LoRA attention-only con GRPO durante 685 pasos en Hugging Face Jobs, despues 52 pasos adicionales attention-only, y finalmente esta ejecucion con LoRA r=16 y alpha=32 sobre las proyecciones de self-attention y MLP del bloque de lenguaje, durante 50 pasos. El entrenamiento combino estados de pagina grabados y reproducidos (acciones humanas mas recompensas de progreso de page-graph capturadas con Firecrawl) con sitios sandbox en vivo. La ejecucion se detuvo en el paso 58 por un crash de servidor, por lo que el paso 50 es el ultimo checkpoint guardado.

El metodo de optimizacion es GRPO on-policy con Halo (White Circle). El modo de razonamiento (thinking) esta desactivado: el modelo emite directamente la accion JSON. La entrada es exclusivamente visual (una captura por turno), sin acceso al DOM.

## Capacidades

- Generacion de acciones de navegador en JSON a partir de una captura de pantalla por turno.
- Acciones soportadas: `click`, `scroll`, `keyboard_type`, `keyboard_press`, `goto` y `send_msg_to_user`.
- Razonamiento multi-paso dentro de un episodio de hasta 30 turnos, con historial de acciones propias.
- Uso de busqueda web (Tavily) en la evaluacion descrita, aunque la capacidad es del entorno de agente, no del adaptador en si.
- Comprension de imagen (screenshot) heredada del modelo base multimodal.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling generico: no disponible; la unica interfaz documentada es el esquema JSON de acciones de navegador.
- Modo thinking: desactivado explicitamente.

## Casos de uso

- Automatizacion de tareas web repetitivas: el agente recibe una captura de la pagina y ejecuta clics, scroll y escritura para completar formularios o flujos de compra, sin necesidad de parsear el DOM.
- Evaluacion de agentes de navegador en benchmarks: sirve como brazo experimental en tareas de WebGym, WebVoyager y Online-Mind2Web, donde el autor reporta mejoras frente al base.
- Rellenado de formularios y busquedas en sitios sin API: el modelo puede encadenar `goto`, `keyboard_type` y `keyboard_press` a partir de la imagen renderizada, util en entornos legacy o con DOM ofuscado.
- Agentes de computer-use en sandbox: al operar solo con pixeles, es adecuado para entornos aislados donde no se quiere exponer la estructura interna de la pagina.
- Investigacion en post-entrenamiento con RL: el adaptador y el dataset `halo-screen-steps-v8` sirven como referencia reproducible de GRPO on-policy con LoRA de bajo rango sobre un modelo multimodal.
- Prototipado de asistentes que informan al usuario: la accion `send_msg_to_user` permite interrumpir el flujo y pedir confirmacion o aclaraciones durante una tarea larga.
- Reduccion de acciones invalidas en pipelines de agentes: segun el autor, el adaptador baja de 2,9 a 0 acciones invalidas por episodio, lo que lo hace util como capa de accion en entornos productivos con validacion estricta.

## Benchmarks y rendimiento

Evaluacion en navegador en vivo, 30 turnos, con busqueda Tavily, sobre 174 tareas de WebGym test, WebVoyager y Online-Mind2Web (solo tareas donde ningun brazo fue bloqueado):

| Metrica | Base | Adaptador | n |
|---|---|---|---|
| Exito (juez Muse Ember 1.1, 3 votos) | 46,4 % | 50,4 % | 125 |
| Exito (juez GLM Flash) | 47,1 % | 54,9 % | 102 |
| Acciones invalidas por episodio | 2,9 | 0 | no disponible |
| Episodios que agotan el limite de 30 turnos | 56 de 180 | 23 de 180 | 180 |
| Episodios con CAPTCHA de Google (con pagina de busqueda Tavily) | 65 | 1 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base `google/gemma-4-26B-A4B-it` en bf16 y del procesador multimodal (el ejemplo de servicio limita a `max_soft_tokens` 1120).
- GPU recomendadas: no disponibles en la informacion proporcionada; el despliegue documentado usa vLLM 0.32.0, lo que en la practica implica GPUs de datacenter con memoria suficiente para el modelo base.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: vLLM 0.32.0 con `VLLM_USE_V2_MODEL_RUNNER=0`, `--enable-lora`, `--max-lora-rank 16` y `--mm-processor-kwargs '{"max_soft_tokens": 1120}'`. El autor advierte que el runner V2 gestiona mal la atencion de imagen de Gemma 4 por encima de 1024 tokens de imagen.
- El adaptador debe aplicarse como LoRA, no fusionarse en pesos bf16, porque el redondeo del delta pequeno en bf16 pierde parte de la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kamikaze-san/gemma4-26b-a4b-halo-screen-agent-lora` | Adaptador LoRA sobre Gemma 4 26B-A4B | No disponible | Agente de navegador por screenshot, GRPO | Gemma | Hugging Face (17 descargas) |
| `google/gemma-4-26B-A4B-it` (base) | 26B totales (A4B) | No disponible | Multimodal image-text-to-text generico | Gemma | Hugging Face |
| Otros agentes de navegador open source | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion con datos disponibles es frente al modelo base, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- Muestras de evaluacion pequenas (n=125 y n=102 segun el juez), por lo que las diferencias reportadas tienen incertidumbre apreciable.
- Los jueces LLM pueden equivocarse en respuestas casi correctas.
- Algunas respuestas del agente son prematuras (cierra la tarea antes de completarla).
- Entrenado y evaluado solo con capturas de pantalla, sin acceso al DOM; no se ha validado en entornos que requieran inspeccion estructural.
- El checkpoint publicado es el paso 50, no el final de la ejecucion (que se detuvo en el paso 58 por un crash de servidor).
- Licencia Gemma: hay que cumplir los terminos del modelo base para uso comercial.
- El adaptador no debe fusionarse en bf16 si se quiere preservar su efecto.
- Requiere vLLM 0.32.0 con `VLLM_USE_V2_MODEL_RUNNER=0`; versiones o runners distintos pueden degradar la atencion de imagen.
- Construido especificamente para la competicion WhiteCircle Halo; el soporte y mantenimiento posteriores no estan garantizados.
- Idiomas soportados y contexto maximo no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kamikaze-san/gemma4-26b-a4b-halo-screen-agent-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Writeup: https://huggingface.co/spaces/kamikaze-san/halo-screen-agent-writeup
- Dataset y codigo de entrenamiento: https://huggingface.co/datasets/kamikaze-san/halo-screen-steps-v8
