# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-writing-1.00ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-writing-1.00ep es un modelo de recompensa (reward model) de tipo Bradley-Terry discriminativo, obtenido mediante fine-tuning del modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B sobre el subconjunto `writing` del dataset ChuGyouk/RubricHub-RM-Distill-v2-dedup. Lo publica el usuario gyouk en Hugging Face y su proposito es puntuar respuestas de texto para tareas de alineamiento, filtrado de datos o evaluacion automatica de calidad de escritura.

El modelo parte de la arquitectura Llama 3.1 de 8B parametros (7.504.928.768 parametros reales en safetensors) y se presenta como un clasificador de texto con una cabeza de puntuacion escalar (`score.weight`), pensado para producir un unico valor de recompensa por par prompt-respuesta. El entrenamiento se realizo con FSDP2, longitud maxima de 16.384 tokens, batch global de 64, learning rate de 5e-7 y una sola epoca, con backbone en BF16, pesos maestros en FP32 y cabeza de score estricta en FP32.

Su relevancia actual radica en que los reward models son componentes clave en pipelines de RLHF, RLAIF, best-of-N y evaluacion automatica, y este checkpoint esta especializado en el dominio de escritura, lo que permite usarlo como juez o filtro en tareas donde la calidad redaccional es el criterio principal. No obstante, se trata de un checkpoint con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, por lo que debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de clasificacion escalar (`score.weight`) para Bradley-Terry |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens en entrenamiento (`max_length=16384`, truncamiento por la derecha); contexto nativo del base Llama 3.1: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos guardados en FP32; el ejemplo de uso aplica BF16 al backbone) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 30,0 GB, pesos en `torch.float32`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del reward model Skywork-Reward-V2-Llama-3.1-8B, que a su vez se construye sobre Llama 3.1-8B. La formulacion es un Bradley-Terry discriminativo: el modelo recibe un par (prompt, respuesta) y emite una puntuacion escalar mediante una cabeza lineal de una sola salida (`num_labels=1`), que se interpreta como recompensa o logit de preferencia. No es un modelo generativo en su uso previsto, sino un clasificador de texto (`pipeline: text-classification`).

El entrenamiento se realizo sobre el subconjunto `writing` del dataset ChuGyouk/RubricHub-RM-Distill-v2-dedup, con PyTorch FSDP2, longitud maxima de 16.384 tokens con truncamiento por la derecha, batch global de 64, learning rate 5e-7, weight decay 1e-3, schedule coseno con warmup del 5 % y una sola epoca (checkpoint `1.00ep`, step `final`). La innovacion tecnica destacable es la mezcla de precisiones: computo del backbone en BF16, pesos maestros en FP32 y cabeza de score junto con la perdida Bradley-Terry en FP32 estricto, guardandose todos los pesos finales en FP32 para evitar perdida de precision en la cabeza de recompensa.

## Capacidades

- Puntuacion de recompensa: asigna un valor escalar a un par prompt-respuesta, util para ranking y seleccion.
- Evaluacion de calidad de escritura: especializado en el dominio `writing` del dataset de entrenamiento.
- Ranking de respuestas: al ser Bradley-Terry, permite ordenar candidatos por preferencia estimada.
- Filtrado de datos: puede puntuar grandes corpus para descartar respuestas de baja calidad.
- Best-of-N y reranking: seleccion de la mejor respuesta entre varias generaciones de un LLM.
- Integracion con Transformers: carga directa mediante `AutoModelForSequenceClassification` con `num_labels=1`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles (segun tags del repo).
- Soporte de contexto largo en entrenamiento: hasta 16.384 tokens por muestra.
- Generacion de texto, razonamiento general, codigo, matematicas, vision, audio, tool calling y agentes: no disponibles como capacidades de este checkpoint (es un reward model, no un modelo instructivo).

## Casos de uso

- RLHF y RLAIF: usar el modelo como reward model en un bucle de optimizacion de politicas de generacion de texto, puntuando pares prompt-respuesta y guiando la actualizacion del modelo generador con la senal Bradley-Terry.
- Best-of-N sampling: generar N respuestas con un LLM y seleccionar la de mayor puntuacion segun este reward model, mejorando la calidad final sin reentrenar el generador.
- Filtrado de datasets de escritura: puntuar corpus de articulos, resenas o textos creativos para descartar muestras de baja calidad antes de usarlas en entrenamiento supervisado.
- Evaluacion automatica de asistentes conversacionales: sustituir o complementar evaluaciones humanas en tareas de redaccion, comparando respuestas de distintos modelos con un juez escalar reproducible.
- Reranking en pipelines de generacion aumentada: ordenar multiples candidatos de respuesta larga (hasta 16.384 tokens) priorizando calidad redaccional antes de mostrarlos al usuario.
- Investigacion en alineamiento: analizar como varia la recompensa estimada ante cambios de estilo, longitud o estructura del texto, aprovechando la cabeza FP32 para comparaciones finas.
- Destilacion de rubricas: al proceder de un dataset de destilacion de rubricas (`RubricHub-RM-Distill`), puede emplearse para aproximar juicios basados en rubricas de evaluacion en dominios de escritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP32 (formato de guardado): aproximadamente 30 GB solo para pesos, mas overhead de activaciones y contexto; requiere GPU de 40 GB o superior (A100 40/80 GB, H100).
- VRAM estimada en BF16 (backbone convertido, como en el ejemplo de la model card): aproximadamente 15-16 GB para pesos, con overhead adicional segun longitud de secuencia.
- VRAM estimada en cuantizacion de 8 bits: no disponible en la informacion proporcionada.
- GPU recomendadas: A100 80 GB o H100 para FP32 completo; A100 40 GB o RTX 4090 (24 GB) para BF16 con secuencias moderadas.
- Cabe en GPU de consumo: si, en BF16 sobre RTX 4090 (24 GB) o RTX 3090 (24 GB), con margen limitado si se usan secuencias cercanas a 16.384 tokens.
- Opciones de despliegue: Transformers con `AutoModelForSequenceClassification` y FlashAttention 2; text-embeddings-inference segun tags del repo; vLLM, llama.cpp, Ollama y TGI: no confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-writing-1.00ep | 7,5 B | 16.384 (entrenamiento) | Reward model dominio `writing` | no disponible | Hugging Face (gyouk) |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (base) | 8 B aprox. | no disponible | Reward model general | no disponible | Hugging Face (Skywork) |
| Modelos de recompensa de la familia Llama-3.1-8B de terceros | 8 B aprox. | variable | Reward model general | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparacion se limita a parametros, contexto de entrenamiento y disponibilidad.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de usarlo en produccion.
- Idiomas no especificados: el soporte multilingue es incierto y no esta documentado.
- Especializacion estrecha: entrenado solo en el subconjunto `writing`, por lo que su senal puede no generalizar a otros dominios (codigo, matematicas, dialogo tecnico).
- Riesgo de sobreajuste al dataset de destilacion de rubricas: puede reproducir sesgos del profesor o del esquema de rubricas usado en `RubricHub-RM-Distill-v2-dedup`.
- Riesgo de reward hacking: como todo reward model, puede ser explotado por politicas generadoras que optimicen la puntuacion sin mejorar la calidad real.
- Sesgos conocidos: no documentados en la informacion disponible; cabe esperar los sesgos heredados de Llama 3.1 y del corpus de escritura empleado.
- Repo con cero descargas y cero likes: sin validacion comunitaria ni evidencia de robustez en produccion.
- Pesos en FP32 y repo de 30 GB: coste de almacenamiento y VRAM elevado frente a versiones BF16.
- No es un modelo generativo: no debe usarse para generar texto, razonar ni invocar herramientas.
- Contexto de 16.384 tokens en entrenamiento con truncamiento por la derecha: respuestas mas largas se recortan, lo que puede sesgar la puntuacion.

## Enlaces

- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-writing-1.00ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v2-dedup
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
