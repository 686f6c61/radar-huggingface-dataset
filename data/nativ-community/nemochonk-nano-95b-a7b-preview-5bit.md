# nativ-community/NemoChonk-Nano-95B-A7B-Preview-5bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-5bit es una conversion cuantizada en formato MLX del modelo multimodal Mistral NemoChonk Nano 95B A7B Preview, publicada por la comunidad nativ-community. El modelo base lo desarrolla Mistral y esta disenado para entrada de texto e imagen (pipeline image-text-to-text) sobre Apple silicon. La nomenclatura A7B indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 7.000 millones de parametros activos sobre un total de 95.000 millones.

La relevancia de esta ficha radica en que permite ejecutar en Mac un modelo de 95B de parametros en una huella de pesos de 56,90 GB, combinando cuantizacion 5-bit afina en las proyecciones de lenguaje con los expertos enrutados en su formato MXFP4 original y el codificador de vision a precision nativa. Incluye ademas un drafter MTP (multi-token prediction) empaquetado de 1,88 GB que habilita decodificacion especulativa en MLX-VLM.

La conversacion esta orientada a desarrolladores que necesitan evaluar rapidamente si este checkpoint encaja en su flujo de trabajo local en Apple silicon, por lo que se detallan formato, requisitos de memoria y limitaciones de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + imagen), formato MLX |
| Parametros totales | 95B (segun nomenclatura del modelo base; no verificado) |
| Parametros activos | ~7B (según nomenclatura A7B; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 5-bit affine (grupos de 64) en 248 proyecciones de lenguaje; MXFP4 (grupos de 32) en expertos enrutados; vision encoder, embeddings, output head, routers y normalizacion a precision nativa |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | safetensors (MLX), mas fichero mtp-native.safetensors para el drafter |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE multimodal de Mistral, con capacidad de procesar texto e imagen y generar texto. La conversion de nativ-community aplica una estrategia de precision mixta: 248 proyecciones de lenguaje (incluyendo atencion y capas feed-forward) pasan a 5-bit affine con grupos de 64, mientras que los expertos enrutados conservan su formato MXFP4 original con grupos de 32. Los componentes criticos para la estabilidad numerica (codificador de vision, embeddings, cabeza de salida, routers y normalizacion) se mantienen a precision nativa del modelo.

Un elemento tecnico destacable es el drafter MTP empaquetado (mtp-native.safetensors, 1,88 GB), que contiene los tensores originales de Mistral para decodificacion especulativa, incluidos expertos MXFP4. Con la revision de MLX-VLM indicada (commit ff87dd13) el drafter se activa automaticamente; en versiones anteriores puede habilitarse con `--draft-model`. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento, con parametro `--reasoning-effort` para controlar el esfuerzo de razonamiento.
- Entrada de imagen y respuesta textual (visual question answering) mediante `--image`.
- Procesamiento multimodal texto-imagen en Apple silicon a traves de MLX-VLM.
- Decodificacion especulativa con el drafter MTP empaquetado (o autoregresiva estandar con `--no-mtp`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local multimodal en Mac: ejecutar preguntas sobre imagenes (por ejemplo, analisis de capturas o documentos escaneados) sin salir del equipo, gracias a la entrada de imagen y al codificador de vision a precision nativa.
- Prototipado de agentes de razonamiento: usar `--reasoning-effort low` o superior para tareas de razonamiento de varios pasos en local, aprovechando el drafter MTP para reducir latencia.
- Evaluacion de cuantizaciones para investigacion: comparar la calidad de esta conversion 5-bit affine + MXFP4 frente a otros formatos de la coleccion de nativ-community antes de fijar un checkpoint de produccion.
- Generacion de texto en entornos con restricciones de privacidad: al ejecutarse en Apple silicon local, los datos no salen del dispositivo, adecuado para documentos sensibles.
- Analisis de imagenes en flujos de trabajo de diseno o QA visual: extraer descripciones o responder preguntas sobre capturas en pipelines locales.
- Demostraciones y benchmarking en Mac: medir throughput y memoria real con MLX-VLM para dimensionar futuros despliegues en equipos Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria de pesos: 56,90 GB para los tensores objetivo mas 1,88 GB del drafter MTP empaquetado (total ~58,8 GB, coincidente con el tamano del repo).
- La memoria en tiempo de ejecucion depende ademas de la longitud de contexto y de la configuracion de cache, por lo que puede superar los 60 GB.
- Orientado a Apple silicon (formato MLX): no es directamente ejecutable en GPU NVIDIA sin reconversion.
- Cabe en Mac con memoria unificada de 64 GB o superior; en equipos de 32 GB o menos no es viable.
- Despliegue: MLX-VLM (revision ff87dd13 o superior para MTP automatico). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| nativ-community/NemoChonk-Nano-95B-A7B-Preview-5bit | 95B totales / ~7B activos (no verificado) | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face, MLX | Cuantizacion 5-bit affine + MXFP4, multimodal, MTP incluido |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / ~7B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face | Modelo base sin cuantizar; mayor huella de memoria |
| Otros formatos de la coleccion nativ-community | Mismo modelo base | No disponible | Misma licencia | Hugging Face | Distintas precisiones de cuantizacion; comparables entre si |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- El recuento de parametros (95B totales, ~7B activos) proviene de la nomenclatura y no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La cuantizacion 5-bit affine introduce perdida de precision respecto al modelo base; la calidad en tareas sensibles debe validarse empiricamente.
- Los expertos enrutados permanecen en MXFP4, por lo que el ahorro total de memoria es menor de lo que sugiere el nombre "5bit".
- Licencia Mistral 5 Ecosystem Open-Weight License: es necesario revisar los terminos (LICENSE.md) antes de uso comercial; no es una licencia permisiva estandar.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados en la informacion proporcionada.
- Restringido a Apple silicon y MLX-VLM; no hay soporte documentado para ecosistemas CUDA.
- La memoria en ejecucion puede superar los 60 GB segun contexto y cache; planificar en consecuencia en equipos de 64 GB.
- El modelo tiene muy pocas descargas (59) y 0 likes en el momento de la consulta, lo que sugiere una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/nativ-community/NemoChonk-Nano-95B-A7B-Preview-5bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revision del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Coleccion de cuantizaciones: https://huggingface.co/collections/nativ-community/mistral-5-6b299961ca8bd1ae2182cdea
- MLX-VLM (revision con MTP): https://github.com/Neywa-Labs/mlx-vlm/tree/ff87dd133c86ba61475517a3ef0fd2fa4a0efe54
- Sitio del autor: https://runnativ.ai/
