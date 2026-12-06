# Jundot/clef-flash-oQ6e

## Resumen

clef-flash-oQ6e es una cuantizacion mixta de precision del modelo Cloudflare/clef-flash, un modelo de decision de 9B post-entrenado a partir de Qwen/Qwen3.5-9B. A diferencia de un modelo generativo convencional, clef-flash convierte un estado y un esquema de preguntas tipadas en decisiones, devolviendo una probabilidad para cada opcion permitida de cada pregunta en un unico pase forward. Esta version ha sido producida por el usuario Jundot mediante la herramienta oQ (oMLX v0.8.0), que asigna bits por sensibilidad medida de cada capa.

El checkpoint conserva intactos el backbone de lenguaje de Qwen3.5-9B, el codificador de vision y la cabeza de esquema conjunta (joint schema head), por lo que mantiene la capacidad de procesar entradas imagen-texto ademas de texto. La cuantizacion afecta solo a los pesos del backbone y del encoder visual, con un promedio efectivo de 6.700 bits por peso en el backbone y 7.264 bits por peso en el checkpoint completo.

La relevancia de esta ficha es doble: por un lado documenta un formato de cuantizacion poco habitual (oQ6e, basado en redondeo con matriz de importancia y refit de escala y sesgo por grupos), y por otro describe un modelo de decision estructurada que no encaja en las categorias habituales de chat o generacion de codigo. El repositorio ocupa 8,7 GB y esta publicado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-9B) con codificador de vision y cabeza de esquema conjunta |
| Parametros totales | 9.409.813.744 (segun safetensors); 9.532B pesos logicos segun la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ6e mixta: affine 6-bit grupo 64 (8.061B pesos), affine 8-bit grupo 64 (0.892B pesos), BF16 (0.579B pesos) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), mas joint_head.safetensors y joint_head_config.json |

## Arquitectura y entrenamiento

clef-flash-oQ6e no es un modelo entrenado desde cero, sino una re-cuantizacion del checkpoint Cloudflare/clef-flash, que a su vez deriva del backbone Qwen3.5-9B. La arquitectura combina tres componentes: un backbone de lenguaje de 8.954B pesos logicos, un codificador de vision de 0.456B pesos y una cabeza de esquema conjunta de 0.122B pesos. La cabeza de esquema es la pieza diferencial: recibe un estado y un esquema de preguntas tipadas y emite, en un solo pase forward, una distribucion de probabilidad sobre las opciones permitidas de cada pregunta.

El proceso de cuantizacion oQ6e, ejecutado con oMLX 0.8.0, asigna bits en funcion de la sensibilidad medida de cada capa, redondea cada grupo con una matriz de importancia construida a partir de 128 muestras de 512 tokens y aplica un refit de minimos cuadrados ponderados sobre la escala y el sesgo de cada grupo. El resultado son 6.100 GiB en formato affine 6-bit, 0.882 GiB en affine 8-bit y 1.078 GiB en BF16, para un total de 8.060 GiB. La model card indica que la version actual (actualizada el 2026-11-19) usa un redondeo oQe refinado que reduce el error de cuantizacion al mismo tamano y velocidad. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Decision estructurada: dado un estado y un esquema de preguntas tipadas, devuelve una probabilidad para cada opcion permitida de cada pregunta en un unico pase forward.
- Procesamiento imagen-texto: incluye codificador de vision y pipeline image-text-to-text.
- Razonamiento sobre estados: el modelo esta post-entrenado para interpretar un estado como entrada y mapearlo a decisiones, no para generar texto libre.
- Servicio mediante endpoint dedicado: oMLX expone el checkpoint a traves de POST /v1/systemone.
- Capacidades del backbone Qwen3.5-9B subyacente (generacion de texto, codigo, matematicas): presentes en los pesos, aunque el post-entrenamiento orienta el modelo a la tarea de decision.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Clasificacion de tickets de soporte con esquema fijo: se define un esquema de preguntas tipadas (categoria, urgencia, producto afectado) y el modelo devuelve la probabilidad de cada opcion en un solo pase, lo que permite umbralizar y derivar a revision humana cuando la confianza es baja.
- Enrutamiento de decisiones en pipelines de negocio: cualquier flujo que requiera elegir entre opciones discretas a partir de un estado estructurado (por ejemplo, aprobar, rechazar o escalar una solicitud) puede beneficiarse de la salida probabilistica por opcion.
- Moderacion de contenido con criterios multiples: el esquema de preguntas permite evaluar varias dimensiones (toxicidad, spam, legalidad) de forma conjunta y con probabilidades calibradas por dimension.
- Analisis de documentos con vision: al conservar el codificador de vision, el modelo puede recibir una imagen junto con el estado y el esquema, util para extraer decisiones a partir de formularios escaneados o capturas.
- Triaje medico o legal asistido: con un esquema de preguntas tipadas sobre sintomas o clausulas, el modelo produce probabilidades por opcion que un profesional puede revisar; la salida probabilistica facilita la trazabilidad.
- Evaluacion automatizada de respuestas: dado un estado (pregunta y respuesta candidata) y un esquema de criterios, el modelo asigna probabilidad a cada nivel de calidad, util en pipelines de RLHF o control de calidad.
- Despliegue en hardware Apple Silicon: al estar en formato MLX, el checkpoint puede servirse en equipos con chip Apple mediante oMLX, lo que facilita prototipado local sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa 8.060 GiB en disco; en memoria se necesita espacio adicional para activaciones y cache, por lo que se recomienda al menos 10-12 GB de memoria unificada o VRAM.
- GPU recomendadas: al ser un formato MLX, el destino natural es Apple Silicon (M1 Pro o superior con 16 GB o mas de memoria unificada). Para GPUs NVIDIA no se proporcionan pesos en formato compatible en este repositorio.
- Cabe en consumer GPU: en el ecosistema Apple, si; en GPUs NVIDIA consumer no hay formato GGUF ni safetensors estandar en este repo, por lo que no es directamente desplegable sin conversion.
- Opciones de despliegue: oMLX (endpoint POST /v1/systemone); otras herramientas como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| clef-flash-oQ6e | 9,4B (9,53B logicos) | No disponible | MLX safetensors | Apache-2.0 | Decision estructurada imagen-texto |
| Cloudflare/clef-flash | 9B (aproximado) | No disponible | safetensors | Apache-2.0 | Modelo base sin cuantizar |
| Qwen/Qwen3.5-9B | 9B (aproximado) | No disponible | safetensors | No disponible en la informacion | Backbone generativo de proposito general |

La comparativa se limita a los modelos citados en la informacion disponible; no se dispone de datos de rendimiento comparado ni de otros modelos de decision estructurada equivalentes.

## Limitaciones y advertencias

- El modelo esta especializado en decision estructurada; no debe esperarse de el generacion de texto libre de calidad comparable a su backbone original.
- No se dispone de informacion sobre sesgos del modelo base ni sobre la composicion de su dataset de entrenamiento, lo que impide evaluar riesgos de sesgo.
- Riesgo de alucinacion: al emitir probabilidades sobre opciones de un esquema cerrado, el riesgo se traslada a una calibracion incorrecta de las probabilidades, no a texto inventado; aun asi, las probabilidades no deben interpretarse como certezas sin validacion.
- La longitud de contexto no esta documentada, lo que limita la planificacion de despliegues con estados largos.
- Los idiomas soportados no estan documentados; no se puede garantizar un rendimiento multilingue.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Cloudflare/clef-flash; conviene revisar el LICENSE del repositorio.
- El checkpoint esta en formato MLX y depende de oMLX para su servicio; no es portable directamente a stacks NVIDIA sin conversion.
- La model card advierte de que la version actual re-cuantiza con un redondeo refinado; copias anteriores deben descargarse de nuevo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/clef-flash-oQ6e
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
- Pull request de mejora oQe: https://github.com/jundot/omlx/pull/4930
- Pull request de refinamiento del redondeo oQe: https://github.com/jundot/omlx/pull/5292
