# BobClawblaw/DeepSeek-V4.1-Flash-1017-TensorFold-e2e3-p4-h8

## Resumen
DeepSeek-V4.1-Flash-1017-TensorFold-e2e3-p4-h8 es una cuantizacion comunitaria del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek, publicada por el usuario BobClawblaw. No es un modelo nuevo: es una conversion de los pesos del modelo base a codigos afines de MLX (formato `safetensors`) para ejecutarse con el motor Metal nativo de TensorFold sobre un unico Mac de Apple Silicon con 256 GB de memoria unificada (M5 Ultra). El pipeline declarado es `image-text-to-text`, por lo que el modelo conserva capacidades de vision-lenguaje.

La ficha tecnica del autor describe una cuantizacion mixta: 2 bits para los expertos enrutados de las capas 0-9 y 30-39 y para las tres etapas de borrador de DSpark, 3 bits para los expertos enrutados de las capas 10-29, 4 bits para las proyecciones densas y el experto compartido, y 8 bits para la cabeza y la torre de vision. El repositorio ocupa 418,1 GB (201 GB en shards, mas las tablas Engram en FP8). Su relevancia radica en que demuestra inferencia de un modelo MoE de contexto ultra largo (1.048.576 tokens) en hardware de consumo con decodificacion especulativa y con calidad medida frente a los pesos fp4 del release original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de DeepSeek V4.1; el repositorio incluye etapas de borrador DSpark y tablas Engram |
| Parametros totales | no disponible (el recuento de parametros de la Hub esta sin verificar y no debe usarse para inferir tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (el autor verifico una prompt de 1.007.409 tokens con recuperacion correcta) |
| Tipos de cuantizacion | MLX affine, grupo 64: 2 bits (expertos enrutados capas 0-9 y 30-39, y borradores DSpark), 3 bits (expertos enrutados capas 10-29), 4 bits (proyecciones densas, experto compartido, proyecciones del indexer), 8 bits (cabeza y torre de imagen); tablas Engram en FP8 e4m3 con escalas e8m0; normas, routers, compresores y tensores de hiperconexion en bf16/fp32 |
| Idiomas soportados | ingles y chino (etiquetas de la model card); no disponible la lista completa |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX affine); no es un checkpoint de `mlx-lm`; shards de 201 GB y tablas Engram divididas en tres partes por tabla |

## Arquitectura y entrenamiento
El modelo base es un transformer con arquitectura Mixture-of-Experts de DeepSeek (familia V4.1), con un experto compartido, un indexador de atencion dispersa, mecanismo de hiperconexion y tablas Engram de n-gramas almacenadas en FP8. El repositorio no entrena: solo cuantiza y repaqueta los pesos del release `deepseek-ai/DeepSeek-V4.1-Flash-1017` (revision `1bae0e10`) mediante codigos afines de MLX para el motor Metal de TensorFold. Los expertos enrutados se apilan por capa como `layers.N.ffn.experts.w{1,2,3}` con forma [384, out, in] y `wo_a` se apila por grupos con forma [8, 1024, 4096].

La innovacion tecnica destacable es el esquema de cuantizacion mixta por componente (`e2e3-p4-h8`) combinado con decodificacion especulativa mediante borradores DSpark, que permiten decodificar a 67,5-94,4 tok/s en un solo flujo y 89,8-102,1 tok/s con cuatro flujos simultaneos. El autor reporta una divergencia KL de 0,138 y una concordancia top-1 de 0,909 frente a los pesos fp4 del release original, y una desviacion NRMS del 8,08% respecto a la cadena FP64 de DeepSeek (frente al 4,22% que separa FP32 de FP64). No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF/DPO.

## Capacidades
- Generacion de texto conversacional en ingles y chino.
- Vision-lenguaje: procesamiento de imagenes pegadas o mediante URL HTTPS publicas con `vision_urls` de la receta.
- Razonamiento con modo de pensamiento activable y desactivable (reserva de 32.768 tokens en las pruebas con thinking on).
- Matematicas de nivel escolar y competitivo (GSM8K, MATH-500, MGSM).
- Tool calling y function calling (58/60 en el harness del autor).
- Salida estructurada JSON (30/30 en el harness).
- Contexto ultra largo de 1.048.576 tokens con recuperacion fiable.
- Decodificacion especulativa con borradores DSpark integrados.

## Casos de uso
- Analisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir arboles de codigo enteros y responder preguntas cruzadas entre ficheros sin troceado agresivo; el autor verifico recuperacion sobre una prompt de 1.007.409 tokens.
- Atencion al cliente multilingue en ingles y chino: conversaciones multi-turno con historial extenso y salida JSON estructurada (30/30 en el harness) para integrarse en backends de ticketing.
- Procesamiento de documentos con imagenes: el pipeline `image-text-to-text` permite extraer informacion de capturas, diagramas o paginas escaneadas pasadas como imagen o URL publica.
- Agentes con tool calling en local: los 58/60 en herramientas permiten construir flujos de agente con llamadas a APIs y razonamiento multi-paso sobre hardware de sobremesa Apple.
- Razonamiento matematico asistido: GSM8K 247/250 y MATH-500 al menos 465/500 con thinking off lo hacen util para tutoria o verificacion de ejercicios en un entorno privado.
- Evaluacion de cuantizaciones: el repositorio sirve como referencia reproducible para estudiar el impacto de esquemas mixtos 2/3/4/8 bits frente a fp4 y FP64, con metricas KL y NRMS publicadas.
- Despliegue privado en Apple Silicon: al ejecutarse en un unico M5 Ultra con 256 GB, encaja en escenarios con requisitos de soberania de datos donde no se quiere enviar prompts a la nube.

## Benchmarks y rendimiento

| Check | Thinking off | Thinking on |
|---|---|---|
| GSM8K (primeras 250) | 247/250 (98,8%) | 243/250 (97,2%) |
| MATH-500 (grader fijo del suite) | al menos 465/500 | al menos 469/500 |
| MATH-500 (segun lo calificaron las ejecuciones) | 457/500 (91,4%) | 451/500 (90,2%) |
| MGSM (8 idiomas, 30 cada uno) | 217/240 (90,4%) | no ejecutado |
| MMLU (342 preguntas) | 307/342 (89,8%) | no ejecutado |
| IFEval (150 prompts) | 129/150 loose, 122/150 strict | no ejecutado |
| Tools | 58/60 | no ejecutado |
| Structured output | 30/30 | no ejecutado |
| GPQA-Diamond | no ejecutado | no ejecutado (dos de las primeras veinte preguntas entraron en bucle) |
| Problemas de thinking del harness | no aplica | 10/10 |

Rendimiento en un M5 Ultra: decodificacion de 67,5-94,4 tok/s en un flujo con borradores DSpark y 89,8-102,1 tok/s con cuatro flujos; prompts en frio de 1.093-1.392 tok/s; una prompt de 1.007.409 tokens se proceso en 29,7 minutos con recuperacion correcta. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware
- Memoria: el autor indica que el modelo se ejecuta en un unico Mac con 256 GB de memoria unificada; el repositorio ocupa 418,1 GB en disco (201 GB en shards mas tablas Engram de unos 34 GB cada parte).
- GPU recomendadas: Apple Silicon M5 Ultra con 256 GB; no hay soporte documentado para A100, H100 ni RTX 4090, ya que el motor es Metal nativo de TensorFold y los pesos son MLX affine.
- GPU de consumo: no cabe en GPUs de consumo convencionales; el requisito es un Mac de gama alta con memoria unificada muy grande.
- Despliegue: receta `deepseek-v41-flash-mlx-m5-ultra` con la rama `deepseek-v41-main` de TensorFold (no es upstream) y los runners de referencia del gist del autor. No es compatible con `mlx-lm`, vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: 67,5-94,4 tok/s en decodificacion de un flujo, 89,8-102,1 tok/s con cuatro flujos, 1.093-1.392 tok/s en prompts en frio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | referencia fp4 del release | no disponible en la informacion | Hugging Face `deepseek-ai/DeepSeek-V4.1-Flash-1017` |
| DeepSeek-V4.1-Flash-1017-TensorFold-e2e3-p4-h8 | no disponible | 1.048.576 | GSM8K 247/250, MMLU 307/342, MATH-500 al menos 465/500 (thinking off) | MIT | Hugging Face, 244 descargas, 4 likes |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- El recuento de parametros de la Hub esta sin verificar y no debe usarse para inferir tamano ni VRAM.
- La cuantizacion a 2 bits en los expertos de las capas 0-9 y 30-39 introduce divergencia medible: KL 0,138 y concordancia top-1 de 0,909 frente a los pesos fp4 del release.
- En thinking on, GSM8K falla cuatro problemas que thinking off acierta, por interpretacion ambigua del enunciado.
- En GPQA-Diamond con thinking on, dos de las primeras veinte preguntas entraron en bucle de razonamiento bajo decodificacion greedy, incluso con 53.248 tokens; el loop guard de la receta los cierra, pero ambos se respondieron incorrectamente.
- El grader de MATH-500 del suite tenia errores (unidades, separadores `{,}`, llaves de conjuntos, orden de listas, matrices con espacios); las cifras "al menos" reflejan que las ejecuciones solo guardaron los primeros 40 fallos.
- La cuantizacion esta pensada exclusivamente para el motor Metal de TensorFold en Apple Silicon; no es un checkpoint de `mlx-lm` y no hay soporte documentado para otros runtimes.
- La rama de TensorFold necesaria (`deepseek-v41-main`) no esta en upstream, lo que implica dependencia de un fork comunitario.
- Los idiomas declarados son solo ingles y chino; no hay informacion sobre cobertura en castellano.
- La licencia MIT del repositorio de cuantizacion no aclara las condiciones del modelo base; conviene revisar la licencia de `deepseek-ai/DeepSeek-V4.1-Flash-1017` antes de uso comercial.
- Riesgo de alucinacion no cuantificado en la informacion disponible; las metricas publicadas son de un harness propio del autor, no de un suite independiente.

## Enlaces
- Hugging Face: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1017-TensorFold-e2e3-p4-h8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Receta de serving: https://github.com/BobClawblaw/deepseek-v41-flash-mlx-m5-ultra
- Mirror de la receta: https://recipes.c21r.com/recipe/deepseek-v41-flash-mlx-m5-ultra/
- TensorFold (rama deepseek-v41-main): https://github.com/BobClawblaw/TensorFold/tree/deepseek-v41-main
- Mirror de TensorFold: https://recipes.c21r.com/BobClawblaw/TensorFold/
- Gist con runners de referencia: https://gist.github.com/BobClawblaw/5e120cb3f7a7b3c9d7ca9b40ebea29f0
- Harness de calidad: https://github.com/BobClawblaw/recipe-harness
- Mirror del harness: https://recipes.c21r.com/BobClawblaw/recipe-harness/
- Receta GLM-5.3 (suite reutilizado): https://github.com/BobClawblaw/glm53-flash-exl3-2x-dgx-sparks
- Mirror del portal de recetas: https://recipes.c21r.com/
