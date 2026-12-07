# liataynat/ZhiTu-All

## Resumen
ZhiTu-All (知图) es un modelo multimodal image-text-to-text obtenido por fine-tuning supervisado (SFT) del modelo base Qwen/Qwen3.5-4B-Base. Lo desarrolla el autor independiente liataynat y su objetivo declarado es reforzar el razonamiento visual en chino mediante un conjunto de entrenamiento de chain-of-thought (CoT) traducido al chino: 527.809 muestras de razonamiento imagen-texto procedentes de datasets públicos multiorigen, con las preguntas, respuestas y razonamientos existentes vertidos al chino. El resultado es un modelo de aproximadamente 5.175 millones de parametros (5,17 B) que mantiene la torre visual y el projector congelados y aplica SFT sobre todos los parametros del lenguaje.

La relevancia del modelo es doble. Por un lado, demuestra un caso de adaptacion linguistica completa de un modelo multimodal pequeno (4B) a un idioma distinto del de su entrenamiento original, sin RL y con un presupuesto de computo modesto (2 epocas, LR 1e-5, batch global 32, contexto de 32K). Por otro, publica un paquete de evaluacion chino congelado de 15 benchmarks (22.964 registros de puntuacion y 16.153 imagenes originales) que permite reproducir sus resultados, algo poco habitual en fine-tunes independientes.

El modelo se distribuye bajo licencia Apache-2.0 heredada del modelo base, con la salvedad de que esa licencia no cubre los datos ni las imagenes de origen. El repositorio ocupa 123,4 GB e incluye pesos, datos de entrenamiento y el paquete de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5): torre visual + projector + modelo de lenguaje; fine-tuning SFT sobre el LM |
| Parametros totales | 5.174.964.736 (5,17 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.000 tokens (contexto de entrenamiento declarado) |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos en safetensors bfloat16; no se listan GGUF ni cuantizaciones) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 (pesos; no cubre datos ni imagenes de origen) |
| Formato de pesos | safetensors (libreria transformers, clase Qwen3_5ForConditionalGeneration) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-4B-Base, una arquitectura multimodal con torre visual, projector y un modelo de lenguaje subyacente. Durante el fine-tuning se congelaron la torre visual y el projector, y se aplico SFT sobre la totalidad de los parametros del lenguaje. No se realizo RL ni DPO: el unico mecanismo de alineacion es la supervision sobre el corpus CoT. El entrenamiento uso 2 epocas, learning rate 1e-5, batch global de 32 y contexto de 32K tokens.

El dataset de entrenamiento, denominado zh528k, contiene 527.809 muestras de razonamiento imagen-texto. Se construyo con un pipeline propio que toma muestras de datasets publicos, traduce preguntas, respuestas y razonamientos al chino, conserva la imagen original y el ID de muestra, y aplica comprobaciones de formato e integridad con reintentos sobre muestras anomalas. Cada registro conserva el nivel de profesor, el hash de imagen y la posicion de origen en Parquet. El autor advierte que no se reviso semanticamente cada CoT de forma individual. Los datos se publican en `data/zh528k/train.jsonl.gz` y el manifiesto de entrega en `metadata/release_manifest.json`.

## Capacidades
- Generacion de texto y razonamiento multimodal: respuestas a preguntas sobre imagenes con cadenas de razonamiento explicitas (CoT) en chino e ingles.
- Razonamiento matematico visual: resolucion de problemas de matematicas sobre figuras y diagramas (evaluado en MathVista y MathVerse).
- Razonamiento cientifico: preguntas de ciencia con soporte visual (ScienceQA).
- Comprension de graficos y documentos: lectura de chart y figuras (ChartQA, CharXiv reasoning).
- Razonamiento logico y espacial: tareas de logica visual y conteo (LogicVista, VisuLogic, CountBenchQA).
- Interaccion con entornos de escritorio: el benchmark OSWorld-G sugiere capacidad de razonamiento orientado a tareas de agente sobre interfaz grafica.
- Capacidades multilingues limitadas a chino e ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible como funcionalidad documentada; el modelo se entrena con CoT pero no se describe una etiqueta de control de razonamiento.

## Casos de uso
- Asistencia en tareas de escritorio y automatizacion de GUI: el salto de +20,92 pp en OSWorld-G (ingles) y +18,62 pp (chino) respecto al base indica que el modelo puede interpretar capturas de pantalla y razonar sobre acciones en interfaces, util para agentes de automatizacion de flujos ofimaticos.
- Tutoria educativa en chino: con un corpus CoT de 527.809 muestras y mejoras de +2,13 pp en ScienceQA y +6,10 pp en MathVista (chino), es adecuado para explicar paso a paso problemas de ciencia y matematicas a partir de fotografias de ejercicios.
- Analisis de graficos y documentos financieros: ChartQA sube +0,84 pp y CharXiv reasoning +7,20 pp en chino, lo que permite extraer y razonar sobre series y ejes en informes escaneados.
- Verificacion de razonamiento logico en imagenes: la mejora de +11,30 pp en VisuLogic (chino) lo hace util en tareas de validacion de puzzles, tests de aptitud y evaluacion cognitiva asistida por imagen.
- Preprocesado multimodal para pipelines de datos: al conservar hash de imagen y trazabilidad de origen, el modelo y su dataset sirven para generar descripciones y razonamientos etiquetados en chino sobre grandes volumenes de imagenes.
- Investigacion en adaptacion linguistica de modelos multimodales: el paquete de benchmarks congelado (15 tareas, 22.964 registros) permite reproducir la evaluacion y comparar estrategias de SFT frente al base sin reentrenar.
- Atencion al cliente con soporte de imagenes en chino: con contexto de 32K tokens puede mantener conversaciones multi-turno que incluyan capturas de producto o errores, aunque el soporte de tool calling no esta documentado.

## Benchmarks y rendimiento
Resultados publicados por el autor sobre 15 benchmarks, comparando el modelo base y ZhiTu con prompts en ingles y en chino (mismo modelo SFT en las cuatro columnas; Δ en puntos porcentuales):

| Benchmark | Base EN | ZhiTu EN (Δ) | Base ZH | ZhiTu ZH (Δ) |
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
| Media 6 escenarios reales | 75,67 | 78,52 (+2,85) | 74,57 | 77,24 (+2,68) |
| Media 9 analiticos | 58,96 | 63,50 (+4,54) | 58,50 | 63,21 (+4,70) |
| Media 15 total | 65,64 | 69,51 (+3,86) | 64,93 | 68,82 (+3,89) |

El autor indica que OSWorld-G se evaluo con respuesta original, pensamiento abierto, prompt nativo y puntuacion geometrica; los otros 14 usan el juicio de respuesta final de Compass CV_PROMPT, y MMBench V1.1 usa exactitud por linea. La mejora global en chino es de aproximadamente +6,00 % relativo y +3,89 pp absolutos. Se observan retrocesos moderados en CV-Bench-2D, CV-Bench-3D y MMBench V1.1.

## Requisitos de hardware
- VRAM estimada para inferencia: con 5,17 B parametros, en bfloat16 se necesitan en torno a 10-11 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto de 32K la cache KV crece de forma apreciable.
- Cuantizaciones: el repositorio no publica GGUF ni versiones cuantizadas; no disponible un calculo oficial de VRAM por cuantizacion.
- GPU recomendadas: A100 40/80 GB, H100 y L40S para despliegue con contexto largo; RTX 4090 (24 GB) y RTX A6000 (48 GB) son viables para inferencia en bfloat16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y previsiblemente en RTX 4080 (16 GB) con contexto reducido; no se documenta soporte para GPUs de 8 GB.
- Opciones de despliegue: transformers con `Qwen3_5ForConditionalGeneration`, `AutoProcessor` y `attn_implementation="sdpa"`; vLLM, TGI, llama.cpp y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZhiTu-All | 5,17 B | 32K | Multimodal CoT en chino via SFT | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | ~4 B | no disponible | Base multimodal original | Apache-2.0 (heredada) | Hugging Face |
| Alternativas multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos publicados es frente a su propio modelo base: ZhiTu mejora la media de 15 benchmarks en +3,86 pp (prompt ingles) y +3,89 pp (prompt chino), con un retroceso de 1,04-1,58 pp en CV-Bench-2D/3D y de 0,53-1,15 pp en MMBench V1.1. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- El entrenamiento es exclusivamente SFT sobre CoT traducidos automaticamente; el autor reconoce que no se reviso semanticamente cada cadena de razonamiento, lo que puede propagar errores de traduccion o de razonamiento del profesor.
- Riesgo de alucinacion en tareas de razonamiento visual complejo: los resultados en VisuLogic (25,70-26,80) y SFE (17,11-18,80) siguen siendo bajos en terminos absolutos.
- Retroceso respecto al base en tareas de percepcion visual general: CV-Bench-2D, CV-Bench-3D y MMBench V1.1 empeoran entre 0,5 y 1,6 pp.
- Cobertura linguistica limitada a chino e ingles; no se documenta soporte de otros idiomas.
- La licencia Apache-2.0 cubre los pesos, pero no los datos de entrenamiento ni las imagenes de origen, que conservan sus terminos (ver THIRD_PARTY_NOTICES.md). El uso comercial de los pesos es posible, pero la redistribucion de datos requiere revisar cada fuente.
- El codigo de entrenamiento y evaluacion esta en el repositorio GitHub liataynat/ZhiTu, que segun la model card sigue siendo privado y requiere autorizacion de acceso, lo que limita la reproducibilidad independiente.
- El paquete de benchmarks se distribuye congelado con prompts en chino, pero las referencias y preguntas del juez de Compass se mantienen en ingles original; hay que respetar ese formato para reproducir las cifras.
- El repositorio pesa 123,4 GB e incluye datos e imagenes; la descarga completa no es necesaria para inferencia, pero el autor advierte que el archivo de datos historicos no esta completamente entregado.
- No se documenta soporte de tool calling ni de modo thinking controlable, lo que limita su uso en pipelines de agentes que dependan de function calling.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/liataynat/ZhiTu-All
- Codigo y README de entrenamiento/evaluacion: https://github.com/liataynat/ZhiTu
- Avisos de terceros y licencias de datos: https://huggingface.co/liataynat/ZhiTu-All/blob/main/THIRD_PARTY_NOTICES.md
- Paquete de benchmarks chino: https://huggingface.co/liataynat/ZhiTu-All/tree/main/benchmarks/mvr15
- Registro de verificacion de descarga: https://huggingface.co/liataynat/ZhiTu-All/blob/main/benchmarks/mvr15/download_verification.json
- Resultados por pregunta en chino: benchmarks/mvr15/results/zh/README.md (dentro del repositorio del modelo)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
