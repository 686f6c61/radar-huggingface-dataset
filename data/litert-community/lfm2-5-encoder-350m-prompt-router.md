# litert-community/LFM2.5-Encoder-350M-Prompt-Router

## Resumen

LFM2.5-Encoder-350M-Prompt-Router es un modelo encoder de 350 millones de parametros desarrollado por LiquidAI y orientado a una tarea muy concreta: el enrutado zero-shot de prompts. En lugar de clasificar texto con etiquetas fijas entrenadas de antemano, el modelo compara la representacion del prompt con la representacion de cada "lane" (categoria) definida en texto libre y devuelve un logit por lane, lo que permite cambiar el conjunto de destinos sin reentrenar.

Esta ficha corresponde a la conversion publicada por la comunidad litert-community a formato LiteRT (`.tflite`) para inferencia on-device en movil y escritorio. La conversion mantiene las dos firmas `route_128` y `route_512` con batch 1, hasta 8 lanes por pasada y una unica pasada de CPU, y ofrece dos variantes: `wi8fc` (int8 dynamic-range, 365 MB) y `fp16` (713 MB).

Su relevancia practica es que un router de prompt de 350M en int8 con 34,5 ms por pasada en Apple M4 Max permite clasificar y despachar peticiones en el propio dispositivo, sin llamar a un modelo grande ni exponer el prompt a un servicio remoto. La tarea de routing es un componente de infraestructura habitual en sistemas multiagente, enrutado de herramientas (tool calling) y filtrado previo de peticiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder (familia LFM2/LFM2.5 Encoder, texto); formato de inferencia LiteRT / TFLite |
| Parametros totales | 350M (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 o 512 tokens, segun firma (`route_128` / `route_512`) |
| Tipos de cuantizacion | `wi8fc` (int8 dynamic-range en linears + embedding, convs en float, 365 MB) y fp16 (pesos fp16, computo float, 713 MB) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | `.tflite` (LiteRT) y `tokenizer.json` de Hugging Face |

Detalles adicionales de la conversion:

| Aspecto | Valor |
|---|---|
| Firmas de entrada | `route_128`, `route_512` (batch 1, right-padded) |
| Lanes maximos | 8 |
| Tensores de entrada | `input_ids` int32 [1,S], `attention_mask` int32 [1,S], `text_pool` float32 [1,1,S], `category_pool` float32 [1,8,S] |
| Tensor de salida | float32 [1,8] (un logit por slot de lane) |
| Libreria | `ai-edge-litert` (interpreter / SignatureRunner) |
| Tamano del repo | 3,1 GB |

## Arquitectura y entrenamiento

El modelo base, `LiquidAI/LFM2.5-Encoder-350M-Prompt-Router`, es un encoder de la familia LFM2.5 de LiquidAI, con 350 millones de parametros y una cabeza de clasificacion orientada a routing zero-shot. La conversion a LiteRT anade a la topologia del modelo dos matrices de pooling adicionales en la entrada: `text_pool`, que actua como pooling por media sobre los tokens del prompt, y `category_pool`, con una fila por lane (hasta 8) que hace el pooling por media sobre los tokens de esa lane. De este modo, tanto el prompt como cada categoria se representan por un unico vector mean-pooled y el modelo genera un logit por lane.

El prompt se formatea de forma determinista con el prefijo `Categories:\n- <lane 1>\n- <lane 2>...\n\nText:\n<prompt>` y se tokeniza con el `tokenizer.json` estandar de Hugging Face. El softmax se aplica unicamente sobre las N primeras lanes reales, ya que las filas no usadas de `category_pool` producen un logit de sesgo constante que hay que ignorar. No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO. Tampoco se documenta ninguna tecnica de decodificacion especulativa ni atencion lineal.

## Capacidades

- Enrutado zero-shot de prompts: dada una lista de lanes en texto libre, devuelve una probabilidad por lane en una sola pasada.
- Hasta 8 lanes por invocacion, con un maximo de 128 o 512 tokens (prompt + categorias) segun la firma elegida.
- Clasificacion de texto generica (`pipeline_tag: text-classification`) reutilizando la misma cabeza.
- Funcionamiento completamente offline y local: no requiere red ni servicio externo durante la inferencia.
- Ejecucion en CPU movil y de escritorio; la variante fp16 tambien esta preparada para compilacion AOT en NPU de Snapdragon (Hexagon).
- No realiza generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling. Es un encoder, no un LLM generativo.
- Soporte multilingue: no disponible (no consta en la model card).

## Casos de uso

- Enrutado previo a un orquestador multiagente: antes de llamar a un modelo grande, se clasifica la peticion del usuario contra lanes como "soporte tecnico", "ventas", "facturacion" o "charla general" en 34,5 ms (route_128) en Apple M4 Max, y solo se invoca al agente correspondiente.
- Seleccion de herramienta en un pipeline de tool calling: las herramientas disponibles se describen como lanes en texto libre y el router decide cual es la mas probable antes de ejecutar la llamada, reduciendo el numero de tokens enviados al LLM principal.
- Filtrado de seguridad y moderacion en el dispositivo: definir lanes como "contenido permitido", "requiere revision" o "bloqueado" y descartar peticiones antes de que salgan del terminal, con la ventaja de que el prompt no abandona el movil.
- Clasificacion de tickets y correo entrante en aplicaciones de escritorio: el modelo int8 de 365 MB corre en CPU sin GPU y puede etiquetar cada mensaje en una pasada, usando lane slots distintos a los del producto servidor.
- Ahorro de energia y de red en aplicaciones moviles: con 145 ms por pasada en iPhone 17 Pro (route_512) y 34,5 ms en M4 Max (route_128), el router cabe en el presupuesto de latencia de una interaccion movil sin enviar datos a la nube.
- Investigacion sobre routing dinamico: permite experimentar con definiciones de lanes nuevas sin reentrenar el encoder, ya que las categorias se especifican en texto libre en cada llamada.
- Prototipado de clasificadores sin datos etiquetados: se define el conjunto de etiquetas en la primera llamada y se evalua la calidad del zero-shot antes de invertir en fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card solo reporta metricas de latencia de la conversion:

| Dispositivo | Hilos | `route_128` | `route_512` | Variante |
|---|---|---|---|---|
| Apple M4 Max (macOS) | 8 | 34,5 ms | 112,3 ms | `wi8fc` (int8) |
| iPhone 17 Pro | 6 | no medido | 145 ms | `wi8fc` (int8) |

Las cifras de Mac corresponden a la mediana de 20 ejecuciones en caliente con `ai-edge-litert` 2.1.6 y XNNPACK, con la maquina en reposo.

## Requisitos de hardware

- VRAM/RAM para inferencia: no se especifica. Los ficheros ocupan 365 MB (`wi8fc`) y 713 MB (fp16) en disco; el consumo en memoria durante la ejecucion no consta en la model card.
- GPU recomendadas: el modelo esta pensado para CPU. La variante fp16 se ejecuta en la NPU Hexagon de Snapdragon mediante compilacion AOT, segun la model card.
- Consumer GPU: no aplica al ser un modelo on-device; no se documenta despliegue en GPU de Nvidia.
- Opciones de despliegue: `ai-edge-litert` en Python (`Interpreter` y `SignatureRunner`), runtime LiteRT en Android/iOS con las mismas firmas `route_128` y `route_512`, y NPU de Snapdragon con compilacion AOT de la variante fp16.
- Latencia estimada: 34,5 ms y 112,3 ms en Apple M4 Max con 8 hilos (route_128 y route_512); 145 ms en iPhone 17 Pro con 6 hilos para route_512.
- Dependencias: `pip install ai-edge-litert numpy "tokenizers<1" huggingface_hub`.

## Comparativa con modelos similares

No hay datos de rendimiento del modelo en la informacion disponible, por lo que no se puede comparar calidad de clasificacion frente a alternativas. La comparacion se limita a caracteristicas estructurales:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| litert-community/LFM2.5-Encoder-350M-Prompt-Router | 350M | 128 / 512 tokens (firmas) | lfm1.0 | Hugging Face, LiteRT (.tflite) |
| LiquidAI/LFM2.5-Encoder-350M-Prompt-Router | 350M | no disponible | lfm1.0 | Hugging Face (modelo base, sin conversion LiteRT) |
| Otros clasificadores de texto on-device | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Al ser un encoder de clasificacion, no genera texto: no puede usarse como LLM ni como modelo de razonamiento.
- Ventana muy corta: como maximo 512 tokens (o 128 en `route_128`) contando prompt y categorias juntas; si la tokenizacion supera `seq_len`, el script de ejemplo aborta.
- Maximo de 8 lanes por invocacion; la fila no usada de `category_pool` produce un logit de sesgo constante que hay que excluir del softmax, algo que la integracion debe implementar explicitamente.
- El formato de prompt es fijo (`Categories:\n- ...\n\nText:\n...`) y el calculo de `text_pool` y `category_pool` depende de los offsets del tokenizer; cualquier desviacion degrada el resultado sin aviso.
- Riesgo de alucinacion en rutas: el modelo siempre devuelve un logit por lane, aunque el prompt no encaje en ninguna, y no se documenta un umbral de rechazo ("ninguna de las anteriores").
- Sesgos: no se documenta ninguna evaluacion de sesgo, ni de cobertura idiomatica (idiomas soportados no disponibles).
- Licencia lfm1.0 (`license_name: lfm1.0`, `license: other`): es necesario revisar el `LICENSE` del repositorio antes de cualquier uso comercial o redistribucion, especialmente al tratarse de un derivado cuantizado.
- La variante fp16 puede no caber en los limites de memoria de CPU de telefono segun la propia model card, que recomienda int8 para movil.
- La cuantizacion int8 dynamic-range no conserva los pesos originales; no hay informe de la perdida de calidad frente al modelo base.

## Enlaces

- Repositorio LiteRT: https://huggingface.co/litert-community/LFM2.5-Encoder-350M-Prompt-Router
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-Prompt-Router
- Demo de prompt routing: https://huggingface.co/spaces/LiquidAI/prompt-routing
