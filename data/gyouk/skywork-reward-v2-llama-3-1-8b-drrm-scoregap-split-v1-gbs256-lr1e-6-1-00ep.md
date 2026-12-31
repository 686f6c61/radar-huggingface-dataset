# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-ScoreGap-split-v1-gbs256-lr1e-6-1.00ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-DRRM-ScoreGap-split-v1-gbs256-lr1e-6-1.00ep es un modelo de recompensa discriminativo de tipo Bradley-Terry obtenido mediante ajuste fino del modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B. Lo publica el usuario gyouk en Hugging Face y esta especializado en el subconjunto `medical` del dataset ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-ScoreGap-split-v1, con 308.114 ejemplos de entrenamiento y 16.416 de validacion.

El modelo resuelve la tarea de puntuar respuestas (text classification con `num_labels=1`), devolviendo una puntuacion escalar utilizable en pipelines de alineamiento (RLHF, DPO, reranking de candidatos) y en evaluacion automatizada de respuestas, con enfasis en dominios medicos segun las etiquetas de la model card. Su relevancia inmediata es acotada: se trata de un checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta, con pesos en FP32 (30,0 GB de repositorio) y sin resultados de benchmarks publicados.

La arquitectura subyacente es la del backbone Llama 3.1 de 8B con una cabeza de clasificacion escalar (`score.weight`) entrenada con precision FP32 estricta, sobre una ventana de 16.384 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3.1 con cabeza de clasificacion escalar (`AutoModelForSequenceClassification`, `num_labels=1`) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (`max_length=16384`, truncamiento por la derecha durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; la model card no documenta GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 30,0 GB, pesos en `torch.float32`) |

## Arquitectura y entrenamiento

El modelo parte de Skywork/Skywork-Reward-V2-Llama-3.1-8B y anade o reutiliza una cabeza de recompensa Bradley-Terry que produce un unico logit por par instruccion-respuesta. El ajuste fino se realizo con PyTorch FSDP2 sobre 8 GPU H100 de 80 GB, con `global_batch_size=256`, `lr=1e-6`, `weight_decay=1e-3`, scheduler coseno con `warmup=0.05` y una epoca completa sobre el subconjunto `medical` del dataset citado (308.114 ejemplos de entrenamiento, 16.416 de validacion).

El detalle tecnico mas relevante es el esquema de precision: computo del backbone en BF16, pesos maestros en FP32 y cabeza de puntuacion y perdida Bradley-Terry en FP32 estricto. Los artefactos publicados se guardan enteros en FP32, lo que explica el tamano de 30,0 GB del repositorio para un modelo de ~7,5B parametros. Para evaluacion, la model card recomienda cargar con `dtype=torch.float32` y `flash_attention_2`, y convertir despues el backbone a BF16 dejando la cabeza de puntuacion en FP32. No se documenta RLHF, DPO ni datos adicionales de preentrenamiento propios; tampoco se especifica la composicion interna del dataset.

## Capacidades

- Puntuacion escalar de respuestas para pares instruccion-respuesta (reward model discriminativo).
- Clasificacion de texto con salida numerica continua (`text-classification`, `num_labels=1`).
- Aplicable a comparacion por pares dentro del marco Bradley-Terry, util para filtrar candidatos o construir preferencias.
- Especializacion declarada en dominio medico por las etiquetas de la model card (`medical`).
- Ventana de 16.384 tokens, suficiente para conversaciones multi-turno y documentos de longitud media rodeados de contexto.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).
- Compatibilidad con Text Embeddings Inference y con endpoints segun las etiquetas del repositorio.
- Multilingue: no documentado; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Reranking de respuestas en RLHF y DPO: el modelo devuelve una puntuacion escalar por respuesta que permite ordenar candidatos generados por una politica y construir pares de preferencia; su ventana de 16.384 tokens cubre instrucciones con contexto largo.
- Evaluacion automatizada en dominios medicos: para puntuar respuestas de asistentes clinicos o QA sanitarias; la etiqueta `medical` del dataset de ajuste indica especializacion declarada en ese dominio, y la cabeza FP32 reduce el error numerico en la puntuacion.
- Filtrado de datos sinteticos: en pipelines de generacion de datos de entrenamiento, descartar respuestas de baja puntuacion antes de incorporarlas al conjunto de instrucciones; el coste por ejemplo es una pasada *forward* de un modelo de 8B.
- Recompensa en decodificacion best-of-N: dada una instruccion, generar N candidatos y seleccionar el de mayor puntuacion antes de responder al usuario; requiere una GPU de gama alta con el modelo en BF16.
- Control de calidad en conjuntos de evaluacion medicos: comparar la calidad relativa de respuestas de distintos sistemas sobre las mismas preguntas, usando la puntuacion como metrica auxiliar frente a juicios humanos.
- Verification pipeline en produccion con TGI o Text Embeddings Inference: si se despliega como servicio de clasificacion, puede integrarse en un microservicio que reciba pares prompt-respuesta y devuelva el score; la etiqueta `endpoints_compatible` facilita el despliegue gestionado.
- Investigacion en rubric-based reward modeling: el identificador del checkpoint indica un experimento DRRM con split ScoreGap y un horizonte de 1,00 epoca y batch global 256, reproducible frente a otras ejecuciones del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La busqueda web realizada se corresponde con un listado de DefiLlama sobre bridge aggregators, sin relacion con el modelo, y la model card no incluye tablas de MMLU, GSM8K, RewardBench ni de evaluacion de pares de preferencia.

## Requisitos de hardware

- VRAM estimada en FP32 (formato publicado): aproximadamente 30 GB solo de pesos; con activaciones y KV cache para 16.384 tokens, se situa en la practica en el rango de 40-60 GB, fuera de GPU de consumo habituales.
- VRAM estimada con backbone en BF16 y cabeza en FP32 (configuracion recomendada para evaluacion): alrededor de 16-18 GB de pesos; con activaciones, cabe en una GPU de 24 GB como la RTX 4090 o A10G para lotes pequenos y contextos moderados, y con holgura en A100 40 GB, H100 80 GB, L40S 48 GB o A6000 48 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y A6000 (48 GB) en BF16; en GPUs de 16 GB solo con cuantizacion externa, que no esta documentada por el autor.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `flash_attention_2`; Text Embeddings Inference (etiqueta `text-embeddings-inference`); endpoints gestionados (etiqueta `endpoints_compatible`). vLLM, llama.cpp, Ollama y TGI no se documentan explicitamente en la informacion disponible.
- Latencia y throughput: no disponibles. Como referencia estructural, el entrenamiento se ejecuto en 8x H100 80 GB con batch global 256 y una epoca sobre 308.114 ejemplos, pero no se publican tiempos, tokens por segundo ni latencias de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B-DRRM-ScoreGap-split-v1-gbs256-lr1e-6-1.00ep | 7,5B | 16.384 | Reward model Bradley-Terry | no disponible | no disponible |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (base) | ~8B | no disponible en la informacion | Reward model | no disponible | no disponible |
| Otros modelos de recompensa publicos de 7-9B (p. ej. familia de reward models basedos en Qwen o Mistral) | 7-9B | no disponible | Reward model | no disponible | no disponible |

La comparativa queda limitada porque la informacion proporcionada solo incluye datos del modelo base y del propio checkpoint; no se dispone de cifras de benchmark ni de ficha detallada de alternativas para contrastar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al estar ajustado sobre un subconjunto `medical` de un dataset concreto, puede sobrerrepresentar los estilos de respuesta presentes en ese origen y penalizar formatos distintos.
- Riesgo de alucinacion: relevante en tanto que el modelo puntua respuestas; si el backbone hereda sesgos o errores factuales del base Llama 3.1 8B, la puntuacion puede favorecer respuestas fluidas pero incorrectas.
- Limitacion de contexto: 16.384 tokens con truncamiento por la derecha durante el entrenamiento; instrucciones o respuestas mas largas pierden informacion final y la puntuacion puede degradarse sin aviso.
- Idiomas: no disponibles en los metadatos; no hay garantia de calibracion fuera del idioma predominante del dataset de ajuste.
- Licencia: no disponible. Esto bloquea o condiciona el uso comercial en produccion: es imprescindible verificar la licencia del modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B antes de cualquier despliegue.
- Adopcion y madurez: 0 descargas y 0 likes; se trata de un checkpoint de investigacion reciente (creado y actualizado el 2026-12-31) sin validacion comunitaria.
- Formato de pesos: los artefactos estan en FP32 (30,0 GB), lo que idiomaticamente no es optimo para produccion; es necesario aplicar la conversion a BF16 descrita en la model card o cuantizar por cuenta propia.
- Cabeza de recompensa: la puntuacion solo es interpretable como orden relativo dentro del mismo dominio; no es una probabilidad calibrada ni una metrica absoluta de correccion.
- Naturaleza del entrenamiento: una sola epoca sobre 308.114 ejemplos con `lr=1e-6`; no se publican ablaciones ni evaluacion de deriva respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-ScoreGap-split-v1-gbs256-lr1e-6-1.00ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-ScoreGap-split-v1
- W&B Run: nombre de proyecto `verl-DRRM-rm-ft`, run `h100-skywork-v2-llama3.1-8b-medical-scoregap-split-v1-gbs256-lr1e-6` (entidad `hopittss`); no se proporciona URL directa en la informacion disponible.
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada.
- Enlace devuelto por la busqueda web, sin relacion con el modelo y descartado como referencia: https://defillama.com/bridge-aggregators
