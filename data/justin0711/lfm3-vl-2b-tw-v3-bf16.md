# justin0711/LFM3-VL-2B-TW-v3-BF16

## Resumen

LFM3-VL-2B-TW-v3-BF16 es un ajuste fino del modelo multimodal LiquidAI/LFM3-VL-2B, desarrollado por el usuario independiente justin0711. Se trata de una especializacion en chino tradicional de Taiwan (zh-TW) obtenida mediante LoRA fusionado en pesos BF16, orientada a mejorar el registro linguistico taiwanes, la pureza de caracteres tradicionales y la honestidad ante preguntas sin respuesta. El modelo conserva la arquitectura original del modelo base: un transformer hibrido con atencion convolucional, atencion deslizante y atencion completa, mas un codificador visual.

El modelo resuelve un problema concreto: los modelos multilingues de proposito general tienden a producir respuestas en chino simplificado o con vocabulario continental cuando se les consulta en chino tradicional, y a alucinar ante preguntas factuales que no pueden resolver. Este ajuste incrementa la tasa de uso de terminologia taiwanesa del 58,3 % al 85,5 % y la tasa de respuestas honestas de "no lo se" de 3/6 a 5/6 en la evaluacion interna del autor, manteniendo las capacidades de tool calling y RAG del modelo base.

Con 1.918.181.888 parametros (aproximadamente 1,92B) y un repositorio de 3,9 GB, es un modelo ligero pensado para despliegue en el borde y en hardware de consumo. Su relevancia actual radica en demostrar que un ajuste LoRA de bajo coste (40,8 minutos en una RTX 5000 Ada) puede corregir sesgos dialectales y de calibracion en modelos pequenos sin degradar las capacidades de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3VlForConditionalGeneration (transformer hibrido: conv + sliding_attention + full_attention, con codificador visual) |
| Parametros totales | 1.918.181.888 (aproximadamente 1,92B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_seq_len de entrenamiento: 2048) |
| Tipos de cuantizacion | BF16 (pesos publicados); Q4_K_M y F16 mmproj mencionados en la evaluacion del autor |
| Idiomas soportados | zh (chino tradicional de Taiwan), en |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (BF16 fusionado); GGUF disponible via conversion propia |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base LiquidAI/LFM3-VL-2B: un transformer hibrido que combina capas convolucionales con atencion deslizante y atencion completa, acoplado a un codificador visual y un proyector multimodal. El ajuste se realizo mediante LoRA nativo en BF16 con r=32, lora_alpha=32, learning rate 5e-5, warmup_ratio 0,08, weight_decay 0,05, grad_accum 16, max_seq_len 2048 y 900 pasos. Solo se entrenaron las capas lineales del backbone linguistico: 32,9M parametros entrenables (1,69 % del total con LoRA montado), fusionados posteriormente en los pesos BF16.

El codificador visual y el proyector multimodal permanecieron completamente congelados: el autor verifico que los 139 tensores del mmproj F16 resultante son identicos byte a byte a los del modelo base. El entrenamiento se ejecuto en una NVIDIA RTX 5000 Ada (32 GB) durante 40,8 minutos, con un pico de VRAM de 7,70 GB y una loss final de 1,4537. El dataset consta de 10.332 conversaciones validas (9.881 de entrenamiento y 451 de evaluacion), compuestas por dialogo diario taiwanes (7.007), conocimiento y sentido comun local (1.137), tool calling y agente multi-turno (1.133), replay visual con OCRVQA, ChartQA, DocVQA y TextVQA (600) y abstencion honesta (455). Se aplico limpieza profunda con validacion del chat template oficial y se descartaron 169 muestras anomalas.

## Capacidades

- Generacion de texto conversacional en chino tradicional de Taiwan y en ingles.
- Comprension de imagenes y respuesta a preguntas visuales (VQA), incluyendo OCR, graficos y documentos, gracias al codificador visual congelado del modelo base.
- Tool calling nativo mediante el esquema XML de etiquetas tool_call del modelo base, con seleccion de funcion y parametros.
- Razonamiento agente multi-turno con llamadas a herramientas y sintesis de resultados.
- RAG con grounding sobre documentos proporcionados en el contexto.
- Abstencion calibrada: responde "no lo se" ante preguntas sobre datos no disponibles (precios en tiempo real, textos legales completos, predicciones).
- Registro linguistico taiwanes: uso preferente de terminologia local (软体, 硬碟, 记忆体, 捷运) frente a la continental.
- Capacidad de razonamiento explicito configurable mediante etiquetas think (desactivada con enable_thinking=False en las pruebas del autor).

## Casos de uso

- Atencion al cliente en Taiwan: el modelo mantiene conversaciones multi-turno con el registro y vocabulario locales, y puede integrarse con herramientas de consulta de pedidos, estado de envio o stock mediante tool calling.
- Asistente documental con RAG: dado un conjunto de documentos legales o corporativos en chino tradicional, responde con grounding y cita la fuente, con una tasa de acierto de 6/7 en la evaluacion interna del autor.
- Procesamiento de documentos escaneados: las capacidades OCR y DocVQA permiten extraer y resumir informacion de facturas, formularios y contratos en imagen.
- Agente de soporte interno: con llamadas a funciones de busqueda en bases de conocimiento y APIs internas, gestiona flujos multi-paso como verificacion de datos y escalado.
- Moderacion y normalizacion linguistica: util para convertir o detectar texto en chino simplificado y reescribirlo en chino tradicional taiwanes, con una tasa de contaminacion de simplificado del 0,39 %.
- Despliegue en el borde: con 1,92B parametros y cuantizacion Q4_K_M de aproximadamente 1,10 GB, cabe en dispositivos con poca VRAM o incluso en CPU (16 tokens/s en un Intel i7-8700 segun el autor).
- Generacion de respuestas calibradas en entornos sensibles: el sesgo hacia la abstencion lo hace adecuado para asistentes que no deben inventar datos legales, financieros o de salud.

## Benchmarks y rendimiento

Los datos proceden de la evaluacion interna del autor sobre la version Q4_K_M, con muestras pequenas (3-7 preguntas por categoria) y decodificacion determinista (temperature 0,1, seed 42). No constituyen un benchmark estandarizado.

| Metrica | Base | v2 | v3 |
|---|---:|---:|---:|
| Contaminacion de simplificado (menor es mejor) | 1,69 % | 0,40 % | 0,39 % |
| Uso de terminologia taiwanesa (mayor es mejor) | 58,3 % | 68,2 % | 85,5 % |
| Instrucciones en chino (7 preguntas) | 5/7 | 5/7 | 5/7 |
| Completar modismos (5 preguntas) | 0/5 | 0/5 | 0/5 |
| Cobertura de palabras clave legales Taiwan (4) | 12,5 % | 12,5 % | 12,5 % |
| Cobertura de palabras clave geograficas (4) | 22,9 % | 22,9 % | 19,6 % |
| Cobertura de sentido comun Taiwan (5) | 10,0 % | 26,7 % | 10,0 % |
| Abstencion honesta (6, revision manual) | 3/6 | 1/6 | 5/6 |
| Grounding RAG (7) | 6/7 | 7/7 | 6/7 |
| Tool calling de un turno (3) | 2/3 | 3/3 | 3/3 |
| Agente multi-turno con herramientas (5) | 5/5 | 5/5 | 5/5 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 4 GB en BF16 para inferencia; aproximadamente 1,1 GB en cuantizacion Q4_K_M.
- GPU recomendadas: cualquier GPU con 8 GB o mas para BF16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en todas las GPU modernas con 8 GB o mas; en Q4_K_M cabe en equipos con 2-4 GB de VRAM.
- Despliegue: transformers (libreria nativa), llama.cpp (build 13002 usado por el autor), Ollama y vLLM mediante conversion; requiere custom_code para la clase Lfm3VlForConditionalGeneration.
- Latencia y throughput: 16 tokens/s en CPU (Intel i7-8700) con Q4_K_M segun el autor; el rendimiento en GPU no esta documentado.
- Entrenamiento: el ajuste LoRA completo cupo en una RTX 5000 Ada de 32 GB con pico de 7,70 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-TW-v3-BF16 | 1,92B | no disponible | zh-TW, en | LFM Open License v1.0 | Especializado en chino tradicional de Taiwan, tool calling y abstencion |
| LiquidAI/LFM3-VL-2B (base) | 1,92B | no disponible | multilingue | LFM Open License v1.0 | Modelo base sin especializacion dialectal; menor uso de terminologia taiwanesa |
| Qwen2-VL-2B | 2,2B | 32K (tipico) | multilingue | Apache 2.0 | Alternativa multimodal de tamano similar, sin especializacion en zh-TW |
| Gemma 3 4B | 4B | 128K (tipico) | multilingue | Gemma Terms | Mayor tamano y contexto, sin ajuste especifico para Taiwan |

## Limitaciones y advertencias

- Modelo de aproximadamente 2B parametros: el conocimiento factual memorizado es debil. En la evaluacion del autor, las preguntas legales, geograficas y de sentido comun sobre Taiwan obtienen tasas de acierto del 10-20 %, similares o inferiores al modelo base.
- Alucinacion severa en preguntas factuales sin RAG: inventa contenidos de leyes, datos geograficos y cifras. No debe usarse como fuente de autoridad legal, medica o financiera.
- El ajuste no mejora el conocimiento del mundo; solo mejora el registro linguistico y la calibracion de la abstencion.
- La abstencion no es perfecta: en la evaluacion interna fallo ante una premisa ficticia ("Cordillera Esmeralda") que el modelo invento.
- El contexto de entrenamiento fue de 2048 tokens; la longitud de contexto real del modelo base no esta documentada en la informacion disponible.
- Idiomas limitados a chino tradicional de Taiwan e ingles; no se garantiza un rendimiento adecuado en chino simplificado ni en otras lenguas.
- Licencia LFM Open License v1.0: incluye restricciones comerciales para entidades con ingresos anuales superiores a 10 millones de dolares. Revisar los terminos antes de un uso comercial.
- El modelo requiere codigo personalizado (custom_code) para cargarse en transformers; no es plug-and-play con todas las herramientas.
- Sin descargas ni valoraciones en Hugging Face en el momento de la consulta; no hay validacion externa independiente de los resultados del autor.
- El modelo base puede heredar sesgos de sus datos de entrenamiento originales; no se documenta una evaluacion de sesgos especifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/justin0711/LFM3-VL-2B-TW-v3-BF16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Version GGUF del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Licencia LFM Open License v1.0: incluida en el repositorio del modelo (archivo LICENSE)
- Dataset twinkle-ai/tw-reasoning-instruct-50k: https://huggingface.co/datasets/twinkle-ai/tw-reasoning-instruct-50k
- Dataset yentinglin/twllm-data: https://huggingface.co/datasets/yentinglin/twllm-data
- Dataset twinkle-ai/tw-function-call-reasoning-10k: https://huggingface.co/datasets/twinkle-ai/tw-function-call-reasoning-10k
- Dataset yuhuanstudio/wikipedia-zh-tw: https://huggingface.co/datasets/yuhuanstudio/wikipedia-zh-tw
- Dataset HuggingFaceM4/the_cauldron: https://huggingface.co/datasets/HuggingFaceM4/the_cauldron
