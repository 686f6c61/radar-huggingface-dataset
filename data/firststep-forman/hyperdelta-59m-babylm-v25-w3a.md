# firstStep-forMan/HyperDelta-59M-BabyLM-v25-w3A

## Resumen

HyperDelta-59M-BabyLM-v25-w3A es un modelo de lenguaje causal de 59,44 millones de parametros (40,56 M no pertenecientes a embeddings) desarrollado por el usuario firstStep-forMan y orientado explicitamente al reto BabyLM Challenge 2026 en la categoria Strict-Small. Implementa una arquitectura hibrida que combina atencion local deslizante con RoPE y un mecanismo paralelo Gated DeltaNet con estado de streaming constante, de modo que el coste computacional crece de forma estrictamente lineal con la longitud de la secuencia y el estado recurrente es O(1) independientemente de N.

El modelo se entrena exclusivamente con el corpus oficial BabyLM 2026 Strict-Small de 10 millones de palabras, sin datos sinteticos, sin datos externos, sin modelos maestro y sin tokens de cadena de razonamiento. Utiliza un tokenizador Unigram de 32.768 entradas y una profundidad recurrente latente de pensamiento T_train en [1..3], con T_eval = 3, sobre una ventana de secuencia de 1024 tokens. La relevancia actual radica en su enfoque de eficiencia estructural (contexto largo con estado constante) combinado con un presupuesto de entrenamiento auditado que respeta estrictamente el limite de 100 millones de palabras del desafio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal recurrente latente hibrido: atencion local deslizante con RoPE (W=512, 3 cabezas) + Gated DeltaNet paralelo (H-DeltaScan, 3 cabezas); 1 capa Prelude, 8 capas Core y 1 capa Coda |
| Parametros totales | 59,44 M (40,56 M no pertenecientes a embeddings) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 1024 tokens de secuencia de entrenamiento; ventana local de 512 tokens; estado de streaming constante O(1) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code) |

Otros detalles de configuracion: dimension del modelo d = 576, 6 cabezas con d_h = 96, K = 1 stream y profundidad recurrente latente T_eval = 3.

## Arquitectura y entrenamiento

HyperDelta-RT v2.5 es un transformer causal 100 % de izquierda a derecha con computo O(N) y estado recurrente O(1). Cada bloque combina atencion local hibrida con ventana deslizante de 512 posiciones y RoPE (3 cabezas) con un modulo Gated DeltaNet paralelo denominado H-DeltaScan (3 cabezas), que mantiene un estado de streaming de tamano constante al margen de la longitud de la secuencia. La red se organiza en 10 capas unicas: una capa Prelude, un nucleo de 8 capas Core repetido con recursion latente de profundidad T (entre 1 y 3 durante el entrenamiento, 3 en evaluacion) y una capa Coda. La dimension oculta es 576 con 6 cabezas de 96 dimensiones cada una.

El entrenamiento se realizo exclusivamente sobre los seis ficheros oficiales train_10M del corpus BabyLM 2026 Strict-Small, con un total de 99.834.757 palabras expuestas (por debajo del limite de 100.000.000), una exposicion maxima de 9,987x por fichero, bloques de seq_len + 1 = 1025 tokens, hard_max_epochs = 10 y sin fuga de datos de desarrollo. No se emplearon datos sinteticos, datos externos, modelos maestro ni tokens de cadena de razonamiento. Se optimizo con AdaMuon + AdamW, decaimiento coseno WSD, EMA y SWA. El tokenizador es un Unigram de 32.768 entradas entrenado unicamente sobre los archivos train_10M, con 0 tokens UNK, BOS automatico `<|bos|>`, separador de pares `<|bos|> $A <|eos|> $B`, preservacion de saltos de linea y alineacion de prefijos para tareas de lectura.

## Capacidades

- Generacion de texto causal en ingles con contexto de hasta 1024 tokens.
- Procesamiento de secuencias largas con coste lineal O(N) y estado de streaming constante, adecuado para inferencia en streaming.
- Razonamiento latente recurrente mediante profundidad T_eval = 3 (pensamiento iterativo sin tokens de cadena de razonamiento).
- Evaluacion en tareas linguisticas de bajo presupuesto: juicios de gramaticalidad (BLiMP), conocimiento de entidades (EWoK), seguimiento de entidades, razonamiento composicional (COMPS) y sentido comun (GlobalPIQA).
- Clasificacion y comprension de lenguaje natural mediante (Super)GLUE en 7 tareas.
- Modelado de lectura humana (Reading): prediccion de tiempos de fijacion ocular y de tiempos de lectura por region.
- Codigo y tool calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles.

## Casos de uso

- Investigacion academica en adquisicion del lenguaje: el modelo sirve como referencia reproducible para experimentar con el presupuesto Strict-Small de BabyLM (10 M de palabras) y comparar arquitecturas hibridas frente a transformers estandar.
- Evaluacion de arquitecturas lineales y recurrentes: permite medir si un diseno hibrido atencion-local + DeltaNet iguala a transformers de atencion completa en tareas BLiMP, EWoK y COMPS con el mismo presupuesto de datos.
- Inferencia en streaming de bajo consumo: gracias al estado O(1) independiente de N, puede desplegarse en entornos donde la memoria disponible es fija y se procesan flujos de texto continuos, como registros de sensores o diarios de eventos.
- Estudio de lectura humana (Reading): la alineacion del tokenizador con prefijos y la preservacion de saltos de linea permiten alimentar el modelo a simulaciones de fijacion ocular y tiempos de lectura por palabra.
- Base para fine-tuning ligero en tareas de clasificacion en ingles: con 59,44 M de parametros y licencia Apache 2.0, se puede adaptar a clasificacion de texto, analisis de sentimiento o deteccion de entidades con recursos modestos.
- Ensenanza de arquitecturas eficientes: el codigo de la arquitectura (H-DeltaScan, recursion latente) sirve como material didactico para cursos de modelos secuenciales y eficiencia computacional.
- Analisis de sesgos y comportamiento linguistico en modelos pequenos: el modelo permite cuantificar que fenomenos gramaticales y de sentido comun puede capturar un LM entrenado con 10 M de palabras.

## Benchmarks y rendimiento

Resultados verificados en babyLM-eval/strict (BabyLM 2026 Strict-Small):

| Benchmark | Resultado |
|---|---|
| NLP Average (7 tareas) | 53,23 |
| BLiMP | 75,83 |
| BLiMP Supplement | 65,65 |
| EWoK | 53,19 |
| Entity Tracking (Filtered) | 15,73 |
| COMPS | 54,22 |
| GlobalPIQA | 39,08 |
| (Super)GLUE (7/7) | 68,90 |
| MNLI | 60,74 |
| RTE | 65,47 |
| MRPC | 85,23 |
| QQP | 71,64 |
| BoolQ | 68,38 |
| WSC | 65,38 |
| MultiRC | 65,43 |
| Reading (Human-like) | 4,40 (Eye-tracking 5,6; SPR 3,2) |

No se proporcionan resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32, 59,44 M de parametros): aproximadamente 0,24 GB de pesos mas el estado de streaming y activaciones; el modelo es utilizable en practicamente cualquier GPU.
- En bf16/fp16 la huella de pesos es de aproximadamente 0,12 GB, coherente con el tamano del repositorio de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; tambien funciona en CPU. GPU de datacenter (A100, H100) no son necesarias, aunque pueden utilizarse para batched inference o entrenamiento.
- Cabe en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, incluso GPUs integradas con memoria compartida.
- Opciones de despliegue: transformers con trust_remote_code; otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan confirmadas en la informacion disponible y requeririan soporte especifico para la arquitectura custom_code.
- Latencia y throughput: no disponibles en la informacion proporcionada; el diseno O(N)/O(1) sugiere escalabilidad lineal con la longitud de la secuencia y memoria constante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Datos de rendimiento disponibles |
|---|---|---|---|---|---|
| HyperDelta-59M-BabyLM-v25-w3A | 59,44 M | 1024 tokens (ventana local 512) | Hibrido atencion local + DeltaNet, estado O(1) | Apache 2.0 | Si (BabyLM strict) |
| Alternativas BabyLM Strict-Small | No disponible | No disponible | No disponible | No disponible | No disponible |
| Otros modelos pequenos de 50-100 M de parametros (p. ej. GPT-2 small) | 124 M (GPT-2 small) | 1024 | Transformer de atencion completa | MIT (GPT-2) | No disponible en la informacion proporcionada |

No se dispone de datos comparativos de modelos de la misma categoria en la informacion proporcionada; se recomienda contrastar los resultados con la tabla oficial del BabyLM Challenge 2026 para la categoria Strict-Small.

## Limitaciones y advertencias

- Entrenado exclusivamente en 10 M de palabras en ingles: el conocimiento del mundo, el vocabulario y las capacidades factuales son muy limitados; no es apto para tareas de conocimiento abierto.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Ventana de contexto de 1024 tokens de entrenamiento; el estado O(1) no implica necesariamente una calidad equivalente a la de modelos con contexto extendido entrenado especificamente.
- Requiere trust_remote_code: existe riesgo de ejecutar codigo personalizado al cargar el modelo; conviene revisar el codigo de la arquitectura antes de desplegarlo.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene revisar las condiciones del corpus BabyLM (uso de investigacion) y de las licencias asociadas a los datos de evaluacion.
- Riesgo de alucinacion: al ser un modelo pequeno con 10 M de palabras, cualquier generacion de contenido factual debe considerarse no fiable.
- Rendimiento bajo en seguimiento de entidades (Entity Tracking Filtered 15,73) y en GlobalPIQA (39,08), lo que indica limitaciones en razonamiento de sentido comun y mantencion de estado a lo largo del tiempo.
- No se han publicado cuantizaciones ni formatos GGUF; la conversión a otros formatos no esta documentada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta (creado y actualizado el 2026-12-30), por lo que no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/firstStep-forMan/HyperDelta-59M-BabyLM-v25-w3A
- BabyLM Challenge: no se proporciona enlace en la informacion disponible.
- Paper arquitectonico (Gated DeltaNet / H-DeltaScan): no se proporciona enlace en la informacion disponible.
- Repositorio babylm-eval/strict: no se proporciona enlace en la informacion disponible.
