# Delta-OPD/Delta-OPD-rlinf-7b-to-qwen3-1.7b-adaptive-kl

## Resumen

Delta-OPD-rlinf-7b-to-qwen3-1.7b-adaptive-kl es un modelo de estudiante de 1,7 mil millones de parametros obtenido mediante destilacion on-policy (Delta-OPD) sobre la base Qwen/Qwen3-1.7B. Lo publica el proyecto Delta-OPD y su proposito es trasladar capacidades de razonamiento matematico de un profesor de 7B (RLinf-7B) a un modelo mucho mas compacto, manteniendo coherencia con una referencia congelada (DeepSeek-R1-Distill-Qwen-7B) mediante una penalizacion KL adaptativa.

El modelo se distribuye en formato BF16 safetensors compatible con transformers y con text-generation-inference. Su relevancia radica en que documenta de forma transparente una receta de destilacion con ajuste dinamico del coeficiente KL por paso global, y en que ofrece un checkpoint seleccionado por validacion en AIME24 y AIME25, lo que facilita reproducir y auditar el proceso de seleccion.

La ventana de contexto, el numero de tokens de entrenamiento y la composicion del dataset no se detallan en la informacion disponible. El entrenamiento se realizo en 8 GPU durante 300 pasos con 128 prompts y 4 respuestas por paso, longitud maxima de respuesta de 2.048 tokens y tasa de aprendizaje de 1e-6 con AdamW.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), ajuste fino del modelo base Qwen/Qwen3-1.7B |
| Parametros totales | 2.031.739.904 (2,03B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; los pesos se publican en BF16 safetensors |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, formato Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B y se ajusta mediante destilacion on-policy Delta-OPD con regularizacion KL adaptativa frente al estudiante inicial congelado. El coeficiente KL arranca en 2,5 y se actualiza una vez por paso global: se multiplica por 0,99 si la media de recompensa ponderada por tokens del lote (`delta_opd/weighted_reward_token_mean`) es negativa, y por 1,01 si es positiva, con recorte al intervalo [0,5, 2,5]. El profesor empleado es RLinf-7B y la referencia es DeepSeek-R1-Distill-Qwen-7B.

El entrenamiento se llevo a cabo con 8 GPU, 300 pasos, 128 prompts x 4 respuestas por paso, longitud maxima de respuesta de 2.048 tokens, optimizador AdamW y tasa de aprendizaje de 1e-6. El checkpoint publicado es `global_step_150`, convertido desde FSDP a BF16 en formato Hugging Face con `scripts/convert_fsdp_to_hf.sh`. La seleccion se hizo con validacion durante el entrenamiento en los pasos 30, 60, ..., 300, usando como criterio la media de la precision en AIME24 y AIME25 con `mean@32` (30 preguntas por dataset, 32 muestras por pregunta), desempatando a favor del paso mas temprano. No se usaron conjuntos de test reservados para la seleccion. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto en formato conversacional (chat template de Qwen3).
- Razonamiento matematico de competicion, evaluado en AIME24 y AIME25.
- Razonamiento multi-paso orientado a problemas matematicos (la receta emplea respuestas con hasta 2.048 tokens).
- Capacidad multilingue limitada a ingles y chino.
- Integracion con el ecosistema transformers y text-generation-inference (etiquetas `endpoints_compatible` y `text-generation-inference`).
- No se documenta en la informacion disponible soporte especifico de tool calling, function calling, uso de agentes, vision, audio ni modo de pensamiento explicito; la model card no menciona etiquetas think.
- No se documenta de forma explicita si conserva las capacidades nativas de tool calling del modelo base Qwen3-1.7B; no hay datos al respecto.

## Casos de uso

- Resolucion de problemas matematicos de competicion en entornos de evaluacion: el modelo se ha optimizado y seleccionado con AIME24 y AIME25, por lo que es adecuado para bancos de pruebas de razonamiento matematico de nivel olimpiada en ingles y chino.
- Tutorias de matematicas en ingles y chino: puede integrarse en un chatbot conversacional que resuelva ejercicio paso a paso, usando el chat template de Qwen3 y la longitud de respuesta de hasta 2.048 tokens con la que se entreno.
- Experimentos reproducibles de destilacion: sirve como referencia publica de una receta Delta-OPD con KL adaptativa, util para investigadores que quieran replicar el ajuste de coeficientes por paso global.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1,7B en BF16 con etiqueta de compatibilidad con endpoints, puede servirse en infraestructura pequena donde un profesor de 7B no cabria.
- Generacion de soluciones intermedias en pipelines de evaluacion offline: util para generar cadenas de razonamiento largas y puntuarlas con verificadores externos en tareas de matematicas.
- Prototipado de asistentes sobre Qwen3-1.7B: al compartir arquitectura y tokenizador con el base, puede sustituir al modelo original en un pipeline transformers existente sin cambios de codigo mas alla del identificador.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los de validacion usados para seleccionar checkpoint, con `mean@32` sobre 30 preguntas por dataset y 32 muestras por pregunta:

| Paso | AIME24 acc mean@32 | AIME25 acc mean@32 | Media |
|---|---|---|---|
| 150 (seleccionado) | 0,5615 | 0,4229 | 0,4922 |
| 300 | 0,5625 | 0,4021 | 0,4823 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos, ni evaluaciones de MMLU, HumanEval, GSM8K u otros benchmarks generales.

## Requisitos de hardware

- Parametros: 2,03B. En BF16, el peso ocupa aproximadamente 4,06 GB, coherente con un repositorio de 4,1 GB; sumando estados de KV y overhead, se recomienda al menos 6-8 GB de VRAM en BF16.
- Cuantizacion: con cuantizacion a 8 bits el peso bajaria a unos 2 GB y a 4 bits a unos 1 GB; sin embargo, la informacion disponible no incluye ficheros cuantizados publicados.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM, como RTX 3070, RTX 4060 Ti 16 GB, RTX 4090 o RTX 3090; en BF16 tambien cabe en A10, L4, A100 o H100 sin necesidad de tensor parallel.
- Cabe en GPU consumer: si, con margen razonable en GPU de 8 GB o superiores en BF16, y en GPU de 4-6 GB si se cuantiza externamente.
- Opciones de despliegue: transformers (instrucciones oficiales en la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`) y, en general, herramientas que lean safetensors en formato Hugging Face; la model card no documenta conversion a GGUF ni despliegue con vLLM u Ollama.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Delta-OPD-rlinf-7b-to-qwen3-1.7b-adaptive-kl | 2,03B | no disponible | AIME24 0,5615 / AIME25 0,4229 (mean@32, validacion) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (modelo base) | 1,7B | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face |
| RLinf-7B (profesor) | no disponible | no disponible | no disponible | no disponible | usado solo para entrenamiento, no redistribuido |
| DeepSeek-R1-Distill-Qwen-7B (referencia) | no disponible | no disponible | no disponible | no disponible en esta ficha | no redistribuido en esta release |

Los datos de contexto, rendimiento y licencia de los modelos comparados no se detallan en la informacion proporcionada; deben consultarse en sus respectivas model cards.

## Limitaciones y advertencias

- Solo se documentan evaluaciones en AIME24 y AIME25; no hay evidencia publicada de rendimiento en otros dominios como codigo, dialogo general o matematica de nivel escolar.
- Los resultados de la tabla de seleccion proceden de validacion durante el entrenamiento y no de conjuntos de test reservados, por lo que pueden no reflejar rendimiento fuera de ese banco de evaluacion.
- Al tratarse de destilacion con una recompensa ponderada por `weighted_reward_token_mean`, podria haber sobreajuste al formato de preguntas de competicion y a las longitudes de respuesta usadas en entrenamiento (maximo 2.048 tokens).
- Idiomas soportados solo ingles y chino; no se garantiza calidad en castellano.
- La ventana de contexto no esta documentada, lo que impide asumir un uso fiable con entradas largas.
- Riesgo de alucinacion presente como en cualquier modelo generativo de 1,7B, agravado por la ausencia de datos de evaluacion fuera de matematicas.
- Licencia Apache 2.0: permite uso comercial y redistribucion; no obstante, los modelos profesor y referencia no se redistribuyen y sus condiciones deben revisarse aparte en sus propias model cards.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no existe validacion independiente de la comunidad.
- El repositorio contiene solo pesos, configuracion, tokenizador, config de generacion, model card y licencia; no incluye checkpoints de entrenamiento, estados del optimizador, logs ni trayectorias de generacion.

## Enlaces

- Hugging Face: https://huggingface.co/Delta-OPD/Delta-OPD-rlinf-7b-to-qwen3-1.7b-adaptive-kl
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado en la busqueda web enlaces relevantes adicionales sobre este modelo (los resultados devueltos corresponden a la aerolinea Delta, a la radio Delta FM, a Delta Plus y a la entrada genérica de «Delta» en Wikipedia, sin relacion con el modelo).
