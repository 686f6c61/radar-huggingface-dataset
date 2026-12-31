# brianbellx/Qwen3.5-9B-Surgery-Math

## Resumen

Qwen3.5-9B-Surgery-Math es un checkpoint derivado de Qwen/Qwen3.5-9B, publicado por el usuario brianbellx, que aplica una tecnica de edicion de pesos en espacio de pesos (Weight-Space Programming, WSP) para corregir un fallo concreto del modelo base: el exceso de razonamiento (overthinking) en problemas matematicos de nivel medio. El resultado es un modelo multimodal texto-imagen de 9.653.104.368 parametros, en precision bfloat16, con la misma arquitectura, tokenizador y plantilla de chat que el original.

La intervencion es minima y quirurgica: se editan 16 neuronas MLP SwiGLU en 6 capas tardias (L24, L26, L28, L29, L30 y L31), lo que supone 96 de 393.216 neuronas MLP (0,024%) y 1.179.648 entradas de peso no nulas. No hay backpropagation, ni pasos de optimizador, ni modificaciones en `lm_head`, ni hooks de ejecucion. Los pesos se fusionan directamente en disco en bfloat16 tras calcularse en float64 dentro de `torch.no_grad()`.

Su relevancia practica esta en el salto de rendimiento reportado sobre el base sin coste de inferencia adicional: en MATH-500 pasa del 11,40% al 61,60% (5,40x), en GSM8K del 53,90% al 87,95% y en ARC-Challenge del 77,56% al 86,43%, con una perplexidad en WikiText-2 practicamente identica (7,94641 frente a 7,94690). El checkpoint cuesta 19,3 GB en el Hub y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `qwen3_5` (clase `Qwen3_5ForConditionalGeneration`); el detalle interno de atencion y capas no se especifica en la model card |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los benchmarks se evaluaron con presupuestos de 2.048 tokens (MATH-500) y 1.536 tokens (GSM8K, ARC-Challenge) |
| Tipos de cuantizacion | no disponible (el checkpoint publicado esta en bfloat16 puro; el autor no publica variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del repo | 19,3 GB |
| Metodo de edicion | Weight-Space Programming, gradiente nulo, configuracion `F3_02_pushpull_L24_31_k16_a44` (18 tensores MLP en L24, L26, L28, L29, L30, L31; `\|\|ΔW\|\|_F = 30,3671`) |
| Neuronas editadas | 96 de 393.216 en MLP (0,024%); 1.179.648 entradas de peso no nulas |
| Integridad | `config.json`, `tokenizer.json`, `tokenizer_config.json` y `chat_template.jinja` identicos byte a byte a Qwen/Qwen3.5-9B, sin codigo Python propio |
| SHA-256 del delta fuente | `f2055600de5db8da66aa0ede08cba7e1a529eb9508986b65587f4e844d5930c8` |

## Arquitectura y entrenamiento

El modelo no es un finetune en el sentido clasico. Parte de los pesos de Qwen/Qwen3.5-9B y aplica una edicion determinista en espacio de pesos (Weight-Space Programming) con cierre analitico y sin gradientes. La edicion se concentra en 16 neuronas SwiGLU "silenciosas" por capa en seis capas tardias (L24, L26, L28, L29, L30, L31), es decir, 18 tensores MLP en total. Los pesos nuevos se calculan en float64 dentro de `torch.no_grad()` y se fusionan en los archivos estándar bfloat16 del checkpoint, de forma que el resultado es un modelo autocontenido que se carga con la clase `Qwen3_5ForConditionalGeneration` sin hooks, sin `lm_head` modificado y sin dependencias de ejecucion extra.

La verificacion de integridad indica una paridad de recarga top-1 del 100,0% con `max_abs_logit_diff = 0.0` al recargar los pesos en bfloat16 desde disco. Las evaluaciones se hicieron con la receta oficial de decodificacion en modo thinking del modelo base: `enable_thinking=True`, `do_sample=True`, `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `presence_penalty=1.5` y `repetition_penalty=1.0`. En la model card se llega a indicar que aparecen etiquetas think sueltas dentro del cuerpo de la respuesta final en 26 de 500 respuestas largas de MATH-500. No se documentan datos de entrenamiento adicionales, composicion del dataset ni fases de RLHF o DPO, porque no las hay: el proceso completo es una edicion de pesos sin optimizacion.

## Capacidades

- Generacion de texto y razonamiento multimodal texto-imagen, reutilizando el pipeline y la plantilla de chat de Qwen3.5-9B.
- Modo thinking activable mediante `enable_thinking=True` en la plantilla de chat; el checkpoint esta especificamente ajustado para que ese modo no se quede atascado en trazas matematicas largas.
- Razonamiento matematico aritmetico y algebraico de nivel escolar y competicion: MATH-500 y GSM8K son los benchmarks objetivos.
- Capacidad de reduccion de tokens de razonamiento en problemas de nivel medio: en MATH-500 el mediano de tokens baja a 911, 1.126, 1.347 y 1.732 en los niveles 1 a 4, y en GSM8K la mediana cae de 1.453 a 867 tokens.
- Conocimiento general y ciencias en formato de respuesta forzada: ARC-Challenge sube al 86,43% en zero-shot.
- Soporte de conversacion multi-turno con la plantilla estandar de Qwen, sin cambios en `chat_template.jinja`.
- Tool calling, agentes, capacidades de audio y demas habilidades heredadas del base: no documentadas de forma especifica en la model card de este checkpoint; deberian evaluarse ademas de las del modelo base.

## Casos de uso

- Resolucion de problemas matematicos en produccion educativa: es el caso diseno del checkpoint. Puede generar paso a paso soluciones de problemas de algebra, aritmetica y probabilidad con un presupuesto de 1.500-2.048 tokens, donde el modelo base fallaba por trazas circulares y aqui responde con un mediano de 1.431 tokens en el conjunto sellado `sealed_math500`.
- Tutoria o correccion automatica de ejercicios con feed de feedback: con el 87,95% en GSM8K y 61,60% en MATH-500, el modelo sirve para generar soluciones verificables que luego un evaluador valida contra la respuesta de referencia, reduciendo el coste de revision humana de los casos correctos.
- Evaluacion de cadenas de pensamiento en investigacion: es un caso de estudio publicado con controles (control ortogonal con norma emparejada y `cos < 1e-5`, que se queda en 8,40% en MATH-500), util para quien investiga edicion de pesos y atribucion causal de comportamientos de razonamiento.
- Despliegue de bajo coste como asistente de ciencias en un LMS: con 9,65 mld. de parametros cabe en una GPU A100 40 GB o en dos RTX 4090 con cuantizacion, y funciona a traves del servidor compatible con endpoints de Hugging Face, vLLM o SGLang.
- Filtrado de respuestas y generacion de distractores en datasets de matematica: el mejor rendimiento en niveles 3 y 4 (75,24% y 53,91%) lo hace util para etiquetar ejercicios de dificultad media, precisamente donde el base se queda en 10,48% y 3,12%.
- Integracion en pipelines de experimentacion de razonamiento con presupuesto de tokens: el checkpoint permite comparar escalado adaptativo de tokens por nivel sin cambiar el modelo base; los datos por nivel (de 911 a 2.048 tokens medianos) sirven para calibrar politicas de truncado dinamico.
- Comparacion de metodos de edicion sin reciclado de contexto: al no requerir hooks ni `lm_head`, cualquier marco de inferencia que cargue un `Qwen3_5ForConditionalGeneration` estándar lo sirve directamente; util para A/B testing en pipelines ya montados.

## Benchmarks y rendimiento

Todos los resultados proceden del autor y se evaluaron con pesos recargados desde disco en bfloat16 y la receta de sampling en modo thinking descrita arriba.

| Benchmark | Base Qwen/Qwen3.5-9B | Qwen3.5-9B-Surgery-Math | Control ortogonal emparejado por norma (`cos < 1e-5`) | McNemar exacto (`p`, `W:L`) |
|---|---|---|---|---|
| MATH-500 completo (500/500, 2.048 tok) | 11,40% (57/500) | 61,60% (308/500, 5,40x) | 8,40% (42/500) | 5,53e-76 (251:0) |
| Subconjunto sellado `sealed_math500` (199, 2.048 tok) | 12,56% (25/199) | 63,32% (126/199, mediana 1.431 tok) | 9,55% (19/199) | 7,89e-31 (101:0) |
| GSM8K completo zero-shot (1.319/1.319, 1.536 tok) | 53,90% (711/1.319, mediana 1.453 tok) | 87,95% (1.160/1.319, mediana 867 tok) | no disponible | 9,73e-129 (453:4) |
| ARC-Challenge completo zero-shot (1.172/1.172, 1.536 tok) | 77,56% (909/1.172, mediana 738 tok) | 86,43% (1.013/1.172, mediana 601 tok) | no disponible | 1,38e-17 (131:27) |
| WikiText-2 test PPL (297.192 tok) | 7,94690 | 7,94641 (-0,0062%) | 7,97642 (+0,372%) | no disponible |

Escalado de tokens por dificultad en MATH-500 completo:

| Nivel | Pass@1 base | Pass@1 editado | Mediana de tokens editado |
|---|---|---|---|
| Nivel 1 (43) | 41,86% | 90,70% | 911 |
| Nivel 2 (90) | 25,56% | 86,67% | 1.126 |
| Nivel 3 (105) | 10,48% | 75,24% | 1.347 |
| Nivel 4 (128) | 3,12% | 53,91% | 1.732 |
| Nivel 5 (134) | 0,75% | 32,09% | 2.048 |

No se han publicado resultados de HumanEval, MMLU ni de benchmarks de codigo o multimodalidad para este checkpoint.

## Requisitos de hardware

- VRAM estimada en bfloat16: alrededor de 19,3 GB de pesos, mas KV cache y overhead; en la practica, al menos 24 GB de VRAM para inferencia con lotes pequenos y contexto corto.
- GPU recomendadas para bfloat16 nativo: NVIDIA H100 (80 GB), A100 (80 GB o 40 GB con ajustes), L40S. En dos RTX 4090 (24 GB cada una) con `device_map="auto"` es posible, aunque la atencion multimodal y el contexto largo fuerzan cuidado con el reparto de capas.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con cuantizacion a 8 bits (aproximadamente 10 GB de pesos) o 4 bits (aproximadamente 5-6 GB de pesos). El autor no publica variantes GGUF, AWQ ni GPTQ, asi que la cuantizacion hay que hacerla por cuenta del usuario con herramientas como `llm-compressor` o `bitsandbytes`.
- Opciones de despliegue: `transformers` con `Qwen3_5ForConditionalGeneration` (codigo de ejemplo en la model card), vLLM y SGLang (el autor indica pasar `presence_penalty=1.5` para reproducir la receta de evaluacion). No se documenta soporte especifico en llama.cpp ni Ollama, y al no haber GGUF publicado se necesita conversion manual.
- Latencia y throughput: no disponible. Unico dato operativo: en MATH-500 la mediana de tokens generados es de 911 a 2.048 segun nivel de dificultad, y en GSM8K baja de 1.453 a 867 tokens frente al base, lo que reduce directamente el tiempo por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-9B (base) | 9.653.104.368 | no disponible | 11,40% | 53,90% | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-Surgery-Math | 9.653.104.368 | no disponible | 61,60% | 87,95% | Apache 2.0 | Hugging Face |
| Control ortogonal emparejado por norma (`cos < 1e-5`) | no disponible | no disponible | 8,40% | no disponible | no disponible | Solo resultados en la model card |

Alternativas de terceros (otras familias de 7-9B de razonamiento matematico o variantes modificadas de Qwen3.5-9B): no disponible; la model card no las compara y no consta una referencia oficial del autor para ellas.

## Limitaciones y advertencias

- Los benchmarks se han evaluado con presupuesto de razonamiento de 2.048 tokens en MATH-500 y 1.536 en GSM8K y ARC-Challenge; con presupuestos mayores o menores los resultados pueden variar.
- Aparecen etiquetas think sueltas dentro del cuerpo de la respuesta final en 26 de 500 respuestas largas de MATH-500 (5,20%). En GSM8K (0/1.319) y ARC-Challenge (0/1.172) no se observo el problema, pero conviene sanear la salida en produccion si el destino final es un usuario.
- Es un checkpoint especializado y aislado: no incluye los parches de codigo ni de abstencion del mismo autor. No debe asumirse que mejore tareas fuera de matematicas y ciencias; de hecho, WikiText-2 cambia solo -0,0062% y no hay datos sobre HumanEval, MMLU o tareas multimodales.
- Los benchmarks proceden del propio autor del checkpoint y del control; no se han visto replicaciones independientes en la informacion disponible.
- El modo thinking habilitado cambia la longitud y el formato de las respuestas; si el consumidor espera respuestas directas sin traza, hay que desactivar `enable_thinking` y volver a validar los resultados.
- La licencia es Apache 2.0, igual que el base, con lo que el uso comercial esta permitido; las restricciones de uso derivadas del modelo base no se detallan mas alla del enlace a la licencia de Qwen.
- No hay cuantizaciones oficiales publicadas, por lo que desplegar en hardware de consumo implica cuantizar por cuenta propia y reevaluar el impacto en precision en las tareas matematicas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/brianbellx/Qwen3.5-9B-Surgery-Math
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Repositorio de codigo y libreria de verificacion: https://github.com/brianbell-x/surgery
