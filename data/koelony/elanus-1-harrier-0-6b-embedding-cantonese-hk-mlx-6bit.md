# koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-MLX-6bit

## Resumen
Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-MLX-6bit es una cuantizacion MLX de 6 bits (`group_size=64`, `bits=6`, afin) del modelo de embeddings de texto Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK de Koelony, orientado a recuperacion de informacion en cantonés de Hong Kong (`yue-HK`), chino tradicional (`zh-HK`/`zh-TW`), code-switching cantonés-ingles y recuperacion cross-lingual con japones e ingles. Parte de `microsoft/harrier-oss-v1-0.6b`, un modelo de 0,6 mil millones de parametros con arquitectura Qwen3, dimension de embedding de 1024 y `max_position_embeddings` nativo de 32.768 tokens.

La pieza clave es que esta variante reduce el peso original BF16 de 1.136,9 MiB a 462,0 MiB manteniendo una paridad de coseno media de 0,997612 frente al baseline PyTorch BF16, con un R@1 de 91,67% y un NDCG@10 de 95,63 en el conjunto HK Chat. Esta pensada para despliegue compacto en GPU Metal de Apple Silicon mediante `mlx-embeddings`, lo que la convierte en una opcion practica para RAG y busqueda semantica en portatiles con chip M-series.

Con licencia MIT, formato safetensors y soporte multilingue, el modelo resulta relevante para equipos que necesitan indexar corpus en chino tradicional y cantonés en hardware de consumo, donde las alternativas de embedding de mayor tamano no caben o no ofrecen cobertura de `yue-HK`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (backbone `microsoft/harrier-oss-v1-0.6b`), pooling de ultimo token y normalizacion L2 |
| Parametros totales | No disponible de forma verificada; la nomenclatura del modelo indica 0.6B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos en el backbone Qwen3; 4.096 tokens por defecto en `sentence_bert_config.json` |
| Tipos de cuantizacion | MLX 6-bit afin (`group_size=64`, `bits=6`); existen variantes MLX 8-bit, GGUF y ONNX (FP16/FP32/Q4) en repos hermanos |
| Idiomas soportados | Cantonés (`yue`), chino (`zh`, tradicional HK/TW), ingles (`en`), japones (`ja`), multilingue |
| Licencia | MIT |
| Formato de pesos | Safetensors (formato MLX) |
| Dimension de embedding | 1024 |
| Libreria | `mlx` / `mlx-embeddings` |
| Tamano del repo | 0,5 GB |
| Pipeline | `feature-extraction` |

## Arquitectura y entrenamiento
El modelo es un encoder de embeddings derivado del backbone Qwen3 de 0,6B (`microsoft/harrier-oss-v1-0.6b`), ajustado por Koelony para tareas de recuperacion en cantonés de Hong Kong y chino tradicional. Utiliza pooling de ultimo token con token EOS y normalizacion L2, aplicados automaticamente por `mlx-embeddings` a traves de `outputs.text_embeds`. El modelo requiere un prefijo asimetrico en las consultas: `Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery: `, mientras que los documentos se pasan sin prefijo.

La cuantizacion se realizo directamente desde los pesos BF16 originales (`model.safetensors`, 1.136,9 MiB, SHA-256 `b4629a0e1d9cc0a02d4c928691716a7e0e4071135a712b0994785e0973775051`) aplicando cuantizacion afin de 6 bits con `group_size=64`. El autor verifico la paridad en GPU Metal de Apple Silicon frente al baseline PyTorch BF16 sobre 64 textos de paridad cantonés/multilingue y la suite HK Chat. La cuantizacion a 4 bits se evaluo y se descarto explicitamente porque la paridad de coseno caia a media 0,9664 y minimo 0,9242. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de embeddings de texto de 1024 dimensiones para recuperacion semantica y similitud.
- Recuperacion asimetrica query-documento con prefijo de instruccion en las consultas.
- Soporte nativo de cantonés de Hong Kong (`yue-HK`), chino tradicional (`zh-HK`/`zh-TW`), code-switching cantonés-ingles, ingles y japones.
- Recuperacion cross-lingual entre estos idiomas.
- Adecuado para pipelines RAG, busqueda semantica y reranking por similitud coseno.
- Ejecucion en Apple Silicon mediante Metal GPU con `mlx-embeddings`.
- Capacidad de secuencias de hasta 32.768 tokens nativos (4.096 por defecto, configurable en inferencia).
- No dispone de tool calling, generacion de texto ni capacidades de vision o audio: es un modelo exclusivamente de extraccion de caracteristicas.

## Casos de uso
- Busqueda semantica en archivos de medios en cantonés de Hong Kong: indexar articulos de prensa, foros y transcripciones y recuperar pasajes relevantes con un R@1 de 91,67% en HK Chat, cubriendo `yue-HK` y chino tradicional donde los modelos occidentales rinden peor.
- Pipelines RAG sobre documentacion chino-inglesa: usar el prefijo de instruccion en las consultas y pasar los fragmentos sin prefijo para mantener la paridad asimetrica entre query y documento.
- Chatbots de atencion al cliente en code-switching cantonés-ingles: el modelo gestiona mezcla de idiomas en una misma frase, habitual en Hong Kong, facilitando recuperacion de respuestas desde bases de conocimiento.
- Busqueda cross-lingual japones-cantonés: recuperar documentos en japones o ingles a partir de consultas en cantonés tradicionar gracias a la cobertura multilingue declarada.
- Despliegue en portatiles Mac para prototipado de sistemas de recuperacion: los 462 MiB del paquete MLX 6-bit caben comodamente en memoria unificada y permiten latencias medianas de 10,7 ms en M4 Max.
- Clasificacion y deduplicacion de documentos por similitud: comparar embeddings normalizados con producto escalar para agrupar articulos o detectar duplicados en corpus chinos.
- Reranking de resultados de busqueda en produccion: usar el modelo como bi-encoder para reordenar candidatos segun similitud coseno con la consulta prefijada.

## Benchmarks y rendimiento

| Variante | Tamano (MiB) | Coseno medio vs BF16 | Coseno minimo vs BF16 | HK Chat R@1 | HK Chat NDCG@10 | Latencia mediana (M4 Max) | Estado |
|---|---:|---:|---:|---:|---:|---:|---|
| Base BF16 | 1.136,9 | 0,999790 | 0,999548 | 94,44% | 96,65 | 12,3 ms | PASS |
| MLX 8-bit | 604,1 | 0,999549 | 0,999039 | 94,44% | 96,65 | 11,1 ms | PASS |
| MLX 6-bit (este repo) | 462,0 | 0,997612 | 0,993521 | 91,67% | 95,63 | 10,7 ms | PASS |
| MLX 4-bit (descartado) | no disponible | 0,9664 | 0,9242 | no disponible | no disponible | no disponible | Excluido |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, MTEB) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 462,0 MiB de pesos en precision 6-bit; con activaciones y buffers de batching, el consumo tipico sera inferior a 1,5 GB en inferencia.
- GPU recomendadas: Apple Silicon con Metal (M1/M2/M3/M4); la variante MLX solo se ejecuta en plataformas Apple con `mlx-embeddings`.
- Cabe en cualquier Mac con chip M-series y en memoria unificada de 8 GB o superior.
- Opciones de despliegue: `mlx-embeddings` (recomendado para este repo); existen builds GGUF para `llama.cpp`/Ollama/LM Studio y ONNX en repos hermanos.
- Latencia: 10,7 ms mediana por codificacion en M4 Max segun la model card.
- Throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Elanus-1-Harrier MLX 6-bit (este) | ~0.6B (no verificado) | 32.768 nativos / 4.096 por defecto | MIT | MLX safetensors | 462,0 MiB, R@1 91,67%, NDCG@10 95,63 |
| Elanus-1-Harrier MLX 8-bit | ~0.6B (no verificado) | 32.768 nativos / 4.096 por defecto | MIT | MLX safetensors | 604,1 MiB, R@1 94,44%, recomendado por el autor |
| Elanus-1-Harrier Base BF16 | ~0.6B (no verificado) | 32.768 nativos / 4.096 por defecto | MIT | Safetensors PyTorch | 1.136,9 MiB, referencia sin perdida |
| `microsoft/harrier-oss-v1-0.6b` | ~0.6B | 32.768 | no disponible | Hugging Face | Modelo base original; no optimizado para `yue-HK` |

## Limitaciones y advertencias
- La cuantizacion 6-bit introduce una perdida medible frente a BF16 (coseno medio 0,997612 y minimo 0,993521); el R@1 en HK Chat cae del 94,44% al 91,67%, unos 2,8 puntos.
- El modelo esta optimizado para cantonés de Hong Kong y chino tradicional; su rendimiento en otros idiomas europeos o en chino simplificado no esta documentado.
- Requiere prefijo de instruccion obligatorio en consultas; omitirlo degrada la recuperacion, ya que el modelo se entreno con esquema asimetrico.
- Requiere `padding_side="right"` en el tokenizador para aplicar correctamente el pooling de ultimo token y la normalizacion L2.
- La truncacion por defecto es de 4.096 tokens aunque el backbone admite 32.768; textos mas largos se truncaran salvo que se ajuste `max_length`.
- Es un modelo de extraccion de caracteristicas: no genera texto, no soporta tool calling ni agentes.
- Riesgo de alucinacion no aplicable al no generar texto, pero los embeddings pueden recuperar pasajes dedicados erroneamente si el corpus esta fuera de dominio.
- Licencia MIT: permite uso comercial y modificacion siempre que se conserve el aviso de copyright y la licencia.
- Solo se ejecuta en plataformas Apple con Metal si se usa esta variante MLX; para otras plataformas hay que usar los repos GGUF u ONNX.

## Enlaces
- Hugging Face (este repo): https://huggingface.co/koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-MLX-6bit
- Modelo base BF16: https://huggingface.co/koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK
- Variante MLX 8-bit: https://huggingface.co/koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-MLX-8bit
- Builds GGUF: https://huggingface.co/koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-GGUF
- Builds ONNX: https://huggingface.co/koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-ONNX
- Scripts de inicio rapido: https://github.com/koelony/koel-embed-elanus
