# haiping/Qwen3-Embedding-0.6B-velox

## Resumen

Qwen3-Embedding-0.6B-velox es una conversion del modelo de embeddings Qwen/Qwen3-Embedding-0.6B al formato propietario `.vi` del motor de inferencia velox-inferer, realizada por el usuario haiping. No se trata de un modelo nuevo ni de un fine-tune en sentido estricto, sino de un artefacto empaquetado que reproduce el comportamiento del modelo original con pesos cuantizados en FP8 E4M3 para reducir el espacio en disco y acelerar la inferencia. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer de 0.6 mil millones de parametros especializado en generar representaciones vectoriales densas para tareas de recuperacion, ranking y similitud semantica.

La relevancia de esta variante reside en su integracion con velox-inferer: el artefacto expone un endpoint compatible con la API de OpenAI (`POST /v1/embeddings`) y un prefilter de ranking denominado System One. El pooling es de ultimo token con normalizacion L2 y 1024 dimensiones, con truncacion MRL configurable mediante el parametro `dimensions`. La licencia Apache-2.0 del modelo original se mantiene.

El modelo esta pensado para entornos donde se requiere baja latencia y huella de memoria reducida, como la RTX 5090 empleada en las pruebas de precision reportadas. La cuantizacion FP8 afecta unicamente a las matrices de capa (q, k, v y gate/up apiladas), mientras que el embedding de tokens se conserva en BF16 en RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para embeddings (basado en Qwen3-Embedding-0.6B) |
| Parametros totales | 0.6 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 E4M3 en matrices de capa; BF16 en token embedding |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | artefacto `.vi` (velox-inferer); tokenizer incluido |
| Dimension de salida | 1024 (truncable via MRL con `dimensions`) |
| Pooling | ultimo token, normalizado L2 |
| Tamano del artefacto | 763.344.857 bytes (~728 MiB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-Embedding-0.6B, un transformer encoder derivado de la familia Qwen3 y especializado en generar embeddings de texto. La variante velox no reentrena el modelo: aplica una conversion con `velox import-qwen3-embedding --fp8 all`, que cuantiza las matrices de proyeccion (q, k, v y las proyecciones gate/up apiladas) a FP8 E4M3 con un multiplicador BF16 por fila. El embedding de tokens se mantiene en BF16 y velox lo retiene en RAM del sistema. El tokenizer original se incluye en el artefacto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, ya que la model card no los detalla. La innovacion tecnica principal es el empaquetado en formato `.vi` con cuantizacion FP8 selectiva, que permite servir el modelo mediante velox-inferer con un endpoint compatible con OpenAI y un prefilter de ranking integrado.

## Capacidades

- Generacion de embeddings de texto densos de 1024 dimensiones, con truncacion MRL configurable.
- Recuperacion semantica y ranking de documentos mediante similitud coseno.
- Endpoint compatible con la API de OpenAI (`POST /v1/embeddings`).
- Prefilter de ranking "System One" integrado en velox-inferer.
- Pooling de ultimo token con normalizacion L2.
- Soporte de tokenizer incluido en el artefacto.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Recuperacion aumentada (RAG): el modelo genera embeddings de chunks de documentos y consultas para indexar y recuperar pasajes relevantes; su dimension de 1024 y la truncacion MRL permiten ajustar el coste de almacenamiento en el indice vectorial.
- Busqueda semantica en produccion: desplegado con velox-inferer, expone un endpoint compatible con OpenAI que se integra sin cambios en clientes existentes que ya consumen la API de embeddings.
- Ranking de candidatos en pipelines de busqueda: el prefilter System One usa el modelo para reducir el conjunto de documentos antes de un reranker mas costoso, aprovechando las metricas de recuperacion reportadas (R@8 0.840 en SciFact).
- Deduplicacion y clustering de textos: los embeddings normalizados permiten agrupar documentos similares por similitud coseno en tareas de curacion de datos.
- Clasificacion zero-shot por similitud: comparar embeddings de textos contra embeddings de etiquetas para asignar categorias sin entrenamiento adicional.
- Filtrado de contenido en pipelines de moderacion: calcular similitud contra un conjunto de referencia de textos problematicos para priorizar revision.
- Sistemas de recomendacion basados en contenido: representar items y perfiles de usuario en el mismo espacio vectorial para recuperar items afines.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son las metricas de recuperacion sobre los pools de SciFact (200 consultas x 256 documentos) y la comparacion de precision frente a transformers en fp32 sobre 23 textos.

| Metrica | Valor |
|---|---|
| Similitud coseno vs transformers fp32 (23 textos) | 0.9919–0.9976 |
| Token ids identicos vs fp32 | si |
| R@8 (SciFact) | 0.840 |
| R@16 (SciFact) | 0.910 |
| R@32 (SciFact) | 0.950 |
| nDCG@10 (SciFact) | 0.707 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de generacion en la informacion disponible, lo cual es esperable al tratarse de un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto ocupa ~728 MiB en disco; en FP8 con token embedding en BF16 en RAM del sistema, la VRAM necesaria es del orden de 1 GB o menos, aunque no se especifica una cifra exacta.
- GPU recomendadas: RTX 5090 (usada en las pruebas de precision reportadas); cualquier GPU con soporte FP8 E4M3 es adecuada.
- Cabe en GPU de consumo: si, dado el tamano reducido del modelo y la cuantizacion FP8.
- Opciones de despliegue: velox-inferer mediante `velox serve ... --embed-artifact qwen3-embedding-0.6b-fp8.vi`; no se documentan otros motores (vLLM, llama.cpp, Ollama, TGI) para este artefacto `.vi`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-Embedding-0.6B-velox | 0.6B | no disponible | Apache-2.0 | `.vi` (FP8) | Variante cuantizada para velox-inferer |
| Qwen/Qwen3-Embedding-0.6B | 0.6B | no disponible | Apache-2.0 | safetensors | Modelo original en precision completa |
| Otros modelos de embeddings de ~0.6B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita al modelo original, ya que la informacion proporcionada no incluye datos de alternativas de la misma categoria.

## Limitaciones y advertencias

- El artefacto esta empaquetado exclusivamente para velox-inferer en formato `.vi`; no es directamente cargable con transformers, vLLM ni llama.cpp.
- La cuantizacion FP8 introduce una desviacion respecto a fp32 (coseno 0.9919–0.9976), aceptable para recuperacion pero no identica al modelo original.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma en la informacion proporcionada.
- La longitud de contexto no esta disponible; conviene verificar la del modelo base antes de usarlo con documentos largos.
- El modelo es de embeddings: no genera texto ni soporta tool calling, por lo que no debe usarse como modelo generativo.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda conservar los avisos de licencia del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/haiping/Qwen3-Embedding-0.6B-velox
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
