# furiosa-ai/Qwen3.5-0.8B

## Resumen

Qwen3.5-0.8B es un modelo denso de vision-lenguaje de 0,8 mil millones de parámetros desarrollado originalmente por el equipo Qwen (Alibaba). Este repositorio, publicado por furiosa-ai, empaqueta el checkpoint original junto con un Furiosa Executable Bundle (FXB) para ejecutarlo en aceleradores FuriosaAI RNGD mediante la librería Furiosa-LLM. El modelo combina un codificador de visión con un decodificador que mezcla atención lineal Gated DeltaNet y atención completa.

Su relevancia radica en que permite desplegar un modelo multimodal (imagen y texto) en hardware de inferencia especializado con solo media tarjeta RNGD (4 PEs de los 8 disponibles), manteniendo los pesos en BF16 sin cuantización. Además, soporta razonamiento opcional (desactivado por defecto) y tool calling, lo que lo hace útil para pipelines de agentes y aplicaciones conversacionales con entrada visual.

El checkpoint upstream se publica bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 densa (`Qwen3_5ForConditionalGeneration`), codificador de visión + decodificador con Gated DeltaNet y atención completa |
| Parametros totales | 873.438.784 (aproximadamente 0,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Sin cuantización: pesos, activaciones y KV cache en BF16/16-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 5,3 GB) |
| Entrada / salida | Imagen + texto / texto |
| Motor de inferencia | Furiosa-LLM (también vLLM, SGLang y Transformers vía modelo upstream) |
| Hardware soportado | FuriosaAI RNGD |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3.5 en variante densa, con un codificador de visión acoplado a un decodificador de lenguaje. El decodificador combina atención lineal Gated DeltaNet con atención completa, un diseño híbrido que reduce el coste computacional en secuencias largas respecto a la atención completa pura. La clase de implementación es `Qwen3_5ForConditionalGeneration`.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo upstream es un fine-tune de Qwen/Qwen3.5-0.8B, y este repositorio mantiene los pesos en BF16 sin cuantización, con el KV cache también en 16 bits. La innovación destacable del despliegue es el empaquetado FXB para RNGD, con paralelismo tensorial de tamaño 4 PEs (media tarjeta), y la separación del razonamiento mediante el parser `qwen3`.

## Capacidades

- Generación de texto conversacional con soporte de mensajes multimodales al estilo OpenAI (`image_url` junto a texto).
- Comprensión visual: descripción de imágenes, respuesta a preguntas sobre contenido visual.
- Razonamiento opcional: el modo thinking está desactivado por defecto y se activa por petición con `enable_thinking`; el razonamiento se devuelve en un campo separado (`message.reasoning` o `delta.reasoning`) cuando el servidor usa `--reasoning-parser qwen3`.
- Tool calling / function calling mediante el parser `qwen3_coder` (alias `qwen3_xml`), con formato XML de llamadas a herramientas.
- Soporte de agentes y razonamiento multi-paso a través de la combinación de tool calling y modo thinking.
- Capacidades multilingües: no disponible en la información proporcionada.
- Entrada de imágenes por URL remota (`http://`/`https://`), base64 inline (`data:`) o ruta local (`file://`, requiere `--allowed-local-media-path`).
- API compatible con OpenAI expuesta por el servidor Furiosa-LLM.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas de pantalla o fotos de productos, respondiendo en texto gracias a la API compatible con OpenAI y al soporte de `image_url`.
- Automatización de soporte técnico con imágenes: análisis de capturas de error o diagramas enviados por usuarios para generar diagnósticos y pasos de resolución, aprovechando la combinación de visión y tool calling para consultar sistemas internos.
- Agentes de automatización con herramientas: integración en pipelines donde el modelo decide qué función invocar (vía parser `qwen3_coder`) para consultar bases de datos, APIs o servicios, con razonamiento multi-paso activable por petición.
- Procesamiento de documentos con imágenes: extracción de información de formularios, recibos o etiquetas fotografiadas, con salida estructurada en texto y posibilidad de encadenar llamadas a herramientas de validación.
- Asistentes de accesibilidad: descripción de imágenes para usuarios con discapacidad visual en aplicaciones móviles o web, con latencia baja al ejecutarse en media tarjeta RNGD.
- Clasificación y enrutamiento de contenido visual: análisis de imágenes entrantes para categorizarlas y derivarlas al flujo adecuado, usando el modo sin razonamiento para minimizar latencia.
- Despliegue en entornos con hardware FuriosaAI: inferencia de un modelo multimodal en media tarjeta RNGD, útil cuando se quiere maximizar la densidad de réplicas por tarjeta (dos réplicas por tarjeta con 4 PEs cada una).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM equivalente: el checkpoint pesa aproximadamente 0,87B parámetros en BF16, lo que supone unos 1,7 GB de pesos; el repo completo ocupa 5,3 GB (incluye el bundle FXB). El KV cache se mantiene en 16 bits.
- GPU recomendadas: el despliegue documentado es en FuriosaAI RNGD, con paralelismo tensorial de 4 PEs (media tarjeta de 8 PEs). El modelo upstream también puede ejecutarse en vLLM, SGLang y Transformers sobre GPU convencionales, aunque no se detallan requisitos concretos en la información disponible.
- Cabe en consumer GPU: no disponible en la información proporcionada (el tamaño de pesos en BF16 es compatible con GPUs de 8 GB o más, pero no se confirma en la documentación).
- Opciones de despliegue: Furiosa-LLM (`furiosa-llm serve`), vLLM, SGLang y Transformers (según la model card upstream).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B (este repo, furiosa-ai) | 0,87B | No disponible | Imagen + texto | Apache 2.0 | Hugging Face, bundle FXB para RNGD |
| Qwen/Qwen3.5-0.8B (upstream) | 0,87B | No disponible | Imagen + texto | Apache 2.0 | Hugging Face, vLLM/SGLang/Transformers |
| Alternativas de 0,8B multimodal | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa directa disponible es con el checkpoint upstream Qwen/Qwen3.5-0.8B, del que este repositorio es un fine-tune/empaquetado para RNGD. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta; como modelo de 0,8B, la capacidad de razonamiento y fidelidad factual es limitada en comparación con modelos de mayor tamaño.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; el bundle FXB está sujeto a los términos de FuriosaAI.
- El despliegue documentado está orientado a hardware FuriosaAI RNGD; para GPU convencionales debe consultarse la model card upstream.
- El campo `reasoning` no forma parte de la especificación OpenAI y solo aparece en respuestas con contenido de razonamiento; acceder a él en otros casos provoca `AttributeError`.
- El servidor Furiosa-LLM sirve actualmente solo entradas de texto e imagen para este modelo.
- El acceso a rutas locales de imagen requiere el flag `--allowed-local-media-path`.
- El modo thinking está desactivado por defecto; para obtener razonamiento hay que activarlo por petición y arrancar el servidor con `--reasoning-parser qwen3`.
- El tool calling requiere `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/furiosa-ai/Qwen3.5-0.8B
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- FuriosaAI: https://furiosa.ai
- Documentación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Guía de instalación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
