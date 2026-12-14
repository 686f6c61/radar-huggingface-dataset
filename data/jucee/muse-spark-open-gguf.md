# jucee/Muse-Spark-Open-GGUF

## Resumen

Muse Spark Open 816B-A42B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por meta-models, con 816 mil millones de parametros totales y 42 mil millones activos por token. Este repositorio concreto, publicado por el usuario jucee, contiene una cuantizacion GGUF del modelo original pensada especificamente para ejecutarse en Apple Silicon mediante Jucee, una aplicacion de escritorio gratuita y de codigo abierto que permite correr modelos de gran tamano en un solo Mac o repartidos entre varios Macs conectados por Thunderbolt 5.

La relevancia de esta publicacion radica en que hace accesible un modelo de escala frontera (816B) en hardware de consumo profesional: un Mac Studio con 256 GB de memoria unificada puede ejecutar la version cuantizada `UD-IQ2_XXS` (210 GiB) con decodificacion especulativa sin perdidas mediante DFlash 2, alcanzando entre 31 y 35 tokens por segundo. La version `MXFP4` (429 GiB) requiere 512 GB o un cluster multi-Mac, pero preserva los pesos de los expertos en formato MXFP4 original sin recuantizar.

El modelo soporta vision gracias a un encoder de percepcion separado (`mmproj-Q8_0.gguf`, 2 GB), lo que lo convierte en un modelo multimodal capaz de leer imagenes ademas de generar texto. La licencia es la Muse Model License, una licencia propia que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; 61 capas de expertos enrutados (capas 1 a 60 en MXFP4, capas 0 y 61 en Q8_0) |
| Parametros totales | 819.991.575.808 (aproximadamente 816B) |
| Parametros activos | 42B (aproximadamente, segun denominacion A42B) |
| Longitud de contexto | Evaluado hasta 32K tokens en los benchmarks publicados; limite maximo no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, repack sin perdida) + Q8_0 (proyecciones densas, embeddings, cabeza de salida, primeras y ultimas capas MoE) + F32 (layer norms, gates residuales, routers); UD-IQ2_XXS (aproximadamente 2 bits dinamicos) |
| Idiomas soportados | no disponible |
| Licencia | muse-model-license (licencia propia; el drafter DFlash 2 usa NVIDIA Open Model Agreement) |
| Formato de pesos | GGUF (shards de 10 archivos para MXFP4, 6 para UD-IQ2_XXS); vision encoder en `mmproj-Q8_0.gguf`; drafter en GGUF Q8_0 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 816B parametros totales y 42B activos por token, distribuidos en 61 capas de expertos enrutados mas capas densas. La cuantizacion MXFP4 de este repositorio se construye a partir de `intel-ai/Muse-Spark-Open-816B-A42B-MXFP4`: los expertos enrutados de las capas 1 a 60 se reempaquetan sin perdida desde safetensors MXFP4 sin desquantizar ni recuantizar, mientras que las capas 0 y 61 (primera y ultima MoE) se cuantizan de BF16 a Q8_0 para preservar la proteccion del modelo original en los extremos. Las proyecciones densas, embeddings de tokens y cabeza de salida pasan a Q8_0 para mantener activas las rutas de atencion fusionadas de Jucee; layer norms, gates residuales y routers permanecen en F32.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de este despliegue es la decodificacion especulativa sin perdidas mediante DFlash 2, un drafter de 4,43 GiB en Q8_0 GGUF convertido desde `nvidia/Muse-Spark-Open-816B-A42B-DFlash2`, que se activa automaticamente en ejecuciones residentes (Macs de 512 GB y clusters multi-Mac) y se desactiva por defecto en ejecuciones con streaming desde SSD porque la verificacion de multiples tokens draft obliga a leer expertos adicionales desde disco.

## Capacidades

- Generacion de texto conversacional y razonamiento de proposito general.
- Procesamiento de imagenes mediante el encoder de vision Perception Encoder (`mmproj-Q8_0.gguf`), disponible a partir de Jucee v0.2.1.
- Decodificacion especulativa sin perdidas con DFlash 2 en ejecuciones residentes.
- Ejecucion distribuida entre varios Macs con reparto tensorial asimetrico por Thunderbolt 5 RDMA.
- Ejecucion con streaming desde SSD en Macs de 128 GB para el tier UD-IQ2_XXS.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de gran escala en Apple Silicon: un Mac Studio con 256 GB ejecuta el tier UD-IQ2_XXS (210 GiB) a 31-35 tok/s de decodificacion, lo que permite usar un modelo de 816B en un puesto de trabajo sin depender de la nube ni de GPUs dedicadas.
- Procesamiento de documentos con imagenes: gracias al encoder de vision adjunto, el modelo puede leer capturas, diagramas o paginas escaneadas y responder preguntas sobre su contenido, integrado en flujos de analisis documental en local.
- Clusters de estaciones de trabajo Mac: el reparto tensorial asimetrico por TB5 RDMA permite sumar la memoria de un Studio y un MacBook Pro para servir el tier MXFP4 (429 GiB), adecuado para equipos que ya disponen de varios Macs de gama alta.
- Investigacion y evaluacion de modelos frontera: la disponibilidad de dos niveles de cuantizacion (MXFP4 casi sin perdida y UD-IQ2_XXS agresiva) permite estudiar el impacto de la cuantizacion en las respuestas sin acceso a infraestructura de datacenter.
- Prototipado de asistentes conversacionales privados: al ejecutarse integramente en hardware local, es apto para escenarios donde los datos no pueden salir del dispositivo, como entornos sanitarios o juridicos.
- Pruebas de decodificacion especulativa: el drafter DFlash 2 incluido permite medir el efecto de la decodificacion especulativa sin perdidas sobre el throughput en distintos tamanos de contexto (4K, 16K, 32K) y configuraciones de hardware.

## Benchmarks y rendimiento

Rendimiento medido con Jucee v0.1.0 sobre Mac Studio (M5 Ultra, 256 GB) y MacBook Pro (M5 Max, 128 GB), cuantizacion `UD-IQ2_XXS` con DFlash 2, cache KV en frio y 128 tokens de salida:

| Modo / prompt | Decodificacion | Prefill | Notas |
|---|---|---|---|
| 1x Mac Studio (256 GB), 4K | 31,6 tok/s | 884 tok/s | Un solo Mac Studio de 256 GB (exo requiere multi-Studio) |
| 1x Mac Studio (256 GB), 16K | 33,1 tok/s | 847 tok/s | Tambien ejecutable con streaming desde SSD en un Mac de 128 GB |
| 1x Mac Studio (256 GB), 32K | 35,7 tok/s | 807 tok/s | Decodificacion especulativa DFlash 2 sin perdidas activada |
| Studio + MBP TB5 Tensor, 16K | 31,4 tok/s | 591 tok/s | Reparto tensorial asimetrico TB5 RDMA entre Studio y MBP de 128 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada para MXFP4: aproximadamente 429 GiB de pesos; recomendado 512 GB en un solo Mac, 512 GB o mas repartidos entre varios Macs, o 128 GB o mas con streaming desde SSD.
- VRAM/memoria unificada para UD-IQ2_XXS: aproximadamente 210 GiB de pesos; recomendado 256 GB en un solo Mac, 128 GB con streaming desde SSD, o dos Macs de 128 GB en modo Pipeline.
- Vision encoder: 2,03 GiB adicionales, cargado junto a cualquiera de los dos tiers.
- Drafter DFlash 2: 4,43 GiB adicionales en ejecuciones residentes.
- Espacio en disco: el repositorio ocupa 688,7 GB; al unir los shards hay que reservar unos 45 GiB extra para MXFP4 y unos 47 GiB extra para UD-IQ2_XXS.
- GPU recomendadas: Apple Silicon de gama alta (M5 Ultra con 256 GB, M5 Max con 128 GB); no se menciona soporte para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en el sentido de que cabe en Macs de gama alta con memoria unificada suficiente; no se documenta ejecucion en GPUs discretas de consumo.
- Opciones de despliegue: aplicacion Jucee (macOS 15 o posterior), con instalacion mediante script `curl` o DMG; tambien es posible descargar los archivos desde un checkout del codigo fuente con `download_model.sh`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 31,4 a 35,7 tok/s y prefill de 591 a 884 tok/s segun configuracion y contexto, con la cuantizacion UD-IQ2_XXS y DFlash 2 en Jucee v0.1.0.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse Spark Open 816B-A42B (esta ficha) | 816B / 42B | hasta 32K evaluado | muse-model-license | GGUF para Apple Silicon via Jucee | Vision encoder y drafter DFlash 2 incluidos |
| Muse Spark Open 816B-A42B MXFP4 (intel-ai) | 816B / 42B | no disponible | no disponible | safetensors MXFP4 en Hugging Face | Fuente upstream de la cuantizacion MXFP4 de este repo |
| Muse Spark Open 816B-A42B DFlash2 (nvidia) | no disponible (drafter) | no disponible | NVIDIA Open Model Agreement | safetensors en Hugging Face | Drafter de decodificacion especulativa, no modelo completo |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento de Muse Spark Open con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia `muse-model-license` es una licencia propia; es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial, ya que no se detallan aqui sus terminos.
- El drafter DFlash 2 se distribuye bajo la NVIDIA Open Model Agreement, con condiciones distintas a las del modelo principal.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion ni comportamiento multilingue; se desconoce la cobertura de idiomas distintos del ingles.
- El contexto maximo real no esta documentado: los benchmarks solo llegan a 32K tokens y no se especifica el limite de la ventana.
- El despliegue esta ligado a la aplicacion Jucee y a macOS 15 o posterior sobre Apple Silicon; no se documenta soporte para otros runtimes (llama.cpp, vLLM, Ollama) ni para GPUs discretas.
- Las ejecuciones con streaming desde SSD desactivan DFlash 2 por defecto, lo que reduce el throughput respecto a las ejecuciones residentes.
- El modelo requiere hardware de gama muy alta (256 GB o 512 GB de memoria unificada) o configuraciones multi-Mac; en Macs de 128 GB solo es viable con streaming desde SSD o reparto entre dos equipos.
- El repositorio ocupa 688,7 GB y la union de shards requiere decenas de GiB libres adicionales, lo que puede ser un cuello de botella en discos pequenos.
- No se han publicado resultados de benchmarks de calidad, por lo que no es posible validar el rendimiento del modelo en tareas estandar frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jucee/Muse-Spark-Open-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B
- Cuantizacion MXFP4 upstream: https://huggingface.co/intel-ai/Muse-Spark-Open-816B-A42B-MXFP4
- Drafter DFlash 2 (NVIDIA): https://huggingface.co/nvidia/Muse-Spark-Open-816B-A42B-DFlash2
- Drafter DFlash 2 en GGUF: https://huggingface.co/jucee/Muse-Spark-Open-DFlash2
- Aplicacion Jucee: https://jucee.ai
- Codigo fuente de Jucee: https://github.com/bitnautlabs/jucee
- Releases de Jucee: https://github.com/bitnautlabs/jucee/releases/latest
- Receta de cuantizacion MXFP4: https://github.com/bitnautlabs/jucee/blob/main/recipes/muse-spark-mxfp4/muse-spark-mxfp4.sh
