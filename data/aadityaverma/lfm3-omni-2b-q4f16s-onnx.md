# aadityaverma/LFM3-Omni-2B-q4f16s-ONNX

## Resumen

LFM3-Omni-2B-q4f16s-ONNX es una cuantizacion comunitaria en formato ONNX del decodificador de texto del modelo multimodal LiquidAI/LFM3-Omni-2B-ONNX, publicada por el usuario aadityaverma. El objetivo es reducir el peso de los ficheros de pesos para que el modelo pueda ejecutarse en el navegador mediante WebGPU con onnxruntime-web en equipos con 8 GB de memoria, algo que la version oficial de Liquid AI no consigue con fluidez en ese entorno.

El modelo base es LFM3-Omni-2B, un modelo any-to-any de Liquid AI con aproximadamente 2.000 millones de parametros que combina decodificador de texto, codificador de vision, codificador de audio y decodificadores auxiliares (profundidad y codec de voz). Esta variante solo incluye el decodificador de texto; las entradas de imagen, video y audio y la salida de voz requieren los grafos laterales del export oficial.

Es relevante porque demuestra una via practica de inferencia local de un modelo de 2B en navegador con aceleracion WebGPU: reduce el fichero de pesos de 1.413 MB a 1.116 MB (-21%) re-cuantizando a 4 bits todos los pesos que el export oficial dejaba en 8 bits, a cambio de recortar la ventana de contexto de 128.000 a 32.768 tokens. En un Apple M1 de 8 GB con Chrome pasa de unos 0,1 tok/s a 22-24 tok/s de decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer con 11 capas de atencion y 13 capas convolucionales (extraidas de los tensores de cache del decode); no se detalla la arquitectura completa en la informacion disponible |
| Parametros totales | ~2B (segun el nombre del modelo base; no se especifica el desglose exacto) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (reducida desde 128.000 del export oficial) |
| Tipos de cuantizacion | 4 bits asimetrico, bloque 32 (`MatMulNBits`), con f16 en caches; sin capas en 8 bits |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`), con condiciones; uso comercial solo para entidades con ingresos anuales inferiores a 10 millones de USD |
| Formato de pesos | ONNX con datos externos (`onnx/decoder_q4f16s.onnx` + `onnx/decoder_q4f16s.onnx_data`), ejecutable con onnxruntime y onnxruntime-web (WebGPU) |

## Arquitectura y entrenamiento

Esta publicacion no entrena ningun modelo: es una re-cuantizacion post-entrenamiento del decodificador de texto de LiquidAI/LFM3-Omni-2B-ONNX. Segun la model card, todos los pesos `MatMulNBits` que el export oficial mantenia en 8 bits (la `lm_head` junto con el embedding de tokens, 12 capas `down_proj` de MLP y algunas proyecciones q/k/v de atencion) se han re-cuantizado a 4 bits asimetricos con bloque 32, respetando el propio layout de 4 bits del export. Ademas, las tablas rotatorias se han recortado a 32.768 posiciones, lo que explica la reduccion de contexto.

El grafo resultante mantiene 11 capas de atencion con caches clave/valor de forma `[1, 4, past, 128]` en fp16 y 13 capas convolucionales con cache `[1, 2048, 7]` en fp16, y acepta ademas entradas multimodales (`image_features`, `video_features`, `audio_features` de 2048 dimensiones y `audio_out_codes` de 12 codigos) que el decodificador puede recibir desde los grafos laterales del export oficial. El proceso de conversion esta documentado en `recipe/shrink.py` y validado con `recipe/compare.py`, ambos ejecutables en CPU con `onnx` y `onnxruntime`. No se detallan datos de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF, DPO) del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en modo greedy, con prefill troceado en bloques de como maximo 1.024 tokens.
- Decodificacion de contexto largo de hasta 32.768 tokens mediante caches clave/valor y caches convolucionales persistentes.
- Generacion de codigo (validado con un prompt de funcion factorial en Python) y tareas de conteo y respuesta directa.
- Generacion de salidas estructuradas, como JSON de un widget de interfaz (validado en las pruebas de comparacion).
- Capacidad multimodal en el decodificador: acepta caracteristicas de imagen, video y audio y codigos de salida de audio, siempre que se conecten los grafos laterales (`vision_encoder_q8`, `audio_encoder`, `depth_decoder`, `codec_decoder`) del export oficial.
- Ejecucion completamente en el dispositivo del usuario, sin servidor, mediante onnxruntime-web con WebGPU.
- Soporte de `position_ids`, `attention_mask` y `logits_to_keep` en cada paso de decodificacion.

## Casos de uso

- Chat local en navegador: mediante onnxruntime-web y WebGPU, el decodificador se integra en una aplicacion web (el autor aporta el motor de referencia en `src/lfm3/` de pocagi) y permite conversar sin salida a red, algo util para datos sensibles que no deben salir del equipo.
- Pruebas y prototipado de aplicaciones any-to-any en el cliente: al aceptar `image_features`, `video_features`, `audio_features` y `audio_out_codes`, sirve para validar en el navegador el flujo completo de un asistente multimodal antes de desplegar los grafos laterales en servidor.
- Generacion de codigo asistida en herramientas web: el modelo responde correctamente a prompts de codigo (funcion factorial en Python en la comparacion) con 22-24 tok/s en un M1, suficiente para autocompletado interactivo en un editor web.
- Extraccion de respuestas directas y tareas cortas de razonamiento: prompts como contar del 1 al 20 o responder "OK" se resuelven con 100% de coincidencia respecto al decodificador oficial, por lo que es adecuado para tareas de respuesta breve en las que la latencia importa.
- Generacion de JSON para interfaces dinamicas: la prueba de widget de interfaz en JSON muestra que el modelo produce salidas estructuradas coherentes, aprovechable en formularios o configuradores que generan su esquema en el cliente.
- Demostraciones educativas y articulos tecnicos: el par de scripts `shrink.py` y `compare.py` permite reproducir y auditar el efecto de la cuantizacion a 4 bits sobre logits y tokens, un recurso practico para explicar tecnicas de cuantizacion en un blog.
- Almacenamiento reducido en aplicaciones de escritorio: un fichero de 1.116 MB frente a 1.413 MB facilita empaquetar el modelo en instaladores o PWA sin depender de servidores.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Solo publica una comparacion de fidelidad frente al decodificador oficial en ONNX Runtime CPU, decodificacion greedy, 32 tokens nuevos y 5 prompts:

| Prompt | Top-1 siguiente token | Solapamiento top-5 | Coseno de logits | Tokens identicos | Primera diferencia |
|---|---|---|---|---|---|
| Reply with OK. | igual | 5/5 | 0.99929 | 100% | ninguna |
| Count from 1 to 20. | igual | 5/5 | 0.99956 | 100% | ninguna |
| Widget de interfaz de prestamo en JSON | igual | 5/5 | 0.99947 | 17% | token 4 (campo valido alternativo) |
| Capital de Francia, una frase | igual | 5/5 | 0.99957 | 100% | ninguna |
| Funcion factorial en Python | igual | 5/5 | 0.99946 | 100% | ninguna |

Acuerdo medio de tokens: 0,834. El propio autor advierte que esta prueba no constituye un benchmark completo y que la `lm_head` en 4 bits puede alterar decisiones ajustadas, como muestra el prompt del widget. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria estimada: el fichero de pesos ocupa 1.116 MB, por lo que cabe holgadamente en GPUs de 4 GB o mas; el autor ha validado el uso en un Apple M1 de 8 GB de memoria unificada.
- GPU recomendadas: Apple M1 (8 GB) con Chrome y WebGPU es el entorno medido; no se proporcionan mediciones para NVIDIA u otras plataformas. La model card indica que los telefonos moviles son, por norma general, demasiado pequenos para ejecutar un modelo de 2B en una pestaña de navegador, especialmente en iOS.
- Cabe en GPU de consumo: si, en equipos con 8 GB de memoria (validado en M1); para GPUs dedicadas el requisito de VRAM seria de al menos 2 GB contando pesos y caches, aunque no hay mediciones.
- Opciones de despliegue: onnxruntime-web con WebGPU (version 1.31 o superior, por los kernels WebGPU de algunas operaciones), onnxruntime en CPU para las pruebas de `compare.py`; el modelo exporta caches con `preferredOutputLocation: "gpu-buffer"`.
- Latencia y throughput medidos: en Chrome WebGPU sobre Apple M1 de 8 GB con otros navegadores abiertos, frente a ~0,1 tok/s del export oficial (que intercambia pesos en cada pasada), esta variante alcanza 22-24 tok/s de decodificacion y ~130 ms de prefill en caliente. Se advierte de una primera ejecucion lenta tras recargar por el paginado de pesos por parte del sistema operativo, que se mitiga con una generacion de calentamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-Omni-2B-q4f16s-ONNX (esta ficha) | ~2B | 32.768 | ONNX q4f16s (1.116 MB) | LFM 1.0 | Solo decodificador de texto; 22-24 tok/s en M1/Chrome WebGPU |
| LiquidAI/LFM3-Omni-2B-ONNX (oficial) | ~2B | 128.000 | ONNX q4f16 (1.413 MB) | LFM 1.0 | Export completo con grafos de vision, audio y codec; ~0,1 tok/s en M1/Chrome segun el autor |
| Otros modelos de 2B para navegador | No disponible | No disponible | No disponible | No disponible | No hay datos en la informacion proporcionada para comparar con alternativas de misma categoria |

La unica comparativa documentada es frente al decodificador oficial del modelo base. No se dispone de datos de otros modelos on-device equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo contiene el decodificador de texto: sin los grafos laterales del export oficial no hay entrada de imagen, video ni audio ni salida de voz, pese a que la etiqueta de pipeline sea any-to-any.
- Contexto reducido a 32.768 tokens frente a los 128.000 del export oficial, por el recorte de las tablas rotatorias.
- La cuantizacion de la `lm_head` y del embedding a 4 bits puede cambiar decisiones ajustadas: en la prueba del widget de interfaz el primer token divergente llega en la posicion 4, con acuerdo medio de tokens de 0,834 frente al original.
- No es un lanzamiento oficial de Liquid AI y no ha sido evaluado mas alla de la comprobacion de 5 prompts descrita; no hay benchmarks academicos.
- Medido en una sola maquina (Apple M1, 8 GB, Chrome, macOS 14); el rendimiento en otras plataformas no esta verificado.
- La licencia LFM Open License v1.0 permite uso, modificacion y redistribucion con condiciones, pero el uso comercial se limita a entidades con ingresos anuales inferiores a 10 millones de USD; conviene revisar `LICENSE` antes de un uso comercial.
- "LFM" y "Liquid AI" son marcas de Liquid AI; se usan aqui solo para identificar el modelo de origen.
- En maquinas con poca memoria, la primera ejecucion tras una recarga puede ser lenta por el paginado de pesos; es necesario un calentamiento previo.
- El decodificador requiere alimentar de vuelta `present_*` como `past_*` en cada paso y prefill en bloques de como maximo 1.024 tokens; el motor debe implementar esa gestion de caches.
- La plantilla de chat incluye etiquetas de generacion en Jinja que son marcadores de entrenamiento y deben eliminarse si el motor Jinja no las soporta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aadityaverma/LFM3-Omni-2B-q4f16s-ONNX
- Modelo base oficial: https://huggingface.co/LiquidAI/LFM3-Omni-2B-ONNX
- Aplicacion pocagi: https://github.com/aadityaverma/pocagi
- Motor de referencia en pocagi: https://github.com/aadityaverma/pocagi/tree/main/src/lfm3
- Fichero de licencia: LICENSE dentro del repositorio del modelo
