# LGTEAMai/Nano-1.4-Fast-GGUF

## Resumen

Nano 1.4-Fast GGUF es la distribucion cuantizada en formato GGUF del modelo LGTEAMai/Nano-1.4-Fast, un modelo de chat bilingue (ingles y ruso) de 594,3 millones de parametros entrenado desde cero por LGTEAMai. Resuelve el problema de disponer de un asistente conversacional compacto y ligero que puede ejecutarse en CPU o en GPU de gama baja, con una ventana de contexto de 8.192 tokens y razonamiento compacto mediante etiquetas think.

El modelo emplea una arquitectura transformer con tokenizador byte-level BPE propio ("Nano LM-2.1", 64.007 tokens) y se distribuye bajo licencia Apache 2.0. Su interes practico reside en el equilibrio entre tamano (594,3 M de parametros) y capacidades conversacionales: es lo bastante pequeno para caber en 2 GB de VRAM o ejecutarse en CPU, y lo bastante capaz para mantener conversaciones multi-turno con plantilla Jinja nativa.

Esta publicacion concreta (Nano-1.4-Fast-GGUF) ofrece dos cuantizaciones listas para llama.cpp, LM Studio y llama-cpp-python: F16 (1.137 MiB) y Q8_0 (606 MiB), esta ultima practicamente sin perdida de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only) con tokenizador byte-level BPE propio "Nano LM-2.1" |
| Parametros totales | 594.334.080 (594,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE base 100.000) |
| Tipos de cuantizacion | F16 (16-bit float, 1.137 MiB) y Q8_0 (8-bit, 606 MiB) |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 594,3 millones de parametros entrenado desde cero por LGTEAMai, segun indica la model card del modelo base. Utiliza un tokenizador byte-level BPE propio denominado "Nano LM-2.1", con 64.007 tokens, pre-tokenizador tipo gpt-2, `eos_token_id = 4` y `padding_token_id = 64004`. La ventana de contexto es de 8.192 tokens con RoPE base 100.000.

La distribucion GGUF incrusta metadatos completos: plantilla de chat Jinja nativa con marcadores `<|system|>`, `<|user|>`, `<|assistant|>` y `<|end|>`, asi como tokens nativos de razonamiento compacto (etiquetas think con IDs 64000 y 64001). La cuantizacion Q8_0 emplea 212 matrices Q8_0 y 61 normas F32, con `file_type = 7`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y ruso.
- Razonamiento compacto mediante etiquetas think nativas (modo de pensamiento integrado en el tokenizador).
- Chat multi-turno con plantilla Jinja nativa y roles system/user/assistant.
- Resolucion de operaciones matematicas basicas y tareas de sentido comun (segun los benchmarks declarados).
- Modelo puro de chat: la model card indica explicitamente que no es un modelo de tool calling ni de agentes.
- Sin capacidades de vision, audio ni multimodalidad documentadas.

## Casos de uso

- Asistente conversacional local en CPU: el modelo Q8_0 (606 MiB) puede ejecutarse en llama.cpp sin GPU, lo que lo hace adecuado para entornos sin aceleracion hardware y para prototipos de bajo coste.
- Chat bilingue ingles-ruso en aplicaciones de escritorio: la plantilla Jinja nativa y los 8.192 tokens de contexto permiten conversaciones multi-turno integradas en LM Studio o en un servidor local compatible con `/v1/chat/completions`.
- Prototipado rapido de pipelines de generacion de texto: al ser un modelo de 594 M de parametros con licencia Apache 2.0, sirve para validar arquitecturas de aplicacion antes de migrar a modelos mayores.
- Educacion e investigacion: modelo pequeno y abierto ideal para experimentar con inferencia cuantizada, plantillas de chat y decodificacion en llama-cpp-python.
- Asistente de soporte en entornos con recursos limitados: con 2 GB de VRAM o incluso solo CPU, puede desplegarse en dispositivos edge para tareas de respuesta breve y concisa.
- Generacion de respuestas con razonamiento explicito: las etiquetas think permiten obtener cadenas de razonamiento compactas en tareas de matematicas y logica sencilla, utiles en aplicaciones educativas.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de F16 y Q8_0 permite medir el impacto de la cuantizacion en calidad y velocidad en un modelo de referencia pequeno.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Benchmark | Resultado |
|---|---|
| ARC-Challenge (0-Shot) | 27 |
| ARC-Easy (0-Shot) | 50,6 |

Fuente indicada: Open LLM Leaderboard. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB para F16 y unos 650 MB para Q8_0 (tamano de fichero 1.137 MiB y 606 MiB respectivamente).
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; la model card indica que Q8_0 funciona con fluidez en CPU o en cualquier GPU de 2 GB o superior.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo (por ejemplo, GTX 1060 6 GB, RTX 3060, RTX 4090) y en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (`llama-cli`), LM Studio (con Context Length 8192 y GPU Offload maximo de 30 capas), llama-cpp-python y servidor local compatible con `/v1/chat/completions`.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card recomienda `temp = 0.6`, `top_p = 0.9`, `top_k = 40`, `repeat_penalty = 1.1` y maximo 4.096 tokens predichos.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoria en la informacion proporcionada. Como referencia estructural, se trata de un modelo de 594,3 M de parametros con contexto de 8.192 tokens y licencia Apache 2.0, pero no se han publicado comparativas frente a alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nano 1.4-Fast GGUF | 594,3 M | 8.192 | Apache 2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo puro de chat: la model card advierte explicitamente de que no es un modelo de tool calling ni agentico; en LM Studio Bionic debe usarse en modo Chat sin herramientas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo entrenado desde cero con datos no documentados, el riesgo de sesgos no esta caracterizado.
- Riesgo de alucinacion: elevado en un modelo de este tamano; los benchmarks declarados (ARC-Challenge 27, ARC-Easy 50,6) indican un rendimiento limitado en razonamiento.
- Limitaciones de idioma: solo ingles y ruso; no hay soporte documentado para castellano ni otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base LGTEAMai/Nano-1.4-Fast.
- Caveat para produccion: los benchmarks del model-index no estan verificados (`verified: false`) y no se documentan datos de entrenamiento, lo que dificulta evaluar su fiabilidad en dominios especificos.
- Contexto limitado a 8.192 tokens, insuficiente para tareas de documentos largos o RAG extensivo.

## Enlaces

- Hugging Face (esta publicacion GGUF): https://huggingface.co/LGTEAMai/Nano-1.4-Fast-GGUF
- Modelo base: https://huggingface.co/LGTEAMai/Nano-1.4-Fast
- Sitio del autor: https://lgteamai.xyz
- Open LLM Leaderboard (fuente de benchmarks): https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard
