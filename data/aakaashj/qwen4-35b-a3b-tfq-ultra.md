# aakaashj/Qwen4-35B-A3B-TFQ-Ultra

## Resumen

Qwen4-35B-A3B-TFQ-Ultra es una cuantizacion del checkpoint base Qwen/Qwen4-35B-A3B, publicada por el usuario aakaashj. Se trata de una version comprimida del modelo original de Qwen mediante la tecnica TFQ (TensorFold Quantization) en su variante Ultra, que aplica 4,5 bits por peso a las capas de expertos enrutados. El checkpoint resultante ocupa 47,07 GB y mantiene en precision de origen (BF16) el codificador de vision, los pesos MTP y el resto de tensores no pertenecientes a los expertos.

El modelo base es una arquitectura MoE (mixture of experts) de Qwen con 35B parametros totales y 3B activos por token, segun la nomenclatura del identificador. La cuantizacion afecta exclusivamente a las 40 capas de expertos enrutados, cuantizadas directamente desde el checkpoint BF16 de Qwen. Ademas, el paquete incluye ocho ficheros FP8 de n-gramas que suman 20,48 GB y que se consultan bajo demanda desde SSD.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de gran contexto (hasta 1.048.576 tokens en una sola secuencia, segun las pruebas del autor) en hardware de una sola unidad, como una NVIDIA DGX Spark o un Apple M5 Max, mediante el runtime TensorFold. No obstante, el modelo solo es utilizable con dicho runtime, distribuido en pull requests en borrador, lo que limita su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con capas de expertos enrutados; codificador de vision y pesos MTP en precision de origen |
| Parametros totales | 35B (segun identificador del modelo base; recuento no verificado por el autor) |
| Parametros activos | 3B (segun identificador del modelo base; recuento no verificado) |
| Longitud de contexto | 1.048.576 tokens (admitidos en una prueba de un solo flujo con TensorFold) |
| Tipos de cuantizacion | TFQ Ultra a 4,5 bits por peso en expertos enrutados; BF16 en vision, MTP y otros tensores; FP8 en tablas de n-gramas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (40 shards TFP5 de expertos + 128 partes de n-gramas en 8 ficheros FP8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) que activa aproximadamente 3B parametros de los 35B totales por token procesado. Incluye un codificador de vision y pesos MTP (multi-token prediction), lo que sugiere capacidades multimodales y decodificacion especulativa. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion principal de esta publicacion es la cuantizacion TFQ Ultra, aplicada con TFQ 4.2.0 y un adaptador de layout de expertos especifico para Qwen4. Las 40 capas de expertos enrutados se cuantizaron a 4,5 bits por peso directamente desde el checkpoint BF16, mientras que el codificador de vision, los pesos MTP y otros tensores conservan la precision original. El paquete incorpora ademas 128 partes de tablas de n-gramas en FP8 (20,48 GB) disenadas para consulta bajo demanda desde SSD, lo que reduce la VRAM necesaria a costa de requerir almacenamiento rapido. La verificacion reportada incluye checksums correctos en los 40 shards TFP5, comprobaciones de cabecera y tamano en las 128 partes de n-gramas, y una prueba de lecturas posicionales en SSD con coincidencia byte a byte entre CUDA y la referencia en CPU.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con niveles de esfuerzo configurables (el autor evaluo con el nivel xhigh del chat template).
- Razonamiento matematico avanzado, evidenciado por la puntuacion en AIME 2026.
- Conocimiento experto y cientifico, medido con GPQA Diamond y MMLU-Pro.
- Seguimiento de instrucciones a nivel de prompt, medido con IFEval.
- Procesamiento de vision, ya que el codificador visual se conserva en precision de origen (aunque las evaluaciones publicadas son solo de texto).
- Prediccion multi-token (MTP) mediante pesos conservados en BF16, lo que habilita decodificacion especulativa.
- Contexto largo de hasta 1.048.576 tokens en un solo flujo, segun la prueba del autor.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el modo thinking y el contexto largo lo permiten tecnicamente.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de documentos extensos: con una ventana de hasta 1.048.576 tokens, el modelo puede procesar libros completos, expedientes legales o bases de codigo en una sola pasada sin chunking, lo que simplifica pipelines de resumen y extraccion.
- Razonamiento cientifico asistido: su puntuacion de 85,4 en GPQA Diamond lo hace adecuado para responder preguntas de nivel doctoral en fisica, quimica y biologia, por ejemplo en herramientas de apoyo a investigadores.
- Resolucion de problemas matematicos: con 96,7 en AIME 2026, puede integrarse en tutores automaticos o sistemas de verificacion de demostraciones que requieran razonamiento simbolico paso a paso.
- Evaluacion de instrucciones complejas: util para validar prompts y plantillas en entornos de desarrollo, ya que su rendimiento en IFEval (81,3 estricto a nivel de prompt) permite detectar instrucciones ambiguas.
- Despliegue en hardware de una sola unidad: gracias a la cuantizacion a 4,5 bits y a las tablas de n-gramas en SSD, puede ejecutarse en una DGX Spark o un Apple M5 Max, lo que habilita prototipos locales de asistentes con contexto muy largo sin infraestructura de cluster.
- Procesamiento multimodal en local: al conservar el codificador de vision en BF16, puede emplearse para tareas de descripcion de imagenes o extraccion de informacion de documentos escaneados en estaciones de trabajo con GPU unica.
- Investigacion sobre cuantizacion: sirve como referencia para estudiar el impacto de TFQ Ultra en la calidad de un MoE, comparando sus resultados con el checkpoint BF16 original en los mismos benchmarks.

## Benchmarks y rendimiento

Evaluacion realizada con EvalScope 1.14.1 sobre este checkpoint servido con TensorFold 1.4.2 en una DGX Spark, 16 peticiones simultaneas, modo thinking en xhigh, temperatura 1.0, top_p 0.95, top_k 20, hasta 131.072 tokens por respuesta, semilla 42, un intento por pregunta, solo texto.

| Benchmark | Preguntas | Puntuacion |
|---|---|---:|
| GPQA Diamond | 198 (todas) | 85,4 |
| AIME 2026 | 30 (todas) | 96,7 |
| MMLU-Pro | 140 (primeras 10 por materia) | 82,1 |
| IFEval (estricto a nivel de prompt) | 150 (primeras 150 de 541) | 81,3 |

El autor advierte que MMLU-Pro e IFEval se ejecutaron sobre subconjuntos (140 de 12.032 preguntas y 150 de 541 prompts), por lo que sus puntuaciones pueden diferir de las del conjunto completo en aproximadamente ±6 puntos. Por ese motivo MMLU-Pro no se envio al leaderboard de Hugging Face; GPQA Diamond y AIME 2026 si se enviaron a sus respectivos leaderboards. No se proporcionan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint completo ocupa 47,07 GB, de los cuales 20,48 GB corresponden a tablas de n-gramas que se consultan desde SSD, por lo que la VRAM necesaria para los pesos en GPU es inferior a esa cifra, pero el autor no la especifica.
- GPU recomendadas: NVIDIA DGX Spark (CUDA nativo) y Apple M5 Max (Metal nativo), segun las pruebas del autor. No se han validado otras GPU en la informacion disponible.
- Cabe en GPU de consumo: no confirmado. El modelo se probo en DGX Spark y M5 Max, no en RTX 4090 ni similares.
- Opciones de despliegue: exclusivamente TensorFold, compilado desde los pull requests en borrador (PR #6286 para DGX Spark, PR #6287 para Apple M5 Max). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: se requiere SSD para las consultas bajo demanda de las tablas FP8 de n-gramas.
- Latencia y throughput: no disponibles. La evaluacion uso 16 peticiones simultaneas con contexto de hasta 131.072 tokens por respuesta, pero no se publican cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TFQ-Ultra | 35B totales / 3B activos (no verificado) | 1.048.576 tokens | Apache 2.0 | safetensors TFQ + n-gramas FP8 | Solo runtime TensorFold (PRs en borrador) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (no verificado) | no disponible | Apache 2.0 | safetensors BF16 | Hugging Face, runtimes estandar |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks del checkpoint base en la informacion proporcionada, por lo que no es posible cuantificar la perdida de calidad introducida por la cuantizacion TFQ Ultra.

## Limitaciones y advertencias

- Dependencia de un runtime no publicado: TensorFold solo esta disponible en pull requests en borrador, sin version estable ni paquete distribuible, lo que impide su uso en produccion sin asumir riesgo de cambios incompatibles.
- Compatibilidad de hardware muy restringida: solo se ha validado en DGX Spark y Apple M5 Max; no hay evidencia de funcionamiento en otras GPU.
- Las puntuaciones de MMLU-Pro e IFEval proceden de subconjuntos pequenos (140 y 150 preguntas) con un margen de error de ±6 puntos, por lo que no son directamente comparables con resultados de conjunto completo.
- El recuento de parametros (35B totales, 3B activos) proviene del identificador del modelo base y no ha sido verificado por el autor; no debe inferirse de el el tamano de los pesos ni la VRAM.
- Las tablas de n-gramas requieren almacenamiento SSD y lecturas posicionales bajo demanda, lo que introduce dependencia de la latencia del disco y complica el despliegue en entornos sin SSD rapido.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de veracidad o calibracion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; las evaluaciones se realizaron solo en texto y presumiblemente en ingles, sin datos sobre otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el runtime TensorFold pueden tener sus propias condiciones; conviene revisar la licencia del checkpoint original de Qwen.
- La cuantizacion a 4,5 bits puede degradar el rendimiento respecto al BF16 en tareas sensibles a la precision numerica; no se aporta una comparacion directa con el modelo base.
- El contexto de 1.048.576 tokens se probo en una unica secuencia; no hay datos sobre estabilidad o calidad en ese regimen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aakaashj/Qwen4-35B-A3B-TFQ-Ultra
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Repositorio TFQ (version 4.2.0): https://github.com/ashhart/TFQ/tree/4acdaa3a31450e6df10d6bf7dcb519b380fb99b4
- TensorFold PR #6286 (NVIDIA DGX Spark, CUDA): https://github.com/ashhart/TensorFold/pull/6286
- TensorFold PR #6287 (Apple M5 Max, Metal): https://github.com/ashhart/TensorFold/pull/6287
- EvalScope (framework de evaluacion): https://github.com/modelscope/evalscope
