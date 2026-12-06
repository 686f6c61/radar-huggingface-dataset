# ahmedihamdy/Ornith-1.5-35B-A3B-MLX-8bit-vision-astro-atlas-streaming

## Resumen

Ornith-1.5-35B-A3B-MLX-8bit-vision-astro-atlas-streaming es una redistribucion del modelo multimodal Ornith-1.5-35B-A3B en formato MLX de 8 bits, reempaquetado por el usuario ahmedihamdy en el denominado formato Astro Atlas. No se trata de un modelo nuevo ni de un reentrenamiento: es el mismo checkpoint byte a byte, reorganizado en disco para que la aplicacion Astronomical (una app gratuita y de codigo abierto para macOS) pueda ejecutar un modelo de 35,15 GB en un Mac con un limite de memoria de 10 GB leyendo los expertos desde el SSD bajo demanda.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35 000 millones de parametros totales y aproximadamente 3000 millones activos por token (de ahi el sufijo A3B), con capacidad de vision (image-text-to-text) y una torre visual de 27 bloques y 447 millones de parametros en bf16. La arquitectura se etiqueta como qwen3_5_moe, lo que sugiere una base derivada de la familia Qwen 3.5, aunque la model card no detalla el linaje exacto ni los datos de entrenamiento.

La relevancia de esta publicacion es fundamentalmente de infraestructura: demuestra una tecnica de streaming de expertos por SSD que permite inferencia de modelos MoE que exceden la memoria unificada disponible en Apple Silicon, con verificacion criptografica de integridad (SHA-256 por fichero) y pruebas de equivalencia funcional token a token frente al checkpoint original. El repositorio tiene 97 descargas y ningun "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta qwen3_5_moe), multimodal con torre de vision |
| Parametros totales | 35B (35,15 GB en 8 bits) |
| Parametros activos | 3B (8 de 256 expertos por capa, 40 capas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (expertos y routers); torre de vision en bf16 |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | Astro Atlas (manifest.json + experts/layer-XXX.atlas + resident.safetensors + optiq/optiq_vision.safetensors); libreria mlx |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 40 capas, 256 expertos por capa y 8 expertos activos por token (activacion dispersa del 3,125 %). Cada experto ocupa un registro de 3,2 MB en el formato Atlas, y cada capa suma 0,80 GB. Los pesos residentes en memoria (atencion, routers, expertos compartidos y embeddings) ocupan 2,42 GB en `resident.safetensors`, mientras que la torre de vision se almacena aparte en `optiq/optiq_vision.safetensors` (0,83 GB, 27 bloques, 447M parametros, bf16).

No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La innovacion tecnica destacable no esta en el modelo sino en el formato de almacenamiento: el Astro Atlas agrupa los nueve tensores de cada experto en un unico registro contiguo alineado a fronteras de 16 KiB, de modo que el lector C++ de Astronomical realiza una sola lectura directa a disco por experto (frente a nueve lecturas dispersas en un checkpoint convencional), evitando la copia intermedia a traves de la cache de ficheros de macOS. La integridad se verifico comparando cada byte de cada experto con el origen, registrando SHA-256 y tamano de cada fichero en `manifest.json`, y comprobando que una peticion sembrada de 10 000 tokens produce la misma respuesta de 359 tokens, token a token, seis veces, tanto desde el Atlas como desde el modelo original.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a preguntas sobre imagenes (pipeline image-text-to-text).
- Descripcion y lectura de contenido visual: la model card documenta que identifico correctamente el titulo, el eslogan y la direccion web de una imagen de vista previa social.
- Procesamiento multimodal con la torre de vision intacta en bf16.
- Capacidad MoE con enrutamiento disperso (8 de 256 expertos por capa).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de modelos grandes en Mac con memoria limitada: con un limite de 10 GB, aproximadamente dos tercios de los 35,15 GB permanecen en el SSD y se leen experto a experto durante la generacion, lo que permite ejecutar el modelo en equipos Apple Silicon que no podrian cargarlo entero.
- Procesamiento privado de documentos e imagenes en local: la app Astronomical ejecuta el modelo sin conexion, adecuado para flujos donde no se permite enviar imagenes a servicios en la nube.
- Analisis de imagenes tecnicas o cientificas: la torre de vision lee texto y elementos visuales de imagenes, util para extraer titulos, etiquetas o descripciones de figuras.
- Asistente conversacional de escritorio: al ser un modelo conversacional en ingles con plantilla de chat incluida, sirve para integrar un asistente local en herramientas de macOS.
- Evaluacion de tecnicas de streaming de expertos: investigadores que estudien el rendimiento de lectura desde SSD en inferencia MoE pueden usar este repositorio como referencia reproducible con verificacion SHA-256.
- Prototipado de pipelines multimodales con MLX: desarrolladores que trabajen con la libreria mlx y quieran experimentar con un MoE multimodal de 35B sin disponer de GPU con memoria suficiente.
- Distribucion de modelos con integridad verificable: el `manifest.json` con SHA-256 por fichero permite desplegar el modelo en entornos donde se audita la procedencia y la integridad de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta pruebas de equivalencia funcional (misma respuesta de 359 tokens en seis ejecuciones) y de integridad de bytes, no metricas de calidad como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria unificada: el modelo completo ocupa 35,15 GB; con el formato Atlas y un limite de 10 GB, aproximadamente dos tercios se leen desde el SSD en cada generacion.
- GPU: Apple Silicon (la libreria es mlx y el formato esta disenado para macOS); no se mencionan GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo: si, en Macs Apple Silicon con memoria unificada suficiente; con el limite de 10 GB documentado, en equipos con al menos esa cantidad de memoria disponible para el motor.
- Despliegue: aplicacion Astronomical (lector C++ con lectura directa de expertos desde la version posterior a 0.2.117); el formato Atlas solo lo lee Astronomical. Para mlx-lm, mlx-vlm u otros motores hay que usar el checkpoint original.
- Almacenamiento: el repositorio ocupa 37,7 GB; se recomienda SSD, ya que el rendimiento depende de la velocidad de lectura secuencial del disco.
- Latencia y throughput: no disponibles; la model card no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B (este, Atlas) | 35B | 3B | no disponible | si | MIT | Atlas/MLX |
| Ornith-1.5-35B-A3B-MLX-8bit-vision (original) | 35B | 3B | no disponible | si | MIT | MLX safetensors |
| Modelos MoE de la familia Qwen 3.5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el checkpoint original del mismo autor: identico en pesos y respuestas, con la diferencia de que el Atlas permite lectura directa de expertos desde SSD en menos lecturas. No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no esta documentada, lo que impide planificar cargas con ventanas largas.
- El formato Astro Atlas solo lo lee la aplicacion Astronomical; no es compatible con mlx-lm, mlx-vlm, llama.cpp, vLLM ni Ollama.
- El rendimiento depende de la velocidad del SSD: cada palabra requiere lecturas de expertos en mas de 30 capas, por lo que discos lentos degradaran la latencia.
- Riesgo de alucinacion inherente a los modelos generativos; la model card no documenta evaluaciones de fidelidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el modelo subyacente ni sobre el formato.
- Es una redistribucion de un modelo de terceros (ornith-ai); la procedencia y el commit de origen se registran en `manifest.json`, pero no se detalla el proceso de entrenamiento original.
- Requiere la version de Astronomical posterior a 0.2.117 para el lector directo de expertos y para modelos con torre de vision en fichero separado; versiones anteriores funcionan por una ruta mas lenta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ahmedihamdy/Ornith-1.5-35B-A3B-MLX-8bit-vision-astro-atlas-streaming
- Modelo base (checkpoint original MLX 8-bit con vision): https://huggingface.co/ahmedihamdy/Ornith-1.5-35B-A3B-MLX-8bit-vision
- Autor original del modelo: https://huggingface.co/ornith-ai
- Aplicacion Astronomical: https://getastronomical.com
