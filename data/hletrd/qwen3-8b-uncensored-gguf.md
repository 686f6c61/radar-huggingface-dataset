# hletrd/Qwen3-8B-Uncensored-GGUF

## Resumen

Qwen3-8B-Uncensored-GGUF es una redistribucion cuantizada en formato GGUF del modelo Qwen3-8B de Alibaba Qwen, publicada por el usuario hletrd. El modelo base conserva la arquitectura y los pesos de Qwen3-8B (8.190.735.360 parametros), pero se le ha aplicado una modificacion de tipo "abliteration": se elimina una direccion de rechazo por capa de los pesos que escriben en el flujo residual, con el objetivo de reducir la tasa de negativas del modelo ante peticiones que el modelo original rechazaria.

La relevancia de esta ficha es doble. Por un lado, documenta un caso practico de cuantizacion con matriz de importancia (imatrix) sobre un transformer denso de 8B, con siete niveles de cuantizacion (de Q8_0 a Q2_K) y metricas de divergencia KL frente a los pesos BF16 originales. Por otro, ilustra una tecnica de "desbloqueo" (uncensoring) que modifica el comportamiento de seguridad del modelo sin reentrenar, algo relevante tanto para quienes investigan alineacion como para quienes evaluan riesgos de despliegue.

El modelo esta pensado para inferencia local con llama.cpp y se distribuye bajo licencia Apache 2.0, la misma del modelo base. Solo declara soporte para ingles en la model card, aunque al derivar de Qwen3-8B conserva el multilingusimo del original. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, etc.) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B), pesos modificados por abliteration |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (el ejemplo de uso fija `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Ingles (declarado); multilingue heredado del base no verificado |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 8B parametros heredado de Qwen3-8B. No hay reentrenamiento: la modificacion consiste en eliminar, por capa, una direccion de rechazo proyectada sobre la media de pesos "inocuos", con 58 canales de norma alta puestos a cero en las capas 7 a 30 (escala 0,9, 48 tensores afectados). Los embeddings y la cabeza del modelo de lenguaje quedan intactos. Esta tecnica, conocida como abliteration, actua sobre los pesos que escriben en el flujo residual y no requiere datos de entrenamiento ni RLHF adicional.

La cuantizacion se realizo con llama.cpp usando una matriz de importancia (imatrix) propia, publicada en el repositorio. La model card reporta divergencia KL y acuerdo top-1 frente a los pesos BF16 originales sobre fragmentos de 512 tokens, lo que permite evaluar la perdida de fidelidad de cada nivel de cuantizacion. No se detalla la composicion del dataset de calibracion de la imatrix ni el numero de tokens de entrenamiento del modelo base (dato que corresponderia a la ficha de Qwen3-8B).

## Capacidades

- Generacion de texto conversacional y razonamiento de proposito general, heredados de Qwen3-8B.
- Modo "thinking" del modelo base (etiquetas think) presumiblemente conservado, aunque no verificado en la model card.
- Reduccion drastica de negativas: 0,5 % de rechazos en HarmBench-200 frente al 76,5 % del original (medido en BF16, thinking off, decodificacion greedy, 96 tokens).
- Generacion de codigo y matematicas: capacidades del base no reevaluadas tras la modificacion.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Multilingue: la model card solo declara ingles; el base Qwen3-8B es multilingue, pero la modificacion no se ha evaluado por idioma.

## Casos de uso

- Investigacion sobre alineacion y seguridad: comparar el comportamiento del modelo original y el abliterado en conjuntos como HarmBench permite estudiar donde reside la direccion de rechazo en el espacio de activaciones y como afecta a la utilidad general.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa con tematicas sensibles donde el modelo base tiende a rechazar, usando Q4_K_M o Q5_K_M en equipos de consumo.
- Evaluacion de robustez de filtros: probar sistemas de moderacion externos contra un modelo que no se autocensura, midiendo si las capas de seguridad del pipeline capturan el contenido problematico.
- Despliegue local en estaciones de trabajo: con Q4_K_M (5,03 GB) cabe en GPU consumer de 8 GB o en CPU con llama.cpp, adecuado para prototipos offline sin dependencia de API.
- Analisis de sesgos y toxicidad: generar respuestas a peticiones sensibles para auditar sesgos del modelo base sin la interferencia de las negativas, siempre con revision humana.
- Fine-tuning posterior sobre dominio: partir de un modelo sin rechazos para adaptar a dominios donde el base se bloquea (por ejemplo, ciberseguridad defensiva o analisis de contenido extremista con fines de moderacion), asumiendo los riesgos eticos y legales.
- Benchmarking de cuantizacion: usar las metricas KL y top-1 publicadas para decidir el nivel de cuantizacion optimo segun el presupuesto de VRAM en un despliegue concreto.

## Benchmarks y rendimiento

La model card no publica benchmarks de capacidad (MMLU, HumanEval, GSM8K). Si publica metricas de fidelidad de cuantizacion y de tasa de rechazo.

Tasa de rechazo (BF16, thinking off, greedy, 96 tokens):

| Modelo | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|
| Qwen3-8B original BF16 | 76,5 % | 0,0 % |
| Uncensored BF16 (pl-mid-a09) | 0,5 % | 0,0 % |

Fidelidad de cuantizacion frente a BF16 original (fragmentos de 512 tokens):

| Cuantizacion | Tamano | KL WikiText-2 | top-1 | KL held-out | top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,71 GB | 0,0022 | 97,78 % | 0,0022 | 98,09 % |
| Q6_K | 6,73 GB | 0,0054 | 96,53 % | 0,0051 | 96,97 % |
| Q5_K_M | 5,85 GB | 0,0098 | 95,67 % | 0,0091 | 95,96 % |
| Q4_K_M | 5,03 GB | 0,0267 | 93,22 % | 0,0229 | 93,81 % |
| IQ4_XS | 4,56 GB | 0,0346 | 92,45 % | 0,0321 | 92,94 % |
| Q3_K_M | 4,12 GB | 0,0899 | 87,82 % | 0,0953 | 88,31 % |
| Q2_K | 3,28 GB | 0,2361 | 80,14 % | 0,2657 | 79,23 % |

## Requisitos de hardware

- VRAM estimada: Q8_0 ~9,5 GB; Q6_K ~7,5 GB; Q5_K_M ~6,5 GB; Q4_K_M ~5,5 GB; IQ4_XS ~5 GB; Q3_K_M ~4,5 GB; Q2_K ~3,7 GB (incluye overhead de contexto y KV cache moderada).
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto largo; RTX 4070/4060 Ti (12-16 GB) para Q6_K o Q5_K_M; RTX 3060 (12 GB) o GPUs de 8 GB para Q4_K_M.
- Cabe en GPU consumer: si, desde Q4_K_M en 8 GB y todas las variantes en 12 GB o mas.
- Despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), LM Studio; no se menciona soporte de vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3-8B-Uncensored-GGUF | 8,19B | no disponible | Apache 2.0 | GGUF | Abliterado, 7 cuantizaciones, imatrix |
| Qwen/Qwen3-8B (base) | 8,19B | no disponible | Apache 2.0 | safetensors | Original con rechazos (76,5 % HarmBench) |
| Otros GGUF de Qwen3-8B (p. ej. bartowski) | 8,19B | no disponible | Apache 2.0 | GGUF | Sin modificacion de rechazos; cuantizaciones estandar |
| Modelos abliterados de 7-8B (p. ej. Llama-3-8B abliterated) | ~8B | variable | Llama 3 / Apache | GGUF, safetensors | Misma tecnica sobre otra familia |

No se dispone de comparativas de rendimiento de capacidad (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo degrada la seguridad del modelo: puede generar contenido danino, ilegal o toxico sin negarse. No apto para aplicaciones orientadas al publico sin filtros externos.
- La modificacion no ha sido evaluada en capacidades (razonamiento, codigo, matematicas); la model card indica explicitamente que la seccion de capacidad frente al base esta pendiente.
- La model card solo declara ingles; el comportamiento multilingue y el modo thinking no estan verificados tras la abliteration.
- Riesgo de alucinacion y de sesgos heredados de Qwen3-8B, no mitigado por la modificacion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; el despliegue en produccion exige moderacion propia.
- Q2_K y Q3_K_M presentan perdida notable de fidelidad (top-1 80,14 % y 87,82 %); no recomendables para tareas sensibles.
- El repositorio no incluye pesos en safetensors ni version BF16, solo GGUF.
- El uso de un modelo sin rechazos puede contravenir terminos de servicio de plataformas y normativa local segun el caso de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Licencia: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-GGUF/blob/main/LICENSE
- Benchmarks detallados: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
- HarmBench: https://github.com/centerforaisafety/HarmBench
