# litert-community/LFM2.5-VL-3B

## Resumen

LFM2.5-VL-3B en formato LiteRT-LM es la conversion del modelo vision-lenguaje LiquidAI/LFM2.5-VL-3B de LiquidAI a `.litertlm`, el formato de ejecucion on-device de LiteRT-LM, el runtime de Google AI Edge (antes TensorFlow Lite). La conversion la mantiene la comunidad litert-community, no el autor original del modelo, y esta pensada para inferencia en dispositivo: moviles Android, portatiles con GPU (WebGPU) y CPU de escritorio y servidor.

El modelo combina un decodificador de texto de arquitectura hibrida de 3.000 millones de parametros con un codificador visual y un adaptador de vision, lo que permite entrada image-text-to-text (preguntas sobre imagenes, captions, OCR, localizacion y conteo de objetos). Con 3.822 descargas y actualizacion el 29 de diciembre de 2026, el paquete mas ligero pesa 2,37 GB en cuantizacion int4, lo que lo coloca en la franja de modelos que caben completos en la memoria de un telefono de gama alta o en un Mac.

Su relevancia actual es practica: la model card documenta latencias medidas en dispositivo (20 tok/s de decodificacion en GPU de Galaxy S26, 0,33 s de TTFT) y trae un aviso importante sobre un fallo de grafo de vision en las variantes sin el sufijo `fixB` que hace que solo llegue al modelo el cuarto superior de la imagen. Quien lo vaya a usar en produccion debe leer esa seccion antes de elegir fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida (decodificador de texto hibrido tipo Liquid + codificador visual y adaptador de vision) |
| Parametros totales | 3B (segun nombre del modelo; desglose no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 e int8 (ficheros .litertlm) |
| Idiomas soportados | No disponible |
| Licencia | lfm-open-license-v1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | LiteRT-LM (.litertlm); variantes int4, int4_fixB, int8, int8_fixB, con sufijo `_v0200` para LiteRT-LM 0.20.0 o posterior |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-VL-3B, un vision-lenguaje de 3.000 millones de parametros con decodificador de texto de arquitectura hibrida (etiquetas `hybrid` y `liquid` en el repo) al que se anaden codificador visual y adaptador de vision. Los ficheros `.litertlm` empaquetan el decodificador de texto, el codificador de vision, el adaptador y los metadatos de placeholder de imagen del tokenizador, de modo que la inferencia con imagen funciona extremo a extremo con el runner `litert-lm run … --attachment`.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO para el modelo base. La conversion a LiteRT-LM no altera el entrenamiento: es un proceso de cuantizacion y exportacion. Si hay detalles documentados de la innovacion concreta de la arquitectura hibrida de LiquidAI (mecanismos de mezcla de atencion y convolucion recurrente), no aparecen en esta model card.

## Capacidades

- Generacion de texto a partir de entrada image-text-to-text (descripcion de imagenes, preguntas y respuestas visuales).
- OCR y lectura de texto en imagenes: la model card cita como caso validado la respuesta sobre una imagen con la palabra "CAT" en mayusculas negras sobre fondo blanco.
- Localizacion de objetos con coordenadas de caja: en un Pixel 11 Pro con LiteRT-LM 0.20.1 el fichero `int4_fixB_v0200` respondio a dos peticiones de localizacion devolviendo una caja por peticion.
- Conteo y enumeracion de objetos, con la salvedad del fallo de grafo de vision en las variantes sin `fixB`.
- Dialogo multi-turno con separacion de roles prompt/respuesta y uso de cache de sesion (`--cache`).
- Ejecucion en multiples backends segun dispositivo: GPU (WebGPU en Mac, GPU de movil), CPU, y NPU en telefonos Snapdragon SM8850 o Google Tensor G6 mediante paquetes AOT y split-cache.
- Ejecucion en navegador mediante el demo web de LiteRT-LM, con el fichero del branch `web`.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Descripcion automatica de imagenes en aplicaciones moviles: integrado en una app Android mediante `com.google.ai.edge.litert:litert`, el modelo genera captions y respuestas sobre fotos del usuario sin salir del dispositivo, con 2,37 GB de peso y sin coste de red ni requisitos de privacidad de subida a la nube.
- Accesibilidad para personas con discapacidad visual: la consulta sobre una imagen se responde localmente en unos 0,33–0,36 s de TTFT en GPU de movil y 20 tok/s de decodificacion, lo que permite una experiencia conversacional fluida en un telefono de gama alta.
- Digitalizacion y OCR de documentos en campo: procesamiento de recibos, etiquetas o carteles en un portatil o movil con backend CPU, sin conectividad, tomando el fichero `int4_fixB_v0200` incluso cuando la calidad de la accion posicional no es critica.
- Prototipado rapido en navegador: el demo web de LiteRT-LM permite probar el modelo sin instalar nada, descargando 2,35 GB desde el branch `web`; util para validar prompts antes de integrar en produccion.
- Inferencia en portatiles Mac: con `uvx --from litert-lm==0.20.0 litert-lm run --backend gpu` sobre WebGPU el modelo se ejecuta en M4 Max sin cargar el stack de PyTorch, alejandose de requisitos de VRAM y de instalacion de CUDA.
- Evaluacion de capacidades de vision en NPU de movil: los paquetes AOT y split-cache para Snapdragon SM8850 y Tensor G6 permiten medir y comparacionar el rendimiento de un VLM de 3B en aceleradores heterogeneos para investigacion de despliegue.
- Automatizacion de pruebas de regresion de modelos: al estar versionado con sufijos de runtime (`v0200`) y tener hallazgos documentados con fechas, sirve como caso de estudio para pipelines de validacion continua de artefactos on-device.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K, etc.). Las unicas mediciones cuantitativas son de rendimiento en dispositivo, tomadas con `LFM2.5-VL-3B_int8.litertlm` y prompt solo de texto (registro edge-compat, LiteRT-LM 0.16.0):

| Plataforma | Backend | Decode (tok/s) | Prefill (tok/s) | TTFT (s) |
|---|---|---|---|---|
| Galaxy S26 | GPU | 20,15–20,23 | 670–744 | 0,33–0,36 |
| Galaxy S26 | CPU | 18,77–19,87 | 228–277 | 0,79–0,95 |

## Requisitos de hardware

- VRAM estimada: no disponible como cifra de VRAM dedicada; el peso del fichero sirve de referencia: 2,37 GB para `LFM2.5-VL-3B_int4_fixB_v0200.litertlm` y 2,35 GB para la variante del branch `web`. El tamaño total del repo es de 44,6 GB, la mayor parte correspondiente al resto de variantes y paquetes.
- Cabe en GPU consumer y en moviles: la model card valida ejecucion en Galaxy S26 (GPU y CPU), Pixel 11 Pro (text decoder en GPU, vision encoder en CPU) y Mac M4 Max (WebGPU).
- GPU y aceleradores recomendados: Snapdragon SM8850 y Google Tensor G6 para NPU (paquetes precompilados AOT y split-cache); GPU movil y WebGPU en Mac para inferencia general; CPU como respaldo universal.
- Opciones de despliegue: LiteRT-LM CLI (`uvx --from litert-lm==0.20.0 litert-lm run …`), Python 3.10 o superior en PyPI, SDK Android `com.google.ai.edge.litert:litert`, demo web de LiteRT-LM y `litert-torch` (antes ai-edge-torch) como convertidor para quien necesite reexportar.
- Latencia y throughput: los datos de la tabla anterior; no hay cifras publicadas para int4 en movil ni para NPU.
- Advertencia operativa: el CLI de litert-lm (probado en 0.19.2 y nightly 0.20.0) puede conservar descargas incompletas en `~/.litert-lm/cache/huggingface/litert-community/LFM2.5-VL-3B/` y reutilizarlas sin comprobar el tamaño, lo que produce un bus error (exit 138 en Mac) o un log con `too large for file size`; en ese caso hay que borrar el fichero y repetir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Formato on-device |
|---|---|---|---|---|---|
| LFM2.5-VL-3B (LiteRT-LM, esta ficha) | 3B | No disponible | Hibrida + vision | lfm-open-license-v1.0 | .litertlm (int4, int8) |
| LiquidAI/LFM2.5-VL-3B (modelo base) | 3B | No disponible | Hibrida + vision | lfm-open-license-v1.0 | Pesos originales del autor (no disponible en detalle) |
| Alternativas de VLM de ~3B (Gemma 3n, Qwen2.5-VL 3B, SmolVLM) | 2–4B | No disponible | Transformer y variantes | Diversas | GGUF, safetensors, litertlm segun proyecto |

Nota: las filas de alternativas son categorias genericas; no se ha aportado informacion verificada de esos modelos en la busqueda, por lo que no se comparan cifras de rendimiento ni de contexto.

## Limitaciones y advertencias

- Fallo conocido de vision en los ficheros `int8`, `int8_v0200`, `int4` e `int4_v0200`: solo el cuarto superior de la imagen llega al modelo, de modo que las respuestas posicionales (localizar, contar, enumerar, "cual esta abajo") pueden ser incorrectas sin mostrar error. Afecta a las versiones de litert-lm 0.16.0, 0.17.0, 0.21.0 y 0.22.0.dev20261221. Para preguntas sobre imagenes hay que usar `int4_fixB_v0200` (CPU o GPU con LiteRT-LM 0.20.0) o `int8_fixB` en CPU.
- Inestabilidad en GPU con versiones antiguas: con litert-lm 0.19.2 en PyPI y Mac M4 Max, los ficheros `int4_fixB_v0200`, `int4_v0200` e `int8_v0200` producen texto corrupto sin error y con codigo de salida 0. Hay que fijar LiteRT-LM 0.20.0 o superior en GPU.
- Degradacion de texto en CPU con LiteRT-LM 0.21.0: `int8_v0200` puede generar frases rotas (ejemplo registrado: "She froze ran froze to the small door, hoping for a friend."), mientras que el fichero int4 no presento ese problema. Se recomienda `int4_fixB_v0200` en CPU.
- Riesgo de alucinacion: como todo VLM de 3B, puede inventar detalles visuales o texto en imagenes; no se han publicado evaluaciones de fidelidad ni tasas de alucinacion.
- Contexto y multilingue: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible, lo que impide asumir comportamiento con textos largos o idiomas distintos del dominante en los datos de entrenamiento.
- Licencia: `lfm-open-license-v1.0` esta etiquetada como `other`; las condiciones de uso comercial deben revisarse en el fichero LICENSE del repo antes de integrar en producto.
- Este repo es una conversion de la comunidad (litert-community) y depende de la version del runtime: los sufijos `v0200` y `fixB` obligan a fijar versiones exactas de LiteRT-LM para cada fichero y plataforma.
- La verificacion de vision en Android se ha hecho con vision encoder en CPU incluso cuando el decodificador de texto esta en GPU; no hay garanticas publicadas de rendimiento equivalente en otras combinaciones de backend.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-VL-3B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=hf://litert-community/LFM2.5-VL-3B@web/LFM2.5-VL-3B_int4_fixB.litertlm
- Registro de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-vl-3b-int8/CARD.md
- Historial del repo (version retirada de `int8_fixB_v0200`): https://huggingface.co/litert-community/LFM2.5-VL-3B/tree/0fd939dcca1a7be068d8016482a1af58b8adbe1b
