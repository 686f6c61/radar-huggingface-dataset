# Artificially-Intelligent-Foundation/aif-salvia

## Resumen

AIF Salvia es un modelo pequeno (1.7B parametros en fp16) desarrollado por Artificially-Intelligent-Foundation, disenado especificamente para leer el razonamiento en bruto (chain of thought) de otro modelo de razonamiento a medida que este se genera en streaming y producir en tiempo real un titulo corto mas un resumen de alto nivel. No es un modelo de proposito general: actua como "sumarizador de razonamiento" dentro de un gateway compatible con la API de OpenAI chat-completions, donde el campo `reasoning_content` del cliente pasa a contener el resumen en vivo, `reasoning_title` contiene el titulo y la respuesta final del modelo upstream se reenvia sin tocar.

Se basa en el modelo Spark-X2.6-1.7B y se distribuye con pesos safetensors (3.4 GB en fp16) y una cuantizacion GGUF Q4_K_M de 1.1 GB. Su propuesta practica es resolver un problema concreto de UX en agentes y modelos de razonamiento: el razonamiento en bruto suele ser largo, ruidoso y dificil de seguir para un usuario final; Salvia transforma ese stream en un titulo y un resumen incremental legibles sin bloquear la respuesta.

Es relevante ahora porque el ecosistema de modelos de razonamiento con `reasoning_content` (DeepSeek-R1/DeepSeek-Reasoner, entre otros) esta normalizando la exposicion del chain of thought en clientes, y Salvia ofrece una capa de postprocesado en streaming con cache KV persistente y latencia de titulo y primer resumen en torno a 3.5 s. Es un proyecto muy reciente (creado el 26 de diciembre de 2026) y con licencia source-available restrictiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (modelo base Spark-X2.6-1.7B) |
| Parametros totales | 1.7B |
| Parametros activos | no disponible (no es MoE segun informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (pesos safetensors, 3.4 GB) y GGUF Q4_K_M (1.1 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Source-available, MITNC Strict (Zenith Source-Available No-Claude License v1.0) |
| Formato de pesos | safetensors y GGUF |
| Pipeline | text-generation |
| Modo de pensamiento | Off (el sumarizador no emite tokens de razonamiento) |
| Campo de decision | `reasoning_mode`: `summary` (por defecto) u `off` |
| Streaming | Cache KV persistente, una sesion por peticion |
| Latencia de referencia | Titulo y primer resumen a ~3.5 s tras la peticion (upstream DeepSeek, Apple M5) |
| API compatible | OpenAI chat-completions (gateway en puerto 8097) |

## Arquitectura y entrenamiento

Salvia es un modelo de 1.7B parametros derivado de Spark-X2.6-1.7B. El autor no detalla en la informacion disponible la arquitectura interna del base (atencion, composicion del dataset, numero de tokens de entrenamiento, si hubo RLHF o DPO), por lo que estos datos figuran como no disponibles. Lo que si se especifica es su comportamiento operativo: opera como un sumarizador incremental en streaming que mantiene una cache KV persistente y procesa el razonamiento del modelo upstream por lotes de tamano frase, alimentando cada lote como un turno nuevo.

La innovacion tecnica destacable es el protocolo de salida y la integracion en gateway: el primer lote devuelve un bloque con titulo y resumen (`<title>...</title>` y `<summary>...</summary>`), y los lotes posteriores devuelven unicamente la frase nueva, de modo que el `reasoning_content` del cliente se acumula como un stream de razonamiento normal. El modelo se entreno, segun la model card, con trazas de razonamiento sinteticas mas un conjunto pequeno de trazas reales, lo que explica los avisos sobre repeticiones o deriva en entradas inusuales. El modelo tiene el modo de pensamiento desactivado: no emite tokens de razonamiento propios.

## Capacidades

- Generacion de texto en ingles orientada a titulo y resumen incremental de razonamiento.
- Consumo de chain of thought en bruto de otro modelo de razonamiento y produccion de titulo mas resumen por lotes de frase.
- Streaming con cache KV persistente y una sesion por peticion.
- Integracion con la API OpenAI chat-completions via gateway propio (puerto 8097), con campos `delta.reasoning_title`, `delta.reasoning_content` y `delta.content` en streaming, y `message.reasoning_title`, `message.reasoning_content` y `message.content` en respuestas no streaming.
- Reenvio sin modificar de la respuesta `content` del modelo upstream.
- Modo `reasoning_mode: "off"` para descartar el razonamiento por completo.
- No soporta tool calling, function calling ni vision segun la informacion disponible.
- Capacidades multilingues limitadas a ingles.
- No dispone de modo de pensamiento (thinking off).

## Casos de uso

- Interfaz de chat con modelos de razonamiento: el gateway se interpone entre el cliente y un modelo upstream (por ejemplo DeepSeek-Reasoner) y sustituye el chain of thought crudo por un titulo y un resumen legible, reduciendo el ruido que ve el usuario mientras el modelo piensa.
- Demos y prototipos de agentes: en aplicaciones donde el razonamiento en bruto es demasiado largo para la UI, Salvia ofrece un resumen progresivo con titulo y deltas por frase, apropiado para paneles de estado o timelines de agente.
- Trazabilidad ligera de ejecuciones: al conservar `reasoning_title` y `reasoning_content` como campos separados, un sistema puede registrar el hilo de razonamiento resumido sin almacenar el chain of thought completo, util en entornos con costes de almacenamiento o privacidad.
- Gateways y proxies LLM: el propio proyecto incluye `gateway.py`, de modo que puede desplegarse como capa transparente delante de cualquier endpoint compatible con OpenAI; el campo `reasoning_mode` permite activar o desactivar el resumen por peticion.
- Monitorizacion en tiempo real de tareas de razonamiento: para operaciones largas (calculos, comparaciones encadenadas), el titulo llega pronto y el resumen se actualiza mientras el modelo piensa, lo que permite mostrar progreso significativo al usuario.
- Evaluacion y depuracion de trazas sinteticas: el modelo se entreno con trazas sinteticas y puede usarse para resumir y etiquetar razonamientos generados automáticamente en pipelines de investigacion, siempre teniendo en cuenta sus avisos de deriva en entradas inusuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en fp16 los pesos ocupan 3.4 GB, por lo que se necesita en torno a 4-6 GB de VRAM contando activaciones y cache KV; en GGUF Q4_K_M (1.1 GB) cabe en GPUs consumer con 2-4 GB de VRAM libres, dependiendo de la longitud de la sesion.
- GPU recomendadas: no hay recomendaciones explicitas en la informacion disponible. Por tamano, cabe en GPUs consumer tipo RTX 3060/4070/4090 y en GPUs de datacenter (A100, H100) sin problema, aunque el uso previsto es de baja latencia en una sola sesion.
- Cabe en GPU consumer: si, tanto en fp16 como en Q4_K_M.
- Opciones de despliegue: gateway propio `gateway.py` (OpenAI-compatible, puerto 8097), carga directa de pesos safetensors desde `model/` con `COMPACTOR_MODEL_DIR` configurable, y GGUF Q4_K_M para motores compatibles con GGUF (la model card incluye el archivo `gguf/aif-salvia-Q4_K_M.gguf`, aunque no detalla motor concreto como llama.cpp u Ollama).
- Latencia y throughput: titulo y primer resumen a ~3.5 s tras la peticion con upstream DeepSeek en Apple M5 (3.50 s en el ejemplo de Alice/Bob/Carol/Dan y 3.64 s en el ejemplo de la tienda de frutas). El resto del resumen se emite en streaming por deltas; no se publican cifras de throughput.

## Comparativa con modelos similares

No hay una comparativa directa en la informacion disponible. Como referencia estructural, el propio proyecto cita Spark-X2.6-1.7B como modelo base, del que Salvia hereda el tamano (1.7B), pero la model card no aporta datos de contexto, licencia ni rendimiento de ese base para comparar. Tampoco se ofrecen cifras frente a sumarizadores genericos (por ejemplo modelos de resumen de 1-2B) ni frente a capas de postprocesado de reasoning comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AIF Salvia | 1.7B | no disponible | MITNC Strict (source-available, restrictiva) | Hugging Face, safetensors + GGUF |
| Spark-X2.6-1.7B (base) | 1.7B | no disponible | no disponible | citado como base |
| Alternativas de resumen de reasoning | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo esta entrenado y documentado en ingles; no se garantiza soporte para otros idiomas.
- Salvia reescribe el texto de razonamiento que ve el cliente, pero no modifica ni filtra la respuesta final; no debe usarse como mecanismo de seguridad o moderacion de contenido.
- El resumen puede perder detalle, por lo que debe tratarse como una nota legible sobre el razonamiento y no como un registro verificado.
- Se entreno con trazas sinteticas mas un conjunto pequeno de trazas reales; la redaccion puede repetirse o derivar en entradas inusuales.
- Licencia MITNC Strict / Zenith Source-Available No-Claude License v1.0: es source-available, no open source; prohibe explicitamente Claude Code, modelos y agentes de Anthropic, y herramientas que transmitan material cubierto a Anthropic. Revisar el archivo LICENSE antes de cualquier uso comercial.
- No se publican benchmarks, longitud de contexto, composicion del dataset ni detalles de arquitectura, lo que dificulta evaluar su calidad objetivo.
- Es un proyecto muy reciente (creado el 26 de diciembre de 2026) con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia de uso en produccion.
- La latencia de ~3.5 s esta medida con upstream DeepSeek yApple M5; puede variar con otros upstreams, hardware y longitudes de traza.
- Depende de un gateway propio y de un campo patentado (`reasoning_mode`) para controlar el comportamiento; clientes que no entiendan `reasoning_title`/`reasoning_content` podrian no aprovechar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Artificially-Intelligent-Foundation/aif-salvia
- Sitio del proyecto: https://aif.fuzzing.uk
- Licencia: https://github.com/Artificially-Intelligent-Foundation/aif-salvia/blob/main/LICENSE
- Repositorio GitHub: https://github.com/Artificially-Intelligent-Foundation/aif-salvia
- Archivos en el repo Hugging Face: `model/model.safetensors`, `gguf/aif-salvia-Q4_K_M.gguf`, `summarizer.py`, `gateway.py`, `client.py`, `examples/demo.py`, `charts/` (banner, pipeline, timeline), `requirements.txt`
