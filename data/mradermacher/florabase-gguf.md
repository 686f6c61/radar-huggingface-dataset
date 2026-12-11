# mradermacher/FloraBase-GGUF

## Resumen

FloraBase-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo jeiku/FloraBase, publicada por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 7.240 millones de parametros (7,24 B) generado mediante mergekit, es decir, es el resultado de una fusion de modelos existentes en lugar de un entrenamiento desde cero. El repositorio ofrece una bateria de cuantizaciones estaticas que van desde Q2_K (2,8 GB) hasta f16 (14,6 GB), pensadas para ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados.

La relevancia de esta ficha es practica: el modelo original solo esta disponible en pesos completos (safetensors), mientras que esta version permite desplegarlo en equipos con VRAM limitada. El autor declara el modelo como orientado al ingles y no publica informacion sobre licencia, contexto, datos de entrenamiento ni evaluaciones, lo que condiciona fuertemente su uso en produccion.

Conviene subrayar que se trata de una publicacion de cuantizacion, no de un modelo nuevo: las capacidades reales dependen integramente de jeiku/FloraBase, del cual no se dispone de model card detallada en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del modelo base jeiku/FloraBase; detalles no disponibles) |
| Parametros totales | 7.241.732.096 (7,24 B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente, jeiku/FloraBase, ha sido generado con mergekit, una herramienta de fusion de modelos que combina los pesos de dos o mas modelos preentrenados mediante tecnicas como SLERP, TIES, DARE o model stock. Esto implica que no existe un entrenamiento propio documentado: no hay informacion sobre el numero de tokens utilizados, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La etiqueta "merge" en el repositorio confirma este origen.

La arquitectura es presumiblemente un transformer decoder-only de 7,24 B de parametros, coherente con la familia de modelos de tamano 7B sobre la que suele operar mergekit. No obstante, no se especifica la familia concreta (Llama, Mistral, Qwen u otra), el tipo de atencion, ni innovaciones tecnicas como atencion lineal o decodificacion especulativa. El trabajo de mradermacher se limita a la conversion a GGUF y a la generacion de cuantizaciones estaticas; no hay imatrix ni quants ponderados disponibles en el momento de la publicacion, segun indica el propio autor.

## Capacidades

- Generacion de texto en ingles: capacidad basica esperada de un modelo de 7 B, sin documentacion especifica de rendimiento.
- Razonamiento y conocimiento general: no disponible (no hay evaluaciones publicadas).
- Generacion de codigo y matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion local: al estar en GGUF, es compatible con llama.cpp, Ollama, LM Studio y otros motores que consumen este formato.

## Casos de uso

- Prototipado local en equipos de consumo: gracias a las cuantizaciones Q4_K_M (4,5 GB) o Q5_K_M (5,2 GB), el modelo puede ejecutarse en GPUs con 6-8 GB de VRAM, lo que permite experimentar con un modelo de 7 B sin infraestructura dedicada.
- Pruebas de concepto de generacion de texto en ingles: util para validar pipelines de inferencia (prompting, streaming, integracion con APIs) antes de migrar a un modelo con licencia y evaluaciones conocidas.
- Evaluacion comparativa de tecnicas de fusion: al ser un merge, sirve para estudiar como se comportan las fusiones de modelos frente a sus progenitores en tareas de texto general.
- Despliegue en entornos air-gapped: el formato GGUF y su tamano contenido permiten llevar el modelo en un USB o en una imagen de contenedor para entornos sin conectividad.
- Fine-tuning ligero sobre cuantizaciones: aunque limitado, es posible usar variantes Q8_0 o f16 como base para experimentos de adaptacion con LoRA en ingles.
- Educacion e investigacion: como ejemplo practico de cuantizacion estatica y de las diferencias de calidad entre Q2_K, Q4_K_M y Q8_0 en un modelo de 7 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q2_K ~2,8 GB; Q3_K_M ~3,6 GB; IQ4_XS ~4,0 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB. A estas cifras hay que sumar el espacio para el contexto KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones medias y altas; A100 o H100 solo si se busca throughput elevado con f16 o para servir multiples instancias.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas usando Q4_K_M o inferiores; Q8_0 requiere 8-10 GB y f16 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF; no es compatible directamente con vLLM o TGI en formato GGUF sin conversion.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| FloraBase-GGUF (esta ficha) | 7,24 B | no disponible | no disponible | GGUF | Fusion via mergekit, solo ingles |
| Mistral-7B-Instruct (referencia) | 7,24 B | 32k (v0.2/v0.3) | Apache 2.0 | safetensors, GGUF | Modelo ampliamente evaluado y con licencia permisiva |
| Llama-3.1-8B-Instruct (referencia) | 8,03 B | 128k | Llama 3.1 Community License | safetensors, GGUF | Mayor contexto y evaluaciones publicas |
| Qwen2.5-7B-Instruct (referencia) | 7,62 B | 128k | Apache 2.0 | safetensors, GGUF | Multilingue y con benchmarks publicados |

La comparativa es orientativa: para FloraBase no hay datos de contexto, licencia ni rendimiento, por lo que la eleccion frente a estas alternativas depende de la disponibilidad de documentacion, que en este caso es practicamente nula.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; en la practica, esto bloquea su adopcion en produccion sin aclaracion previa.
- Modelo de fusion sin evaluaciones: no hay benchmarks ni datos de entrenamiento, por lo que el comportamiento real es incierto.
- Solo ingles: no se debe esperar un rendimiento fiable en castellano u otros idiomas.
- Riesgo de alucinacion: inherente a los modelos de 7 B sin alineamiento documentado; no hay informacion sobre RLHF o DPO.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no es posible evaluar sesgos de genero, raza o ideologicos.
- Contexto no especificado: impide planificar casos de uso con documentos largos.
- Cuantizaciones de baja precision: Q2_K y Q3_K pueden degradar notablemente la calidad; el propio autor recomienda Q4_K_M o superiores.
- Sin quants imatrix: el autor indica que no hay versiones ponderadas, lo que limita la calidad en tamanos pequenos.
- Repositorio de cuantizacion, no modelo original: cualquier correccion o actualizacion debe buscarse en jeiku/FloraBase.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/FloraBase-GGUF
- Modelo base: https://huggingface.co/jeiku/FloraBase
- Pagina de descargas del autor: https://hf.tst.eu/model#FloraBase-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- mergekit (herramienta de fusion): https://github.com/arcee-ai/mergekit
