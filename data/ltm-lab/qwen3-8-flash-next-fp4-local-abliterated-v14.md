# LTM-Lab/Qwen3.8-Flash-Next-FP4-Local-Abliterated-v14

## Resumen

Qwen3.8-Flash-Next-FP4-Local-Abliterated-v14 es una conversión del checkpoint DevelopingDad/Qwen3.8-Flash-Next-FP4-Local-Abliterated, publicado por el usuario LTM-Lab, que añade una arquitectura de memoria episódica persistente entre peticiones sobre los pesos originales. El modelo no entrena ni re-cuantiza nada: los pesos son idénticos bit a bit al modelo base en formato FP4-Local (precisión mixta ModelOpt, expertos NVFP4 con escalas comprimidas). Lo que cambia es el nombre de arquitectura (`Qwen4ExpV14ForConditionalGeneration`), un `auto_map`, opciones de memoria en `config.json` y dos ficheros de código que implementan el almacén de memoria.

El modelo pertenece a la familia Qwen3.8-Flash-Next, con 187.931.804.131 parámetros totales según los safetensors del repositorio (102,3 GB), y se sirve con una imagen de vLLM modificada que añade la memoria al motor de inferencia. La propuesta es novedosa: en lugar de recuperar texto y añadirlo al prompt, el sistema escribe eventos de las capas de atención indexada (QSA) en un almacén en disco y los recupera mediante votación entre capas y cabezas, fusionando sus claves y valores en la atención del prompt actual.

Es relevante ahora porque explora un patrón de memoria de largo plazo a nivel de mecanismo interno, no de prompt, manteniendo activadas las optimizaciones habituales de vLLM (CUDA graphs, caché de prefijo, decodificación especulativa MTP con 3 tokens borrador y planificación asíncrona). La licencia es el NVIDIA Open Model Agreement, lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 12 capas de atención indexada (QSA) y 36 capas Gated DeltaNet, más arquitectura de memoria episódica Qwen4ExpV14 |
| Parámetros totales | 187.931.804.131 |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens (perfil de servicio `qwen38-flash-next`) |
| Tipos de cuantización | FP4-Local (ModelOpt mixed precision, NVFP4 en expertos con escalas comprimidas), MXFP8; caché KV en FP8 |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model Agreement (`license: other`) |
| Formato de pesos | safetensors (FP4-Local) |

## Arquitectura y entrenamiento

La arquitectura combina 12 capas de atención indexada (QSA) con 36 capas Gated DeltaNet, un diseño híbrido que mezcla atención tradicional con mecanismos de estado recurrente. Sobre esta base, la versión v14 introduce un sistema de memoria episódica: durante la lectura de un prompt, las claves y valores de las capas QSA se fragmentan en eventos de hasta 128 tokens y se escriben en un almacén en disco, cada uno acompañado de un "engrama" de bajo rango del estado que deja en las 36 capas Gated DeltaNet. En una petición posterior, el prompt se lee una vez para determinar qué solicita; los eventos almacenados cuyas claves captarían su atención se recuperan mediante una votación única para todas las capas y cabezas, y sus engramas se componen en el estado recurrente de la petición. El prompt se relee con las claves y valores recuperados fusionados en la atención mediante log-sum-exp. Nada se recupera como texto ni se añade al prompt.

No se ha entrenado ni ajustado nada en esta conversión: los pesos son los del modelo base, byte a byte. El modelo base incorpora el tag `abliterated`/`heretic`, lo que indica que se ha aplicado una técnica de ablación de rechazos sobre un modelo alineado, usando los datasets `mlabonne/harmful_behaviors` y `mlabonne/harmless_alpaca`. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo original. La innovación técnica destacable es la memoria episódica a nivel de atención con votación entre capas y cabezas, que opera dentro de los CUDA graphs de decodificación y persiste en disco entre reinicios.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 262.144 tokens.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), es decir, entrada multimodal.
- Razonamiento con modo thinking activado por defecto, desactivable mediante `chat_template_kwargs.enable_thinking`.
- Tool calling y function calling, con el parser `qwen3_xml` configurado en el perfil de servicio.
- Memoria episódica persistente entre peticiones: lo dicho en una conversación puede recuperarse en otra conversación separada posterior, con almacén en disco que sobrevive a reinicios.
- Decodificación especulativa MTP con 3 tokens borrador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.

## Casos de uso

- Asistentes conversacionales con memoria de largo plazo: el modelo puede recordar información de sesiones anteriores gracias al almacén de eventos en disco, sin necesidad de reinyectar el historial en el prompt, lo que resulta adecuado para asistentes personales o de soporte que atienden a un mismo usuario a lo largo del tiempo.
- Atención al cliente automatizada: la ventana de 262.144 tokens y la memoria entre peticiones permiten gestionar conversaciones multi-turno con contexto extenso y recuperar detalles de interacciones previas del mismo cliente.
- Análisis de documentos extensos con seguimiento: la combinación de contexto largo y memoria episódica permite procesar documentos de gran tamaño y consultar después detalles de documentos procesados en peticiones anteriores.
- Automatización de flujos con tool calling: el parser `qwen3_xml` y el soporte de function calling permiten integrar el modelo en pipelines que invocan APIs externas, bases de datos o servicios internos.
- Procesamiento multimodal de imágenes y texto: al ser un modelo image-text-to-text, puede emplearse en tareas de descripción, extracción de información o respuesta a preguntas sobre imágenes.
- Investigación en memoria de modelos: el mecanismo de eventos QSA con engramas de estado recurrente y votación entre capas y cabezas es un objeto de estudio para quienes investigan alternativas a la recuperación aumentada basada en texto.
- Despliegue en hardware Blackwell de gama profesional: el perfil de servicio está pensado para una RTX PRO 6000 Blackwell de 96 GB, lo que facilita entornos de laboratorio con una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card menciona una sección "Measured" con resultados de pruebas y limitaciones conocidas, pero no se incluyen cifras concretas en la información proporcionada. No se inventan números.

## Requisitos de hardware

- VRAM estimada: el perfil de servicio está configurado para una GPU de 96 GB (RTX PRO 6000 Blackwell), con utilización de memoria GPU de 0,96 y caché KV en FP8. El repositorio ocupa 102,3 GB en disco.
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB según la model card; no se confirman otras GPU en la información disponible.
- ¿Cabe en GPU de consumo? No hay datos que lo confirmen; con 187.900 millones de parámetros y formato FP4-Local, el requisito documentado es de 96 GB de VRAM, por encima de las GPU de consumo habituales.
- Opciones de despliegue: imagen Docker `lovewin10/vllm-v14:release-10152026-v14` (12,9 GB comprimida), construida sobre `ghcr.io/local-inference-lab/vllm:release-10152026` (unos 44 GB). No es una imagen oficial de vLLM ni de local-inference-lab. Variables de entorno relevantes: `VLLM_V14_MEMORY` (0 desactiva la memoria), `VLLM_V14_MAX_SLOTS` (por defecto 4 peticiones concurrentes con memoria, unas 100 MiB de buffers de decodificación cada una), `VLLM_V14_INDEX_GB` (índice del almacén, por defecto unos 0,53 GiB para un almacén nuevo y hasta 2 GiB), `VLLM_V14_WORK_GB` (1,25 por defecto) y `VLLM_V14_KV_CACHE_GB` (0,25 por defecto).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria entre peticiones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP4-Local-Abliterated-v14 | 187.931.804.131 | 262.144 tokens | Sí, almacén en disco con recuperación por atención | NVIDIA Open Model Agreement | Hugging Face, imagen Docker no oficial |
| DevelopingDad/Qwen3.8-Flash-Next-FP4-Local-Abliterated (modelo base) | No disponible en la información | No disponible | No | No disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma familia o tamaño en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo base está marcado como `abliterated` y `heretic`: se ha aplicado una ablación de rechazos que puede reducir las salvaguardas del modelo alineado original y aumentar la probabilidad de generar contenido dañino o inapropiado.
- Riesgo de alucinación: no se documenta una evaluación específica en la información disponible; como modelo generativo de gran tamaño, el riesgo persiste.
- La memoria episódica puede recuperar eventos irrelevantes o incorrectos: la votación entre capas y cabezas es un mecanismo heurístico y la model card indica que una pregunta sin nada en el almacén que responder se contesta correctamente, aunque no siempre con las mismas palabras que el modelo plano.
- El almacén de memoria persiste en disco y sobrevive a reinicios: implica consideraciones de privacidad y retención de datos, ya que la información de conversaciones anteriores queda almacenada.
- La imagen Docker no es oficial de vLLM ni de local-inference-lab; su uso en producción requiere auditoría propia.
- La licencia NVIDIA Open Model Agreement impone condiciones para uso comercial que deben revisarse antes de desplegar el modelo en producción.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- El despliegue documentado requiere una GPU de 96 GB; no hay datos sobre cuantizaciones alternativas para hardware menor.
- Solo 177 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/LTM-Lab/Qwen3.8-Flash-Next-FP4-Local-Abliterated-v14
- Modelo base: https://huggingface.co/DevelopingDad/Qwen3.8-Flash-Next-FP4-Local-Abliterated
- Imagen Docker en Docker Hub: https://hub.docker.com/r/lovewin10/vllm-v14
- Imagen base de vLLM: ghcr.io/local-inference-lab/vllm:release-10152026
- Paper referenciado en los tags (arxiv:2406.11717): https://arxiv.org/abs/2406.11717
- Dataset mlabonne/harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset mlabonne/harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
