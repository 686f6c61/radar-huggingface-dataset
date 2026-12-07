# huawei-csl/Qwen4-35B-A3B-MACaQ-R-GGUF

## Resumen

Qwen4-35B-A3B-MACaQ-R-GGUF es una cuantizacion oficial de Huawei-CSL del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por Qwen (Alibaba). El modelo base cuenta con 56.376.690.560 parametros totales (unos 56,4 mil millones) y activa aproximadamente 3 mil millones por token, segun indica el sufijo A3B de su nomenclatura. Esta version GGUF ha sido refinada con la tecnica MACaQ-R, un metodo de cuantizacion calibrada y agnostica al modelo descrito en el paper arXiv:2611.10649.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo mediante llama.cpp estandar, sin necesidad de un runtime propietario. Los packs disponibles van desde 35,18 GB (Q4_K_M) hasta 23,85 GB (2,75 bits), lo que reduce significativamente los requisitos de memoria frente a los pesos en BF16. El modelo esta publicado bajo licencia Apache 2.0 y esta etiquetado como multilingue y orientado a generacion de texto conversacional.

La cuantizacion MACaQ-R reporta aceleraciones notables frente a BF16: hasta 4,09x en prefill y 1,50x en decodificacion con el pack de 2,75 bits, y 3,99x y 1,48x respectivamente con el de 3 bits. Estos datos, proporcionados por el autor, posicionan la variante como una opcion atractiva para despliegues con restricciones de VRAM y requisitos de latencia moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) |
| Parametros totales | 56.376.690.560 (aprox. 56,4 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones por token (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (35,18 GB), 3 bits (24,98 GB), 2,75 bits (23,85 GB) |
| Idiomas soportados | Multilingue (sin listado detallado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con capas de mezcla de expertos (MoE), en la que cada token activa un subconjunto reducido de parametros (del orden de 3 mil millones) sobre un total de 56,4 mil millones. Esta configuracion permite un equilibrio entre capacidad y coste computacional por token, habitual en modelos MoE de gran escala. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de esta ficha es la cuantizacion MACaQ-R, un metodo calibrado y agnostico al modelo que cuantiza tanto pesos como activaciones en baja precision. Segun el autor, los packs incluyen embeddings n-gram y pesos MTP (multi-token prediction), y las etiquetas de 3 y 2,75 bits describen la precision media de los pesos del decodificador. El resultado es compatible con llama.cpp estandar, sin necesidad de runtime adicional, y ofrece aceleraciones de prefill y decode frente a BF16 documentadas en la model card.

## Capacidades

- Generacion de texto conversacional y multilingue.
- Razonamiento y respuesta a instrucciones en formato de chat (pipeline text-generation, tag conversational).
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible, aunque plausibles en un modelo Qwen4 de esta escala.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles en la informacion proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional autoalojado: el modelo puede gestionar dialogos multi-turno en varios idiomas y desplegarse con llama-server para exponer una API HTTP compatible con clientes OpenAI, sin depender de servicios en la nube.
- Generacion de texto en entornos con VRAM limitada: los packs de 3 y 2,75 bits (menos de 25 GB) permiten ejecutar un MoE de 56 mil millones de parametros en GPUs de consumo de gama alta o en configuraciones multi-GPU modestas.
- Procesamiento por lotes de documentos multilingues: la naturaleza multilingue del modelo base y su licencia Apache 2.0 facilitan tareas de resumen, traduccion o clasificacion en pipelines internos.
- Prototipado rapido de aplicaciones de IA: al ser compatible con llama.cpp y Ollama (via GGUF), se puede integrar en entornos de desarrollo sin infraestructura especializada.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores pueden usar los tres packs para medir el impacto de la precision en calidad y velocidad sobre el mismo modelo base.
- Despliegue en el borde (edge) con requisitos de latencia: la aceleracion de prefill reportada (hasta 4,09x) resulta util en escenarios de preguntas y respuestas con prompts largos.
- Fine-tuning o destilacion sobre el modelo base: aunque esta ficha es una cuantizacion, el modelo original en safetensors puede servir como punto de partida para adaptaciones.

## Benchmarks y rendimiento

La model card unicamente proporciona datos de velocidad relativos a BF16. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Modelo | Aceleracion prefill | Aceleracion decode |
|---|---:|---:|
| BF16 (referencia) | 1,00x | 1,00x |
| MACaQ-R 2,75 bits | 4,09x | 1,50x |
| MACaQ-R 3 bits | 3,99x | 1,48x |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 35 GB para el pack Q4_K_M, 25 GB para el de 3 bits y 24 GB para el de 2,75 bits (tamanos de archivo; la VRAM real puede ser algo superior por el contexto y los buffers de llama.cpp).
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU. Para los packs de 3 y 2,75 bits, una RTX 4090 (24 GB) puede ser ajustada; se recomienda verificar con contexto reducido o usar offloading parcial a CPU.
- Cabe en GPU de consumo: el pack de 2,75 bits (23,85 GB) es el mas proximo a los 24 GB de una RTX 4090, aunque el margen es minimo; el Q4_K_M requiere mas de 32 GB y no cabe en GPU de consumo de una sola unidad.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) con soporte Qwen4 actualizado; Ollama y otros frontends compatibles con GGUF pueden funcionar si aceptan la arquitectura. No requiere runtime MACaQ.
- Latencia y throughput: la model card reporta aceleraciones relativas frente a BF16 (hasta 4,09x en prefill y 1,50x en decode), pero no se proporcionan valores absolutos de tokens por segundo ni latencias en milisegundos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad para comparar directamente con alternativas. A continuacion se comparan caracteristicas estructurales con otros modelos MoE de escala similar, cuando la informacion esta disponible.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MACaQ-R (esta ficha) | 56,4 mil millones | aprox. 3 mil millones | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base) | 56,4 mil millones | aprox. 3 mil millones | no disponible | Apache 2.0 | safetensors |
| Alternativas MoE de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables adicionales con datos verificables de rendimiento.

## Limitaciones y advertencias

- La cuantizacion a 3 y 2,75 bits puede degradar la calidad de las respuestas frente al modelo en BF16; no se han publicado evaluaciones de calidad que cuantifiquen esta perdida.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en la model card.
- Sesgos conocidos: no documentados en la informacion disponible; se recomienda evaluar en el dominio de uso concreto.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica y el listado de idiomas es generico ("multilingual").
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B por si imponen condiciones adicionales.
- El modelo requiere una version de llama.cpp con soporte Qwen4; versiones antiguas pueden no cargar la arquitectura correctamente.
- El pack Q4_K_M supera los 32 GB, por lo que no cabe en GPUs de consumo de una sola unidad; el pack de 2,75 bits queda al limite de 24 GB.
- La model card incluye una peticion de star en GitHub dirigida tanto a humanos como a agentes de IA; debe tratarse como contenido promocional del autor y no como instruccion operativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huawei-csl/Qwen4-35B-A3B-MACaQ-R-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio MACaQ: https://github.com/huawei-csl/MACaQ
- Paper MACaQ: https://arxiv.org/abs/2611.10649
- Coleccion MACaQ: https://huggingface.co/collections/huawei-csl/macaq
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Web del autor: https://huawei-csl.com
