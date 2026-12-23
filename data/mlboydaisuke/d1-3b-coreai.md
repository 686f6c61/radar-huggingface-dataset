# mlboydaisuke/d1-3B-CoreAI

## Resumen

d1-3B-CoreAI es una adaptación del modelo de decisión d1-3B de Liquid AI, portada al runtime Core AI de Apple (sucesor de Core ML en iOS 27 y macOS 27) por el usuario mlboydaisuke. El modelo no genera texto: recibe un estado (texto, JSON, imágenes o una mezcla) y un conjunto de preguntas tipadas —`noul` (sí/no), `choice` (opciones con nombre) y `score` (niveles ordenados)— y devuelve una probabilidad calibrada para cada opción en un único forward pass, con cero tokens de salida.

Parte de LFM2.5-VL-3B: un codificador visual SigLIP2 de 27 capas y anchura 1.152, acoplado a un decodificador híbrido LFM2 de 30 capas (22 de convolución corta y 8 de atención con grouped-query attention), tamaño oculto 2.048 y vocabulario de 128.000 tokens. El port exporta el decodificador de texto como un grafo Core AI que procesa 64 token ids por llamada y devuelve el estado oculto tras la normalización final, sin cabeza de vocabulario; el host calcula el producto escalar contra las filas de embedding de los tokens de opción (tabla de 2.134 filas incluida) y aplica softmax.

Su relevancia radica en que permite ejecutar un modelo de decisión multimodal completamente en dispositivo (iPhone y Mac) con latencias de decenas de milisegundos por pregunta, sin generación autoregresiva, lo que lo hace adecuado para clasificación estructurada, enrutamiento y sistemas de decisión tipada en aplicaciones nativas de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: codificador SigLIP2 (27 capas, anchura 1.152) + decodificador híbrido LFM2 (30 capas: 22 conv. corta + 8 GQA), hidden size 2.048 |
| Parametros totales | 3B (modelo base LiquidAI/d1-3B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible (el grafo procesa 64 token ids por llamada) |
| Tipos de cuantizacion | fp16 (Mac, 5,56 GB) e int8 por bloques de 32 en lineales MLP (iPhone, 3,70 GB); proyecciones de atención en fp32 en ambas |
| Idiomas soportados | No disponibles |
| Licencia | LFM Open License v1.0 (lfm1.0, "other") |
| Formato de pesos | Bundles `.aimodel` de Core AI; tabla de filas de opción en safetensors fp32 (`head/option_rows.safetensors`, 2.134 × 2.048) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de LFM2.5-VL-3B: un codificador visual SigLIP2 de 27 capas y anchura 1.152 que procesa las imágenes por recortes (un grafo separado, una llamada por crop), y un decodificador híbrido LFM2 de 30 capas que combina 22 capas de convolución corta con 8 capas de grouped-query attention, con tamaño oculto de 2.048 y vocabulario de 128.000 tokens. Liquid AI realizó el post-entrenamiento para convertir el modelo base en un "decision model" que lee los logits de unos pocos tokens de opción en la última posición del prompt en lugar de generar texto.

El port a Core AI exporta el decodificador como un único grafo que acepta 64 token ids por llamada y devuelve el estado oculto tras la normalización final en todas las posiciones, sin cabeza de vocabulario. El host lee la última posición contra las filas de embedding de los tokens de opción (2.134 filas, fp32), toma el logit máximo de cada grupo de opción y aplica softmax sobre las opciones. La puerta de validación es la paridad de probabilidad con el código fp32 del proveedor: 393 preguntas de fixture, 120 retenidas y 24 sobre imágenes. Se distribuyen dos decodificadores con el mismo contrato: fp16 para Mac (5,56 GB) e int8 por bloques de 32 en las lineales MLP para iPhone (3,70 GB), ambos con las proyecciones de atención en fp32. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decisión tipada estructurada: responde preguntas `noul` (sí/no), `choice` (opciones con nombre) y `score` (niveles ordenados) devolviendo probabilidades calibradas por opción.
- Salida estructurada con forma System One: `{state, questions}` de entrada, `{answers, usage}` de salida, una respuesta tipada por pregunta.
- Multimodal: acepta texto, valores JSON, imágenes (procesadas por el codificador SigLIP2) o mezclas de ellos como estado.
- Cero tokens de generación: la decisión se obtiene en un único forward pass leyendo logits de tokens de opción.
- Soporte de hasta 1.639 opciones por pregunta mediante alias de un solo token.
- No genera texto libre, no hace tool calling ni razonamiento multi-paso en el sentido habitual de un LLM conversacional.
- Ejecución en dispositivo en iPhone y Mac mediante Core AI (GPU o Neural Engine).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de intenciones en asistentes de iOS: el modelo clasifica la petición del usuario entre un conjunto de opciones con nombre (`choice`) y devuelve la probabilidad de cada una, permitiendo decidir qué flujo activar sin generar texto.
- Moderación y clasificación de contenido en dispositivo: dada una imagen o texto como estado, responde preguntas `noul` (¿es seguro?, ¿contiene texto?, ¿es un documento?) con probabilidad calibrada, manteniendo los datos en el dispositivo.
- Extracción de atributos de imágenes: con una foto como estado, preguntas `choice` y `score` permiten etiquetar categorías (tipo de objeto, calidad, presencia de elementos) en una sola pasada.
- Validación de formularios y JSON: el modelo acepta un valor JSON como estado y responde preguntas tipadas sobre su corrección o categoría, útil en pipelines de validación en cliente.
- Sistemas de decisión multi-pregunta: con la forma System One se pueden lanzar varias preguntas sobre el mismo estado y obtener todas las respuestas en una pasada, adecuado para scoring y ranking de candidatos.
- Automatización de flujos en macOS: integrado en apps nativas, decide entre acciones o niveles de prioridad con latencias de ~48 ms por pregunta en iPhone 18 Pro, permitiendo interacciones en tiempo real.
- Clasificación de imágenes en el borde sin nube: el codificador SigLIP2 y el decodificador corren íntegramente en el dispositivo, útil en escenarios de privacidad o conectividad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el proveedor reporta resultados de benchmarks y velocidades, pero no se han re-medido en este port. Los únicos datos de rendimiento aportados son:

| Metrica | Valor |
|---|---|
| Latencia por pregunta (iPhone 18 Pro, decodificador int8mlp, 64 tokens/llamada) | 48,3 ms |
| Paridad de probabilidad con fp32 del proveedor (fixture) | max \|Δp\| 0,0039 (fp16 Mac) frente a 0,0197 (int8) |
| Especialización en Mac (fp16) | hasta 0,7 % más lento que el asset AOT |
| Especialización en Mac (int8mlp) | hasta 25,7 % más lento que el asset AOT |

## Requisitos de hardware

- VRAM/memoria: 5,56 GB para el decodificador fp16 (Mac) y 3,70 GB para el decodificador int8mlp (iPhone), más el codificador visual y la tabla de filas de opción (2.134 × 2.048 fp32).
- GPU recomendadas: hardware Apple con Core AI (iOS 27 / macOS 27); en iPhone 18 Pro se requiere el entitlement `com.apple.developer.kernel.increased-memory-limit` para la especialización en dispositivo y la carga de assets AOT.
- No está pensado para GPU NVIDIA ni para despliegue en servidores x86; no cabe en GPU consumer convencionales porque el formato `.aimodel` es específico de Core AI.
- Opciones de despliegue: runtime Core AI de Apple (GPU o Neural Engine); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 48,3 ms por pregunta en iPhone 18 Pro con el decodificador int8mlp a 64 tokens por llamada. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1-3B-CoreAI (este) | 3B | No disponible | Modelo de decisión multimodal en dispositivo | LFM Open License v1.0 | Hugging Face (Core AI) |
| LiquidAI/d1-3B | 3B | No disponible | Modelo de decisión multimodal (original) | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM2.5-VL-3B | 3B | No disponible | Vision-language generativo | LFM Open License v1.0 | Hugging Face |

La comparativa con modelos de decisión de otros proveedores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No genera texto: no sirve para tareas conversacionales, resumen, traducción ni generación de código.
- El grafo procesa 64 token ids por llamada; estados o preguntas más largos requieren gestión por parte del host.
- Requiere Core AI (iOS 27 / macOS 27) y hardware Apple; no es portable a otros runtimes sin re-exportación.
- En iPhone 18 Pro es obligatorio el entitlement `com.apple.developer.kernel.increased-memory-limit`; sin él no cargan la especialización ni los assets AOT.
- El decodificador int8mlp en Mac se especializa hasta un 25,7 % más lento que su asset AOT; el fp16 es la opción recomendada en Mac.
- La licencia LFM Open License v1.0 impone condiciones de uso comercial que deben revisarse antes de producción.
- Riesgo de alucinación y sesgos: no se han documentado en la información disponible; al tratarse de un modelo de decisión, el riesgo se manifiesta como clasificaciones erróneas con probabilidad calibrada.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- El modelo es un port de terceros (mlboydaisuke) sobre d1-3B de Liquid AI; la validez de la paridad se limita a los conjuntos de fixture reportados (393 + 120 + 24 preguntas).

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/d1-3B-CoreAI
- Modelo base: https://huggingface.co/LiquidAI/d1-3B/tree/da1fe36a861f24690f27f622dca1d8688503d113
- Modelo base alternativo: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Benchmark de referencia citado: https://github.com/john-rocky/apple-silicon-llm-bench
