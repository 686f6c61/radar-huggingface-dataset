# brandonmusic/Inkling-2-Small-NVFP4-CSF-Flare

## Resumen

Inkling 2 Small es un modelo multimodal (texto e imagen) desarrollado por Thinking Machines, distribuido aquí por el usuario brandonmusic como un paquete de ejecución precompilado para Hyperflare (Flare), el servidor de inferencia local que Local Inference Lab y NVIDIA mantienen para GPUs NVIDIA de generación SM120 y SM121. El repositorio no contiene pesos en formato estándar, sino un paquete firmado con pesos preparados, kernels compilados, grafos de ejecución capturados y el ejecutable Flare que los sirve en paralelo de tensores sobre cuatro GPUs.

La propuesta es "preparar y luego servir": todo el trabajo costoso (carga del modelo, ajuste de kernels, compilación y captura de grafos CUDA) se realiza antes del despliegue, de modo que la máquina que ejecuta el paquete no compila ni ajusta nada. El modelo atiende hasta 8 peticiones concurrentes con hasta 1.048.576 tokens de contexto por petición y expone una API compatible con OpenAI bajo el nombre `Inkling-2-Small`.

Es relevante ahora porque demuestra un patrón de distribución de modelos empaquetados para hardware concreto (cuatro RTX PRO 6000 Blackwell de 96 GB), con cuantización NVFP4 y decodificación especulativa, y porque su formato es deliberadamente incompatible con Transformers, vLLM, SGLang y llama.cpp: solo lo carga el ejecutable incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión + modelo de lenguaje) con mezcla de expertos (MoE); decodificación especulativa con cabeza draft |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens por petición; caché KV de 1.769.472 tokens en cuatro tarjetas de 96 GB |
| Tipos de cuantizacion | NVFP4 (pesos); CSF (formato del paquete) |
| Idiomas soportados | no disponible (la validación usa un pasaje en inglés) |
| Licencia | Local Inference Lab License, Version 1.0 (lil-license-1.0) |
| Formato de pesos | paquete Hyperflare/Flare propietario (`weights/tp4/rank-*/misc.safetensors` + kernels compilados + grafos CUDA); no compatible con safetensors estándar, GGUF, vLLM, SGLang, llama.cpp ni Transformers |
| Pipeline | image-text-to-text |
| Concurrencia | hasta 8 peticiones simultáneas |
| Imágenes por petición | hasta 4 |
| Tamaño del repositorio | 833,8 GB |
| Ficheros del paquete | 210 |

## Arquitectura y entrenamiento

El modelo combina una torre de visión con un modelo de lenguaje de tipo mezcla de expertos (MoE), según las etiquetas del repositorio. La torre de visión, su memoria de trabajo para la imagen más grande y cuatro ranuras de imagen ocupan 2,0 GiB de cada tarjeta, espacio que en el paquete solo-texto se dedicaba a la caché de claves y valores. El paquete incluye una cabeza draft que propone 7 tokens por ronda para decodificación especulativa.

El paquete está preparado para servicio en paralelo de tensores sobre cuatro GPUs (`weights/tp4/rank-*`). La etapa de preparación, escrita en Python sobre PyTorch, FlashInfer y los kernels b12x, carga el modelo, ajusta cada kernel compitiendo entre variantes y conservando la más rápida, compila los pases forward y los captura como grafos CUDA; el runtime, escrito en Rust, sirve esos grafos sin Python. El paquete del 18 de noviembre de 2026 sustituye al solo-texto del 17 de noviembre: cambian 18 de los 210 ficheros (metadatos primarios, los cuatro `misc.safetensors` con la torre de visión, kernels compilados, grafos e estado inicial), y los otros 192 son idénticos byte a byte. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 1.048.576 tokens por petición).
- Comprensión de imágenes: hasta 4 imágenes por petición; validado con 8 preguntas de imagen una a una, 2 en secuencia, 4 simultáneas y una pregunta de texto en la misma ejecución (15 de 15 correctas).
- Procesamiento de imágenes de alta resolución: una imagen de 3.200 x 2.000 píxeles (4.033 tokens de prompt) se responde en 4,5 segundos de extremo a extremo.
- Servicio concurrente de hasta 8 peticiones con API compatible con OpenAI bajo el nombre `Inkling-2-Small`.
- Decodificación especulativa integrada (cabeza draft de 7 tokens por ronda).
- Parser de enmarcado de salida TMLv0 incluido en el ejecutable Flare.
- Soporte de tool calling y razonamiento multi-paso: no confirmado explícitamente en la información disponible, aunque Hyperflare está descrito como orientado a agentes de código y uso repetido de herramientas.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Agentes de código de larga duración: el contexto de hasta 1.048.576 tokens y la caché KV de 1.769.472 tokens permiten mantener repositorios completos y historiales de herramientas en memoria, con decodificación de 152,8 tokens/s incluso a 128K tokens de contexto.
- Conversaciones extensas con atención al cliente: 8 peticiones concurrentes a 615,6 tokens/s agregados permiten atender varias sesiones simultáneas sin perder el hilo gracias a la ventana de contexto.
- Análisis de documentos e imágenes técnicas: con hasta 4 imágenes por petición y respuesta en 4,5 segundos para una imagen de 3.200 x 2.000 píxeles, sirve para inspección de planos, capturas de pantalla o informes escaneados.
- Procesamiento por lotes de prompts largos: el preprocesado de prompt a 11.199 tokens/s con 8K y 9.153 tokens/s con 128K hace viables pipelines de resumen y extracción sobre corpus grandes.
- Despliegue en estación de trabajo con cuatro GPUs: al no compilar ni ajustar nada en destino, el arranque desde NVMe a las cuatro tarjetas se completa en 60,5 segundos, adecuado para entornos con reinicios frecuentes.
- Evaluación e investigación de inferencia: al ser Hyperflare un prototipo de investigación open source, sirve para estudiar decodificación especulativa, cuantización NVFP4 y paralelismo de tensores en GPUs SM120/SM121.
- Asistente multimodal con API compatible con OpenAI: se integra en aplicaciones existentes sin cambiar el cliente, apuntando a `Inkling-2-Small`.

## Benchmarks y rendimiento

Medido el 18 de noviembre de 2026 sobre cuatro RTX PRO 6000 Blackwell de 96 GB, con cabeza draft de 7 tokens por ronda, sirviendo el ejecutable Flare incluido:

| Prueba | Resultado |
|---|---|
| Decodificación, 1 petición | 179,3 tokens/s |
| Decodificación, 2 peticiones simultáneas (total) | 286,6 tokens/s |
| Decodificación, 4 peticiones simultáneas (total) | 471,9 tokens/s |
| Decodificación, 8 peticiones simultáneas (total) | 615,6 tokens/s |
| Decodificación, 1 petición con 32K tokens de contexto | 177,1 tokens/s |
| Decodificación, 1 petición con 128K tokens de contexto | 152,8 tokens/s |
| Preprocesado de prompt, 8K tokens | 11.199 tokens/s |
| Preprocesado de prompt, 64K tokens | 10.487 tokens/s |
| Preprocesado de prompt, 128K tokens | 9.153 tokens/s |
| Preguntas de imagen (8 individuales, 2 en secuencia, 4 simultáneas y 1 de texto) | 15 de 15 correctas |
| Imagen de 3.200 x 2.000 píxeles (4.033 tokens de prompt), inicio a respuesta | 4,5 segundos |
| Caché KV junto a los pesos | 1.769.472 tokens |
| Arranque, pesos de NVMe a las cuatro tarjetas | 60,5 segundos |
| Perplejidad en pasaje inglés de 4.095 tokens | 6,21 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: cuatro GPUs de 96 GB cada una (384 GB en total); el paquete ocupa 833,8 GB en disco y la caché KV resultante es de 1.769.472 tokens.
- GPUs soportadas: arquitecturas NVIDIA SM120 y SM121; validado en RTX PRO 6000 Blackwell. Hyperflare está pensado para estaciones de trabajo y sistemas compactos como DGX Spark.
- GPU de consumo: no cabe en ninguna GPU de consumo; requiere cuatro tarjetas profesionales de 96 GB.
- Despliegue: exclusivamente mediante el ejecutable Flare incluido en el paquete (`NVIDIA/hyperflare-inference`); no es cargable con vLLM, SGLang, llama.cpp, Ollama, TGI ni Transformers. El runtime sirve una API compatible con OpenAI.
- Latencia y throughput: 179,3 tokens/s en decodificación con una petición y 615,6 tokens/s agregados con ocho; 4,5 segundos para responder a una imagen de 3.200 x 2.000 píxeles.
- Arranque: 60,5 segundos para cargar los pesos desde NVMe en las cuatro tarjetas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (multimodal MoE con contexto de un millón de tokens) ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Formato cerrado al ecosistema Flare: Transformers, vLLM, SGLang y llama.cpp no pueden cargar este paquete, lo que limita la portabilidad y obliga a usar el ejecutable incluido.
- Hardware muy específico: requiere cuatro GPUs NVIDIA SM120/SM121 de 96 GB; no hay ruta de despliegue en hardware de consumo ni en GPUs de generaciones anteriores.
- Hyperflare se describe como prototipo de investigación open source, no como sustituto de motores de producción como vLLM; su uso en producción conlleva riesgo de estabilidad y soporte.
- Licencia Local Inference Lab License 1.0: es necesario revisar el fichero `LICENSE` antes de cualquier uso comercial, ya que las condiciones no se detallan en la información disponible.
- Idiomas soportados no declarados; la única validación documentada usa un pasaje en inglés, por lo que el rendimiento en castellano no está verificado.
- Perplejidad de 6,21 en un pasaje inglés de 4.095 tokens: valor de referencia del paquete, no una evaluación global de calidad.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- El paquete ha cambiado varias veces en pocos días (14, 17 y 18 de noviembre de 2026); conviene fijar la revisión concreta al desplegar.
- La validación de imágenes se limita a 15 preguntas; no hay evaluación a gran escala de la torre de visión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/brandonmusic/Inkling-2-Small-NVFP4-CSF-Flare
- Modelo base: https://huggingface.co/local-inference-lab/Inkling-2-Small-NVFP4-CSF
- Configuración gb202: https://huggingface.co/brandonmusic/Inkling-2-Small-NVFP4-CSF-Flare/blob/gb202/README.md
- Paquete solo-texto del 17-11-2026 (commit): https://huggingface.co/brandonmusic/Inkling-2-Small-NVFP4-CSF-Flare/tree/ca92afae02b1e466756ab223c9adf3a496fbdfc6
- Paquete del 14-11-2026 (commit): https://huggingface.co/brandonmusic/Inkling-2-Small-NVFP4-CSF-Flare/tree/085a16677047bc931f85fe2d62dcd1eaf2267e56
- Hyperflare (repositorio referenciado en la model card): NVIDIA/hyperflare-inference
- Paper referenciado en las etiquetas: arXiv:2406.01574
