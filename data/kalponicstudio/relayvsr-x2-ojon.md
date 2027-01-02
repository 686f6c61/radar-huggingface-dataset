# KalponicStudio/RelayVSR-x2-Ojon

## Resumen

RelayVSR x2 Ojon es una recompresion experimental de pesos del modelo de video upscaling RelayVSR x2, publicada por KalponicStudio en Hugging Face. No es un modelo nuevo entrenado desde cero, sino una cuantizacion mixta W4A8/W6A8 (136 matrices en W4A8 y 164 en W6A8) del checkpoint `relayvsr_x2_lightx2v_int8_convrot.safetensors`, orientada a reducir el peso en disco y el coste de memoria frente a la version INT8 original.

El artefacto pesa 3.775.290.424 bytes (aproximadamente 3,52 GiB) y, segun la model card, logra un 26,88 % menos de tamano que INT8 con una calidad medida de SSIM 0,9897 en un clip de 31 fotogramas a 720p y de 0,9999-1,0000 en 124 fotogramas a 768x768, evaluado en una GPU Intel Arc Pro B60. Su relevancia actual es acotada pero tecnica: interesante para quien necesite ejecutar upscaling de video x2 en hardware Intel XPU o en entornos con presupuesto de VRAM y almacenamiento ajustado, aceptando que se trata de un checkpoint marcado como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (recompresion cuantizada de un modelo de video super-resolution/upscaling de la familia RelayVSR x2) |
| Parametros totales | No disponible (el repo ocupa 3.775.290.424 bytes en safetensors) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible (modelo de vision/video, no de lenguaje) |
| Tipos de cuantizacion | Mixta W4A8 y W6A8 (136 matrices W4A8, 164 matrices W6A8) sobre checkpoint INT8 con ConvRot |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`relayvsr_x2_ojon_mixed_w4w6_experimental.safetensors`) |

## Arquitectura y entrenamiento

Se trata de una recompresion, no de un entrenamiento: la model card indica que los pesos provienen de `relayvsr_x2_lightx2v_int8_convrot.safetensors`, un modelo RelayVSR x2 en INT8 con ConvRot, que a su vez se apoya en una variante LightX2V. La contribucion del autor es aplicar una cuantizacion mixta por matriz (Ojon) repartiendo 136 matrices en W4A8 y 164 en W6A8, reduciendo el tamano un 26,88 % respecto a INT8.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens o fotogramas procesados, ni sobre tecnicas de ajuste como RLHF o DPO (no aplicables directamente a una tarea de restauracion de video). La verificacion de calidad citada se basa en SSIM medido en Intel Arc Pro B60 sobre dos ventanas de prueba (31 fotogramas a 720p y 124 fotogramas a 768x768). El checkpoint requiere ademas un decodificador VAE Flash emparejado (`relayvsr_flash_vae_x2_fp32.safetensors`).

## Capacidades

- Upscaling de video x2: reconstruccion de fotogramas a doble resolucion (por ejemplo, 720p hacia 1440p efectivos, segun el pipeline).
- Restauracion de detalle: mejora de nitidez y reduccion de artefactos de compresion en secuencias de video, medible por SSIM.
- Procesamiento por ventanas de fotogramas: la model card recomienda decodificar ventanas de 15 fotogramas (keyframe window) en Intel XPU para evitar crecimiento del allocator.
- Ejecucion cuantizada de bajo coste: W4A8/W6A8 reduce el sondeo y el peso en memoria frente a INT8.
- Compatibilidad con el ecosistema safetensors.
- No tiene capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingue; es un modelo de vision puro.

## Casos de uso

- Restauracion de archivo en produccion: utilizar el checkpoint para escalar x2 material de 720p a resoluciones mayores en pipelines de postproduccion, con un 26,88 % menos de huella en disco que INT8.
- Despliegue en hardware Intel XPU: el flujo validado en Arc Pro B60 permite ejecutar el modelo en estaciones con GPU Intel, decodificando ventanas de 15 fotogramas para acotar el uso de memoria.
- Transcoder de video en servidor: sustituir un decoder heavy por el VAE Flash fp32 emparejado y procesar ventanas de 15 fotogramas en paralelo.
- Prototipado de investigacion en super-resolution de video: la licencia Apache-2.0 y el formato safetensors facilitan integrar los pesos en scripts de evaluacion propios para medir SSIM frente al checkpoint INT8.
- Distribucion en entornos con almacenamiento limitado: el ahorro de tamano del 26,88 % es util cuando el paquete debe empaquetarse en contenedores o CDN con cuota estricta.
- Evaluacion manual de calidad en clips cortos: usar las metricas reportadas (SSIM 0,9897 en 31f/720p y 0,9999-1,0000 en 124f/768x768) como referencia para validar que la cuantizacion mixta no degrada el resultado en el caso de uso propio.

## Benchmarks y rendimiento

La model card no publica benchmarks comparativos con otros modelos; solo reporta metricas de fidelidad frente al checkpoint INT8 original, medidas en Intel Arc Pro B60:

| Metrica | Escenario | Valor |
|---|---|---|
| SSIM | 31 fotogramas, 720p | 0,9897 |
| SSIM | 124 fotogramas, 768x768 | 0,9999-1,0000 |
| Reduccion de tamano vs INT8 | Repo completo | 26,88 % |
| Matrices cuantizadas | W4A8 / W6A8 | 136 / 164 |
| Tamano del archivo | safetensors | 3.775.290.424 bytes |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar, por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia orientativa, los pesos en safetensors ocupan unos 3,52 GiB en disco; la VRAM efectiva depende de los buffers de activacion y del VAE Flash fp32 emparejado, que no se cuantifica.
- GPU validadas: Intel Arc Pro B60 (entorno XPU en el que se midieron los SSIM y se verifico el checkpoint).
- Otras GPUs: no hay datos publicados de ejecucion en NVIDIA ni AMD; no se puede afirmar compatibilidad.
- Cabida en GPU de consumo: no disponible. El checkpoint esta pensado para el flujo RelayVSR/LightX2V, no para consumer NVIDIA directamente.
- Opciones de despliegue: el autor solo documenta el flujo con el VAE Flash (`relayvsr_flash_vae_x2_fp32.safetensors`) y la decodificacion de ventanas de 15 fotogramas en XPU; no menciona vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| RelayVSR x2 Ojon (este) | Video upscaling x2 (recompresion) | 3,52 GiB | Mixta W4A8/W6A8 | Apache-2.0 | 26,88 % menor que INT8; requiere VAE Flash fp32; validado en Arc Pro B60 |
| RelayVSR x2 INT8 (`relayvsr_x2_lightx2v_int8_convrot`) | Video upscaling x2 (checkpoint base) | ~4,8 GiB (inferido del ahorro del 26,88 %) | INT8 | Apache-2.0 (segun la card) | Es el punto de partida de la recompresion |
| Otros modelos de video super-resolution (Real-ESRGAN, BasicVSR++) | Video upscaling | No disponible en la informacion | No disponible | No disponible | No hay datos comparativos publicados |

No se dispone de benchmarks cruzados entre este checkpoint y alternativas de la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental: el nombre del archivo incluye `experimental`, y el repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria.
- Dependencia obligatoria del VAE Flash fp32 (`relayvsr_flash_vae_x2_fp32.safetensors`): sin el, el checkpoint no es utilizable.
- Hardware: los unicos datos de ejecucion son en Intel Arc Pro B60; no hay evidencia publicada de funcionamiento en NVIDIA o AMD.
- Memoria en XPU: la model card advierte de crecimiento del allocator si no se decodifica una ventana de 15 fotogramas a la vez.
- Palabras clave del pipeline: no se indica `pipeline` en los metadatos de Hugging Face, por lo que la integracion automatica en librerias no esta garantizada.
- Idiomas: no disponible; irrelevante para la tarea pero el metadato falta.
- Licencia: Apache-2.0, sin restriccion comercial explicita en la card, pero la propia card remite a los terminos Apache-2.0 de upstream RelayVSR.
- No es un modelo de lenguaje: no soporta texto, agentes, tool calling ni razonamiento; cualquier evaluacion de ese tipo no aplica.
- Riesgo de alucinacion en reconstruccion: un SSIM de 0,9897 en 31f/720p implica diferencias medibles frente a INT8; conviene validar visualmente el contenido generado en el propio caso de uso antes de pasar a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/KalponicStudio/RelayVSR-x2-Ojon
