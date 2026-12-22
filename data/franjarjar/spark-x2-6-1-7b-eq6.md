# Franjarjar/Spark-X2.6-1.7B-EQ6

## Resumen

Spark-X2.6-1.7B-EQ6 es una cuantización de 6 bits en formato EQ (LaneQuant) del modelo base XHToken/Spark-X2.6-1.7B, publicada por el usuario Franjarjar. El archivo ocupa 1,47 GB en disco con una media de 6,87 bits por peso y está pensado para ejecutarse en Espetero, un motor de inferencia nativo en Metal para Apple Silicon desarrollado por el mismo autor de la cuantización.

El modelo resuelve el problema de desplegar un modelo de 1,7B de parámetros en hardware Apple con un compromiso calidad/tamaño más favorable que las cuantizaciones GGUF convencionales: según la model card, la divergencia KL frente al modelo BF16 es de 0,0094 en Wikitext+código (2K), frente a 0,1195 del Q4_K_M oficial, con un tamaño menor (1,47 GB frente a 1,77 GB).

Es relevante porque introduce un formato de cuantización propio (EQ) con soporte de GPTQ en las matrices y cuantización afín MLX de 8 bits en el embedding/LM head, además de publicar métricas de fidelidad distribucional y resultados en tareas de oficina con el harness SparkACEHarness. El modelo base soporta inglés y chino y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Spark-X2.6-1.7B; detalles de arquitectura no disponibles) |
| Parametros totales | 1,7B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | Hasta 32K tokens evaluados en la model card (rendimiento medido a 128, 8K y 32K) |
| Tipos de cuantizacion | 6-bit EQ (LaneQuant) con GPTQ en todas las matrices; gates de salida de atención en BF16; embedding/LM head atados en MLX affine 8-bit. Media: 6,87 bits por peso |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EQ propio de Espetero; no cargable por llama.cpp, MLX ni transformers) |

## Arquitectura y entrenamiento

La cuantización parte del modelo base XHToken/Spark-X2.6-1.7B (revisión `6850268`) y se genera con la herramienta `espetero quantize` (commit `5c3bba7`). Todas las matrices se cuantizan a 6 bits EQ con GPTQ, excepto los gates de salida de atención, que se mantienen en BF16, y el embedding/LM head atado, que usa cuantización afín MLX de 8 bits. El resultado son 1,47 GB en disco con 6,87 bits por peso de media.

La calibración se realizó con dos capturas del forward de los pesos BF16: 120.832 tokens de texto por defecto de Espetero (calibration_v5 de mlx-lm) y 253.952 tokens de conversaciones en chino extraídas de allenai/tulu-3-sft-mixture, a partes iguales (0,5/0,5). No se incluyó texto de OfficeBench en la calibración. Las reglas de cuantización están en `rules.txt` dentro del repositorio. No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento multi-paso y modo de pensamiento extendido (la model card advierte de que, como el modelo BF16, a veces "piensa" durante miles de tokens ante peticiones cortas).
- Ejecución de tareas de oficina mediante SparkACEHarness (20 tareas de oficina en chino evaluadas: listas filtradas, listas de acciones, cálculos de tasas, generación de archivos).
- Soporte de tool calling y argumentos de herramienta (la model card menciona "agent output" y "tool arguments" en la evaluación de fidelidad).
- Compatibilidad con clientes OpenAI, Anthropic y Ollama a través del servidor de Espetero (`espetero serve`).
- Capacidades multilingües limitadas a inglés y chino.
- No se mencionan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el modelo se ejecuta en Espetero con Metal a 220 tokens/s en contexto de 128 tokens y 168 tokens/s a 32K en un M4 Max, lo que permite usarlo como asistente interactivo sin GPU dedicada.
- Automatización de tareas de oficina en chino: con SparkACEHarness y `--harness spark-ace --min-p 0.05`, el modelo resuelve tareas como filtrar listas, generar listas de acciones y producir archivos; en las pruebas obtuvo 17 de 20 tareas "Office-Usable" y 3,67 de 5 en Strict Pass (mediana de 42,5 s por tarea).
- Agentes con tool calling: la evaluación de fidelidad incluye argumentos de herramienta generados por el propio modelo, y el servidor expone API compatible con OpenAI/Anthropic/Ollama, lo que facilita integrarlo en flujos de agentes existentes.
- Procesamiento de contexto largo en local: con 32K tokens de contexto y 168 tokens/s de decodificación en M4 Max, es adecuado para resumir documentos extensos o mantener conversaciones multi-turno largas en chino o inglés.
- Desarrollo y pruebas de cuantización: el repositorio incluye `rules.txt` y el comando de cuantización, útil para reproducir o adaptar el proceso EQ a otros modelos.
- Prototipado de pipelines de oficina con verificación humana: dado que la model card recomienda revisar la salida (fallos típicos: filas incorrectas en listas filtradas, propietarios o fechas erróneas, tasas 100 veces mayores), encaja en flujos donde un humano valida el resultado antes de usarlo.
- Evaluación comparativa de formatos de cuantización: las métricas de divergencia KL frente a BF16 y Q4_K_M permiten usar este archivo como referencia en estudios de compresión de modelos pequeños.

## Benchmarks y rendimiento

Divergencia KL por token frente al modelo BF16 ejecutado en fp32 (menor es mejor):

| Archivo | Tamaño | Bits/peso | Wikitext + código, 2K | Chat chino, 2K | Chat chino, 8K | Salida de agente, 4K |
|:--|--:|--:|--:|--:|--:|--:|
| Este archivo (EQ6) | 1,47 GB | 6,87 | 0,0094 | 0,0028 | 0,0032 | 0,0024 |
| Q4_K_M (GGUF oficial) | 1,77 GB | 8,26 | 0,1195 | 0,0552 | 0,0587 | 0,0353 |

Coincidencia top-1 en la primera columna: 96,2 % para este archivo, 85,7 % para el Q4_K_M. Las columnas cubren 202K, 121K, 122K y 121K tokens respectivamente.

Rendimiento de decodificación en M4 Max (una secuencia, Espetero):

| Archivo | 128 tokens | 8K tokens | 32K tokens |
|:--|--:|--:|--:|
| Este archivo (EQ6) | 220 tok/s | 194 tok/s | 168 tok/s |
| Q4_K_M (GGUF oficial) | 222 tok/s | 199 tok/s | 170 tok/s |

Spark-ACE OfficeBench V1.1 (20 tareas de oficina en chino, ejecutadas con SparkACEHarness sobre Espetero):

| Archivo | Ejecuciones | Office-Usable (de 20) | Strict Pass (de 20) | Tiempo por tarea, mediana / media |
|:--|--:|--:|--:|--:|
| Este archivo (EQ6) | 3 | 17, 17, 17 | 3,67 (rango 1-5) | 42,5 / 55,4 s |
| Q4_K_M (GGUF oficial) | 4 | 15,25 (rango 13-17) | 3,25 (rango 2-5) | 41,6 / 56,6 s |

La model card advierte de que estas ejecuciones no demuestran que este archivo sea mejor en las tareas: la diferencia está dentro de la variación del Q4_K_M entre ejecuciones. El juez fue una IA, no el scorer de XHToken, por lo que Strict Pass no es comparable con la cifra publicada por XHToken.

## Requisitos de hardware

- VRAM/almacenamiento: 1,47 GB en disco para los pesos; el modelo está diseñado para memoria unificada de Apple Silicon.
- GPU recomendadas: Apple Silicon con Metal (probado en M4 Max). No hay datos de rendimiento en GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no aplica a GPU de consumo NVIDIA/AMD porque el formato EQ solo lo carga Espetero.
- Opciones de despliegue: Espetero 0.3.3 o superior (`brew install JarJarFran/espetero/espetero`; `espetero serve --model Franjarjar/Spark-X2.6-1.7B-EQ6`). Para SparkACEHarness, compilar Espetero desde `main` hasta que exista una release posterior a 0.3.3 y arrancar con `--harness spark-ace --min-p 0.05`. llama.cpp, MLX y transformers no cargan archivos EQ.
- Latencia y throughput: 220 / 194 / 168 tokens/s a 128 / 8K / 32K tokens de contexto en M4 Max; mediana de 42,5 s por tarea de oficina en OfficeBench.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño en disco | Licencia | Disponibilidad |
|:--|:--|:--|:--|:--|:--|
| Spark-X2.6-1.7B-EQ6 (este) | 1,7B (recuento no verificado) | hasta 32K evaluados | 1,47 GB (6,87 bits/peso) | Apache 2.0 | Solo Espetero (Apple Silicon) |
| Spark-X2.6-1.7B Q4_K_M (GGUF oficial) | 1,7B | no disponible | 1,77 GB (8,26 bits/peso) | Apache 2.0 | llama.cpp y motores compatibles GGUF |
| XHToken/Spark-X2.6-1.7B (BF16) | 1,7B | no disponible | no disponible | Apache 2.0 | transformers/MLX/Espetero |

Frente al Q4_K_M oficial, este archivo es un 17 % más pequeño y tiene una divergencia KL entre 12 y 20 veces menor en las columnas medidas, con throughput muy similar (220 frente a 222 tok/s a 128 tokens). La contrapartida es que solo funciona con Espetero, mientras que el GGUF es portable a llama.cpp.

## Limitaciones y advertencias

- Formato propietario: los archivos EQ solo se cargan con Espetero; llama.cpp, MLX y transformers no los soportan.
- Solo Apple Silicon: el motor es nativo en Metal; no hay soporte documentado para otras plataformas.
- Riesgo de errores en tareas de oficina: fallos típicos documentados son filas incorrectas en listas filtradas, propietarios o fechas erróneas en listas de acciones y tasas mostradas 100 veces más grandes, en archivos que aparentan estar terminados. La model card recomienda verificar la salida antes de usarla.
- Modo de pensamiento excesivo: como el BF16, a veces genera miles de tokens de razonamiento ante peticiones cortas.
- Idiomas limitados a inglés y chino; no hay datos de rendimiento en castellano.
- Contexto: el rendimiento medido llega a 32K; no se especifica si el modelo base soporta más.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el formato tienen autores distintos; XHToken no participó en este archivo ni en las ejecuciones publicadas.
- Los resultados de OfficeBench no demuestran superioridad frente al Q4_K_M y usan un juez distinto al scorer de XHToken.
- Recuento de parámetros no verificado; no se debe inferir tamaño de pesos ni VRAM a partir de la etiqueta 1.7B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Franjarjar/Spark-X2.6-1.7B-EQ6
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-1.7B
- Licencia del modelo base: https://huggingface.co/XHToken/Spark-X2.6-1.7B/blob/main/LICENSE
- Motor Espetero: https://github.com/JarJarFran/espetero
- Documentación del formato EQ: https://github.com/JarJarFran/espetero/blob/main/docs/eq.md
- Resultados de OfficeBench: https://github.com/JarJarFran/espetero/blob/main/docs/spark_officebench.md
- Spark-ACE OfficeBench V1.1: https://github.com/XHToken/spark-ace-harness/tree/main/benchmarks/officebench
- Dataset de calibración: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
