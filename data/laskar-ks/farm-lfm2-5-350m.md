# laskar-ks/farm-lfm2.5-350m

## Resumen

`laskar-ks/farm-lfm2.5-350m` es un ajuste fino (fine-tune) del modelo base `LiquidAI/LFM2.5-350M` desarrollado por el usuario laskar-ks. Se trata de un modelo especializado con un unico proposito: controlar un robot de granja dentro de una simulacion pixel-art de 24x15 celdas, respondiendo en cada llamada con una frase corta y una llamada a herramienta (tool call) que indica la accion, el objetivo y la ruta de desplazamiento completa.

El modelo no es un asistente general. Solo conoce una tarea fija definida por un system prompt concreto, un mapa de 24x15 y un conjunto cerrado de 8 herramientas (`water`, `sow`, `harvest`, `feed`, `refill_water`, `deposit`, `sleep`, `wait`). Su relevancia radica en ser un ejemplo de modelo pequeno (350M de parametros) entrenado mediante LoRA para una tarea de agente con tool calling determinista, con cuantizaciones GGUF listas para `llama-server` y un entorno de simulacion y evaluacion incluido en el repositorio.

La ficha se basa en la model card y en los metadatos de Hugging Face; el tamano de parametros indicado (350M) proviene del nombre del modelo base, no de una verificacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de LiquidAI/LFM2.5-350M; la model card no detalla la arquitectura interna) |
| Parametros totales | 350M (segun el nombre del modelo base; no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 4096` |
| Tipos de cuantizacion | GGUF Q8_0 (379 MB) y Q4_K_M (229 MB); LoRA en safetensors (r=64, alpha=128) |
| Idiomas soportados | ingles (`en`) |
| Licencia | `lfm1.0` (license: other) |
| Formato de pesos | GGUF, safetensors (adaptador LoRA), JSON (spec de herramientas) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `LiquidAI/LFM2.5-350M`; solo indica que el ajuste se realizo mediante un adaptador LoRA con rango 64 y alpha 128. El repositorio incluye el adaptador en la carpeta `lora/` junto con los pesos cuantizados en GGUF, lo que permite reproducir o continuar el ajuste.

El entrenamiento se apoya en un entorno de simulacion incluido en el repositorio (`farm_env.py`), que contiene el mapa, el calculo de rutas mas cortas y un profesor basado en reglas (rule-based teacher). El archivo `farm_data.py` define el formato de prompt, los datos de entrenamiento, el parser de respuestas y la evaluacion. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF o DPO. El modelo esta disenado para operar con `temperature=0`, `max_tokens=96` y sin historial de conversacion: cada decision es una conversacion nueva con system prompt y estado del entorno.

## Capacidades

- Generacion de texto breve en ingles: una frase corta que describe la accion elegida.
- Tool calling / function calling con 8 herramientas fijas (`water`, `sow`, `harvest`, `feed`, `refill_water`, `deposit`, `sleep`, `wait`), cada una con parametros `x`, `y` y `route` cuando procede.
- Planificacion de rutas: genera rutas como `"left 5, up 3, right 4"` hacia la celda adyacente al objetivo, usando la ruta mas corta con el menor numero de giros.
- Razonamiento de prioridades: ordena las necesidades del entorno por urgencia (score = segundos de espera x peso) y aplica reglas del system prompt (ir a dormir, depositar si la cesta esta llena, recargar agua o pienso si faltan recursos).
- Decodificacion determinista: pensada para `temperature=0` y `tool_choice=auto`.
- Compatibilidad con `llama.cpp` / `llama-server` con `--jinja` para tool calls.
- No dispone de capacidades generales de conversacion, codigo, matematicas ni vision; el propio autor indica que "solo conoce esta tarea".

## Casos de uso

- Control de agente en simulacion de granja: el modelo recibe el estado del robot (posicion, inventario, hora y necesidades ordenadas) y devuelve la accion y la ruta; es adecuado porque el prompt y las herramientas estan fijados en `farm_spec.json` y el modelo ha sido ajustado exactamente para ese formato.
- Prototipado de agentes con tool calling en modelos pequenos: sirve como referencia para evaluar si un modelo de 350M puede seguir un protocolo estricto de una frase mas una llamada a herramienta con `llama-server --jinja`.
- Investigacion sobre ajuste fino con LoRA para tareas cerradas: el repositorio incluye el adaptador, el entorno, los datos y el parser, lo que permite reproducir el pipeline de entrenamiento y evaluacion.
- Benchmark de determinismo en inferencia: con `temperature=0` y `max_tokens=96` se puede medir la consistencia de las decisiones del modelo frente al profesor basado en reglas de `farm_env.py`.
- Integracion en pipelines de simulacion por lotes: el despliegue con `-np 2` y `--cache-ram 0` permite atender dos peticiones concurrentes con memoria estable, util para ejecutar episodios completos de simulacion.
- Demostracion educativa de agentes basados en LLM: el ejemplo de la model card (estado de la granja, peticion HTTP a `/v1/chat/completions` y salida esperada) sirve para explicar el flujo completo de un agente con herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de la tarea de granja; solo muestra un ejemplo de salida para un estado concreto del entorno.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos GGUF ocupan 379 MB (Q8_0) y 229 MB (Q4_K_M), por lo que la VRAM necesaria es de aproximadamente 0,5-1 GB incluyendo el contexto de 4096 tokens.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM libre, y en CPU.
- Opciones de despliegue: `llama-server` con `--jinja` (requerido para tool calls), `llama.cpp`, y cualquier runtime compatible con GGUF; el ejemplo usa `-c 4096 -np 2 --temp 0 -ub 192 --cache-ram 0`.
- Latencia y throughput estimados: no disponibles; no se publican mediciones. El ejemplo de la model card genera 39 tokens con `max_tokens=96`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laskar-ks/farm-lfm2.5-350m | 350M (segun nombre del base) | no disponible (ejemplo con 4096) | Agente de granja con 8 herramientas | lfm1.0 | Hugging Face, GGUF y LoRA |
| LiquidAI/LFM2.5-350M | 350M (segun nombre) | no disponible | Modelo base generalista | lfm1.0 | Hugging Face |
| Otros modelos de 350M con tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otros modelos especializados en la misma tarea.

## Limitaciones y advertencias

- El modelo solo funciona con el system prompt y las 8 herramientas definidas en `farm_spec.json`; fuera de ese contrato su comportamiento no esta garantizado.
- No es un asistente general: no responde preguntas abiertas, no genera codigo ni mantiene conversaciones multi-turno (la model card indica explicitamente "No history").
- El mapa es fijo (24x15) y las coordenadas de instalaciones (pozo en (6,2), granero en (2,3), casa en (9,3), gallinas en (14,5), vacas en (20,5), peces en (17,11)) estan fijadas en el prompt y las herramientas.
- Riesgo de alucinacion en coordenadas o rutas si el estado de entrada no sigue el formato esperado; el uso de `temperature=0` reduce pero no elimina este riesgo.
- Idioma: solo ingles.
- Licencia `lfm1.0` (license: other): es necesario revisar los terminos en el enlace de licencia del modelo base antes de cualquier uso comercial.
- El despliegue requiere `--jinja` en `llama-server` para que funcionen los tool calls; sin esa opcion el modelo no emite llamadas a herramientas correctamente.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laskar-ks/farm-lfm2.5-350m
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M/blob/main/LICENSE
