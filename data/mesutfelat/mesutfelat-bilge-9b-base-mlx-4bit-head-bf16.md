# mesutfelat/mesutfelat-Bilge-9B-base-MLX-4bit-head-bf16

## Resumen

mesutfelat-Bilge-9B-base-MLX-4bit-head-bf16 es una conversion comunitaria a formato MLX del modelo Bilge-9B-base, desarrollado originalmente por TUBITAK BILGEM. La conversion la firma mesutfelat, que se presenta como Lead AI Architect en Nokia y aclara que se trata de un trabajo independiente a titulo personal, sin aprobacion ni certificacion de TUBITAK. El resultado es un modelo de completado de texto (no instruct, sin plantilla de chat) de 9.031.693.312 parametros, cuantizado a 4 bits en las proyecciones del transformer y con la cabeza de salida en bfloat16, pensado para ejecutarse en Apple Silicon mediante mlx-lm.

El modelo base Bilge-9B-base es un transformer preentrenado de tipo Qwen3 (asi lo indican los tags) orientado a turco e ingles. Esta conversion resuelve el problema de desplegar un modelo de 9B en equipos Apple con memoria unificada: los pesos ocupan 5,93 GB decimales frente a los aproximadamente 18 GB que requeriria el modelo en bf16, con una perdida de calidad medida y acotada (perplejidad de 21,38 frente a 20,79 en bf16, un +2,82%).

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion mixta (4 bits en proyecciones, bf16 en cabeza de salida y normalizaciones) con evaluacion empirica en turco; por otro, advierte de que se trata de un artefacto de comunidad con cero descargas y sin benchmarks publicados por el autor original en esta pagina, por lo que su uso en produccion exige validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags), preentrenado tipo base |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (rope_theta = 1000000) |
| Tipos de cuantizacion | 4 bits afines con grupos de 64 pesos (escala y sesgo en bfloat16); embeddings de tokens a 4 bits; cabeza de salida en bfloat16; normalizaciones en bfloat16 |
| Idiomas soportados | tr, en |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors en formato MLX (libreria mlx, mlx-lm 0.31.1) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen3, segun los tags del repositorio. El autor de la conversion no detalla la composicion del dataset de preentrenamiento original ni si hubo fases de RLHF o DPO; el modelo base es un modelo de completado de texto sin plantilla de chat, lo que sugiere un entrenamiento exclusivamente de preentrenamiento (next-token prediction) sin alineamiento instruct. La revision del modelo fuente utilizada es `80a1afcddd45b33cebad7924d3233316d33dde88`.

La innovacion tecnica de esta ficha reside en la receta de cuantizacion mixta. Las proyecciones del transformer se cuantizan a 4 bits con grupos afines de 64 pesos, cada uno con escala y sesgo en bfloat16; los embeddings de tokens tambien van a 4 bits, pero la cabeza de salida se mantiene en bfloat16 y las normalizaciones permanecen en bfloat16. El autor compara esta configuracion con una cuantizacion uniforme de 4 bits: la uniforme ocupa 5,08 GB y obtiene perplejidad 27,448, mientras que mantener la cabeza en bf16 anade 848 MB y reduce la perplejidad un 22,11% (intervalo del 95%: -22,65% a -21,58%). Ademas, el autor copio `rope_theta` (1000000) desde `rope_parameters` al nivel superior de `config.json` para compatibilidad con mlx-lm 0.31.1, y normalizo `eos_token_id` de `[1]` a `1`. Los ficheros `tokenizer.json`, `tokenizer_config.json`, `generation_config.json` y las tres licencias se mantienen sin cambios byte a byte.

## Capacidades

- Generacion de texto por completado (text completion): el modelo no tiene plantilla de chat ni comportamiento instruct; se usa con prompts de continuacion.
- Razonamiento y conocimiento general heredados del preentrenamiento de Bilge-9B-base, sin evaluacion publicada en esta pagina.
- Capacidad multilingue limitada a turco e ingles (tags tr, en).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta vision, audio ni modo thinking.
- Inferencia local en Apple Silicon via mlx-lm, con decodificacion greedy o muestreo (temperature 0.6, top-p 0.9, repetition penalty 1.1 segun la configuracion de generacion del modelo fuente).

## Casos de uso

- Completado de texto en turco en estaciones de trabajo Apple: el modelo permite continuar parrafos, articulos o documentacion tecnica en local con 5,93 GB de pesos, sin depender de servicios en la nube y con datos que no salen del equipo.
- Prototipado de aplicaciones NLP en turco sobre macOS: investigadores que necesiten un modelo base de 9B para fine-tuning o evaluacion pueden cargarlo con mlx-lm y iterar rapidamente en un M3 Max sin GPU dedicada.
- Generacion aumentada por recuperacion (RAG) en turco: aunque no es instruct, puede usarse como motor de completado sobre contextos recuperados, condicionando la continuacion al pasaje y midiendo la calidad con perplejidad sobre el corpus propio.
- Evaluacion de tecnicas de cuantizacion: el repositorio documenta una comparativa rigurosa entre 4 bits uniforme y 4 bits con cabeza en bf16, por lo que sirve como caso de estudio reproducible para quien investigue cuantizacion mixta en MLX.
- Clasificacion de noticias en turco por completado: el autor reporta 90,75% de exactitud en trmteb/news-cat usando 5 demostraciones y seleccion de la etiqueta mas probable, un patron aplicable a tareas de clasificacion zero/few-shot con modelos base.
- Extraccion de respuestas (QA extractiva) en turco: con 3 demostraciones y generacion greedy, el autor obtiene 52,24 de exact match y 73,87 de F1 en mteb/TurHistQuadRetrieval, util para construir pipelines de pregunta-respuesta sobre documentos historicos turcos.
- Base para fine-tuning supervisado: al ser un modelo base sin alineamiento, es un punto de partida adecuado para adaptarlo a dominios concretos (legal, sanitario, industrial) con datos propios en turco.

## Benchmarks y rendimiento

Evaluacion en turco realizada por el autor de la conversion en un Apple M3 Max con 128 GB de memoria unificada, MLX 0.31.1 y mlx-lm 0.31.1, comparando contra el mismo modelo en MLX a precision bf16:

| Metrica | Este modelo (4-bit + head bf16) | bf16 | Cambio [IC 95%] |
|:---|---:|---:|---:|
| Perplejidad (menor es mejor) | 21,38 | 20,79 | +2,82% [2,49; 3,15] |
| QA exact match | 52,24 | 53,24 | -1,00 [-3,07; 0,99] |
| QA word F1 | 73,87 | 75,36 | -1,49 [-2,98; 0,02] |
| Exactitud noticias | 90,75 | 89,00 | +1,75 [0,50; 3,25] |

Datos adicionales aportados por el autor:

| Metrica | Valor |
|---|---|
| KL medio (bf16 frente a este modelo) | 0,09444 nats por posicion |
| Coincidencia del token mas probable | 83,81% de las posiciones |
| Perplejidad de 4 bits uniforme | 27,448 (5,08 GB) |
| Cambio de perplejidad al mantener cabeza en bf16 | -22,11% [-22,65; -21,58] |
| Perplejidad en 220 documentos extra (60.866 posiciones) | 20,619 frente a 26,268 de 4 bits uniforme (-21,50%) |
| KL medio (fp32 frente a este modelo) | 0,06359 nats por posicion |
| Coincidencia de token ID frente a fp32 | 78,99% de las posiciones |

Protocolo: perplejidad sobre 88.150 posiciones de 350 entradas turcas (trmteb/news-cat, trmteb/75haber, trmteb/scifact-tr, trmteb/tquad), entradas truncadas a 512 tokens; QA con 3 demostraciones y 802 preguntas sobre 254 pasajes de mteb/TurHistQuadRetrieval; noticias con 5 demostraciones y 400 items de trmteb/news-cat. El autor advierte que estos prompts y muestras difieren de la evaluacion del publicador y que no se conoce el solapamiento con el entrenamiento. No hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 5,93 GB decimales de pesos (5,25 bits por parametro original incluyendo cabeceras y metadatos); pico de asignacion MLX de 6,54 GB medido por el autor.
- Plataforma: exclusivamente Apple Silicon (MLX); no es ejecutable directamente en CUDA sin conversion previa.
- GPU recomendadas: Apple M3 Max con 128 GB de memoria unificada es el equipo de referencia del autor; cualquier chip Apple con al menos 16 GB de memoria unificada deberia poder cargar los pesos, aunque el autor no documenta pruebas en otros chips.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; no aplica a GPUs NVIDIA/AMD en este formato.
- Despliegue: mlx-lm 0.31.1 (libreria `mlx`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Rendimiento medido: 16,7 tokens/s de mediana en decodificacion (rango 6,8-48,6) con prompt de 402 tokens y 256 tokens greedy; procesamiento de prompt de 409,8 tokens/s de mediana. El autor advierte que el Mac estaba compartido con otras cargas (uso agregado de GPU del 96% y 99% en las pausas), por lo que las cifras pueden variar sustancialmente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mesutfelat-Bilge-9B-base-MLX-4bit-head-bf16 | 9,03B | no disponible | 4 bits + head bf16 (MLX) | bilge-community-1.0 | Hugging Face, 0 descargas |
| BILGEM-AI/Bilge-9B-base (original) | 9,03B | no disponible | bf16 (PyTorch) | bilge-community-1.0 | Hugging Face |
| Bilge-9B-base en MLX bf16 (referencia del autor) | 9,03B | no disponible | bf16 (MLX) | bilge-community-1.0 | Referencia interna del autor, no publicada como repo independiente en la informacion disponible |
| Cuantizacion 4 bits uniforme (variante descartada) | 9,03B | no disponible | 4 bits uniforme (MLX) | bilge-community-1.0 | No publicada; solo datos en la model card |

No se dispone de comparacion con modelos de otros fabricantes (por ejemplo, Qwen3-8B o Llama-3.1-8B) en la informacion proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- Modelo base sin plantilla de chat ni alineamiento instruct: no es adecuado para dialogos de asistente sin fine-tuning previo.
- Conversion no oficial: el autor declara explicitamente que no ha sido aprobada, probada, certificada ni respaldada por TUBITAK ni TUBITAK BILGEM; no debe presentarse como release oficial.
- Licencia bilge-community-1.0 (etiquetada como "other"): es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial; la informacion disponible no aclara los terminos exactos.
- Perdida de calidad frente a bf16: +2,82% de perplejidad y -1,00 puntos de exact match en QA; la exactitud en noticias mejora 1,75 puntos, pero el autor califica las comparaciones de QA y noticias como exploratorias.
- Riesgo de alucinacion: inherente a un modelo base de completado; no hay evaluacion de factualidad publicada.
- Idiomas: solo turco e ingles; el rendimiento en castellano no esta documentado y previsiblemente sera pobre.
- Contexto: la longitud de contexto no se indica en la informacion disponible; las evaluaciones truncan a 512 tokens.
- Reproducibilidad: el autor advierte que el Mac estaba compartido con otras cargas durante las mediciones de velocidad; el throughput puede diferir en otros equipos.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion independiente de la comunidad.
- Dependencia de mlx-lm 0.31.1: versiones distintas pueden requerir ajustes en `config.json` (por ejemplo, `rope_theta` a nivel superior).
- El modelo no soporta tool calling ni agentes de forma documentada; no debe asumirse esa capacidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mesutfelat/mesutfelat-Bilge-9B-base-MLX-4bit-head-bf16
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms
- Dataset de evaluacion de noticias: https://huggingface.co/datasets/trmteb/news-cat
- Dataset de evaluacion QA: https://huggingface.co/datasets/mteb/TurHistQuadRetrieval
- Dataset adicional de evaluacion: https://huggingface.co/datasets/trmteb/75haber
- Dataset adicional de evaluacion: https://huggingface.co/datasets/trmteb/scifact-tr
- Dataset adicional de evaluacion: https://huggingface.co/datasets/trmteb/tquad
