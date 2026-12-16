# FastFlowLM/D1-Omni-600M-NPU2

## Resumen

D1-Omni-600M-NPU2 es un paquete de pesos cuantizados de LiquidAI/d1-omni-600M (revision `02b55d70`), un modelo de decisión de 587 millones de parámetros para texto, imagen y audio construido sobre LFM2.5-Encoder-350M. Lo publica FastFlowLM y está empaquetado específicamente para la NPU AMD Ryzen AI (XDNA 2), con el runtime FastFlowLM 1.0.17 o superior. No es un modelo generativo: responde a peticiones de tipo *System One*, es decir, preguntas con nombre de sí/no, elección entre opciones o puntuación sobre un estado, devolviendo las probabilidades asociadas a cada respuesta sin generar tokens.

La relevancia práctica está en el coste: al no decodificar texto, una consulta cuesta aproximadamente una pasada del codificador sobre el estado, con latencias de decenas de milisegundos en hardware de portátil. El paquete reduce los pesos de 2,35 GB en fp32 a 859 MB almacenando las capas lineales del tronco, la cabeza de decisión, el tower de visión y los proyectores en bfp16 (8 bits, punto flotante por bloques), y manteniendo el codificador de audio en unos 15 bits efectivos mediante una parte bfp16 más el residuo de redondeo también en bfp16.

La ventana es de hasta 16.384 posiciones por pregunta, contando conjuntamente posiciones de texto, imagen y audio. La licencia es `lfm1.0`, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador LFM2.5-Encoder-350M con cabeza de decisión (clasificación zero-shot); no generativa |
| Parametros totales | 769.318.401 según metadatos del Hub; 587 M según la model card (excluye probablemente el tower de visión y el codificador de audio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 16.384 posiciones por pregunta (texto, imagen y audio combinados) |
| Tipos de cuantizacion | bfp16 (8 bits, block floating point) en tronco, cabeza de decisión, visión y proyectores; codificador de audio con ~15 bits (bfp16 + residuo bfp16); embeddings y capa oculta del scorer en bf16; sesgos, normas, kernels de convolución y proyecciones de posición de audio en fp32 |
| Idiomas soportados | No disponible en los metadatos del Hub |
| Licencia | `lfm1.0` (campo `license: other`) |
| Formato de pesos | Safetensors (tamaño del repo: 0,9 GB; pesos: 859 MB) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/d1-omni-600M, un "decision model" de 587 M de parámetros construido sobre LFM2.5-Encoder-350M, con un tower de visión, un codificador de audio y proyectores multimodales que alimentan una cabeza de decisión. En lugar de generar tokens, el modelo lee el estado y cada pregunta en una pasada propia del codificador y produce distribuciones de probabilidad sobre las opciones definidas en la petición. Las preguntas pueden ser de tres tipos: `noul` (sí/no), `choice` (elección entre criterios con nombre) y `score` (puntuación sobre una escala de criterios). El pipeline declarado en el Hub es `zero-shot-classification`.

Este paquete de FastFlowLM no reentrena el modelo: cambia el formato de los pesos y el backend de ejecución. Las capas lineales se almacenan preempaquetadas en bfp16 y se multiplican en la NPU en bfp16 con acumulación en fp32. El codificador de audio conserva mayor precisión (cada capa lineal se guarda como una parte bfp16 más una parte bfp16 de su residuo de redondeo). `tokenizer.json`, `tokenizer_config.json` y `LICENSE` son idénticos byte a byte a los del upstream; `config.json` es el del upstream con el `auto_map` de remote-code sustituido por la versión de FastFlowLM. Prompts, ids de token, renderizado de opciones, truncado, lectura de salida y temperaturas por tipo de pregunta siguen el runtime upstream.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Clasificación zero-shot de un estado (cadena de texto, cualquier valor JSON o `null` cuando el medio es todo el estado) mediante preguntas de sí/no, elección y puntuación.
- Devuelve probabilidades calibradas por opción, no texto generado; el contrato de respuesta replica la llamada upstream `system_one(state, questions, images, audio)`.
- Entrada de imagen: PNG, JPEG o WebP, hasta 32 MB y 16 MP; las imágenes grandes se dividen en hasta 10 tiles de 512 px más una miniatura. Con imagen, el texto de estado y pregunta se recorta a 896 tokens, tal como se entrenó.
- Entrada de audio: WAV, FLAC, MP3, Ogg Vorbis y WebM Opus (no AAC), o forma de onda decodificada con `sampling_rate`. Los canales se promedian, se remuestrea a 16 kHz y el clip se corta a 30 s (una posición cada 80 ms).
- Una petición admite imágenes o un único clip de audio, no ambos.
- Rechaza con HTTP 422 vídeo, preguntas habladas y los tipos de pregunta de texto, número, fecha y caja de los modelos d1 mayores.
- Servicio HTTP en `POST /v1/systemone` (alias `POST /v1/decisions`) mediante `flm serve --decision d1-omni:600m`, opcionalmente junto a un modelo de chat.
- No soporta tool calling, agentes ni razonamiento multi-paso: no es un modelo generativo.

## Casos de uso

- Enrutado de tickets de soporte: con una pregunta `choice` sobre criterios como facturación, técnico o fraude, el modelo asigna el ticket al equipo correcto en una sola pasada, sin coste de decodificación y con latencia de decenas de milisegundos.
- Detección de intención de reembolso o cancelación: una pregunta `noul` sobre el estado de la conversación devuelve la probabilidad de que el cliente esté pidiendo un reembolso, lo que permite disparar flujos automáticos con un umbral calibrado.
- Triaje de urgencia: una pregunta `score` con una escala de tres niveles ("puede esperar", "hoy", "bloquea al cliente") prioriza la cola de atención con una latencia inferior a 100 ms en textos cortos.
- Moderación y clasificación de contenido multimodal: combinando una imagen (hasta 16 MP, con tiles) y una pregunta de elección sobre categorías de política, se puede prefiltrar contenido antes de enviarlo a un modelo generativo más caro.
- Análisis de llamadas de atención al cliente: con clips de hasta 30 s y preguntas de elección o puntuación, se etiquetan llamadas por motivo, tono o resolución sin transcribir el audio.
- Verificación de condiciones en pipelines de automatización: al aceptar cualquier valor JSON como estado, el modelo puede evaluar reglas expresadas como preguntas de sí/no sobre registros estructurados, actuando como clasificador ligero en el borde.
- Segunda opinión barata junto a un LLM: el ejemplo de la model card muestra `flm serve lfm3:1.7b --decision d1-omni:600m`, de modo que el modelo de chat genera y el modelo de decisión comprueba condiciones concretas con probabilidades explícitas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica una comparación de fidelidad frente al modelo upstream en fp32, con el mismo código y sobre 235 peticiones que cubren todos los tipos de pregunta:

| Peticiones | Respuestas | Misma respuesta top | KL media |
|---|---:|---:|---:|
| Texto (133 peticiones) | 294 | 98,98 % | 0,0025 |
| Con imágenes (54 peticiones) | 106 | 100,00 % | 0,0066 |
| Con clip de audio (48 peticiones) | 99 | 97,98 % | 0,0024 |

Las cinco respuestas que difieren (tres de texto y dos con audio) son decisiones ajustadas también para el modelo upstream: sus dos opciones principales están a 0,054 o menos de distancia, y en 4 de los 5 casos a 0,05 o menos.

Latencias medidas por HTTP en un AMD Ryzen AI 9 HX 370 (Strix Point, XDNA 2), Ubuntu 24.04, XRT y FastFlowLM 1.0.17, mediana de 7 ejecuciones:

| Petición | Posiciones por pregunta | Latencia mediana |
|---|---:|---:|
| 1 pregunta, texto corto | 44 | 28 ms |
| 5 preguntas, texto corto | 107 | 51 ms |
| 1 pregunta | 893 | 49 ms |
| 1 pregunta | 1.817 | 85 ms |
| 5 preguntas | 1.823 | 393 ms |
| 1 pregunta | 7.295 | 376 ms |
| 1 pregunta | 15.875 | 1,19 s |
| Imagen 640 x 426, 5 preguntas | 280 | 125 ms |
| Imagen 2560 x 1704 (con tiles), 5 preguntas | 1.816 | 543 ms |
| Clip de 4 s, 3 preguntas | 82 | 98 ms |
| Clip de 30 s, 3 preguntas | 403 | 153 ms |

## Requisitos de hardware

- Hardware objetivo: NPU AMD Ryzen AI (XDNA 2), por ejemplo Ryzen AI 9 HX 370 (Strix Point). Requiere XRT y FastFlowLM 1.0.17 o superior; no se documenta ejecución en GPU NVIDIA ni en CPU.
- Memoria: 859 MB de pesos; el servidor ocupa 0,3 GB tras la carga (el tower de visión y el codificador de audio se cargan en la primera petición que los usa) y alrededor de 1,8 GB en uso.
- VRAM: no aplica en el sentido habitual; el modelo reside en la NPU y en memoria del sistema. No hay datos de requisitos de memoria dedicada para GPU.
- Despliegue: `flm serve --decision d1-omni:600m` (opcionalmente junto a un modelo de chat) y API HTTP en `POST /v1/systemone`. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: ver la tabla de la sección anterior; cada pregunta se procesa en su propia pasada sobre el estado, por lo que el coste escala aproximadamente con el número de preguntas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| D1-Omni-600M-NPU2 (este paquete) | 769 M en metadatos Hub (587 M según model card) | 16.384 posiciones por pregunta | Decisión multimodal (texto, imagen, audio), bfp16 para NPU AMD | `lfm1.0` | Hugging Face, runtime FastFlowLM |
| LiquidAI/d1-omni-600M (upstream) | 587 M | 16.384 posiciones por pregunta | Decisión multimodal, fp32 | `lfm1.0` | Hugging Face |
| Modelos d1 mayores de LiquidAI | No disponible | No disponible | Decisión, con tipos de pregunta adicionales (texto, número, fecha, caja) | No disponible | Hugging Face |

La comparativa con modelos de otra familia (clasificadores zero-shot tipo NLI o LLMs pequeños usados como clasificadores) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no hace tool calling ni razonamiento multi-paso. Solo responde a preguntas de tipo `noul`, `choice` y `score`.
- Respuestas cercanas a un empate pueden cambiar respecto al upstream. La model card documenta el caso de la imagen de dos gatos: el upstream en fp32 responde "dos" (0,53) frente a "tres o más" (0,36), el upstream en bfloat16 queda en 0,49 / 0,41, y este paquete responde "tres o más" (0,58) frente a "dos" (0,31). La causa es el tower de visión de 8 bits; conviene verificar en imágenes propias las respuestas que importen.
- Con imágenes, el texto de estado y pregunta se recorta a 896 tokens, lo que limita el contexto textual disponible en peticiones con imagen.
- Una petición admite imágenes o un único clip de audio, no ambos; el audio se corta a 30 s y no se acepta AAC.
- Se rechazan con HTTP 422 vídeo, preguntas habladas y los tipos de pregunta de texto, número, fecha y caja de los modelos d1 mayores.
- Licencia `lfm1.0` (etiquetada como `other`): hay que revisar el archivo LICENSE del repositorio antes de uso comercial. La model card se interrumpe en la sección de licencia ("This package contains a conver..."), por lo que no se dispone del texto completo de las condiciones.
- Idiomas soportados no disponibles en los metadatos; no se puede asumir cobertura multilingüe.
- Sesgos conocidos y tasas de alucinación: no disponibles en la información proporcionada. Al devolver probabilidades, la calibración de los umbrales de decisión es responsabilidad de quien integra el modelo.
- El paquete está atado a la NPU AMD Ryzen AI (XDNA 2) y a FastFlowLM; no se documentan alternativas de despliegue en otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/D1-Omni-600M-NPU2
- Modelo base: https://huggingface.co/LiquidAI/d1-omni-600M
- Repositorio FastFlowLM: https://github.com/ROCm/FastFlowLM
- Guía con ejemplos de petición (bash, PowerShell, Python): https://fastflowlm.com/docs/models/d1/
- Resultados de latencia y precisión: https://fastflowlm.com/docs/benchmarks/d1_results/
