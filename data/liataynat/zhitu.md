# liataynat/ZhiTu

## Resumen

ZhiTu (知图) es un modelo multimodal de tipo image-text-to-text obtenido por ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-4B-Base. Lo desarrolla el usuario liataynat y su objetivo declarado es reforzar el razonamiento visual en chino mediante un conjunto de entrenamiento de cadena de pensamiento (CoT) traducido al chino: 527.809 muestras de razonamiento imagen-texto procedentes de datasets publicos multi-fuente. El modelo conserva la licencia Apache-2.0 del Qwen original y esta pensado para tareas de razonamiento visual, analisis de graficos, matematicas con imagenes y comprension cientifica.

La propuesta tecnica es concreta: se congelan la torre visual y el proyector, y se aplica SFT sobre todos los parametros del lenguaje, sin RL. El entrenamiento usa 2 epocas, learning rate 1e-5, batch global de 32 y contexto de 32K. El resultado es un modelo de aproximadamente 5.175 millones de parametros (5,17 B) que mantiene el rendimiento del base en tareas perceptivas y mejora de forma notable en tareas analiticas, con un incremento medio de +3,86 pp en ingles y +3,89 pp en chino sobre las 15 pruebas reportadas por el autor.

Es relevante ahora porque demuestra que un SFT bien construido sobre un modelo de 4B puede mejorar el razonamiento visual en chino sin degradar tareas de percepcion, y porque publica tanto los pesos como el conjunto de datos CoT y el paquete de evaluacion con 22.964 registros puntuados. La contrapartida es que el codigo de entrenamiento y evaluacion permanece en un repositorio privado con acceso restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), torre visual + proyector + modelo de lenguaje; atencion con implementacion SDPA |
| Parametros totales | 5.174.964.736 (5,17 B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 32K durante el entrenamiento; contexto de inferencia no especificado de forma independiente |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 (pesos); los datos e imagenes originales conservan sus propias condiciones |
| Formato de pesos | Safetensors (libreria transformers) |
| Tamano del repositorio | 122,7 GB (incluye pesos, datos de entrenamiento e imagenes) |
| Modelo base | Qwen/Qwen3.5-4B-Base |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

ZhiTu parte de Qwen3.5-4B-Base, un transformer multimodal con torre visual, proyector y decodificador de lenguaje. El ajuste fino congela la torre visual y el proyector y aplica SFT sobre la totalidad de los parametros del lenguaje. No se emplea RLHF ni DPO: el autor indica explicitamente que no hay RL. La configuracion de entrenamiento es de 2 epocas, learning rate 1e-5, batch global 32 y contexto de 32K, con un objetivo CoT completo en chino.

El conjunto de datos se construyo con una pipeline propia que toma muestras de razonamiento imagen-texto de datasets publicos multi-fuente y traduce al chino las preguntas, respuestas y cadenas de razonamiento existentes, conservando la imagen original y el identificador de muestra. Se realizan comprobaciones de formato e integridad y reintentos sobre muestras anomalas, hasta llegar a 527.809 registros. Los registros conservan el nivel de profesor, el hash de imagen y la posicion de origen en Parquet. El autor advierte que no se ha revisado semanticamente cada CoT de forma individual. La innovacion destacable no es arquitectonica sino de datos: un corpus CoT visual en chino a gran escala que mejora el razonamiento analitico sin degradar la percepcion.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes.
- Razonamiento en cadena de pensamiento (CoT) en chino, con soporte de modo de pensamiento abierto en las pruebas reportadas.
- Comprension de escenas reales, conteo de objetos y estimacion espacial 2D y 3D.
- Razonamiento matematico con imagenes (MathVista, MathVerse).
- Interpretacion de graficos y documentos (ChartQA, CharXiv).
- Razonamiento cientifico y de conocimiento (ScienceQA, MMMU).
- Razonamiento logico y visual (LogicVista, VisuLogic).
- Interaccion conversacional multi-turno.
- Idiomas: chino e ingles; no se documentan otras lenguas.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no documentado de forma explicita; las pruebas incluyen OSWorld-G, orientado a tareas de agente, pero no se detalla la integracion de herramientas.

## Casos de uso

- Analisis de graficos financieros y dashboards: el modelo obtiene 83,52 en ChartQA en chino y 64,50 en CharXiv reasoning, por lo que puede extraer tendencias y responder preguntas sobre figuras y tablas en informes internos.
- Tutoria educativa en chino: con ScienceQA en 94,74 y MathVista mini en 79,60, es adecuado para resolver problemas de ciencias y matematicas a partir de la foto del enunciado y explicar el razonamiento paso a paso.
- Asistencia en tareas de interfaz (OSWorld-G): la mejora de +18,62 pp en chino en esta prueba sugiere utilidad para interpretar capturas de pantalla y guiar acciones sobre aplicaciones de escritorio.
- Verificacion de inventario y conteo: CountBenchQA en 86,86 permite contar objetos en imagenes de almacen o estanterias y responder consultas de stock con una unica pasada.
- Revision de documentacion tecnica con diagramas: MMMU val en 65,56 y CV-Bench-2D en 78,86 permiten responder preguntas sobre esquemas, planos y diagramas tecnicos en chino.
- Analisis de imagenes medicas o cientificas de apoyo: con ScienceQA y MMMU como referencia, puede servir para preclasificar y describir hallazgos visuales, siempre con supervision humana.
- Generacion de descripciones y metadatos en chino para catalogos de imagenes: el pipeline image-text-to-text y el soporte de conversacion multi-turno permiten etiquetar lotes de imagenes con descripciones razonadas.

## Benchmarks y rendimiento

Resultados reportados por el autor en 15 pruebas, comparando el modelo base y ZhiTu con preguntas en ingles y en chino (mismo modelo SFT en las cuatro columnas; no son dos modelos distintos).

| Benchmark | Base EN | ZhiTu EN (Δpp) | Base ZH | ZhiTu ZH (Δpp) |
|---|---:|---:|---:|---:|
| OSWorld-G Original | 30,14 | 51,06 (+20,92) | 30,14 | 48,76 (+18,62) |
| CV-Bench-2D | 81,36 | 80,11 (-1,25) | 79,90 | 78,86 (-1,04) |
| CV-Bench-3D | 91,25 | 90,58 (-0,67) | 89,33 | 87,75 (-1,58) |
| MMBench V1.1 | 90,09 | 88,95 (-1,15) | 89,87 | 89,34 (-0,53) |
| RealWorldQA | 73,07 | 72,94 (-0,13) | 71,50 | 71,90 (+0,39) |
| CountBenchQA | 88,09 | 87,47 (-0,62) | 86,65 | 86,86 (+0,21) |
| SFE | 14,34 | 17,11 (+2,77) | 15,06 | 18,80 (+3,73) |
| MMMU val | 61,89 | 67,78 (+5,89) | 63,56 | 65,56 (+2,00) |
| ScienceQA | 93,46 | 94,10 (+0,64) | 92,61 | 94,74 (+2,13) |
| MathVista mini | 77,90 | 79,80 (+1,90) | 73,50 | 79,60 (+6,10) |
| MathVerse mini | 66,90 | 76,35 (+9,44) | 68,35 | 76,27 (+7,92) |
| LogicVista | 57,72 | 61,97 (+4,25) | 59,06 | 60,18 (+1,12) |
| VisuLogic | 13,70 | 26,80 (+13,10) | 14,40 | 25,70 (+11,30) |
| ChartQA | 83,44 | 83,68 (+0,24) | 82,68 | 83,52 (+0,84) |
| CharXiv reasoning | 61,30 | 63,90 (+2,60) | 57,30 | 64,50 (+7,20) |
| Media 6 pruebas realistas | 75,67 | 78,52 (+2,85) | 74,57 | 77,24 (+2,68) |
| Media 9 pruebas analiticas | 58,96 | 63,50 (+4,54) | 58,50 | 63,21 (+4,70) |
| Media 15 pruebas | 65,64 | 69,51 (+3,86) | 64,93 | 68,82 (+3,89) |

El autor indica que OSWorld-G se evalua con respuesta abierta, pensamiento abierto y prompt nativo con puntuacion geometrica; las otras 14 pruebas usan el juicio de respuesta final de Compass CV_PROMPT, y MMBench V1.1 se calcula por exactitud linea a linea. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16, los 5,17 B de parametros ocupan unos 10,3 GB solo en pesos; con cache KV y overhead de la torre visual conviene prever 14-16 GB. En cuantizacion de 8 bits, aproximadamente 6-7 GB; en 4 bits, unos 4-5 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40 GB u 80 GB, H100 y L40S para despliegue en produccion; RTX 4090 (24 GB) y RTX A6000 (48 GB) para inferencia en bf16 sin problemas.
- GPU de consumo: cabe en RTX 4090 y en tarjetas de 16 GB (RTX 4080, 4070 Ti Super) en bf16 con margen ajustado; en 8 bits puede ejecutarse en GPUs de 8-12 GB.
- Opciones de despliegue: transformers con `Qwen3_5ForConditionalGeneration` y `attn_implementation="sdpa"`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: el repositorio completo ocupa 122,7 GB; para solo inferencia basta con descargar los safetensors, mientras que los datos y las imagenes de entrenamiento son opcionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ZhiTu | 5,17 B | 32K (entrenamiento) | Apache-2.0 | SFT multimodal con CoT en chino | Pesos y datos publicos; codigo privado |
| Qwen3.5-4B-Base | ~4 B | no disponible | Apache-2.0 | Base multimodal sin SFT CoT | Publico |
| Alternativas de 4-7 B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros para establecer una comparativa cuantitativa con otros modelos de la misma categoria. La comparacion mas directa y fiable es contra su propio modelo base, recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- El ajuste es solo SFT, sin RLHF ni DPO; no hay garantia de alineacion con preferencias humanas ni de rechazo de contenido inadecuado.
- Riesgo de alucinacion en tareas de razonamiento abierto: el autor no reporta evaluaciones de factualidad ni de calibracion.
- El CoT de entrenamiento se tradujo automaticamente y no se reviso semanticamente cada muestra; pueden existir errores de traduccion o de razonamiento heredados.
- Idiomas limitados a chino e ingles; el rendimiento en otras lenguas no esta documentado.
- Degradacion leve en tareas perceptivas: CV-Bench-2D, CV-Bench-3D y MMBench V1.1 bajan entre 0,5 y 1,6 pp respecto al base.
- Resultados muy bajos en SFE (18,80) y VisuLogic (25,70), lo que limita su uso en tareas de ese tipo.
- La licencia Apache-2.0 cubre los pesos, pero no los datos ni las imagenes originales, sujetos a sus propias condiciones (ver THIRD_PARTY_NOTICES.md).
- El codigo de entrenamiento y evaluacion esta en un repositorio privado con acceso restringido, lo que dificulta la reproducibilidad completa.
- El repositorio pesa 122,7 GB; conviene descargar solo los pesos si no se necesita el corpus de entrenamiento.
- No hay pesos cuantizados oficiales ni soporte documentado para vLLM, llama.cpp u Ollama, lo que complica el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liataynat/ZhiTu
- Repositorio de codigo (privado, requiere autorizacion): https://github.com/liataynat/ZhiTu
- Avisos de terceros y licencias de datos: https://huggingface.co/liataynat/ZhiTu/blob/main/THIRD_PARTY_NOTICES.md
- Paquete de evaluacion en chino (mvr15): https://huggingface.co/liataynat/ZhiTu/tree/main/benchmarks/mvr15
- Verificacion de descarga del paquete de evaluacion: https://huggingface.co/liataynat/ZhiTu/blob/main/benchmarks/mvr15/download_verification.json
- Resultados por pregunta en chino: benchmarks/mvr15/results/zh/README.md (dentro del repositorio de Hugging Face)
- Manifiesto de publicacion: metadata/release_manifest.json (dentro del repositorio de Hugging Face)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
