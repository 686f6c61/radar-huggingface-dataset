# firelzrd/Nanbeige4.3-3B-Chiseled-HIA-GGUF

## Resumen
Nanbeige4.3-3B-Chiseled-HIA-GGUF es una distribucion en formato GGUF del modelo Nanbeige4.3-3B-Chiseled, un transformer de aproximadamente 3.000 millones de parametros (4.169.800.704 pesos completos segun los metadatos del Hub) preparado para su uso con HIA (Hierarchical Indexed Attention), una atencion dispersa sin entrenamiento que acelera la generacion de contexto largo en llama.cpp sobre CUDA. Lo publica el usuario firelzrd, y los pesos provienen de la cuantizacion Q8_0 de WarCollarIndustries/Nanbeige4.3-3B-Chiseled-GGUF (revision d66afc9), sin modificaciones: la innovacion reside en el motor de inferencia (hiattn), no en el modelo.

El interes de esta ficha es doble: por un lado, ofrece un modelo conversacional multilingue (ingles y chino) de licencia Apache 2.0 y tamano contenido, apto para equipos de consumo; por otro, sirve como vehiculo de prueba para HIA, una tecnica de atencion dispersa que permite ventanas de contexto de hasta 262.144 tokens con cache de clave y valor cuantizada en q8_0. La model card advierte explicitamente de que este finetune concreto todavia no se ha ejecutado con HIA, por lo que las configuraciones recomendadas proceden de las mediciones realizadas sobre Nanbeige4.3-3B base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B; atencion dispersa HIA aplicada en el motor de inferencia, no en los pesos) |
| Parametros totales | 4.169.800.704 (metadatos del Hub; el nombre comercial indica 3B) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | Hasta 262.144 tokens con HIA en llama.cpp (`-c 262144`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q8_0 (unica incluida en este repositorio); otras cuantizaciones en el repo del autor original |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento
El modelo es un transformer denso de la familia Nanbeige4.3-3B, afinado por WarCollarIndustries ("Chiseled") y posteriormente cuantizado a Q8_0. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se emplearon tecnicas de alineacion como RLHF o DPO; todos esos datos deben considerarse no disponibles en esta ficha.

La innovacion tecnica relevante no esta en los pesos sino en el runtime: HIA (Hierarchical Indexed Attention) es un mecanismo de atencion dispersa training-free implementado en el fork hiattn de llama.cpp. Se activa mediante variables de entorno (`HIATTN=1 HIATTN_PP=1 HIATTN_REST=2 HIATTN_PLANES=1 HIATTN_READ=256 HIATTN_ALIKE=6 HIATTN_SUBS=32`) y requiere `-np 1` porque necesita un unico texto en la cache. En un llama.cpp sin HIA, el modelo funciona con atencion completa convencional. La model card indica que este finetune aun no se ha probado con HIA y que los parametros sugeridos se extrapolan de las mediciones sobre Nanbeige4.3-3B.

## Capacidades
- Generacion de texto conversacional en ingles y chino (pipeline `text-generation`, tag `conversational`).
- Razonamiento de contexto largo gracias a la combinacion de HIA y cache KV cuantizada en q8_0, con ventana configurable hasta 262.144 tokens.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- Ejecucion en llama.cpp con atencion completa estandar o con atencion dispersa HIA acelerada por CUDA.
- Soporte de tool calling, function calling, modo thinking, vision o audio: no disponible segun la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no documentadas en la model card.

## Casos de uso
- Analisis de documentos extensos en ingles o chino: con una ventana de hasta 262.144 tokens y HIA activo, el modelo puede procesar contratos, informes o libros completos en una sola pasada sin troceado, reduciendo el coste de atencion cuadratica en la fase de generacion.
- Asistentes conversacionales multilingues en equipos de consumo: al ser un modelo de ~3B en Q8_0 (4,4 GB de repositorio), cabe en GPUs consumer con 8 GB o mas de VRAM y permite desplegar un chatbot local en ingles y chino sin dependencia de la nube.
- Resumen y extraccion de informacion de historiales largos: la cache KV en q8_0 y la atencion dispersa hacen viable mantener conversaciones o sesiones de analisis de cientos de miles de tokens en memoria.
- Prototipado y evaluacion de tecnicas de atencion dispersa: este repositorio sirve como banco de pruebas para investigadores que quieran medir el impacto de HIA en latencia y calidad frente a atencion completa, comparando con el repositorio Nanbeige4.3-3B-HIA-GGUF donde ya existen mediciones.
- Generacion de texto en pipelines de CI o entornos sin GPU dedicada: al ser GGUF y compatible con llama.cpp, puede ejecutarse en CPU con cuantizaciones mas agresivas del modelo original, aunque este repo solo distribuye Q8_0.
- Despliegue en servidor llama.cpp con endpoints compatibles: el tag `endpoints_compatible` facilita integrarlo detras de una API tipo OpenAI para aplicaciones internas de generacion de texto en ingles y chino.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni similares, y tampoco cifras de latencia o throughput para este finetune concreto; las mediciones de HIA citadas corresponden al modelo Nanbeige4.3-3B base en el repositorio Nanbeige4.3-3B-HIA-GGUF.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 4,5-5 GB para los pesos Q8_0 (4,4 GB de repositorio) mas la cache KV; con `-ctk q8_0 -ctv q8_0` y contexto de 262.144 tokens la cache crece de forma proporcional al contexto, por lo que conviene presupuestar VRAM adicional o reducir la ventana.
- GPU recomendadas: cualquier GPU CUDA con 8 GB o mas de VRAM para contexto moderado; para contexto muy largo con HIA se recomienda una GPU con 16-24 GB (RTX 4090, A100, H100) segun el tamano de cache necesario.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) para contextos moderados.
- Opciones de despliegue: llama.cpp (build hiattn para HIA en CUDA, o llama.cpp estandar con atencion completa), llama-server con `-fa on` y cache KV en q8_0. vLLM, Ollama y TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card solo afirma cualitativamente que HIA hace mas rapida la generacion de contexto largo en llama.cpp sobre CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nanbeige4.3-3B-Chiseled-HIA-GGUF (este) | ~3B (4,17B en metadatos) | Hasta 262.144 con HIA | Apache 2.0 | GGUF Q8_0, HIA training-free, en/zh |
| Nanbeige4.3-3B-HIA-GGUF (firelzrd) | ~3B | Hasta 262.144 con HIA | Apache 2.0 | Version base con mediciones publicadas de HIA |
| WarCollarIndustries/Nanbeige4.3-3B-Chiseled-GGUF | ~3B | No disponible | Apache 2.0 | Repositorio de origen de la cuantizacion, sin HIA |
| WarCollarIndustries/Nanbeige4.3-3B-Chiseled | ~3B | No disponible | Apache 2.0 | Modelo base en safetensors |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de otros autores; la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias
- La model card advierte de que este finetune no se ha ejecutado con HIA; las configuraciones recomendadas se extrapolan del modelo base y podrian no ser optimas.
- HIA requiere `-np 1` (un unico texto en la cache) y un build especifico de llama.cpp (hiattn); sin el, el modelo funciona con atencion completa y sin las ventajas de velocidad.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de seguridad, sesgos o tasas de alucinacion para este finetune.
- La cuantizacion Q8_0 introduce una perdida minima pero no nula respecto a los pesos originales; no se ofrecen otras cuantizaciones en este repositorio.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del finetune original en sus respectivos repositorios.
- El contexto efectivo de 262.144 tokens depende de la VRAM disponible para la cache KV, incluso con cuantizacion q8_0.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/firelzrd/Nanbeige4.3-3B-Chiseled-HIA-GGUF
- Codigo hiattn: https://github.com/firelzrd/hiattn
- Documentacion de HIA: https://github.com/firelzrd/hiattn/blob/hia/docs/hiattn.md
- Paper (ingles): https://github.com/firelzrd/hiattn/releases/download/v1.0/hia_en.pdf
- Paper (japones): https://github.com/firelzrd/hiattn/releases/download/v1.0/hia_ja.pdf
- Modelo original: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- GGUF de origen: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled-GGUF
- Resultados de HIA en el modelo base: https://huggingface.co/firelzrd/Nanbeige4.3-3B-HIA-GGUF
