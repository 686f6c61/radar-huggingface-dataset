# koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-GGUF

## Resumen
Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-GGUF es la distribucion en formato GGUF de un modelo de embeddings de texto de 0,6 mil millones de parametros desarrollado por Koelony, con foco en cantonés de Hong Kong (yue-HK), chino tradicional (zh-HK/zh-TW) y code-switching cantonés-ingles. El modelo base es un ajuste fino de microsoft/harrier-oss-v1-0.6b, construido sobre la arquitectura Qwen3-0.6B, y devuelve vectores de 1024 dimensiones para tareas de recuperacion, RAG y memoria de agentes.

La relevancia de este repositorio es de despliegue: todos los pesos estan cuantizados sobre los originales en BF16 y verificados contra la linea base de PyTorch, de modo que se pueden ejecutar sin PyTorch mediante llama.cpp, Ollama o LM Studio. El modelo base soporta hasta 32.768 posiciones, aunque la evaluacion y la configuracion por defecto se limitan a 4.096 tokens. La licencia MIT permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (modelo de embeddings con pooling tipo LAST, `qwen3.pooling_type = 3`) |
| Parametros totales | 0,6B (segun nombre y model card; recuento sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 posiciones maximas nativas; evaluacion y truncamiento por defecto a 4.096 tokens (`sentence_bert_config.json`) |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | yue (cantonés de Hong Kong), zh (chino tradicional y simplificado), en, ja, multilingue |
| Licencia | MIT |
| Formato de pesos | GGUF (el modelo base en safetensors BF16) |
| Dimension del embedding | 1024 |
| Modelo base | koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK (ajuste fino de microsoft/harrier-oss-v1-0.6b) |
| Tamano del repositorio | 4,4 GB |

## Arquitectura y entrenamiento
El modelo es un bi-encoder asimetrico con encoder basado en Qwen3-0.6B. Emplea pooling sobre el ultimo token (`pooling last`), factor RoPE de 1.000.000 y una configuracion de tokenizador con BOS desactivado y EOS activado. El proceso de ajuste fino respecto a microsoft/harrier-oss-v1-0.6b se ha especializado en cantonés de Hong Kong, chino tradicional y recuperacion entre idiomas, incluyendo japones e ingles.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Si se documenta que la conversion a GGUF se hizo directamente desde los pesos BF16 con SHA-256 `b4629a0e1d9cc0a02d4c928691716a7e0e4071135a712b0994785e0973775051` y que cada variante se verifico en CPU frente a la referencia PyTorch BF16.

## Capacidades
- Generacion de embeddings de texto para recuperacion semantica y busqueda.
- Recuperacion asimetrica: las consultas llevan el prefijo `Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery: ` y los documentos se pasan en texto plano.
- Soporte de cantonés de Hong Kong (yue-HK), chino tradicional (zh-HK/zh-TW), ingles y japones, con capacidad multilingue y code-switching.
- Integracion con llama.cpp mediante `llama-server --embeddings --pooling last`.
- Compatibilidad con Ollama y LM Studio para despliegue local sin PyTorch.
- Compatible con endpoints de tipo OpenAI en `/v1/embeddings`.
- No dispone de tool calling, razonamiento multi-paso, vision ni audio: es exclusivamente `feature-extraction`.

## Casos de uso
- RAG local en cantonés: indexar documentos en cantonés o chino tradicional con Q8_0 (610 MiB) y consultar con el prefijo instruct; el modelo alcanza un Recall@1 del 94,44% en el conjunto HK Chat.
- Busqueda semantica en foros y redes sociales de Hong Kong: gestiona texto mezclado cantonés-ingles propio de conversaciones urbanas.
- Memoria de agentes de IA: almacenar y recuperar hechos de conversaciones en local con llama.cpp u Ollama, sin dependencias de PyTorch.
- Asistentes para Obsidian: plugins compatibles con servidores OpenAI pueden apuntar a `llama-server` en `127.0.0.1:8080` para indexar notas personales en chino tradicional.
- Recuperacion cruzada entre idiomas: lanzar consultas en ingles o japones y recuperar pasajes en chino tradicional o cantonés, aprovechando el soporte multilingue del backbone Qwen3.
- Sistemas de atencion al cliente para comercios de Hong Kong: normalizar y buscar respuestas frecuentes con contexto por documento de hasta 4.096 tokens.
- Clasificacion y deduplicacion por similitud coseno: comparar pares de documentos con vectores de 1024 dimensiones y umbrales afinados contra la linea base BF16.

## Benchmarks y rendimiento
Resultados de paridad de las cuantizaciones frente a la referencia PyTorch BF16 (64 textos de paridad y conjunto HK Chat):

| Variante | Cuantizacion | Tamano (MiB) | Cos media vs BF16 | Cos minima vs BF16 | HK Chat R@1 | HK Chat NDCG@10 |
|---|---|---:|---:|---:|---:|---:|
| PyTorch baseline | BF16 | 1.136,9 | 1,000000 | 1,000000 | 94,44% | 96,65 |
| BF16.gguf | BF16 | 1.142,7 | 0,999829 | 0,999645 | 94,44% | 96,65 |
| F16.gguf | F16 | 1.142,7 | 0,999835 | 0,999623 | 94,44% | 96,65 |
| Q8_0.gguf (recomendado) | Q8_0 | 609,8 | 0,999520 | 0,998917 | 94,44% | 96,65 |
| Q6_K.gguf | Q6_K | 472,2 | 0,997232 | 0,994961 | 91,67% | 95,63 |
| Q5_K_M.gguf | Q5_K_M | 423,8 | 0,994943 | 0,988498 | 91,67% | 95,63 |
| Q4_K_M.gguf | Q4_K_M | 378,3 | 0,986993 | 0,969230 | 94,44% | 96,65 |

La model card remite a la ficha del modelo base para los resultados completos de HK-Bench v2. No se publican resultados de MMLU, HumanEval ni GSM8K porque el modelo no genera texto.

## Requisitos de hardware
- Inferencia en CPU sin PyTorch es viable: las variantes Q8_0 (609,8 MiB) y Q6_K (472,2 MiB) estan verificadas en CPU. La variante BF16 aprovecha CPUs con AVX-512 BF16.
- Memoria necesaria segun cuantizacion (solo pesos): entre unos 378 MiB (Q4_K_M) y 1,14 GiB (BF16/F16), mas el overhead de la pila `llama.cpp` y el almacenamiento del indice vectorial.
- Cabe en cualquier GPU de consumo con 2 GB o mas de VRAM e incluso en sistemas solo CPU; no se requieren A100 ni H100.
- Opciones de despliegue: `llama.cpp` (`llama-server --embeddings --pooling last`), Ollama y LM Studio. Existen builds complementarias en ONNX (FP16/FP32/Q4) y MLX 8-bit/6-bit para Apple Silicon.
- Parametros recomendados de servidor: `-c 4096 -b 4096 -ub 4096 --pooling last`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Dimension | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-GGUF | 0,6B | 32K nativo, 4K evaluado | 1024 | yue-HK, zh, en, ja | MIT | GGUF, ONNX, MLX, safetensors |
| microsoft/harrier-oss-v1-0.6b | 0,6B | no disponible | no disponible | multilingue general | no disponible | safetensors |
| Qwen3-0.6B (backbone generativo) | 0,6B | 32K | no aplica (generativo) | multilingue | no disponible | safetensors, GGUF |

No se dispone de datos comparativos de rendimiento frente a otros modelos de embedding especializados en cantonés en la informacion proporcionada.

## Limitaciones y advertencias
- Exige prefijo asimetrico en las consultas: omitirlo degrada la recuperacion. Los documentos deben pasar sin prefijo.
- No se debe anadir manualmente `<|endoftext|>`: los GGUF ya aplican EOS una vez, y duplicarlo degrada la similitud coseno.
- Ventana por defecto de 4.096 tokens, aunque el backbone soporte 32.768; pasar de 4.096 puede degradar la precision fuera de la longitud evaluada.
- Q4_K_M esta marcado como WARN por deriva en documentos largos; se recomienda Q8_0 como opcion por defecto.
- Modelo de embedding puro: no genera texto, no hace tool calling y no razona de forma autonoma.
- No se documentan sesgos, composicion del dataset de ajuste ni evaluacion de alucinacion (no aplica al ser un encoder).
- Riesgo de menor cobertura en idiomas distintos de los evaluados (yue-HK, zh-HK/zh-TW, en, ja).
- Licencia MIT: permite uso comercial sin restricciones, pero conviene mantener el aviso de copyright.

## Enlaces
- Repositorio GGUF: https://huggingface.co/koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-GGUF
- Modelo base BF16: https://huggingface.co/koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK
- Builds ONNX: https://huggingface.co/koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-ONNX
- MLX 8-bit: https://huggingface.co/koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-MLX-8bit
- MLX 6-bit: https://huggingface.co/koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK-MLX-6bit
- Scripts de inicio rapido: https://github.com/koelony/koel-embed-elanus
- Modelo original: https://huggingface.co/microsoft/harrier-oss-v1-0.6b
