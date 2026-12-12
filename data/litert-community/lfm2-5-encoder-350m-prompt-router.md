# litert-community/LFM2.5-Encoder-350M-Prompt-Router

## Resumen

LFM2.5-Encoder-350M-Prompt-Router es un modelo encoder de 350 millones de parametros desarrollado originalmente por LiquidAI y convertido a LiteRT (`.tflite`) por la comunidad litert-community para inferencia en dispositivo. Su funcion no es generar texto, sino actuar como clasificador de prompts: recibe un texto y una lista de hasta 8 "carriles" (lanes) definidos en lenguaje natural, y devuelve una puntuacion de pertenencia para cada uno. Es un router zero-shot, es decir, no requiere entrenamiento adicional para definir nuevas categorias.

El modelo resuelve un problema concreto en arquitecturas de agentes y sistemas multi-modelo: decidir a que modelo, herramienta o pipeline enviar cada consulta sin entrenar un clasificador especifico. Al estar empaquetado en formato LiteRT con variantes int8 (365 MB) y fp16 (713 MB), esta pensado para ejecutarse en CPU de moviles, portatiles y NPUs de Qualcomm Snapdragon, no en servidores con GPU.

La relevancia actual viene de dos frentes: por un lado, la popularizacion de sistemas de routing de prompts en produccion (enrutar a modelos baratos vs. caros, a agentes especializados, etc.); por otro, la demanda de inferencia local en edge sin depender de la nube. Este modelo cubre ambos con un coste computacional minimo (decenas de milisegundos por pasada en CPU moderna).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base LiquidAI LFM2.5-Encoder), con cabezas de pooling para texto y categorias |
| Parametros totales | 350M (segun nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 o 512 tokens segun firma (`route_128` / `route_512`) |
| Tipos de cuantizacion | int8 dynamic-range (`wi8fc`, 365 MB) y fp16 (713 MB) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | TFLite (`.tflite`), tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer que hereda del LFM2.5-Encoder de LiquidAI. La innovacion principal no esta en el backbone sino en la interfaz de inferencia: el modelo recibe cuatro tensores simultaneamente. `input_ids` y `attention_mask` codifican la concatenacion de la lista de carriles y el prompt en un formato fijo (`Categories:\n- <lane 1>\n- <lane 2>…\n\nText:\n<prompt>`). Los otros dos tensores, `text_pool` y `category_pool`, son matrices de pesos de mean-pooling que indican al modelo que tokens pertenecen al prompt y que tokens pertenecen a cada carril. La salida es un vector de 8 logits, uno por slot de carril; los carriles no usados generan un logit de sesgo constante que debe ignorarse aplicando softmax solo sobre los N carriles reales.

Esta construccion permite que el mismo modelo, en una sola pasada de CPU, puntue el prompt contra todos los carriles a la vez, sin necesidad de ejecutar el encoder una vez por categoria. El entrenamiento original de LiquidAI no esta detallado en la informacion disponible (no se especifican tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO). La conversion a LiteRT usa cuantizacion int8 dynamic-range en linears y embeddings, manteniendo convoluciones en float, y una variante fp16 con computo float para escritorio y NPU.

## Capacidades

- Clasificacion zero-shot de prompts contra hasta 8 categorias definidas en texto libre.
- Routing de prompts a modelos, herramientas o pipelines en sistemas de agentes.
- Puntuacion simultanea de multiples carriles en una sola pasada (no requiere N inferencias).
- Soporte de dos longitudes de secuencia: 128 tokens (baja latencia) y 512 tokens (prompts largos).
- Inferencia en CPU de movil, escritorio y NPU Qualcomm Hexagon (variante fp16 compilada AOT).
- Ejecucion local sin conexion a red (on-device).
- No genera texto, no hace tool calling, no soporta agentes multi-step por si mismo; es un componente de clasificacion dentro de un sistema mayor.
- Capacidades multilingues: no disponibles (no especificadas en la informacion proporcionada).

## Casos de uso

- Routing de consultas en atencion al cliente: el modelo clasifica cada mensaje entrante en carriles como "facturacion", "soporte tecnico", "reclamaciones" o "small talk" en una pasada de 34-145 ms, y el sistema deriva al agente o modelo adecuado sin entrenar un clasificador supervisado.
- Enrutado coste-eficiente en pipelines LLM: decidir si una consulta va a un modelo pequeno local o a un modelo grande en la nube, reduciendo coste de inferencia en produccion. El router corre en CPU del propio servidor de borde.
- Clasificacion de intenciones en asistentes de voz o chat en movil: al ejecutarse en LiteRT sobre CPU de telefono (145 ms en iPhone 17 Pro para 512 tokens), permite decidir la accion localmente antes de llamar a un servicio remoto.
- Moderacion y triaje de contenido: clasificar prompts de usuario en carriles como "consulta medica", "consejo legal", "contenido sensible" para aplicar politicas o derivar a revision humana.
- Routing en sistemas multi-agente: dado un conjunto de agentes especializados (codigo, datos, busqueda web, redaccion), el modelo asigna cada tarea al agente correspondiente sin reentrenamiento al anadir nuevos agentes (basta con describir el nuevo carril en texto).
- Filtrado previo en pipelines RAG: decidir si una pregunta pertenece al dominio cubierto por el indice documental antes de ejecutar la busqueda vectorial, ahorrando latencia y coste.
- Enrutado en dispositivos IoT o embedded: la variante int8 de 365 MB cabe en dispositivos con recursos limitados y permite clasificacion local sin enviar datos a la nube (privacidad).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta latencias de inferencia:

| Dispositivo | Hilos | `route_128` | `route_512` |
|---|---|---|---|
| Apple M4 Max (macOS) | 8 | 34,5 ms | 112,3 ms |
| iPhone 17 Pro | 6 | no medido | 145 ms |

Las cifras de Mac son la mediana de 20 ejecuciones en caliente con `ai-edge-litert` 2.1.6 y XNNPACK. La cifra de iPhone proviene de la verificacion on-device con la API C de TFLite. No se reportan metricas de precision (accuracy, F1) del routing.

## Requisitos de hardware

- VRAM: no aplica (modelo para CPU y NPU, no GPU). Memoria RAM estimada: ~365 MB para la variante int8 y ~713 MB para fp16.
- GPU recomendadas: no aplica; el modelo esta empaquetado para LiteRT en CPU y NPU Qualcomm Hexagon.
- Cabe en cualquier movil moderno (iPhone 17 Pro medido) y en CPU de escritorio (Apple M4 Max medido). La variante fp16 puede exceder limites de memoria en CPU de algunos telefonos (por el desempaquetado fp32 por firma de XNNPACK); en esos casos usar la int8.
- Opciones de despliegue: runtime LiteRT (`ai-edge-litert` en Python, APIs SignatureRunner en Android/iOS), TFLite C API, y compilacion AOT para NPU Snapdragon Hexagon (variante fp16).
- Latencia: 34,5 ms (`route_128`) y 112,3 ms (`route_512`) en Apple M4 Max con 8 hilos; 145 ms (`route_512`) en iPhone 17 Pro. Throughput no reportado pero implicito: ~9 req/s en M4 Max para 128 tokens y ~7 req/s para 512 tokens en un solo hilo de proceso.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia cualitativa, este modelo se situa en la categoria de clasificadores de texto pequenos para routing on-device, donde alternativas habituales serian clasificadores BERT-mini o destilados, pero no se aportan datos comparativos verificables. Indico "no disponible" para evitar inventar cifras.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, solo logits de clasificacion. No sirve para tareas de generacion, codigo, matematicas ni razonamiento.
- Limite duro de 8 carriles por invocacion; para mas categorias hay que encadenar varias llamadas o agrupar.
- Longitud de contexto maxima de 512 tokens; prompts mas largos deben truncarse y pueden degradar la clasificacion.
- El softmax debe aplicarse solo sobre los carriles reales: los slots no usados producen un logit de sesgo constante que hay que ignorar, lo que introduce un error facil de cometer en integraciones.
- Idiomas soportados no documentados; no se garantiza calidad multilingue.
- Licencia lfm1.0 (license: other): es necesario revisar los terminos del archivo LICENSE del repositorio antes de uso comercial; no es una licencia permisiva estandar.
- No se han publicado metricas de precision del routing, por lo que el rendimiento cualitativo en dominios concretos debe validarse empiricamente antes de produccion.
- La variante fp16 puede fallar por memoria en CPU de telefonos; usar int8 en esos casos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea cuando los carriles son ambiguos o solapados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-Encoder-350M-Prompt-Router
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-Prompt-Router
- Demo Space de routing: https://huggingface.co/spaces/LiquidAI/prompt-routing
- Licencia (archivo LICENSE en el repo): https://huggingface.co/litert-community/LFM2.5-Encoder-350M-Prompt-Router/blob/main/LICENSE
