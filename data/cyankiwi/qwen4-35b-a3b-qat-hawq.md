# cyankiwi/Qwen4-35B-A3B-QAT-HAWQ

## Resumen

cyankiwi/Qwen4-35B-A3B-QAT-HAWQ es una cuantización de entrenamiento consciente de la cuantización (QAT) del modelo Qwen4-35B-A3B, publicado por el colectivo cyankiwi sobre el checkpoint base de Qwen. El modelo usa la arquitectura Qwen4, que combina atención lineal y atención dispersa (sparse attention) para reducir el coste de la caché KV y acortar la latencia en secuencias largas, y está orientado a cargas de trabajo agénticas de largo horizonte.

El repositorio se presenta como compatible con transformers, vLLM, SGLang y TokenSpeed, e incluye un módulo de predicción multi-token (MTP) actualizado para acelerar la generación. Es relevante ahora porque ofrece una variante cuantizada con un tamaño de 26,71 GB, lo que facilita el despliegue local en GPUs de gama alta de consumidor, con una licencia comunitaria propia (cyankiwi Community Model License 1.0) y 1846 descargas registradas.

La información disponible no detalla el número de idiomas soportados ni datos de entrenamiento del modelo base, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4: híbrido de atención lineal y atención dispersa, con embeddings n-gram y módulo MTP (predicción multi-token) |
| Parametros totales | 35B (según el nombre del modelo; no verificado en la model card) |
| Parametros activos | 3B (según el nombre del modelo; no verificado en la model card) |
| Longitud de contexto | 1.000.000 tokens (contexto nativo declarado para la arquitectura Qwen4) |
| Tipos de cuantizacion | QAT-HAWQ con embeddings n-gram en FP8; no se detallan otros formatos |
| Idiomas soportados | No disponible |
| Licencia | cyankiwi Community Model License 1.0 (licencia "other" con LICENSE propia) |
| Formato de pesos | safetensors (transformers, compressed-tensors) |

## Arquitectura y entrenamiento

La arquitectura Qwen4 descrita en la model card combina atención lineal con atención dispersa. Según el texto, este diseño reduce de forma drástica la huella de la caché KV y permite un contexto nativo de 1.000.000 tokens con menor latencia en secuencias largas. Además, incorpora embeddings n-gram que mejoran la calidad del modelo sin coste adicional de cómputo ni de memoria del acelerador.

Esta variante concreta aplica QAT (quantization-aware training) seguido de una cuantización HAWQ-calibrada por cyankiwi, con el conjunto de calibración cyankiwi/calibration-medium. El tamaño del modelo indicado es de 26,71 GB y los embeddings n-gram en FP8 ocupan 20,52 GB. La versión de la licencia indicada es cyankiwi 26.12.15, y la actualización del 2026/12/07 mejoró la velocidad de generación mediante el módulo MTP sin cambiar los pesos principales. No se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con ventanas de contexto de hasta 1.000.000 tokens.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con soporte de procesamiento de imágenes y texto.
- Capacidades agénticas de largo horizonte orientadas a flujos de trabajo de conocimiento, según la descripción del modelo base.
- Mejora en programación para entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Generación acelerada mediante el módulo de predicción multi-token (MTP).
- Compatibilidad declarada con transformers, vLLM, SGLang y TokenSpeed, lo que sugiere soporte de batching continuo y despliegue en servidores de inferencia.
- No se ha documentado soporte explícito de tool calling, function calling ni modos de razonamiento especial en la información disponible.

## Casos de uso

- Asistente de desarrollo frontend: el modelo puede recibir capturas de interfaz y código, y generar componentes o maquetaciones. Su contexto nativo de un millón de tokens permite mantener el estado de proyectos completos sin fragmentar el historial.
- Análisis de documentos extensos con imágenes: informes técnicos, manuales o contratos con figuras insertadas se pueden procesar de una sola pasada, aprovechando la combinación de entrada imagen-texto y ventana de contexto amplia.
- Automatización de flujos agénticos de conocimiento: el modelo está diseñado para tareas de largo horizonte; se usaría en pipelines de investigación, revisión documental o asistencia de oficina con múltiples pasos encadenados.
- Generación de código en producción: su compatibilidad con vLLM, SGLang y TokenSpeed permite integrarlo en servicios de autocompletado y revisión de código, con el MTP reduciendo latencia de generación.
- Modelado 3D y desarrollo de videojuegos asistido: el modelo se plantea para producir y revisar entregables creativos usando herramientas profesionales, con capacidad de razonamiento sobre imágenes.
- Despliegue local en estaciones de trabajo: al ser una cuantización QAT-HAWQ de 26,71 GB, puede ejecutarse en GPUs de gama alta de consumidor, lo que resulta útil para entornos con requisitos de privacidad y sin acceso a API externa.
- Documentación técnica automática: generar descripciones y manuales a partir de código y capturas de pantalla dentro de un pipeline de documentación continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El tamaño efectivo de pesos indicado por la model card es de 26,71 GB, más 20,52 GB correspondientes a los embeddings n-gram en FP8, lo que implica un requisito total de almacenamiento de pesos superior a 47 GB.
- No se ha proporcionado VRAM estimada de inferencia; en función del volumen de pesos y de la caché KV reducida por la atención híbrida, sería necesario un presupuesto de memoria igual o superior al tamaño de los pesos cargados.
- GPUs recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumidor: no confirmada; el tamaño de pesos supera el valor de una GPU de 24 GB, por lo que no cabría en una única RTX 4090 salvo reparto en varias unidades.
- Opciones de despliegue declaradas: transformers, vLLM, SGLang y TokenSpeed. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la model card solo indica que el MTP mejora la velocidad de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyankiwi/Qwen4-35B-A3B-QAT-HAWQ | 35B totales / 3B activos (según nombre) | 1.000.000 tokens | cyankiwi Community Model License 1.0 | Hugging Face, 1846 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (según nombre) | 1.000.000 tokens (arquitectura Qwen4) | No disponible en la información | Hugging Face (modelo base referenciado) |
| Qwen4-Max | No disponible | No disponible | No disponible | Blog de Qwen |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Mencionado en la model card |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El conteo de parámetros (35B totales, 3B activos) procede del nombre del modelo y no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- No se ha publicado información sobre sesgos del modelo ni evaluación de alucinaciones.
- La lista de idiomas soportados no está disponible; no se puede asumir un rendimiento multilingüe uniforme.
- La licencia es una licencia comunitaria propia (cyankiwi Community Model License 1.0) y no una licencia permisiva estándar; es necesario revisar sus términos antes de cualquier uso comercial.
- El modelo deriva de un checkpoint base cuyas condiciones de licencia originales no se detallan en la información proporcionada.
- El repositorio ocupa 94,5 GB en total y los pesos desplegables ascienden a 26,71 GB más 20,52 GB de embeddings n-gram, lo que exige planificación de memoria y almacenamiento.
- La cuantización QAT-HAWQ puede introducir degradaciones de precisión frente al modelo base, aunque no se han publicado datos comparativos.
- La model card está orientada a un modelo base de Qwen y no documenta explícitamente las limitaciones específicas de esta variante cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/cyankiwi/Qwen4-35B-A3B-QAT-HAWQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/cyankiwi/Qwen4-35B-A3B-QAT-HAWQ/blob/main/LICENSE
- Dataset de calibración: https://huggingface.co/datasets/cyankiwi/calibration-medium
- Web de cyankiwi: https://cyan.kiwi/
- Perfil de Hugging Face de cyankiwi: https://huggingface.co/cyankiwi
- ModelScope de cyankiwi: https://www.modelscope.ai/organization/cyankiwi
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- API de Qwen Cloud: https://www.qwencloud.com/
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
