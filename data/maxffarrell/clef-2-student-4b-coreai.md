# maxffarrell/clef-2-student-4b-coreai

## Resumen

Clef 2 student 4B Core AI es un modelo experimental de destilacion de conocimiento tipo head-only, publicado por el usuario maxffarrell. Se construye sobre el backbone congelado de Qwen/Qwen3.5-4B, que procesa cada pregunta de forma independiente, y anade una cabeza clasificadora lineal entrenada que mapea el estado oculto final a probabilidades sobre opciones de respuesta multiple. No genera texto: produce directamente puntuaciones por opcion.

El modelo se destila a partir de un profesor local denominado Clef 2 LUT4 (conversion cuantizada de Cloudflare/clef-2), que aporta objetivos suaves (soft targets) para entrenar la cabeza. El paquete Core AI aplica cuantizacion asimetrica de 6 bits con cinco actualizaciones de minimos cuadrados por grupo de 64 pesos, mas offset y escala en FP16, con un coste nominal de 6,5 bits por valor cuantizado. El repositorio ocupa 3,7 GB en disco y esta pensado para ejecutarse en Apple Silicon mediante un helper en C++ y orquestacion en Python.

Su relevancia es acotada: se trata de una prueba de concepto de destilacion y despliegue cuantizado para decisiones de opcion multiple en local, no de un modelo de proposito general. El propio autor advierte que el benchmark es estrecho y no permite inferir fiabilidad en dominio abierto ni preparacion para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con backbone congelado Qwen3.5-4B mas cabeza clasificadora lineal entrenada; bloques de vision transformer para imagenes |
| Parametros totales | No disponible (modelo base de 4B; la cabeza lineal anadida no se cuantifica en numero) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 192 tokens codificados por pregunta, incluyendo estado, imagen y plantilla; hasta 256 parches de vision |
| Tipos de cuantizacion | 6 bits asimetrica con 5 actualizaciones de minimos cuadrados por grupo de 64 pesos, offset y escala FP16 (6,5 bits nominales por valor); tensores pequenos en precision original; cabeza en float32 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Paquete Core AI con pesos cuantizados y helper C++ (quant.cpp); existe tambien un paquete PyTorch en maxffarrell/clef-2-student-4b |

## Arquitectura y entrenamiento

El modelo sigue un esquema de destilacion head-only: el backbone Qwen3.5-4B permanece congelado y procesa cada pregunta por separado, sin inferencia conjunta de esquema como hace Clef 2. Sobre el estado oculto final se entrena una cabeza lineal que emite probabilidades por opcion. El profesor es la conversion cuantizada Clef 2 LUT4 de Cloudflare/clef-2, con enrutamiento de expertos MLX en los registros de evaluacion; el autor aclara que es distinto del modelo BF16 original.

El paquete Core AI implementa cuantizacion asimetrica de 6 bits con cinco actualizaciones de minimos cuadrados por grupo de 64 pesos, mas offset y escala en FP16, lo que da un coste nominal de 6,5 bits por valor cuantizado. Los tensores pequenos se mantienen en precision de origen y la cabeza entrenada en float32. El helper C++ descomprime pesos capa a capa; Core AI ejecuta ambos tipos de bloque decoder, los bloques de vision transformer y la cabeza de decision. Python y PyTorch se encargan del preprocesado, embeddings, proyeccion y fusion de imagen, informacion posicional y orquestacion. El modulo MTP de solo generacion se omite y no se incluye un runner Swift independiente. El entrenamiento cubrio entre 2 y 5 opciones por pregunta; mas opciones no estan validadas.

## Capacidades

- Clasificacion de opcion multiple sobre preguntas con estado y opciones, devolviendo probabilidades por opcion e identificadores de opcion.
- Tres tipos de pregunta: `noul` para si/no, `choice` con diccionario de descripciones de opciones y `score` con lista ordenada de descripciones.
- Procesamiento multimodal limitado: acepta una imagen PIL por pregunta (hasta 256 parches de vision), pensada para imagenes pequenas como 256x256.
- Hasta 16 preguntas por ejecucion, con 2 a 16 opciones cada una y hasta 192 tokens codificados por pregunta.
- No soporta generacion de texto, video ni herramientas (tool calling).
- No soporta agentes ni razonamiento multi-paso; cada pregunta tiene su propio contexto de avance.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion automatizada de cuestionarios de opcion multiple: el modelo recibe un estado y un conjunto de opciones y devuelve probabilidades por opcion, adecuado para corregir o puntuar preguntas cerradas sin generar texto.
- Clasificacion de respuestas si/no en formularios: con el tipo `noul`, puede usarse para decidir entre dos alternativas en encuestas o validaciones binarias.
- Puntuacion ordenada de alternativas: con el tipo `score`, permite ordenar descripciones candidatas, util en tareas de ranking simple.
- Prototipado local en Apple Silicon: el paquete Core AI y el helper C++ permiten ejecutar inferencia en un Mac con Apple Silicon (probado en M4 Max de 64 GB), util para experimentos de destilacion y cuantizacion sin GPU dedicada.
- Investigacion sobre destilacion head-only: sirve como referencia reproducible para comparar un backbone congelado frente a una cabeza entrenada y frente a un profesor cuantizado.
- Clasificacion de preguntas con imagen simple: acepta una imagen por pregunta para tareas de formas o colores basicos, aunque el propio autor indica que las preguntas de imagen solo probaron formas coloreadas sencillas.
- Benchmarking de cuantizacion: el script `benchmark.py` compara 96 predicciones frente a probabilidades guardadas y mide latencia, util para validar portabilidad de resultados numericos entre plataformas.

## Benchmarks y rendimiento

Resultados en un conjunto retenido de 8 registros sinteticos con 96 preguntas (registros agrupados, por lo que no equivalen a 96 ejemplos independientes):

| Modelo | Aciertos sobre gold | Acuerdo con profesor | KL media frente a profesor | Log loss sobre gold | Mediana de segundos por registro de 12 preguntas |
|---|---:|---:|---:|---:|---:|
| Profesor | 95/96 | 96/96 | 0.0000 | 0.0507 | 18.7 |
| Backbone | 86/96 | 87/96 | 0.1341 | 0.1724 | — |
| Student | 91/96 | 92/96 | 0.0803 | 0.1080 | 4.0 |
| Core AI | 93/96 | 92/96 | 0.0856 | 0.1028 | 3.20 |

En las 24 preguntas de comparacion y aritmetica, el backbone sin entrenar acerto 15, el student en PyTorch 20 y el student Core AI 22. Las 24 preguntas de imagen fueron acertadas por ambos formatos de student, pero solo probaban formas coloreadas simples. El autor advierte que las dos respuestas correctas adicionales de Core AI no establecen una ventaja general de la cuantizacion.

El student original y el de Core AI coincidieron en 94/96 respuestas principales, con un cambio absoluto maximo de probabilidad por opcion de 0.2364. La mediana de latencia por registro de 12 preguntas bajo de 35.84 segundos con el runner original a 3.20 segundos con cache de pesos; la primera peticion tardo 14.17 segundos tras construir el runner. El pico de memoria residente alcanzo 25.75 GB entre registros de texto e imagen. KL y log loss usan logaritmos naturales.

## Requisitos de hardware

- Tamano en disco del repositorio: 3.7 GB (3.72 GB segun el autor).
- Memoria residente pico observada: 25.75 GB en registros de texto e imagen, con cache de pesos activada.
- Probado en Apple M4 Max con 64 GB, macOS 27.3, Python 3.12 y Xcode 27 command line tools.
- No se indica soporte para GPU NVIDIA ni requisitos de VRAM para CUDA; el paquete Core AI esta orientado a Apple Silicon.
- Opcion de reducir memoria: `Core(cache_weights=False)` o `python core.py --no-cache`, que libera pesos de bloque entre capas.
- Despliegue: paquete Core AI con helper C++ (`quant.cpp` compilado como `quant.dylib`) y orquestacion Python; existe un paquete PyTorch alternativo en maxffarrell/clef-2-student-4b. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 3.20 segundos por registro de 12 preguntas en M4 Max con cache; primera peticion 14.17 segundos. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el benchmark del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef 2 student 4B Core AI | Backbone 4B mas cabeza lineal | 192 tokens por pregunta | 93/96 aciertos gold, 92/96 acuerdo con profesor | apache-2.0 | Hugging Face, paquete Core AI y PyTorch |
| Clef 2 student 4B (PyTorch) | Backbone 4B mas cabeza lineal | 192 tokens por pregunta | 91/96 aciertos gold, 92/96 acuerdo con profesor | apache-2.0 | Hugging Face |
| Profesor Clef 2 LUT4 | No disponible | No disponible | 95/96 aciertos gold, 96/96 acuerdo | No disponible en la informacion | Hugging Face (maxffarrell/clef-2-coreai-lut4) |
| Backbone Qwen3.5-4B sin entrenar | 4B | No disponible | 86/96 aciertos gold, 87/96 acuerdo | No disponible en la informacion | Hugging Face (Qwen/Qwen3.5-4B) |

La comparativa se limita a las variantes del mismo experimento; no se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el autor indica explicitamente que no debe inferirse fiabilidad en dominio abierto, calibracion ni preparacion para produccion.
- Benchmark estrecho: 8 registros sinteticos con 96 preguntas agrupadas, con nombres, valores, temas, categorias de objeto o paletas distintos de entrenamiento pero plantillas de tarea compartidas.
- No genera texto: solo clasifica opciones; no sirve para generacion, razonamiento abierto ni conversacion.
- Sin soporte de video ni herramientas; sin soporte de agentes ni razonamiento multi-paso.
- Limites de entrada: hasta 16 preguntas, 2 a 16 opciones, 192 tokens codificados por pregunta y 256 parches de vision; imagenes pequenas como 256x256.
- Entrenamiento solo con 2 a 5 opciones; mas opciones no estan validadas.
- Cada pregunta tiene su propio contexto de avance, a diferencia de la inferencia conjunta de esquema de Clef 2.
- Resultados de punto flotante pueden variar entre plataformas.
- Idiomas soportados no disponibles; no se documenta cobertura multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica de forma directa al no generar texto, pero la calibracion de probabilidades no esta validada.
- Restricciones de licencia: apache-2.0, sin restricciones comerciales adicionales indicadas en la informacion disponible.
- Dependencia de Apple Silicon y de compilar el helper C++ (`quant.cpp`) para el paquete Core AI; no se incluye runner Swift independiente.
- El modulo MTP de solo generacion se omite en el paquete Core AI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxffarrell/clef-2-student-4b-coreai
- Paquete PyTorch: https://huggingface.co/maxffarrell/clef-2-student-4b
- Profesor Clef 2 LUT4: https://huggingface.co/maxffarrell/clef-2-coreai-lut4
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Cloudflare/clef-2: https://huggingface.co/Cloudflare/clef-2
- Script de verificacion: https://huggingface.co/maxffarrell/clef-2-student-4b-coreai/blob/main/benchmark.py
- Resultados de evaluacion: https://huggingface.co/maxffarrell/clef-2-student-4b-coreai/blob/main/evaluation/results.json
- Resultados del runner original: https://huggingface.co/maxffarrell/clef-2-student-4b-coreai/blob/60311210c7d0b03c3d0440436b4b982a75ed6cb4/evaluation/results.json
- Referencia de destilacion de conocimiento: https://arxiv.org/abs/1503.02531
