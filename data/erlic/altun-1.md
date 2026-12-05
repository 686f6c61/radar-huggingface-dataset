# erlic/altun-1

## Resumen

ALTUN 1 es un modelo de lenguaje decoder-only de 197 millones de parametros desarrollado por erlic AI, entrenado desde cero (sin pesos preentrenados) sobre un corpus especializado en matematicas y ciencias de la computacion teoricas. Se trata de un prototipo de investigacion cuyo objetivo es explorar hasta donde puede llegar un modelo pequeno entrenado con un dataset curado y de dominio especifico, usando unicamente 2 GPU T4 de Kaggle. El modelo cubre ingles y turco, con aproximadamente un 30% del corpus en turco.

La arquitectura es un transformer decoder-only de 16 capas con d_model 1024, 16 cabezas de atencion y 4 cabezas KV (GQA), activacion SwiGLU con dimension intermedia 2816, RoPE, RMSNorm y embeddings atados. La longitud de contexto es de 1.024 tokens y el vocabulario de 16.384 tokens, construido con un BPE byte-level propio con pre-tokenizacion adaptada a matematicas. El modelo emplea una arquitectura personalizada que no carga con `transformers`; requiere el codigo del repositorio de GitHub del autor.

Es relevante ahora como referencia metodologica: documenta de forma transparente el pipeline completo de entrenamiento (deduplicacion, filtrado de licencias, decontaminacion por 13-gramas), los resultados de evaluacion medidos y las limitaciones reales. No es una herramienta para resolver problemas matematicos de forma fiable: el propio autor advierte que a menudo produce soluciones paso a paso fluidas pero con calculos incorrectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (16 capas, d_model 1024, 16 cabezas / 4 KV con GQA, SwiGLU, RoPE, RMSNorm, embeddings atados) |
| Parametros totales | 197.166.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles y turco |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `config.json`, `tokenizer/`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only clasica con varias decisiones modernas: atencion con grouped-query attention (16 cabezas de consulta y 4 de clave/valor), SwiGLU como activacion en la MLP con dimension intermedia de 2816, normalizacion RMSNorm, codificacion posicional rotatoria (RoPE) y embeddings de entrada/salida atados. El tokenizador es un BPE byte-level propio con 16.384 tokens y pre-tokenizacion orientada a expresiones matematicas. La arquitectura es personalizada y no es compatible con la libreria `transformers`; la inferencia se realiza mediante el codigo del repositorio `erlic-AI/altun`.

El entrenamiento se realizo desde cero sobre aproximadamente 1.940 millones de tokens distribuidos en tres ejecuciones secuenciales, cada una continuando desde los pesos de la anterior. Las fuentes incluyen Mathlib4, Lean 4 core, Metamath set.mm, TheAlgorithms/Python, el libro HoTT, Wikipedia en ingles y turco (categorias de matematicas e informatica), NuminaMath-CoT, MetaMathQA, los conjuntos de entrenamiento de GSM8K y MATH, y problemas paso a paso generados programaticamente y verificables (en ingles y turco, con aproximadamente un 30% en turco). Cada fuente paso por un filtro de licencias (allow-list), eliminacion de duplicados exactos y casi exactos, y decontaminacion por 13-gramas contra los conjuntos de test de GSM8K, MATH y el conjunto de evaluacion propio de ALTUN.

El entrenamiento se ejecuto en 2 GPU T4 con DDP y AMP en FP16, optimizador AdamW, programacion coseno basada en tiempo de reloj (pico de 2.5e-4 en la tercera ejecucion), 131.072 tokens por paso y `torch.compile` activado automaticamente tras medir una aceleracion de 1,39x. La tercera ejecucion realizo 4.291 pasos (562 millones de tokens) a aproximadamente 22.400 tokens/s, sin pasos omitidos, con una perdida de validacion final de 0,645. El autor advierte que las perdidas no son comparables entre ejecuciones porque la mezcla de datos cambio.

## Capacidades

- Generacion de texto y razonamiento paso a paso en el dominio de matematicas y ciencias de la computacion teoricas (aritmetica, teoria de numeros, algebra, calculo, logica, teoria de grafos, combinatoria, complejidad computacional).
- Razonamiento formal basico sobre contenido de Lean 4, Mathlib4 y Metamath.
- Generacion y analisis de codigo sencillo, con enfasis en algoritmos (fuente TheAlgorithms/Python).
- Capacidad multilingue limitada a ingles y turco.
- No soporta tool calling ni function calling (no documentado).
- No soporta capacidades de agente ni razonamiento multi-paso robusto (el propio autor lo desaconseja).
- No dispone de vision, audio ni modo de razonamiento extendido.
- Formato de prompt especifico: `Problem: <pregunta>\nSolution:`.

## Casos de uso

- Investigacion sobre entrenamiento desde cero: sirve como referencia reproducible para estudiar como afectan el tamano del dataset, la mezcla de fuentes y el filtrado de licencias al rendimiento de un modelo pequeno.
- Educacion y docencia: util para mostrar a estudiantes el pipeline completo de un modelo de lenguaje (tokenizacion, entrenamiento, evaluacion, decontaminacion) con codigo abierto y resultados medidos.
- Base para experimentos de ajuste fino: al ser Apache-2.0 y de 197M parametros, se puede adaptar a dominios matematicos acotados o a otros idiomas partiendo de sus pesos.
- Estudio de tokenizadores especializados: su BPE byte-level con pre-tokenizacion matematica es un caso de analisis para investigar el impacto del tokenizador en tareas de calculo.
- Evaluacion comparativa de modelos pequenos: su conjunto de evaluacion propio de 119 preguntas en 13 categorias permite contrastar con otros prototipos del mismo tamano.
- Analisis de errores y alucinacion en razonamiento matematico: sus fallos documentados (calculos incorrectos en soluciones fluidas) lo convierten en un caso de estudio util para investigar modos de fallo.
- Generacion de datos sinteticos controlados en entornos de investigacion donde la correccion no sea critica y se requiera un modelo ligero y de bajo coste.

## Benchmarks y rendimiento

Evaluacion medida con decodificacion greedy y 256 tokens nuevos:

| Benchmark | Resultado | Nota |
|---|---|---|
| Conjunto propio ALTUN (119 preguntas, 13 categorias) | 53,8% (64/119) | En distribucion; conjunto pequeno, alta varianza |
| GSM8K (primeras 200 preguntas de test) | 1,5% (3/200) | Independiente |
| MATH (200 preguntas de test muestreadas) | 5,0% (10/200) | Independiente |
| Conjunto mini en turco (32 preguntas escritas a mano) | 25,0% (8/32) | Conjunto muy pequeno |
| AIME | no ejecutado | Sin datos |
| MiniF2F | no ejecutado | Sin verificador Lean |

Desglose por categoria del conjunto propio ALTUN: Aritmetica 81%, Matematicas formales 83%, Completado de pruebas 80%, Teoria de numeros 67%, Analisis de algoritmos 62%, Algebra lineal 56%, Combinatoria 56%, Complejidad computacional 57%, Algebra 44%, Teoria de grafos 44%, Calculo 33%, Logica matematica 22%, Algoritmos 0%.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en FP16 (pesos de 197M parametros), mas overhead del runtime; inferior a 1 GB en la practica.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; el modelo se entreno en 2 T4, por lo que una sola T4 basta para inferencia.
- Cabe holgadamente en GPU consumer y podria ejecutarse en CPU con latencia aceptable dado su tamano.
- Opciones de despliegue: no es compatible con vLLM, TGI, llama.cpp ni Ollama de forma directa, ya que la arquitectura es personalizada. El unico metodo documentado es el script `python -m inference.run_inference` del repositorio de GitHub.
- Latencia y throughput: no disponibles para inferencia; el entrenamiento alcanzo aproximadamente 22.400 tokens/s en 2 T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| ALTUN 1 | 197M | 1.024 | Matematicas y CS teoricas, desde cero | Apache-2.0 | Arquitectura propia, no carga con `transformers` |
| SmolLM2-135M | 135M | 8.192 | Proposito general | Apache-2.0 | `transformers`, amplio ecosistema |
| Qwen2.5-0.5B | 494M | 32.768 | Proposito general multilingue | Apache-2.0 | `transformers`, vLLM, llama.cpp |
| TinyLlama-1.1B | 1,1B | 2.048 | Proposito general | Apache-2.0 | `transformers`, amplio ecosistema |

No se dispone de resultados de benchmarks comparables entre estos modelos en la informacion proporcionada; las cifras de GSM8K y MATH de ALTUN (1,5% y 5,0%) no son directamente contrastables sin ejecutar los mismos conjuntos sobre las alternativas.

## Limitaciones y advertencias

- El propio autor lo describe como un prototipo de investigacion, no como un resolvedor matematico fiable; produce con frecuencia soluciones fluidas con calculos incorrectos.
- Riesgo elevado de alucinacion en pruebas y demostraciones formales; no emite ninguna afirmacion sobre problemas abiertos (por ejemplo, P vs NP).
- Contexto muy limitado (1.024 tokens) que restringe conversaciones multi-turno y problemas largos.
- Solo soporta ingles y turco; debil en problemas verbales, matematicas de competicion y en turco.
- Sin ajuste fino de seguridad; no se ha alineado con RLHF ni DPO.
- Entrenado con un volumen de datos pequeno en comparacion con los LLM modernos (aproximadamente 1,94B tokens).
- La licencia es Apache-2.0, pero los datos de entrenamiento incluyen material CC-BY-SA (Wikipedia, libro HoTT) y QA generado por maquina; la situacion legal sobre si los pesos entrenados con texto share-alike son obras derivadas no esta resuelta. El autor remite al fichero NOTICE y aclara que no es asesoramiento legal.
- La arquitectura personalizada impide usar herramientas estandar del ecosistema (`transformers`, vLLM, llama.cpp), lo que limita su integracion en produccion.
- La evaluacion en el conjunto propio es en distribucion y con alta varianza; los resultados no deben extrapolarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erlic/altun-1
- Repositorio de codigo, pipeline y evaluacion: https://github.com/erlic-AI/altun
- Fichero NOTICE con licencias de datos: https://github.com/erlic-AI/ALTUN-1/blob/main/NOTICE
- Resumen de evaluacion: `results/evaluation_summary.md` (dentro del repositorio)
