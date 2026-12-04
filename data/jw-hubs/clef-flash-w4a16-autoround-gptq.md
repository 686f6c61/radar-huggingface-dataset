# JW-Hubs/clef-flash-W4A16-AutoRound-GPTQ

## Resumen

Clef-Flash-W4A16-AutoRound-GPTQ es una version cuantizada a 4 bits (W4A16) del modelo multimodal Cloudflare/clef-flash, publicada por el usuario JW-Hubs. El modelo original es un modelo de decision multimodal de aproximadamente 9B parametros, post-entrenado a partir de Qwen3.5, que evalua esquemas estructurados (texto, JSON, imagen y video) y devuelve distribuciones de probabilidad calibradas sobre preguntas tipadas en un unico pase forward, sin generacion autorregresiva de tokens. Esta version concreta emplea Intel AutoRound con cuantizacion simetrica de pesos a 4 bits y activaciones en 16 bits, con group_size=32.

La relevancia de esta publicacion radica en que reduce el peso del modelo a un formato de 4 bits manteniendo en BF16 nativo la torre de vision, la cabeza de esquema conjunto (joint schema head) y las convoluciones lineales de las capas de atencion lineal de Qwen3.5. Segun la model card, esto preserva la precision en tareas de OCR y vision, y no se observo perdida de exactitud frente al checkpoint base en las suites de prueba de texto, estado JSON y multimodal.

El modelo esta pensado para tareas de clasificacion y salida estructurada tipada (image-text-to-typed-output), no para generacion de texto libre. Se distribuye bajo licencia Apache 2.0, en formato safetensors con pesos cuantizados mediante compressed-tensors y GPTQ, e incluye codigo personalizado (joint_schema_model) necesario para su carga e inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5 (atencion lineal + torre de vision + joint schema head) |
| Parametros totales | 2.491.309.296 (pesos safetensors del checkpoint cuantizado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32k tokens (configurado en el ejemplo de vLLM con --max-model-len 32k) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), AutoRound simetrico, group_size=32; torre de vision, joint head y convoluciones lineales en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, GPTQ, AutoRound) con codigo personalizado |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-flash es un modelo multimodal post-entrenado sobre Qwen3.5 que combina una torre de vision con un backbone de lenguaje que incorpora capas de atencion lineal. Su particularidad es una cabeza de esquema conjunto (joint schema head) que evalua preguntas tipadas (choice, score, noul) sobre un estado de entrada (texto, JSON, imagen o video) y produce una distribucion de probabilidad calibrada en un solo pase forward, sin decodificacion autorregresiva. Esta version cuantizada aplica Intel AutoRound W4A16 con simetria y group_size=32 sobre las capas lineales, manteniendo en BF16 nativo la torre de vision, la joint schema head y las convoluciones lineales para evitar derivas en las capas de atencion lineal de Qwen3.5.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el post-entrenamiento del modelo base. La model card unicamente indica que el proceso de cuantizacion no introdujo perdida de exactitud medible en las suites de prueba internas (texto, estado JSON y multimodal) respecto al checkpoint original.

## Capacidades

- Evaluacion de esquemas estructurados: recibe un estado (texto, JSON, imagen o video) y un conjunto de preguntas tipadas, y devuelve respuestas con nivel de confianza calibrado.
- Tipos de pregunta soportados: choice (seleccion entre criterios), score (puntuacion ordinal) y noul (booleano si/no).
- Procesamiento multimodal: soporta entrada de imagen ademas de texto y JSON, con la torre de vision preservada en BF16 para mantener la calidad de OCR.
- Salida tipada y estructurada: disenado para producir image-text-to-typed-output, no generacion de texto libre.
- Inferencia en un unico pase forward sin generacion autorregresiva de tokens, lo que reduce la latencia frente a modelos generativos.
- Soporte de serving via vLLM con endpoint /v1/systemone (requiere vllm > v0.31.0 o imagen nightly).
- Cliente SDK typesafe_sdk para integracion con el endpoint.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Triaje de incidentes en produccion: el modelo recibe el estado de una incidencia (por ejemplo, latencia de base de datos a 4.000 ms y errores 504 en checkout) y devuelve la severidad, el equipo de enrutamiento y la recomendacion de rollback con niveles de confianza, tal como muestra el ejemplo de la model card.
- Clasificacion de documentos con OCR: procesa imagenes de facturas o recibos y responde preguntas booleanas como si el texto es legible o si el importe supera un umbral, gracias a la torre de vision preservada en BF16.
- Enrutamiento automatizado de tickets: dado un estado textual o JSON, clasifica la categoria y la urgencia mediante preguntas de tipo choice y score, adecuado para pipelines de soporte que necesitan salidas deterministas y tipadas.
- Moderacion de contenido estructurada: evalua estados multimodales (texto e imagen) contra criterios definidos y devuelve decisiones booleanas con confianza calibrada, util para sistemas que requieren umbrales explicitos.
- Validacion de estado en agentes: integrado en un pipeline agentico, el modelo puede actuar como evaluador de estado JSON y decidir si se cumple una condicion antes de continuar un flujo multi-paso.
- Despliegue en produccion con vLLM: el ejemplo de serving con --max-model-len 32k, --max-num-seqs 128, kv-cache en fp8 y prefix caching permite atender lotes de peticiones de clasificacion con alta concurrencia.
- Extraccion de decisiones en formularios: a partir de imagenes de documentos, responde preguntas tipadas sobre campos y condiciones, reduciendo la necesidad de un modelo generativo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente afirma que no se observo perdida de exactitud frente al checkpoint base en las suites de prueba de texto, estado JSON y multimodal, sin aportar cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 9,3 GB en formato safetensors cuantizado W4A16; con overhead de activaciones, KV cache y el servidor vLLM se recomienda al menos 16-24 GB de VRAM para contextos moderados.
- GPU recomendadas: A100, H100 o L40S para serving con vLLM a 32k de contexto y lotes concurrentes; RTX 4090 (24 GB) puede ser suficiente para cargas moderadas.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 4090, RTX 3090) para contextos reducidos; en tarjetas de 16 GB puede requerir limitar el contexto o el numero de secuencias.
- Opciones de despliegue: vLLM (requiere vllm > v0.31.0 o imagen vllm/vllm-openai:nightly), con soporte de --kv-cache-dtype fp8, --enable-prefix-caching y --enable-chunked-prefill. La carga directa con transformers requiere el codigo personalizado joint_schema_model incluido en el repositorio.
- Latencia y throughput estimados: no disponibles. La inferencia en un unico pase forward sin generacion autorregresiva sugiere menor latencia que modelos generativos de tamano comparable, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-Flash-W4A16-AutoRound-GPTQ (este) | 2,49B en checkpoint cuantizado (base ~9B) | 32k | Tipada estructurada con confianza | Apache 2.0 | Hugging Face (JW-Hubs) |
| Cloudflare/clef-flash (base) | ~9B | no disponible | Tipada estructurada con confianza | Apache 2.0 | Hugging Face (Cloudflare) |
| Qwen3.5 (modelo de origen) | no disponible | no disponible | Generacion de texto libre | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado para clasificacion y salida tipada, no para generacion de texto libre; usarlo como modelo conversacional general no es su proposito.
- Requiere codigo personalizado (joint_schema_model) y --trust-remote-code en vLLM, lo que implica revisar el codigo antes de desplegarlo en produccion.
- La model card no documenta sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma; los idiomas soportados figuran como no disponibles.
- La calibracion de las probabilidades de salida no ha sido validada de forma independiente en la informacion disponible.
- El modelo base es un post-entrenamiento de Qwen3.5; las limitaciones y sesgos del modelo de origen pueden heredarse.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Cloudflare/clef-flash antes de uso comercial.
- El repositorio tiene un volumen de descargas muy bajo (29) y ninguna validacion externa, por lo que la robustez en produccion no esta contrastada.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/JW-Hubs/clef-flash-W4A16-AutoRound-GPTQ
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio relacionado mencionado en la model card: https://huggingface.co/JW-Hubs/clef-W4A16-AutoRound
- Intel AutoRound: no disponible en la informacion proporcionada
- vLLM: no disponible en la informacion proporcionada
- typesafe_sdk: no disponible en la informacion proporcionada
