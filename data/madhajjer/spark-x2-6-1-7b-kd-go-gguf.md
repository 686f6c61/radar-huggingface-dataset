# madhajjer/Spark-X2.6-1.7B-KD-Go-GGUF

## Resumen

Spark-X2.6-1.7B-KD-Go-GGUF es una cuantización Q8_0 en formato GGUF de un estudiante de 1.7B parámetros destilado por conocimiento (top-32 logits más masa de probabilidad de cola) a partir del modelo maestro XHToken/Spark-X2.6-4B. Lo publica el usuario madhajjer sobre el modelo base XHToken/Spark-X2.6-1.7B, y está orientado específicamente a bucles de verificación de código Go en local sobre GPU consumer antigua (NVIDIA GeForce GTX 1050 con 4 GB de VRAM, arquitectura Pascal).

El problema que resuelve es la dificultad de ejecutar modelos de generación de código útiles en hardware muy limitado: mediante destilación con LoRA (rank 8, alpha 16) sobre 175 prompts de entrenamiento y 20 de validación en Go, el estudiante eleva la tasa de acierto final en el benchmark `verify-loop` `fast18` de 15/18 (Q8_0 original) a 18/18, reduciendo el tiempo de pared de la suite en un 27,3 %. Es relevante ahora porque demuestra que un modelo de 1.7B cuantizado en Q8_0 puede caber en 4 GB de VRAM con decodificación especulativa (DSpark-Q4_1) y mantener 68,6 tokens/s en decodificación de un solo slot.

El repositorio ocupa 1,8 GB e incluye el GGUF Q8_0, su checksum SHA256, un informe JSON de destilación y la plantilla de chat `sharp-spark-chat-template.jinja`. El modelo está entrenado únicamente en inglés y su licencia es Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Spark-X2.6-1.7B; arquitectura interna detallada no disponible) |
| Parametros totales | 1.7B (según nombre del modelo base; recuento no verificado en este repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens en la configuración de servicio documentada (KV cache q8_0); longitud de contexto nativa del modelo base no disponible |
| Tipos de cuantizacion | Q8_0 (publicado en este repo); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 intermedio antes de cuantizar |

## Arquitectura y entrenamiento

El modelo parte del estudiante XHToken/Spark-X2.6-1.7B y se afina mediante destilación de conocimiento por logits con top-32 más masa de probabilidad de cola por token de respuesta, usando como maestro a XHToken/Spark-X2.6-4B. El ajuste se hace con LoRA de rango 8 y alpha 16, tasa de aprendizaje 2e-4, 3 épocas, acumulación de gradiente 8 y semilla 42, con una pérdida combinada `0.7 * KL + 0.3 * CE` aplicada solo a los tokens del asistente. Los datos son 175 prompts de entrenamiento de implementación en Go (147 objetivos) y 20 prompts de validación (17 objetivos), con comprobación de fuga frente a Full-104 (sin solapamiento de objetivos ni de nombres de función, Jaccard máximo de 5-gramas de 0,0028), formateados con `sharp-spark-chat-template.jinja` y con `enable_thinking=False`.

La validación muestra una caída de la entropía cruzada de validación de 0,2566 a 0,1915 (mejor época, la 2). El resultado se fusiona a BF16 y se cuantiza a Q8_0 con las herramientas de upstream ggml-org/llama.cpp (`convert_hf_to_gguf.py` y `llama-quantize Q8_0`). Como innovación técnica destacable, la evaluación en GTX 1050 emplea decodificación especulativa con un borrador DSpark-Q4_1 (`--spec-type draft-dspark`, `--spec-draft-n-max 2`), logrando una tasa de aceptación del 58,7 % y 68,6 tokens/s de decodificación por slot sin pérdida de tasa de acierto.

## Capacidades

- Generación de texto en inglés orientada a código Go, en particular implementación de funciones y corrección guiada por verificación externa.
- Razonamiento y cumplimiento de objetivos en modo de un solo turno (`enable_thinking=False`), con plantilla de chat concisa (`sharp-spark-chat-template.jinja`).
- Integración en bucles de verificación (`verify-loop`) donde el modelo genera código y una herramienta externa compila y prueba los resultados.
- No se documenta soporte de tool calling ni de function calling nativo.
- No se documenta soporte de agentes multi-turno ni de resumen de compactación; el propio autor señala que no está entrenado para trayectorias agenticas con herramientas.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Bucles de verificación de Go en hardware muy limitado: con 16.384 tokens de contexto configurados y Q8_0 en 4 GB de VRAM, se puede ejecutar un ciclo generar-compilar-probar en una GTX 1050 con `llama-server`, usando un verificador externo para cerrar el bucle; el modelo fue entrenado exactamente para este escenario y alcanza 18/18 en `fast18`.
- Generación de implementaciones de funciones Go en un IDE o pipeline local: el modelo recibe un enunciado de función Go y produce la implementación en un solo turno; su tasa de acierto en `fast18` (18/18) y su velocidad (68,6 tokens/s) lo hacen viable para asistencia interactiva en máquinas sin GPU modernas.
- Prototipado de código en entornos aislados y sin GPU de gama alta: al ocupar 1,82 GB en Q8_0, cabe en portátiles o estaciones con 4 GB de VRAM o incluso en CPU con llama.cpp, útil para entornos de desarrollo con hardware restringido.
- Evaluación e investigación en destilación de conocimiento: el repositorio incluye `kd_top32_report.json` con hiperparámetros y métricas de pérdida por época, lo que permite reproducir o comparar recetas de destilación top-32 con LoRA sobre modelos pequeños.
- Benchmarking de decodificación especulativa: el modelo se documenta con el borrador DSpark-Q4_1 y parámetros concretos de llama.cpp (`--spec-draft-p-min 0`, `--spec-draft-n-max 2`), sirviendo como caso de referencia para medir aceptación especulativa (58,7 %) y tiempo de pared en GPUs Pascal.
- Servidor local de generación de código en red interna: `llama-server` con `--jinja`, KV cache q8_0 y un solo slot (`-np 1`) puede atender peticiones de desarrollo en equipo reducido sin salida a la nube, con licencia Apache 2.0 que permite uso comercial.
- Foco de evaluación comparativa frente a modelos de 4B: los datos de `SparkACEHarness` (9 tareas, shell denegado) permiten comprobar cuándo un estudiante de 1.7B con destilación iguala o supera a un modelo de 4B en tareas de compilación de Go (6/9 frente a 6/9 en la variante stock).

## Benchmarks y rendimiento

### Benchmark `verify-loop` `fast18` (GTX 1050 4 GB, llama.cpp b13810, H1, plantilla concisa, KV 8K q8_0, DSpark-Q4_1, seed=1)

| Modelo | Primera llamada | Acierto final | Intentos / peticiones proxy | Tokens de salida | Prefill / `tg` | Aceptación DSpark | Tiempo de pared en caliente |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1.7B Q8_0 (original, cuantización equivalente) | 9/18 | 15/18 | 49 / 80 | 31.098 | 754,2 / 67,5 t/s | 56,4 % | 804,9 s |
| 1.7B Arm A (SFT de referencia, época 1) | 9/18 | 17/18 | 39 / 62 | 23.415 | 738,8 / 66,9 t/s | 57,8 % | 668,0 s |
| 1.7B Arm B (destilación secuencial 4B, época 2) | 11/18 | 17/18 | 38 / 58 | 19.790 | 727,8 / 64,1 t/s | 56,9 % | 567,1 s |
| 1.7B KD Top-32 (época 2, este repo) | 9/18 | 18/18 | 39 / 65 | 23.624 | 761,1 / 68,6 t/s | 58,7 % | 585,3 s (-27,3 %) |
| Referencia: 4B Sharp Q4_1 (control) | 17/18 | 18/18 | 19 / 19 | 1.889 | 298,0 / 44,5 t/s | 92,1 % | 137,1 s |

### `SparkACEHarness`, 9 tareas en shell denegado (límite 240 s, `-np 1`, KV 16K q8_0, DSpark-Q4_1)

| Modelo y harness | `go build` correcto | Tests ocultos correctos | Ejecuciones resueltas | Resueltas rotas | Cortes / error | Tiempo total |
|---|---:|---:|---:|---:|---:|---:|
| 1.7B KD Top-32, stock 45b8d5fa | 6/9 | 1/9 | 9/9 | 8/9 | 0/9 | 582,6 s |
| 1.7B KD Top-32, parcheado + go-verify | 7/9 | 1/9 | 1/9 | 0/1 | 8/9 (6 timeout, 2 compactación) | 1.896,3 s |
| Referencia: 1.7B Q8_0 stock, stock 45b8d5fa | 8/9 | 0/9 | 1/9 | 1/1 | 8/9 | 2.013,5 s |
| Referencia: 1.7B Q8_0 stock, parcheado + go-verify | 6/9 | 2/9 | 1/9 | 0/1 | 8/9 | 2.096,5 s |
| Referencia: 4B Q4_1-pure, stock 45b8d5fa | 6/9 | 3/9 | 4/9 | 3/4 | 5/9 | 1.689,0 s |
| Referencia: 4B Q4_1-pure, parcheado + go-verify | 7/9 | 4/9 | 2/9 | 0/2 | 7/9 | 2.105,5 s |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 1,82 GB en disco; con KV cache q8_0 de 8K o 16K y el borrador DSpark-Q4_1, la configuración documentada funciona en 4 GB de VRAM (GTX 1050) con `-ngl 99 -ngld 99 -fa on`.
- GPU de referencia: NVIDIA GeForce GTX 1050 (Pascal, 4 GB). Funciona en GPUs Pascal con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM; modelos como RTX 4090, A100 o H100 no están documentados y no son necesarios para esta carga.
- Opciones de despliegue: llama.cpp (`llama-server` o `llama-quantize`), con soporte de decodificación especulativa DSpark; también compatible con Ollama y otros entornos que cargan GGUF (no documentado explícitamente).
- Latencia y throughput: prefill 761,1 t/s, decodificación 68,6 t/s por slot único en GTX 1050 con plantilla concisa; con KV de 16K y tareas agenticas el tiempo de pared por tarea ronda entre 582,6 s y 1.896,3 s según el harness.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de servicio | Rendimiento en `fast18` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-1.7B-KD-Go-GGUF (este) | 1,7B | 16.384 tokens configurados | 18/18 final; 68,6 t/s `tg` | Apache 2.0 | GGUF Q8_0 en Hugging Face |
| Spark-X2.6-1.7B (Q8_0 original) | 1,7B | No disponible | 15/18 final; 67,5 t/s `tg` | Apache 2.0 (según base) | Hugging Face / GGUF |
| Spark-X2.6-4B (Sharp Q4_1, control) | 4B | No disponible | 18/18 final; 44,5 t/s `tg` | No disponible en la información | GGUF Q4_1 |
| 1.7B Arm A / Arm B (variantes de destilación) | 1,7B | No disponible | 17/18 final; 64,1-66,9 t/s `tg` | Apache 2.0 | Variantes del autor en el informe `kd_top32_report.json` |

No se han facilitado otros modelos comparables fuera de la familia Spark.

## Limitaciones y advertencias

- Entrenado solo con prompts de implementación de Go en un turno (`enable_thinking=False`); no está entrenado para uso multi-turno con herramientas ni para resumen de compactación, y el autor documenta fallos de compactación automática en el harness agentico (8/9 cortes en la variante parcheada).
- La generalización fuera de `fast18` no está evaluada: el propio autor indica que Holdout-24 no se ha probado, por lo que la tasa de 18/18 no debe extrapolarse a tareas Go arbitrarias.
- Idiomas: solo inglés; no se garantiza comportamiento en castellano u otros idiomas.
- Riesgo de alucinación: al ser un modelo pequeño de 1.7B destilado sobre un conjunto muy acotado de 175 prompts, la fidelidad fuera de dominio es incierta y conviene acompañarlo de verificación externa (compilación y tests).
- Sesgos: no se publican análisis de sesgos; el dataset de entrenamiento es reducido y específico, lo que puede inducir estilos de código sesgados hacia las tareas de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre las salidas generadas recae en quien despliega el modelo.
- Los datos de rendimiento proceden de una única GPU (GTX 1050) y una única versión de llama.cpp (b13810); no se han validado en otras configuraciones.
- El número de parámetros no está verificado en este repositorio y no se ha inferido a partir del tamaño de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/madhajjer/Spark-X2.6-1.7B-KD-Go-GGUF
- Discusión #1 (desglose por tarea de `SparkACEHarness`): https://huggingface.co/madhajjer/Spark-X2.6-1.7B-KD-Go-GGUF/discussions/1
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-1.7B
- Modelo maestro: https://huggingface.co/XHToken/Spark-X2.6-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/madhajjer/go-verify-loop-tasks
- Repositorio de llama.cpp (biblioteca GGUF): https://github.com/ggml-org/llama.cpp
