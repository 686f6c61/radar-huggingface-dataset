# altslate/indic-router-embed-small

## Resumen

`indic-router-embed-small` es un modelo de embeddings de 140 millones de parámetros desarrollado por el usuario altslate, diseñado específicamente para enrutamiento semántico de mensajes de usuario hacia rutas predefinidas (flujos, agentes, herramientas o modelos LLM) en aplicaciones de atención al cliente, voice agents y chatbots. Su particularidad es que cubre usuarios que escriben en lenguas indias, Hinglish o inglés, un nicho poco atendido por los routers semánticos habituales, que suelen rendir mal fuera del inglés.

El modelo parte de `altslate/indic-embed-small` (Apache-2.0) y se ha afinado sobre datos sintéticos generados por un modelo con licencia MIT. La lista de rutas se describe en lenguaje natural y se embebe una sola vez; cada mensaje nuevo requiere únicamente una pasada del encoder y un producto escalar, por lo que puede ejecutarse en CPU o incluso en el navegador vía transformers.js. Si ningún mensaje encaja con las rutas disponibles, el modelo devuelve la etiqueta `other`.

Es relevante ahora porque propone una alternativa ligera (140M parámetros, ~6,5 ms por mensaje en 4 núcleos de CPU con ONNX) a usar un LLM completo como router, con una precisión media de 0,720 en pruebas held-out con 8 rutas candidatas sobre hindi, hinglish, bengalí, kannada, malayalam, tamil, telugu y urdu, frente a 0,578 del mejor modelo abierto de su tamaño que probaron.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), según tag del Hub |
| Parámetros totales | 140.493.696 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (`max_seq_length`) |
| Tipos de cuantización | FP32, FP16 (ONNX), Q8_0 y F16 (GGUF) |
| Idiomas soportados | en, hi, bn, ta, te, kn, ml, mr, gu, ur, pa, or (más Hinglish) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`model.onnx` fp32 564 MB, `model_fp16.onnx` 282 MB), GGUF |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT con 140M de parámetros, derivado de `altslate/indic-embed-small` mediante fine-tuning. El pipeline es `sentence-similarity` y devuelve embeddings normalizados (`sentence_embedding`), listos para similitud coseno o producto escalar. La entrada se trunca a 128 tokens, igual que en entrenamiento y evaluación.

El fine-tuning se realizó sobre datos sintéticos generados por un modelo con licencia MIT. La model card indica explícitamente que no se usaron datos de test ni salidas de Arch-Router durante el entrenamiento. La tarea objetivo es el enrutamiento de intenciones: cada ruta se describe como `"<name>: <description>"` y el modelo produce un vector que se compara contra el del mensaje del usuario mediante producto escalar. Un umbral de 0,375 (guardado en `router_config.json`) determina cuándo responder `other` en lugar de asignar una ruta; se eligió sobre los conjuntos de desarrollo, donde el 15% de los mensajes no tenía ruta correcta.

## Capacidades

- Generación de embeddings de texto para similitud semántica y clasificación de intenciones.
- Enrutamiento de mensajes hacia rutas descritas en inglés o en lenguas indias, con salida `other` cuando ninguna encaja.
- Soporte multilingüe específico para inglés, hindi, bengalí, tamil, telugu, kannada, malayo, maratí, guyaratí, urdu, panyabí y odia, además de Hinglish (mezcla hindi-inglés).
- Clasificación de intenciones en inglés con 150 intenciones más preguntas fuera de alcance (CLINC150).
- Ejecución en CPU (6,5 ms por mensaje con ONNX en 4 núcleos) y en navegador con transformers.js.
- No es un modelo generativo: no produce texto libre, ni tool calling, ni razonamiento multi-paso, ni visión, ni audio.

## Casos de uso

- Enrutamiento de atención al cliente en India: el modelo clasifica mensajes entrantes en rutas como `recharge`, `bill_payment`, `complaint` o `talk_to_agent` en hindi, hinglish, bengalí o tamil, enviando cada conversación al flujo o agente adecuado sin reentrenar cuando cambia la lista de rutas.
- Voice agents y asistentes telefónicos: con 6,5 ms por mensaje en CPU, el router cabe en el bucle de decisión de un agente de voz sin añadir latencia perceptible y sin depender de GPU.
- Chatbots multilingües con detección de intención fuera de dominio: el umbral 0,375 permite derivar a `other` las consultas que no encajan (por ejemplo, preguntas de cultura general), evitando forzar una ruta incorrecta.
- Ejecución en navegador con transformers.js: aplicaciones web que enrutan mensajes localmente usando `onnx/model_fp16.onnx` (282 MB), sin enviar el texto del usuario a un servidor, útil para privacidad y para despliegues edge.
- Pre-filtro antes de un LLM: usar el router para decidir si un mensaje requiere un LLM grande o puede resolverse con una herramienta o flujo determinista, reduciendo coste por consulta.
- Sistemas de soporte con rutas dinámicas: como las descripciones de rutas se embeben en tiempo de ejecución, un producto puede añadir o retirar flujos (por ejemplo, una promoción temporal) sin reentrenar el modelo.
- Clasificación de intenciones en inglés con CLINC150 (0,900 de precisión) para asistentes corporativos que necesitan etiquetar consultas en 150 categorías más out-of-scope.

## Benchmarks y rendimiento

Resultados publicados en la model card (pruebas held-out, 8 rutas candidatas, media de hindi, hinglish, bengalí, kannada, malayalam, tamil, telugu y urdu):

| Modelo | Precisión media (8 rutas) | CLINC150 |
|---|---|---|
| indic-router-embed-small (140M) | 0,720 | 0,900 |
| Horizon-Labs/multilingual-embedding-small | 0,578 | no disponible |
| altslate/indic-embed-small (base) | 0,577 | no disponible |
| multilingual-e5-small | 0,475 | no disponible |
| indic-router-embed (568M, 4x) | 0,747 | 0,937 |
| Qwen3-4B-Instruct-2507 como router (~29x) | 0,766 | 0,965 |
| Arch-Router-1.5B | no disponible | 0,953 |
| Qwen3-1.7B | no disponible | 0,934 |

Desglose por idioma reportado: Hinglish 0,776, inglés 0,791. En CLINC150, el modelo envía a `other` el 70% de las preguntas fuera de alcance, frente al 80% de la versión grande. Las variantes GGUF Q8_0 y F16 dan el 99,0% y el 99,9% de las mismas respuestas en los conjuntos de desarrollo.

## Requisitos de hardware

- VRAM estimada: el modelo cabe holgadamente en cualquier GPU consumer; en FP16 ocupa ~280 MB de pesos, en FP32 ~560 MB, y en Q8_0 ~164 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, la model card reporta 6 ms por mensaje, sin especificar modelo de GPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, incluso iGPU) y en Raspberry Pi o similar con ONNX.
- Opciones de despliegue: sentence-transformers (PyTorch), ONNX Runtime, transformers.js (navegador y Node), llama.cpp vía GGUF (la última capa lineal se ejecuta en numpy en el lado del usuario), y es compatible con text-embeddings-inference y endpoints.
- Latencia y throughput: 6,5 ms por mensaje en 4 núcleos de CPU con ONNX, 60 ms con PyTorch en CPU, 6 ms en GPU. Las rutas se embeben una sola vez, por lo que el coste por mensaje es una única pasada del encoder más un producto escalar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión 8 rutas | CLINC150 | Licencia |
|---|---|---|---|---|---|
| indic-router-embed-small | 140M | 128 tokens | 0,720 | 0,900 | Apache-2.0 |
| indic-router-embed | 568M | no disponible | 0,747 | 0,937 | Apache-2.0 (según model card del proyecto) |
| Arch-Router-1.5B | 1.500M | no disponible | no disponible | 0,953 | no disponible |
| Qwen3-1.7B | 1.700M | no disponible | no disponible | 0,934 | no disponible |
| multilingual-e5-small | no disponible | no disponible | 0,475 | no disponible | no disponible |

La versión small sacrifica entre 2 y 4 puntos de precisión frente a la versión de 568M y frente a routers basados en LLM de 1,5B–4B, a cambio de un coste de inferencia dos órdenes de magnitud menor y ejecución en CPU o navegador.

## Limitaciones y advertencias

- Es un modelo de embeddings, no un generador: no produce respuestas, solo asigna una ruta o `other`.
- El contexto está limitado a 128 tokens; mensajes más largos se truncan, lo que puede degradar el enrutamiento en consultas extensas.
- El umbral 0,375 está calibrado sobre los conjuntos de desarrollo del autor; en tráfico real puede requerir ajuste para controlar la tasa de `other`.
- La precisión en lenguas indias (0,720 de media) es inferior a la de routers basados en LLM grandes (0,766 con Qwen3-4B), por lo que en casos críticos puede ser necesario un modelo mayor.
- En CLINC150 envía a `other` solo el 70% de las preguntas fuera de alcance, es decir, un 30% se clasifican erróneamente en alguna de las 150 intenciones.
- El entrenamiento usa datos sintéticos generados por un modelo MIT; no se detalla la composición ni el volumen del dataset, lo que limita la reproducibilidad.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene revisar la licencia del modelo generador de datos sintéticos si se redistribuye el modelo.
- El modelo base es `indic-embed-small`; hereda los sesgos y limitaciones de cobertura lingüística de ese modelo.
- La model card no documenta sesgos específicos ni evaluación de robustez frente a prompts adversariales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-router-embed-small
- Modelo base: https://huggingface.co/altslate/indic-embed-small
- Versión grande: https://huggingface.co/altslate/indic-router-embed
- GGUF para llama.cpp: https://huggingface.co/altslate/indic-router-embed-small-GGUF
- Demo en navegador: https://huggingface.co/spaces/altslate/indic-router
- Modelo comparado (Horizon-Labs): https://huggingface.co/Horizon-Labs/multilingual-embedding-small
