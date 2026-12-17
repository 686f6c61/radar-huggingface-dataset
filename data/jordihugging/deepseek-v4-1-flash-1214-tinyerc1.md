# JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC1

## Resumen

TinyERC1 es un adaptador LoRA de 17,39 millones de parámetros entrenado sobre el modelo base DeepSeek-V4.1-Flash-1214. Lo publica el usuario JordiHugging en Hugging Face bajo licencia MIT, con el objetivo declarado de calibrar el razonamiento y mejorar el rendimiento en tareas de programación agéntica sin modificar los pesos originales del modelo base.

El adaptador aplica LoRA únicamente sobre las capas tardías (L30–37) del transformer, dejando congeladas las capas L0–29 y L38–39, con rango r=32 y alpha=64. Se entrenó en modo 100% on-policy con effort=75 y reasoning_effort="high", usando selección por plateau-floor con 24 rollouts sobre repositorios SWE-smith, verificación CAD 3D (build123d/OpenCASCADE), flujos con herramientas, programación competitiva, matemáticas de olimpiada y lectura cercana de dominio público anterior a 1928.

Su relevancia radica en que demuestra que un adaptador de apenas el 0,004% de los pesos del modelo base puede mejorar métricas de razonamiento agéntico con un coste de memoria adicional inferior a 0,10 GiB, integrable en el stack spark-ds41f con vLLM sirviendo el modelo base y el adaptador simultáneamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (modelo base DeepSeek-V4.1-Flash-1214) |
| Parametros totales | 17,39 M (adaptador); 0,004% de los pesos del modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT); incluye pesos mlx_1pass en checkpoints/erc1-t360-tiny/ |
| Rango LoRA | r = 32 |
| Alpha LoRA | 64,0 (scale = 2,0) |
| Capas adaptadas | L30–37 (L0–29 y L38–39 congeladas) |
| Proyecciones adaptadas | q_a_proj, kv_a_proj_with_mqa, q_b_proj, o_proj, down_proj |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (commit 8108c1f4) |
| Tamano del repo | 0,1 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador es un LoRA de una sola pasada (1-pass) aplicado sobre las capas 30 a 37 del modelo base DeepSeek-V4.1-Flash-1214. Se adaptan cinco proyecciones por capa: q_a_proj, kv_a_proj_with_mqa, q_b_proj, o_proj y down_proj, con rango r=32 y lora_alpha=64,0. Las capas L0–29 y L38–39 permanecen completamente congeladas, lo que concentra la actualización en el tramo tardío del transformer.

El entrenamiento se realizó 100% on-policy con effort=75 y reasoning_effort="high", empleando una selección por plateau-floor con 24 rollouts. Los datos de entrenamiento abarcan repositorios multi-fichero de SWE-smith, verificación CAD 3D con SolidCraft (build123d/OpenCASCADE), flujos con herramientas, programación competitiva, matemáticas de olimpiada y lectura cercana de textos de dominio público anteriores a 1928. Se declara un entorno clean-room con solapamiento de 0 n-gramas de longitud 13 frente a LiveCodeBench, HumanEval+, MBPP+, Agentic19 y GPQA Diamond, y uso de material permisivo (MIT, Apache-2.0, CC0-1.0).

La integración con el stack spark-ds41f (candidate-85+) utiliza el bloque nativo TileLang "lora", con menos de 0,10 GiB de RAM adicional y aislamiento 0-ULP respecto al modelo base cuando ambos se sirven en el mismo lote mixto mediante vLLM.

## Capacidades

- Razonamiento calibrado en modo effort=75 y reasoning_effort="high" (etiquetas think).
- Programación agéntica multi-fichero sobre repositorios (evaluado en Agentic19).
- Generación y verificación de código de programación competitiva (LiveCodeBench v6 Hard).
- Resolución de problemas de matemáticas de olimpiada (GF-Hard24, en modo think y directo).
- Flujos con herramientas (tool calling) evaluados con DSH + Hermes 16.
- Verificación CAD 3D mediante build123d y OpenCASCADE (SolidCraft).
- Lectura cercana de textos de dominio público anteriores a 1928.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Programación agéntica sobre repositorios: el adaptador reduce el número medio de tokens de 8165 a 5092 en Agentic19 manteniendo 17/19 de pass@1, por lo que es adecuado para agentes que editan múltiples ficheros con presupuesto de tokens ajustado.
- Generación de código competitivo: mantiene 18/20 en LiveCodeBench v6 Hard-20, igual que el modelo base, útil en pipelines de evaluación o generación de soluciones algorítmicas.
- Flujos con herramientas y function calling: obtiene 16/16 en DSH + Hermes 16 con 1018 tokens medios frente a 1358 del base, lo que reduce coste en agentes que encadenan llamadas a herramientas.
- Razonamiento matemático de olimpiada: 24/24 en GF-Hard24 tanto en modo think como en directo, con 242 tokens medios en think frente a 302 del base.
- Verificación CAD 3D: entrenado con SolidCraft (build123d/OpenCASCADE), puede emplearse en pipelines que generan y validan geometría paramétrica.
- Despliegue mixto con el modelo base: gracias al bloque TileLang "lora" de spark-ds41f, se puede servir deepseek-v4.1-flash y deepseek-v4.1-flash-tiny-erc1 en el mismo clúster vLLM con menos de 0,10 GiB de RAM extra y aislamiento 0-ULP.
- Evaluación de calibración de razonamiento: útil como referencia para estudiar cómo adaptadores de rango bajo en capas tardías modifican la longitud de razonamiento sin degradar precisión.

## Benchmarks y rendimiento

| Checkpoint | Agentic19 (pass@1) | Agentic19 Med Tok | LCB v6 Hard-20 | DSH + Hermes 16 | GF-Hard24 Think | GF-Hard24 Direct | Paired GPQA Diamond |
|---|---|---|---|---|---|---|---|
| Stock DeepSeek-V4.1-Flash-1214 | 16/19 | 8165 | 18/20 | 16/16 (1358t) | 24/24 (302t) | 21/24 (48,1t) | — |
| TinyERC1 @ T180 (17,4M, r=32) | 18/19 | 5266 | 17/20 | 16/16 (1408t) | 24/24 (287t) | 21/24 (48,1t) | — |
| TinyERC1 @ T360 (17,4M, r=32) | 17/19 | 5092 | 18/20 | 16/16 (1018t) | 24/24 (242t) | 21/24 (47,9t) | — |
| TinyERC1 @ T540 (17,4M, r=32) | 16/19 | 6265 | 16/20 | 16/16 (950t) | 24/24 (250t) | 21/24 (48,0t) | — |

El checkpoint activo promocionado es erc1-t360-tiny (sha256 a1827fb4f38571fa), que mantiene 17/19 en Agentic19 con 5092 tokens medios (frente a 8165 del stock), 18/20 en LCB v6 Hard-20 y 24/24 en GF-Hard24. La columna Paired GPQA Diamond no tiene valores publicados.

## Requisitos de hardware

- VRAM del adaptador: menos de 0,10 GiB adicionales según la model card (bloque TileLang "lora").
- VRAM total: depende del modelo base DeepSeek-V4.1-Flash-1214, cuyo tamaño no está disponible en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada; el stack de referencia es spark-ds41f con vLLM.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM a través de spark-ds41f (candidate-85/86); pesos mlx_1pass incluidos en checkpoints/erc1-t360-tiny/ para MLX.
- Latencia y throughput: no disponibles; sí se reportan longitudes medias de tokens por tarea (por ejemplo, 5092 tokens en Agentic19 frente a 8165 del base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Agentic19 | LCB v6 Hard-20 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (stock) | no disponible | no disponible | 16/19 | 18/20 | no disponible | Hugging Face |
| TinyERC1 @ T360 (este adaptador) | 17,39 M (adaptador) | no disponible | 17/19 | 18/20 | MIT | Hugging Face |
| TinyERC1 @ T180 | 17,39 M (adaptador) | no disponible | 18/19 | 17/20 | MIT | Hugging Face |
| TinyERC1 @ T540 | 17,39 M (adaptador) | no disponible | 16/19 | 16/20 | MIT | Hugging Face |

No se dispone de información sobre otros adaptadores comparables de terceros en la documentación proporcionada.

## Limitaciones y advertencias

- El adaptador depende del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 (commit 8108c1f4); no es un modelo autónomo.
- El checkpoint T540 degrada el rendimiento (16/19 en Agentic19, 16/20 en LCB v6 Hard-20), por lo que la elección de checkpoint afecta de forma apreciable al resultado.
- El entrenamiento se realizó con effort=75 y reasoning_effort="high"; no se documenta el comportamiento con otros valores de effort.
- No se han publicado datos sobre sesgos, tasas de alucinación, idiomas soportados ni longitud de contexto.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; el ecosistema de validación externa es mínimo.
- La evaluación se basa en conjuntos reducidos (Agentic19 con 19 casos, LCB Hard-20 con 20 casos, GF-Hard24 con 24 casos), lo que limita la significación estadística.
- El despliegue documentado depende de spark-ds41f (candidate-85/86) y vLLM; no se documentan otras rutas de inferencia salvo los pesos mlx_1pass.
- La licencia MIT del adaptador no exime de cumplir la licencia del modelo base, que no está disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC1
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio spark-ds41f: https://github.com/christopherowen/spark-ds41f
