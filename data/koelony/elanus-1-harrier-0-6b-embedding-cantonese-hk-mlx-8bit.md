# koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-MLX-8bit

## Resumen
Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-MLX-8bit es la cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo de embeddings de texto Elanus-1, desarrollado por Koelony. El modelo base deriva de `microsoft/harrier-oss-v1-0.6b` (arquitectura Qwen3) y esta afinado para recuperacion de informacion en cantonés de Hong Kong (`yue-HK`), chino tradicional (`zh-HK`/`zh-TW`), alternancia de codigo cantonés-ingles y recuperacion cruzada de idiomas, incluyendo japones e ingles. Su proposito es servir de codificador de frases para tareas de busqueda semantica y RAG multilingue.

La cuantizacion emplea cuantizacion afina de 8 bits con `group_size=64` sobre pesos BF16 originales, reduciendo el tamano del fichero de 1.136,9 MiB a 604,1 MiB (un 47% menos) manteniendo una similitud coseno media de 0,999549 frente al modelo BF16 y sin perdida en la metrica HK Chat R@1 (94,44%) ni en NDCG@10 (96,65).

Es relevante porque permite ejecutar un modelo de embeddings especifico para variedades linguisticas poco cubiertas (cantonés de Hong Kong, chino tradicional) de forma nativa en GPU Metal de Apple Silicon usando la libreria `mlx-embeddings`, con latencia mediana de 11,1 ms en un M4 Max, sin necesidad de infraestructura GPU dedicada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (encoder de embeddings) |
| Parametros totales | 0,6B (segun nombre del modelo; recuento no verificado, no se infiere tamano de pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos (`max_position_embeddings`); truncacion por defecto de 4.096 tokens en `sentence_bert_config.json` |
| Tipos de cuantizacion | MLX 8-bit afina (`group_size=64`, `bits=8`, afina); tambien existen variantes MLX 6-bit, GGUF y ONNX (FP16/FP32/Q4) en otros repositorios |
| Idiomas soportados | Cantonés (`yue`), chino (`zh`, tradicional HK/TW), ingles (`en`), japones (`ja`), multilingue |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (`model.safetensors`, 604,1 MiB) |
| Dimension de embedding | 1.024 |
| Libreria de inferencia | `mlx-embeddings` |
| Padding | Derecha (`padding_side="right"`) con token EOS |
| Pooling y normalizacion | Ultimo token (last-token pooling) y normalizacion L2 aplicados via `outputs.text_embeds` |

## Arquitectura y entrenamiento
El modelo emplea el backbone Qwen3-0.6B (transformer denso) con `max_position_embeddings` de 32.768 tokens, afinado sobre `microsoft/harrier-oss-v1-0.6b`. Genera embeddings de 1.024 dimensiones mediante last-token pooling y normalizacion L2. La model card no detalla el corpus de entrenamiento (numero de tokens, composicion del dataset ni uso de RLHF/DPO), por lo que esos datos no estan disponibles.

La variante de este repositorio se obtiene por cuantizacion afina de 8 bits (grupo de 64) realizada directamente desde los pesos BF16 originales, verificada en GPU Metal de Apple Silicon contra el baseline en PyTorch BF16 sobre 64 textos de paridad cantonés/multilingue y el conjunto de recuperacion HK Chat. Existe una nota tecnica del autor sobre la cuantizacion 4-bit estandar: fue evaluada y descartada porque la paridad coseno baja a una media de 0,9664 (minimo 0,9242); se recomienda 8-bit o, en su defecto, 6-bit.

## Capacidades
- Generacion de embeddings de texto de 1.024 dimensiones para recuperacion semantica (`feature-extraction`).
- Recuperacion en cantonés de Hong Kong (`yue-HK`) y chino tradicional (`zh-HK`/`zh-TW`).
- Manejo de alternancia de codigo cantonés-ingles.
- Recuperacion cruzada de idiomas, incluyendo japones e ingles.
- Admite prefijo asimetrico para consultas: `Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery: `, mientras que los documentos se codifican sin prefijo.
- Compatible con `mlx-embeddings` sobre GPU Metal de Apple Silicon.
- No dispone de generacion de texto, tool calling ni razonamiento conversacional: es un modelo exclusivamente de embeddings.

## Casos de uso
- RAG documental en Hong Kong: indexar documentos administrativos y articulos en chino tradicional y cantonés, y recuperar pasajes relevantes mediante similitud coseno de embeddings normalizados en L2; el modelo esta afinado para estas variedades y mantiene 94,44% de R@1 en el conjunto HK Chat.
- Busqueda semantica de conversaciones de chat (HK Chat): el modelo alcanza 96,65 de NDCG@10 en el suite de recuperacion HK Chat, lo que lo hace adecuado para localizar mensajes historicamente relevantes en hilos conversacionales.
- Atencion al cliente en cantonés con mezcla de ingles: codificar las consultas de usuarios que alternan cantonés e ingles y recuperar respuestas de una base de conocimiento; el prefijo asimetrico de consulta guia la representacion hacia la recuperacion.
- Duplicados y recomendacion en catalogo de contenidos: detectar noticias, videos o productos casi duplicados en chino tradicional mediante la similitud coseno entre embeddings.
- Recuperacion cruzada japones-ingles: localizar pasajes en ingles o japones relevantes a una consulta formulada en chino o cantonés, aprovechando el entrenamiento multilingue del modelo base.
- Despliegue local en Mac para pipelines de busqueda: usar `mlx-embeddings` en Apple Silicon con latencia mediana de 11,1 ms en M4 Max y 604,1 MiB de pesos, adecuado para prototipado y aplicaciones de escritorio sin GPU dedicada.

## Benchmarks y rendimiento
Resultados de paridad publicados por el autor (medidos en Apple Silicon Metal GPU contra el baseline BF16; el R@1/NCDG@10 corresponden al suite HK Chat):

| Variante | Tamano (MiB) | Cos medio vs BF16 | Cos minimo vs BF16 | HK Chat R@1 | HK Chat NDCG@10 | Latencia mediana (M4 Max) | Estado |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| Base BF16 | 1.136,9 | 0,999790 | 0,999548 | 94,44% | 96,65 | 12,3 ms | PASS |
| **MLX 8-bit (este repo)** | 604,1 | 0,999549 | 0,999039 | 94,44% | 96,65 | 11,1 ms | PASS |
| MLX 6-bit | 462,0 | 0,997612 | 0,993521 | 91,67% | 95,63 | 10,7 ms | PASS |
| MLX 4-bit (descartado) | no disponible | 0,9664 | 0,9242 | no disponible | no disponible | no disponible | Excluido |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de generacion, al ser un modelo de embeddings. Los resultados completos de HK-Bench v2 se encuentran en la model card del modelo base BF16.

## Requisitos de hardware
- GPU Metal de Apple Silicon (el repo esta especificamente construido para `mlx-embeddings` sobre Apple Silicon); GPU NVIDIA/AMD no soportadas por el backend MLX de este repo (existen builds ONNX/GGUF para otros entornos).
- Tamanio de pesos en disco y memoria: 604,1 MiB en 8-bit MLX; el BF16 original ocupa 1.136,9 MiB.
- VRAM/memoria unificada estimada: no disponible de forma explicita; los pesos cuantizados en 8-bit deben caber holgadamente en Mac con memoria unificada de 8 GB o superior, aunque el requisito exacto de activaciones y memoria no se publica.
- Rendimiento medido: latencia mediana de 11,1 ms por lote en un Apple M4 Max (12,3 ms para BF16).
- Alternativas de despliegue: repositorio GGUF para `llama.cpp`, Ollama y LM Studio; repositorio ONNX con FP16/FP32/Q4.
- No se indican cifras de throughput; los datos de latencia y modelo de chip son los unicos publicados.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Recuperacion (HK Chat R@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elanus-1-Harrier-0.6B-Cantonese-HK-MLX-8bit (este) | 0,6B | 32K nativo / 4.096 por defecto | 94,44% | MIT | MLX, GGUF, ONNX |
| Elanus-1-Harrier-0.6B-Cantonese-HK-MLX-6bit | 0,6B | 32K nativo / 4.096 por defecto | 91,67% | MIT | MLX |
| Elanus-1-Harrier-0.6B-Cantonese-HK (BF16) | 0,6B | 32K nativo / 4.096 por defecto | 94,44% | MIT | Safetensors, MLX |
| `microsoft/harrier-oss-v1-0.6b` (base) | 0,6B | 32K | No disponible | No disponible | Hugging Face |

Comparado con el base BF16, la variante 8-bit reduce el tamano de 1.136,9 a 604,1 MiB con paridad practicamente identica y una latencia ligeramente inferior. Frente a la version 6-bit, mantiene el R@1 completo (94,44% frente a 91,67%) a cambio de 142,1 MiB adicionales. No hay datos comparativos publicados frente a otros modelos de embeddings especializados en cantonés.

## Limitaciones y advertencias
- Modelo exclusivamente de embeddings: no genera texto ni razona; no soporta tool calling.
- Requiere prefijo asimetrico obligatorio en consultas; omitirlo degrada la calidad de recuperacion.
- Es necesario `padding_side="right"` con token EOS; el padding incorrecto produce embeddings no validos.
- La truncacion por defecto es de 4.096 tokens pese a la ventana nativa de 32.768; textos mas largos se truncan salvo que se ajuste `max_length`.
- La cuantizacion 4-bit estandar cae a 0,9664 de paridad coseno media y se desaconseja; no usar esa configuracion.
- Los datos de entrenamiento y evaluacion en otros dominios no estan publicados; el rendimiento fuera de cantonés/chino tradicional/japones/ingles no esta verificado.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero los datos de entrenamiento subyacentes no se detallan en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes; es un modelo reciente (creado el 25 de diciembre de 2026), sin ecosistema comunitario verificado.
- El recuento de parametros no esta verificado por la plataforma y no debe inferirse tamano de VRAM a partir de la etiqueta "0.6B".

## Enlaces
- Modelo (este repositorio): https://huggingface.co/koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-MLX-8bit
- Modelo base BF16: https://huggingface.co/koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK
- Variante MLX 6-bit: https://huggingface.co/koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-MLX-6bit
- Builds GGUF: https://huggingface.co/koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-GGUF
- Builds ONNX: https://huggingface.co/koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-ONNX
- Repositorio GitHub con scripts: https://github.com/koelony/koel-embed-elanus
