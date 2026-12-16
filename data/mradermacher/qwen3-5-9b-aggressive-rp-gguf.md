# mradermacher/Qwen3.5-9B-Aggressive-RP-GGUF

## Resumen

Qwen3.5-9B-Aggressive-RP-GGUF es la version cuantizada en formato GGUF del modelo yesessesa/Qwen3.5-9B-Aggressive-RP, un merge de la familia Qwen3.5 de 9B orientado a roleplay con un tono descrito por el autor como "agresivo". El trabajo de cuantizacion lo firma mradermacher, que publica una bateria completa de cuantizaciones estaticas (de Q2_K a f16) listas para usarse con llama.cpp, Ollama y otros runners compatibles con GGUF.

El modelo base cuenta con 8.953.803.264 parametros (unos 8,95 mil millones), lo que lo situa en la categoria de modelos densos de 9B. Al tratarse de un merge realizado con mergekit, no existe una model card tecnica detallada del proceso de entrenamiento ni datos sobre el dataset utilizado. El repositorio ocupa 81,9 GB en total, correspondientes a los 12 ficheros GGUF publicados.

Su relevancia practica reside en que permite ejecutar un modelo de 9B afinado para roleplay en hardware de consumo mediante cuantizaciones de 4 a 6 bits, con ficheros de entre 4,0 y 7,5 GB. El modelo esta etiquetado unicamente como ingles (`en`) y no declara licencia en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5); detalles de capas y atencion no disponibles |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (`en`) segun metadatos |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en formato Hugging Face/transformers |
| Tamano del repo | 81,9 GB (12 ficheros GGUF) |
| Modelo base | yesessesa/Qwen3.5-9B-Aggressive-RP |
| Cuantizador | mradermacher |

## Arquitectura y entrenamiento

El modelo es un merge de la familia Qwen3.5 de 9B construido con mergekit, segun las etiquetas del repositorio (`mergekit`, `merge`). No se dispone de informacion sobre que checkpoints concretos se combinaron, con que metodo de merge (SLERP, TIES, DARE, etc.) ni con que pesos. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Al ser un merge sobre un modelo base Qwen3.5, hereda la arquitectura transformer densa de esa familia, pero la model card no documenta detalles especificos como el tipo de atencion, la longitud de contexto nativa o innovaciones tecnicas particulares. La unica informacion tecnica adicional es la relativa al proceso de cuantizacion: mradermacher indica que las cuantizaciones son estaticas (`quantize_version: 2`, `output_tensor_quantised: 1`) y que existe una variante con cuantizaciones ponderadas/imatrix en el repositorio `mradermacher/Qwen3.5-9B-Aggressive-RP-i1-GGUF`.

## Capacidades

- Generacion de texto en ingles orientada a roleplay y conversacion creativa, segun el nombre y la orientacion del modelo.
- Conversacion multi-turno con personajes, previsiblemente con un estilo de respuesta mas directo o "agresivo" que el modelo base.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling ni modo agente.
- No hay evidencia de capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingues: solo se declara ingles; no se documenta soporte de otros idiomas.
- Capacidades de codigo y matematicas: no documentadas para este merge.

## Casos de uso

- Roleplay conversacional en local: el modelo esta afinado para interacciones de personaje; con cuantizaciones Q4_K_M (5,8 GB) o Q5_K_M (6,6 GB) puede ejecutarse en GPUs de consumo de 8-12 GB y mantener sesiones de roleplay con contexto conversacional.
- Prototipado de chatbots de personaje: util para probar disenos de prompt de sistema y personalidad antes de invertir en modelos mayores, gracias a la disponibilidad de cuantizaciones ligeras (Q2_K de 4,0 GB) que caben en GPUs de 6 GB.
- Investigacion sobre merges y cuantizacion: el repositorio sirve como caso de estudio de un merge con mergekit y de la matriz completa de cuantizaciones estaticas de mradermacher, util para comparar calidad frente a tamano (Q3_K_M, IQ4_XS, Q4_K_S, etc.).
- Generacion de narrativa interactiva y ficcion: el sesgo hacia respuestas mas directas puede encajar en guiones de ficcion o juegos de texto donde se busca un tono mas duro, ejecutandose en Ollama o llama.cpp en un portatil con GPU.
- Evaluacion comparativa de cuantizaciones: al publicarse 12 variantes del mismo modelo, permite medir el impacto de la cuantizacion en perplejidad y calidad de generacion dentro de un mismo checkpoint.
- Despliegue en entornos sin conexion: los ficheros GGUF permiten inferencia totalmente local y offline en estaciones de trabajo con GPU consumer, sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del fichero GGUF mas overhead de contexto): Q2_K ~4-5 GB; Q4_K_M ~6-7 GB; Q6_K ~8-9 GB; Q8_0 ~10-11 GB; f16 ~18-20 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4070 para Q4_K_M/Q5_K_M; RTX 4090 24 GB para Q8_0 o f16; A100/H100 solo si se necesita servir en batch o con contexto muy largo.
- Cabe en GPU consumer: si, desde GPUs de 6 GB con Q2_K/Q3_K_S hasta GPUs de 12-16 GB con Q6_K/Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runner compatible con GGUF; el modelo base es compatible con transformers. No se documenta soporte especifico de vLLM o TGI para la version GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Aggressive-RP-GGUF (este) | ~8,95B | No disponible | No disponible | GGUF (12 cuantizaciones) | Merge con mergekit orientado a roleplay |
| yesessesa/Qwen3.5-9B-Aggressive-RP | ~8,95B | No disponible | No disponible | Hugging Face/transformers | Modelo base sin cuantizar |
| mradermacher/Qwen3.5-9B-Aggressive-RP-i1-GGUF | ~8,95B | No disponible | No disponible | GGUF (imatrix) | Variante con cuantizaciones ponderadas/imatrix del mismo modelo |

No se dispone de datos de benchmarks ni de otros modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia en los metadatos del Hub, por lo que el uso comercial queda sin garantia legal hasta consultar con el autor del modelo base.
- Modelo de roleplay con sesgo "agresivo": el ajuste puede producir respuestas mas hostiles o directas de lo deseable en aplicaciones generales; no se recomienda para atencion al cliente ni usos sensibles sin filtros.
- Solo ingles declarado: el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- Riesgo de alucinacion: al ser un merge sin documentacion de entrenamiento ni evaluaciones, no hay garantias de fiabilidad factual.
- Sin datos de contexto: se desconoce la ventana de contexto nativa, lo que dificulta planificar despliegues con conversaciones largas.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M estan marcadas por el propio cuantizador como de menor calidad; para produccion se recomienda Q4_K_M o superior.
- Sin soporte documentado de tool calling ni agentes: no apto para pipelines que requieran function calling.
- El repositorio ocupa 81,9 GB; descargar todas las cuantizaciones no es necesario, basta con elegir una.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-9B-Aggressive-RP-GGUF
- Modelo base: https://huggingface.co/yesessesa/Qwen3.5-9B-Aggressive-RP
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen3.5-9B-Aggressive-RP-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen3.5-9B-Aggressive-RP-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
