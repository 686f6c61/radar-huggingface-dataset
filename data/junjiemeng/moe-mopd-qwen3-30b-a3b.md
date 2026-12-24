# JunjieMeng/MoE-MOPD-Qwen3-30B-A3B

## Resumen

MoE-MOPD-Qwen3-30B-A3B es un repositorio de checkpoints especializados por dominio obtenidos mediante aprendizaje por refuerzo con GSPO (Group Sequence Policy Optimization) sobre el modelo base Qwen/Qwen3-30B-A3B, un transformer MoE de 30.000 millones de parametros totales y 3.000 millones activos. Lo publica el autor JunjieMeng en Hugging Face y forma parte del proyecto MoE-MOPD alojado en GitHub.

El repositorio no contiene un unico modelo, sino 20 checkpoints verificados (5 pasos por cada uno de los dominios search, if, math y code), cada uno en su propia subcarpeta y utilizable como modelo independiente. El objetivo es estudiar la especializacion por dominio mediante RLVR/GSPO (reinforcement learning with verifiable rewards, con objetivos de tipo GRPO/GSPO) y comparar los expertos resultantes frente a variantes de contraste.

La relevancia actual reside en que documenta publicamente tanto checkpoints "pico" como contrastes de deriva de longitud (search@250) y de colapso sin IcePop (math@250), lo que resulta util para investigar la estabilidad del entrenamiento con RL en arquitecturas MoE de 30B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen3-30B-A3B) |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No se distribuyen cuantizaciones; checkpoints en BF16 y FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (shards de hasta 5.000.000.000 bytes de payload mas cabeceras) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-30B-A3B, un transformer de mezcla de expertos con 30B de parametros totales y 3B activos por token. Sobre esa base, el proyecto MoE-MOPD aplica entrenamiento por refuerzo con recompensas verificables (RLVR) usando el algoritmo GSPO, que optimiza la politica a nivel de secuencia y resulta adecuado para tareas con recompensa programatica en search, instruction following, matematicas y generacion de codigo.

El repositorio contiene 20 checkpoints (pasos 50, 100, 150, 200 y 250 para cada dominio) en rutas del tipo `experts/<dominio>/checkpoint-<paso>/`. Los checkpoints destacados en la model card son `search@100` (BF16), `if@250` (FP32), `math@100` (FP32) y `code@250` (FP32), ademas de dos contrastes: `search@250` (deriva de longitud) y `math@250` (colapso sin IcePop, una tecnica de enmascaramiento/estabilizacion de gradientes). El empaquetado en shards conserva nombres, formas, dtypes y bytes originales de cada tensor, con verificacion SHA-256 por tensor antes de la subida y un `manifest.json` con hashes y tamanos.

## Capacidades

- Generacion de texto autoregresiva con Transformers (soporte Qwen3 MoE).
- Especializacion por dominio: busqueda/recuperacion razonada, seguimiento de instrucciones, matematicas con recompensa verificable y generacion de codigo.
- Reasoning de varios pasos en los dominios entrenados con RLVR.
- Capacidad de ajuste de comportamiento segun el checkpoint elegido (distintos pasos y dominios).
- Capacidades de tool calling y function calling: no confirmadas en la informacion proporcionada.
- Capacidades multimodales o de audio: no disponibles.
- Modo thinking: no confirmado en la informacion proporcionada.

## Casos de uso

- Investigacion en RLVR: usar los checkpoints por paso (50 a 250) para analizar la evolucion del rendimiento y la aparicion de deriva de longitud o colapso durante el entrenamiento con GSPO en modelos MoE.
- Generacion de codigo asistido: el especialista `code@250` actua como modelo de completado/razonamiento de codigo, util en pipelines internos de desarrollo donde se quiera comparar frente al Qwen3-30B-A3B base.
- Razonamiento matematico de referencia: `math@100` sirve como baseline especializado en problemas matematicos con solucion verificable, adecuado para evaluar pipelines de destilacion o generacion de datos sinteticos.
- Seguimiento de instrucciones complejas: `if@250` puede emplearse en tareas de formateo estricto, extraccion estructurada o respuestas sujetas a restricciones explicitas.
- Busqueda razonada (search): `search@100` es util en configuraciones de retrieval-augmented generation donde se requiere multi-hop reasoning sobre documentos recuperados.
- Estudio de estabilidad de MoE: comparar `math@100` frente a `math@250` (colapso sin IcePop) y `search@100` frente a `search@250` (deriva de longitud) para calibrar hiperparametros de RL en modelos de 30B.
- Servicio de generacion de texto: cualquier checkpoint puede desplegarse como modelo causal-LM en infraestructura con GPU de clase datacenter, ya que activa solo 3B de parametros por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica los checkpoints seleccionados como "paper specialist peak" por dominio, sin cifras numericas de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- Memoria estimada (BF16): aproximadamente 60 GB de pesos para los 30B totales, mas activaciones y KV cache; unos 70-80 GB de VRAM en total para inferencia comoda.
- Memoria estimada (FP32): aproximadamente 120 GB de pesos; requiere A100 80GB, H100 80GB o varias GPUs para los checkpoints almacenados en FP32 (if, math, code).
- GPUs recomendadas: A100 80GB, H100 80GB o H200 para los checkpoints FP32; A100 40GB o 80GB y L40S/H100 para los BF16 (search).
- Consumer GPU: no cabe en RTX 4090 (24 GB) en BF16 sin cuantizacion; no se distribuyen pesos cuantizados en el repositorio, por lo que seria necesario cuantizar localmente a GGUF/4-bit, con impacto en la fidelidad del modelo de investigacion.
- Opciones de despliegue: Transformers con Qwen3 MoE y Accelerate (documentado por el autor, con `subfolder` y `dtype` explicito). vLLM, llama.cpp, Ollama y TGI no estan documentados para estos checkpoints; vLLM seria la opcion natural si soporta Qwen3 MoE, pero no se confirma en la informacion proporcionada.
- Latencia y throughput: no disponibles. Al activar solo 3B parametros por token, se espera un coste computacional menor que un dense de 30B, pero no hay medidas publicadas.
- Aparte, el repo tiene un tamano de 2137,3 GB por incluir 20 checkpoints; conviene descargar solo el subfolder necesario con `--include "experts/<dominio>/checkpoint-<paso>/*"`.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MoE-MOPD-Qwen3-30B-A3B | 30B / 3B | No disponible | Apache-2.0 | Hugging Face (JunjieMeng) | 20 checkpoints especializados por dominio, con contrastes de deriva y colapso |
| Qwen/Qwen3-30B-A3B (base) | 30B / 3B | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face (Qwen) | Modelo base sin RL por dominio; referencia directa de partida |
| Otros especialistas RLVR derivados de Qwen3-30B-A3B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- El repositorio contiene 20 checkpoints, no un modelo general: el rendimiento es especifico del dominio y puede degradarse fuera de el.
- Los checkpoints marcados como contrastes (`search@250`, `math@250`) existen precisamente para ilustrar deriva de longitud y colapso sin IcePop; no son los recomendados para uso productivo.
- Riesgo de alucinacion: modelo de 30B con RLVR; no hay evaluaciones publicadas de fidelidad que lo acoten.
- Idiomas soportados: no documentados en la model card; el entrenamiento RL se centra en dominios (search, IF, math, code) sin especificar cobertura linguistica.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin marca blanca; no obstante, el repo tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validacion comunitaria del comportamiento.
- Repositorio de 2137,3 GB: coste de almacenamiento elevado; requiere descarga selectiva por subfolder.
- Los checkpoints FP32 (if, math, code) duplican el coste de memoria frente a BF16.
- No hay documentacion sobre tool calling, modo thinking ni longitud de contexto; cualquier uso que dependa de esas capacidades debe validarse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JunjieMeng/MoE-MOPD-Qwen3-30B-A3B
- Proyecto MoE-MOPD (GitHub): https://github.com/junjie-meng/MoE-MOPD
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Manifiesto de checkpoints: https://huggingface.co/JunjieMeng/MoE-MOPD-Qwen3-30B-A3B/blob/main/manifest.json
