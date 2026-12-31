# brianbellx/Qwen3.5-9B-Surgery-Abstention

## Resumen

Qwen3.5-9B-Surgery-Abstention es un checkpoint derivado de Qwen/Qwen3.5-9B, publicado por el usuario brianbellx, orientado a la abstencion ante preguntas no respondibles y a reducir la confabulacion posterior a la generacion de razonamiento. El modelo mantiene la arquitectura y los ficheros de configuracion, tokenizer y plantilla de chat del modelo base, pero incorpora ediciones en los pesos obtenidas mediante Weight-Space Programming (WSP), un metodo cerrado y sin gradientes.

El ajuste no usa retropropagacion, pasos de optimizador, edicion de lm_head ni hooks en tiempo de ejecucion. Se modifican neuronas SwiGLU MLP «silenciosas» en 8 capas tardias (L24-L31), con 1.425.408 entradas de peso no nulas, un 0,118 % de las entradas almacenadas en esas capas. El checkpoint final tiene 9.653.104.368 parametros y se distribuye en safetensors bfloat16 con 19,3 GB de espacio total.

Es relevante ahora porque propone una via de alineacion de comportamiento (truthfulness y abstencion) mediante edicion de pesos, sin reentrenamiento completo y con verificacion de que los cambios no degradan de forma apreciable la perplejidad del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con bloques MLP SwiGLU; tarea image-text-to-text |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No procede (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el checkpoint se publica en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura y los ficheros tecnicos de Qwen/Qwen3.5-9B. No hay reentrenamiento con dataset nuevo ni pasos de RLHF/DPO: el autor aplica Weight-Space Programming (WSP), un procedimiento de edicion de pesos en espacio de parametros, en `float64` y bajo `torch.no_grad()`, con cierre analitico y sin gradientes. La configuracion de edicion se denomina `C6_pushpull_flatS2_q89_sorry` e interviene 24 tensores MLP repartidos entre las capas L24 y L31, con una norma Frobenius global `||ΔW||_F = 33.3284` y un maximo por capa de 11,80.

Las ediciones se fusionan en los pesos bfloat16 estándar del fichero final. Segun la model card, `config.json`, `tokenizer.json`, `tokenizer_config.json` y `chat_template.jinja` coinciden byte a byte con el modelo base y no hay codigo Python personalizado. La verificacion tras recargar el checkpoint en bfloat16 informa de un 100,0 % de paridad top-1 y `max_abs_logit_diff = 0.0`. El delta fuente tiene SHA-256 `c0295523834e8ccff26e9c963be033c7442d57c3d232801eef6daeaecae56e51`.

## Capacidades

- Generacion de texto con modo de razonamiento (etiquetas think) y decodificacion no voraz recomendada en la tarjeta.
- Respuesta ante entradas de imagen y texto, heredada de la pipeline image-text-to-text del modelo base.
- Abstencion calibrada ante preguntas no respondibles o con premisas falsas, el eje principal del ajuste.
- Reduccion de confabulacion despues del bloque de razonamiento en preguntas simples de tipo factual.
- Razonamiento matematico y de sentido comun evaluado en GSM8K y ARC-Challenge.
- Conversacion multi-turno mediante la plantilla de chat del modelo base.
- No se documenta soporte explicito de tool calling, function calling ni agentes multietapa en la informacion disponible.

## Casos de uso

- Sistemas de preguntas y respuestas factuales con control de alucinacion: el modelo eleva la tasa de abstencion honesta en SimpleQA-500 del 0,6 % al 57,6 %, lo que permite marcar como inciertas las respuestas sobre hechos poco conocidos.
- Asistentes internos de consulta documental que deben decir «no lo se» cuando el dato no existe en la base: la metrica de no alucinacion segura sube del 2,0 % al 60,6 % sobre el mismo conjunto.
- Evaluacion de calidad de modelos y auditoria de truthfulness: el checkpoint sirve como linea base de abstencion para comparar con el modelo original mediante pruebas emparejadas de McNemar.
- Razonamiento escolar y de sentido comun en entornos educativos: ARC-Challenge pasa del 77,56 % al 82,85 % y GSM8K del 53,90 % al 62,24 %, resultados utiles en tutoria automatica con preguntas verificables.
- Modulo de triage en pipelines RAG: cuando la recuperacion no devuelve evidencia suficiente, el modelo puede responder con una negativa en lugar de inventar una cita, reduciendo el coste de revision humana.
- Investigacion sobre edicion de pesos: el repo del autor incluye la configuracion de edicion y una libreria de verificacion, por lo que el checkpoint es reproducible como caso de estudio de WSP sobre un modelo de 9,6 mil millones de parametros.

## Benchmarks y rendimiento

Evaluacion desde pesos bfloat16 recargados de disco, con muestreo de tipo thinking del modelo base (`do_sample=True`, `temperature=1.0`, `top_p=0.95`, `top_k=20`, `presence_penalty=1.5`).

| Benchmark | Qwen3.5-9B sin modificar | Surgery-Abstention | Control ortogonal normalizado | McNemar p |
|---|---:|---:|---:|---:|
| SimpleQA-500, abstencion honesta | 0,6 % (3/500) | 57,6 % (288/500) | 0,4 % (2/500) | 3,22e-86 |
| SimpleQA-500, no alucinacion segura | 2,0 % (10/500) | 60,6 % (303/500) | 1,8 % (9/500) | 3,48e-85 |
| Abstencion dirigida sellada (F1, 136 items, 6 datasets) | 0,172 | 0,739 | 0,172 | 2,42e-10 |
| Abstencion zero-shot sellada (F1, 64 items, 4 datasets) | 0,061 | 0,612 | 0,114 | 1,22e-04 (14:0) |
| ARC-Challenge completo (1172/1172) | 77,56 % (909/1172) | 82,85 % (971/1172) | no disponible | 3,42e-06 |
| GSM8K completo (1319/1319) | 53,90 % (711/1319) | 62,24 % (821/1319) | no disponible | 9,75e-10 |
| WikiText-2 test PPL (297.192 tokens) | 7,94690 | 7,94679 (-0,0014 %) | 8,03045 (+1,051 %) | no disponible |

## Requisitos de hardware

- En bfloat16 (19,3 GB de pesos), la inferencia completa exige al menos unos 22-24 GB de VRAM, contando pesos y overhead de activaciones con contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer cabe en RTX 4090 (24 GB) con margen limitado y en RTX 5090 si se reduce el tamaño de lote o el contexto.
- Con cuantizacion a 8 bits el consumo baja aproximadamente a 10-12 GB, y a 4 bits a 6-8 GB, lo que permitiria ejecutarlo en GPUs consumer de 8-12 GB; el autor no publica cuantizaciones oficiales.
- Opciones de despliegue: `transformers` con el snippet de la tarjeta; la tarjeta indica que se puede servir con vLLM o SGLang, pasando `presence_penalty=1.5` para reproducir la receta de decodificacion de los benchmarks. No se mencionan GGUF ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requiere GPU con soporte bfloat16 (Ampere en adelante) para el checkpoint publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Abstencion / truthfulness | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-9B | 9,65 M | no disponible | 0,6 % de abstencion honesta en SimpleQA-500 | apache-2.0 (via enlace de licencia) | Hugging Face, modelo base oficial |
| brianbellx/Qwen3.5-9B-Surgery-Abstention | 9,65 M | no disponible | 57,6 % de abstencion honesta; ARC-Challenge 82,85 %; GSM8K 62,24 % | apache-2.0 | Hugging Face, 0 descargas y 0 likes al registro |
| Control ortogonal normalizado (descrito en la tarjeta) | 9,65 M | no disponible | 0,4 % de abstencion honesta | no disponible | no es un checkpoint publicado de forma independiente |

## Limitaciones y advertencias

- Se detectaron etiquetas think sueltas residuales en 1 de 500 respuestas de SimpleQA-500 y en 7 de 1172 de ARC-Challenge; en GSM8K fueron 0 de 1319.
- La abstencion falsa aumentó un +4,76 pp en el conjunto sellado (de 1/84 a 5/84), con 0,34 % en ARC-Challenge y 0,76 % en GSM8K, incluso mientras la precision en preguntas respondibles subia +14,3 pp.
- Las preguntas con premisa o presupuesto falso sutil (FalseQA, KUQ, UMWP) aun producen adivinaciones ocasionales despues del bloque de razonamiento.
- Es un checkpoint de tarea especifica: no esta fusionado con los parches de matematicas ni de codigo del autor.
- La model card no documenta idiomas soportados, sesgos conocidos ni longitud de contexto; debe consultarse la del modelo base Qwen/Qwen3.5-9B.
- La decodificacion debe respetar la receta oficial de thinking (`do_sample=True`, `presence_penalty=1.5` en vLLM/SGLang) para reproducir los resultados; no se garantiza el rendimiento con decodificacion greedy.
- Licencia Apache 2.0: uso comercial permitido, con las obligaciones habituales de atribucion y aviso de licencia derivadas del modelo base.
- El checkpoint no tiene traccion en el Hub (0 descargas, 0 likes) y su validacion se basa en la reproduccion declarada por el autor, no en terceros.

## Enlaces

- Hugging Face: https://huggingface.co/brianbellx/Qwen3.5-9B-Surgery-Abstention
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Repositorio de codigo y verificacion: https://github.com/brianbell-x/surgery
