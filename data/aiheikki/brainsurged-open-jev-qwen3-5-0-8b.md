# AIHeikki/brainsurged-open-jev-qwen3.5-0.8b

## Resumen

Brainsurged Open-Jev Qwen3.5-0.8B es un modelo compacto de generacion de texto derivado de Qwen/Qwen3.5-0.8B mediante un proceso de ajuste fino con LoRA de rango 16 y una calibracion posterior de temperaturas. Lo desarrolla AIHeikki y esta orientado a tareas de triaje y decision rapida ("system-1") en entornos de borde, con enfasis en salida estructurada JSON y baja latencia. El artefacto principal es un GGUF cuantizado en Q4_K_M de 516,8 MiB, pensado para ejecutarse en Ollama, llama.cpp y pilas de servicio personalizadas sobre GPU modestas.

El modelo parte de una base de 0,8B parametros (772.845.888 parametros reportados en safetensors) y se distribuye bajo licencia Apache-2.0. Su propuesta de valor no es el razonamiento generalista, sino la clasificacion rapida y determinista de estados y objetivos, con soporte para esquemas JSON estrictos y un modo de pensamiento desactivable. La model card reporta latencias de decenas de milisegundos en NVIDIA L4 dentro de su pila de servicio propia, aunque esas cifras no corresponden a benchmarks estandar de Ollama o llama.cpp.

Es relevante ahora porque ejemplifica una tendencia hacia modelos muy pequenos, especializados y desplegables en el borde para decisiones de negocio (intencion de compra, urgencia, enrutado a equipos) sin depender de APIs externas. La ficha siguiente recoge solo los datos disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-0.8B); no se detalla mas |
| Parametros totales | 772.845.888 (safetensors); la model card cita 873.438.784 para el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (artefacto principal, 516,80 MiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (principal); parches .safetensors de deltas LoRA en el repo |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 0,8B parametros. El ajuste se realizo en dos etapas segun la model card: primero, un entrenamiento LoRA de rango 16 sobre 1.320 ejemplos sinteticos de estado/objetivo contrafactuales (2 epocas, 166 pasos AdamW, 9,34M escalares de adaptador, aproximadamente el 1,083% del modelo, en 5,4 minutos sobre una NVIDIA A100-40GB Spot). Despues, una calibracion "Roof" con gradientes desactivados que aplica escalado de temperatura inversa (beta_temp = 0,85) y verificacion de bucles de etiquetas think, con 0,0% de bucles sin cerrar en las comprobaciones de calibracion.

La model card menciona tambien una variante Round-6 "Chessmaster" (rama v5) con LoRA quirurgico sobre las capas 8..21 y un decodificador exacto branch-and-bound, con 75,83% en Holdout-Chessmaster-120. No se detalla la composicion del dataset de preentrenamiento de la base, ni el numero de tokens, ni si hubo RLHF o DPO. La innovacion destacable es el enfoque de "weight-space programming" con deltas LoRA publicados como parches y una pila de servicio CUDA propia (serving_v5) con decodificador "Jump-Forward".

## Capacidades

- Generacion de texto y clasificacion de estados/objetivos para triaje.
- Salida estructurada JSON estricta mediante `response_format: json_schema` en llama.cpp.
- Control de pensamiento por peticion (`enable_thinking: false`) y presupuesto de razonamiento (`--reasoning-budget 0`).
- Soporte de plantilla de chat Jinja (`--jinja`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o tool calling generico: no disponibles en la informacion proporcionada.
- Variante especializada en ajedrez (rama v5 / Chessmaster) con decodificador branch-and-bound.

## Casos de uso

- Triaje de atencion al cliente: clasificar mensajes entrantes en intencion de compra, urgencia y equipo destino (ventas, soporte, facturacion) con salida JSON estricta, como muestra el ejemplo de la model card.
- Enrutado de tickets en mesas de ayuda: usar el esquema `customer_triage` para decidir automaticamente la cola y prioridad, con temperatura 0 para determinismo.
- Deteccion de riesgo de cancelacion: el modelo puede marcar urgencia y amenaza de baja a partir de texto libre, adecuado por su tamano y latencia para ejecutarse en el borde.
- Prefiltrado en pipelines de agentes: como "system-1" rapido que descarta o deriva casos antes de invocar un modelo mayor, reduciendo coste por peticion.
- Despliegue en dispositivos con recursos limitados: el GGUF Q4_K_M de 516,8 MiB cabe en GPU consumer y en entornos CPU, util para asistentes locales sin conexion.
- Prototipado de clasificadores de negocio: la publicacion de deltas LoRA y parches permite inspeccionar y reutilizar el ajuste como base para dominios propios.
- Evaluacion comparativa de decodificadores: la variante Chessmaster y el decodificador branch-and-bound sirven para estudiar como las ganancias por posicion no se trasladan al juego completo a escala 0,8B.

## Benchmarks y rendimiento

La model card reporta evaluaciones internas en Jevlab sobre Cloud Run NVIDIA L4 con el GGUF Q4_K_M, no benchmarks estandar. Se reproduce lo disponible sin inventar cifras adicionales:

| Evaluacion | Resultado reportado |
|---|---|
| Customer (36 tareas) | parcial en la informacion (tabla truncada) |
| Business (24: Rev/Trust/Spend) | parcial en la informacion (tabla truncada) |
| Subtotal un paso (60) | parcial en la informacion (tabla truncada) |
| Rescue 60 pasos | parcial en la informacion (tabla truncada) |
| Latencia p50 motor (serving_v5, L4) | 32,1 ms |
| Latencia media WAN cliente (L4) | 90,1 ms |
| Chessmaster Holdout-120 | 75,83% |
| Partida vs Jev 1.13.0 | 1/2-1 1/2, p50 motor 54,8 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M ocupa 516,8 MiB en disco; la VRAM de inferencia sera algo superior por el contexto y el runtime, aunque no se da cifra exacta.
- GPU recomendadas: NVIDIA L4 segun la model card; tambien cabe en GPU consumer por su tamano.
- Cabe en GPU consumer: si, dado el tamano del artefacto cuantizado.
- Despliegue: Ollama (`ollama run hf.co/AIHeikki/...`), llama.cpp (`llama-server` con `--gpu-layers 99 --flash-attn on --jinja`), y la pila propia serving_v5 (Docker, `libjev_jump.so`, `fast_gateway.py`).
- Latencia y throughput: p50 motor 32,1 ms y media WAN 90,1 ms en Cloud Run L4 con serving_v5; no son cifras de Ollama ni de dispositivo local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Brainsurged Open-Jev Qwen3.5-0.8B | ~0,77B (safetensors) | no disponible | Apache-2.0 | Especializado en triaje JSON, GGUF Q4_K_M |
| Qwen/Qwen3.5-0.8B (base) | ~0,87B | no disponible | Apache-2.0 | Modelo base generalista |
| AIHeikki/brainsurged-open-jev-qwen3.5-4b | no disponible | no disponible | no disponible | Version 4B del mismo linaje, con resultados Jevlab reportados |
| AIHeikki/brainsurged-chessmaster-qwen3.5-0.8b | no disponible | no disponible | no disponible | Variante especializada en ajedrez |

No se dispone de datos de benchmarks estandar para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; el uso con temperatura 0 y esquema JSON reduce pero no elimina el riesgo.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar los terminos de la base Qwen3.5-0.8B.
- Las cifras de latencia pertenecen a una pila de servicio propia (serving_v5) sobre L4 y no son extrapolables a Ollama o a hardware local.
- Los resultados de evaluacion son internos (Jevlab) y las tablas publicadas estan parcialmente truncadas en la informacion disponible.
- El ajuste se valido contra 214 cadenas de retencion sin coincidencias exactas, pero la propia model card advierte que no es una auditoria de contaminacion semantica ni de preentrenamiento.
- A escala 0,8B, las ganancias por posicion en benchmarks no se traducen necesariamente en rendimiento en tareas de varios pasos, como ilustra la variante Chessmaster.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AIHeikki/brainsurged-open-jev-qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Version 4B: https://huggingface.co/AIHeikki/brainsurged-open-jev-qwen3.5-4b
- Variante Chessmaster: https://huggingface.co/AIHeikki/brainsurged-chessmaster-qwen3.5-0.8b
- Parches y atestaciones: ./patches_and_attestations/
- Fuentes de servicio CUDA: ./serving_v5/ y ./serving_v5/README.md
- Informes internos: ./reports/
- Evaluaciones Jevlab: ./reports/jevlab_evaluations/
