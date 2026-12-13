# Enntity/d3-ultra-NVFP4-Sparkle

## Resumen

d3-ultra-NVFP4-Sparkle es una conversión cuantizada del modelo vllm-sr/d3-ultra, un modelo de 27B parámetros diseñado para responder preguntas tipadas (selección entre opciones, puntuaciones numéricas, sí/no) en una sola pasada. Lo publica el usuario Enntity y su propósito es ejecutarlo dentro de Glitter, el runtime propio del autor, sobre una única unidad NVIDIA DGX Spark. Incluye la torre de visión y la cabeza de lectura del modelo original, por lo que combina entrada de texto e imagen para producir decisiones estructuradas en lugar de texto libre.

La relevancia de esta ficha es acotada: no se trata de un modelo de propósito general ni de un lanzamiento de un laboratorio, sino de un artefacto de despliegue empaquetado para un motor concreto (Glitter) y un hardware concreto (DGX Spark). El pack no incluye motores TensorRT, de modo que no está atado a una versión específica de esa librería. La cuantización NVFP4 reduce el peso a un repositorio de 17,2 GB.

La información publicada es escasa: la model card describe el contenido del pack, el comando de instalación y una medición de latencia, pero no detalla la arquitectura interna, los datos de entrenamiento ni resultados de benchmarks. Todo lo que sigue se limita a lo que el autor declara o a lo que puede inferirse de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base con torre de visión y cabeza de lectura para respuestas tipadas) |
| Parametros totales | 27B (según la model card del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato principal del pack); no se documentan otras variantes en este repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.glit` (pack propietario de Glitter) más `tokenizer.json`, `decision_config.json` y `sparkle.json`; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

No se publica información sobre la arquitectura del transformer subyacente, el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La model card solo indica que d3-ultra es un modelo de 27B que "responde preguntas tipadas (opciones, puntuaciones, sí o no) en una sola pasada", lo que sugiere una cabeza de salida orientada a clasificación o scoring más que a generación autoregresiva abierta, pero el mecanismo exacto no se detalla.

La innovación técnica documentada es de despliegue, no de entrenamiento: la conversión a NVFP4 para ejecutarse en Glitter sobre una DGX Spark, el empaquetado con manifiesto (`sparkle.json`) que incluye tamaño y SHA-256 de cada fichero para verificación de integridad, y la ausencia deliberada de motores TensorRT para desacoplar el pack de una versión concreta de esa librería. El pack conserva la torre de visión y la cabeza de lectura del modelo original, y los ficheros de tokenizer y de códigos de respuesta (`decision_config.json`) se mantienen sin cambios respecto al base.

## Capacidades

- Respuesta a preguntas tipadas en una sola pasada: selección entre opciones, emisión de puntuaciones numéricas y respuestas sí/no.
- Procesamiento de imagen mediante la torre de visión incluida en el pack.
- Lectura de tono y contexto visual en el escenario descrito por el autor (SparkLive), donde el modelo interpreta lo que alguien dice y lo que la cámara capta para que un avatar reaccione.
- Salida estructurada mediante códigos de respuesta predefinidos en `decision_config.json`.
- Ejecución en un único nodo DGX Spark dentro del runtime Glitter.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni agentes.
- No se documentan capacidades multilingües ni modos de razonamiento extendido (etiquetas think).

## Casos de uso

- Aplicaciones de avatar reactivo: el modelo lee el tono del habla y la imagen de cámara y devuelve una decisión tipada que el sistema de avatar traduce en una reacción, tal como se plantea en SparkLive.
- Clasificación de intención en tiempo real: al responder en una sola pasada con opciones predefinidas, encaja en pipelines donde la latencia importa más que la generación de texto libre.
- Puntuación automática de contenido: la cabeza de scoring permite asignar valores numéricos a entradas de texto o imagen sin postprocesado de lenguaje natural.
- Filtrado binario sí/no: útil para moderación o comprobaciones de elegibilidad donde se necesita una decisión rápida y determinista.
- Despliegue en hardware de borde con una sola GPU: el pack NVFP4 de 17,2 GB está pensado para una DGX Spark, lo que facilita entornos con espacio y potencia limitados.
- Prototipado de sistemas de decisión multimodal: la combinación de torre de visión y cabeza de lectura sirve para experimentar con políticas de decisión que consumen imagen y texto a la vez.
- Integración en pipelines con verificación de integridad: el manifiesto con SHA-256 por fichero permite validar el artefacto antes de cargarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento declarado por el autor es de latencia: entre 173 y 179 ms para tres preguntas en una sola pasada, medido en una DGX Spark con otros cinco modelos cargados en el mismo proceso. El autor remite a la carpeta `results/` de SparkLive como comprobante, pero no se incluyen cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación estándar.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 17,2 GB en NVFP4, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos, más el espacio de activaciones y del runtime Glitter.
- GPU recomendada: NVIDIA DGX Spark, el único hardware mencionado explícitamente por el autor.
- Compatibilidad con GPU de consumo: no disponible; no se documenta funcionamiento en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: exclusivamente Glitter (`glitter install sparkscore`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato `.glit` no es estándar.
- Latencia: 173-179 ms para tres preguntas en una pasada en DGX Spark con cinco modelos adicionales cargados en el mismo proceso. No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Enntity/d3-ultra-NVFP4-Sparkle | 27B | no disponible | `.glit` (Glitter) | Apache 2.0 | Optimizado para DGX Spark y runtime Glitter |
| Enntity/d3-ultra-NVFP4 | 27B | no disponible | NVFP4 para Atlas | Apache 2.0 | Misma cuantización, motor distinto (Atlas) |
| vllm-sr/d3-ultra | 27B | no disponible | no disponible | Apache 2.0 | Modelo base sin cuantizar |

No se dispone de información sobre otros modelos de la misma categoría (clasificación y scoring multimodal con salida tipada) que permita una comparación de rendimiento. Los tres modelos listados comparten origen y no constituyen alternativas independientes.

## Limitaciones y advertencias

- La información publicada es mínima: no hay datos de arquitectura, entrenamiento, idiomas ni evaluaciones, lo que impide valorar su calidad objetiva.
- El modelo está diseñado para respuestas tipadas, no para generación de texto libre; usarlo fuera de ese esquema probablemente produzca resultados pobres o inválidos.
- El formato `.glit` y el runtime Glitter son específicos del autor; no hay interoperabilidad documentada con herramientas estándar del ecosistema.
- Dependencia de hardware: el pack está pensado para una DGX Spark y no se documenta su funcionamiento en otras GPU.
- Riesgo de alucinación no evaluado: al no haber benchmarks ni análisis de sesgos, no puede descartarse que las puntuaciones o decisiones sean incorrectas en dominios no cubiertos por el entrenamiento original.
- Aunque la licencia es Apache 2.0, el fichero `NOTICE` impone la obligación de conservar el aviso de d3-ultra y declarar los cambios realizados por Enntity en caso de redistribución.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- No se documentan limitaciones de contexto ni de idioma porque esos datos no se han publicado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Enntity/d3-ultra-NVFP4-Sparkle
- Modelo base: https://huggingface.co/vllm-sr/d3-ultra
- Variante para Atlas: https://huggingface.co/Enntity/d3-ultra-NVFP4
- Runtime Glitter: https://github.com/Enntity/glitter
- Proyecto SparkLive: https://github.com/Enntity/sparklive
