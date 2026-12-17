# banyohavlusu23/MiniCPM5-15B-A2.5B-Broke-Mans-Edition

## Resumen

MiniCPM5-15B-A2.5B-Broke-Mans-Edition es una cuantizacion GGUF podada a nivel de expertos del modelo MoE openbmb/MiniCPM5-15B-A2.5B, publicada por el usuario banyohavlusu23. El objetivo es hacer viable un modelo de mezcla de expertos de 15B parametros totales (2,5B activos) en GPUs de consumo de 6 GB y 8 GB de VRAM, sacrificando un cuarto de los expertos por capa (de 160 a 128 o 96) a cambio de mayor precision por peso (IQ3_S en lugar de IQ2_M).

La propuesta es relevante porque, segun las mediciones del autor, las cuantizaciones tradicionales de 5-6 GB que conservan los 160 expertos caen a ~2 bits por peso y fracasan por agotamiento de presupuesto de razonamiento: el modelo piensa hasta agotar el limite de tokens o de turnos sin llegar a una respuesta. La version podada conserva los expertos asociados a codigo, uso de herramientas y matematicas, reajusta los pesos restantes y obtiene 16/20 tareas resueltas frente a 13/20 de bartowski IQ2_M en el mismo tamano de archivo.

El modelo esta orientado a generacion de texto, uso de herramientas y tareas agenticas en ingles, con licencia Apache 2.0 y formato GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas; capa 0 densa, 27 capas con 160 expertos enrutados, 16 activos por token mas un experto compartido) |
| Parametros totales | 9.563.197.984 (metadatos del Hub); el modelo base se denomina 15B-A2.5B |
| Parametros activos | 2,5B (segun el nombre del modelo base) |
| Longitud de contexto | 65.536 tokens (32.768 recomendado en GPU de 6 GB) |
| Tipos de cuantizacion | IQ3_S (dos variantes: 128 y 96 expertos por capa) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 28 capas: la capa 0 es densa y las 27 restantes tienen 160 expertos enrutados con 16 activos por token, mas un experto compartido. Esta variante aplica poda de expertos (expert pruning) y un proceso de "healing" para reajustar los pesos supervivientes al modelo completo.

El pipeline descrito por el autor consta de: (1) calibracion con 387.000 tokens de codigo, llamadas a herramientas, matematicas y texto general, de los cuales el 35% son trazas de razonamiento del propio modelo (etiquetas think) para que la matriz de importancia vea al modelo operando con razonamiento activo; (2) calculo de saliencia por experto; y (3) eliminacion de expertos y reajuste de los restantes. La matriz de importancia (imatrix) tambien se genera con ese corpus. No se dispone de datos sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo thinking activado por defecto (etiquetas think), con presupuesto de razonamiento configurable via `--reasoning-budget`.
- Generacion y edicion de codigo en repositorios reales, incluyendo ediciones multi-archivo con el repositorio completo en el prompt.
- Uso de herramientas (tool calling / function calling) con el formato `tools` / `tool_calls` del template de chat original, sin modificar.
- Comportamiento agentico multi-turno: el autor evalua tareas con las herramientas `list_files`, `read_file`, `search`, `write_file` y `run_tests`, hasta 12 turnos.
- Razonamiento matematico (los expertos asociados a matematicas se conservan en la poda).
- API compatible con OpenAI mediante `llama-server` en `http://localhost:8080/v1`.
- Capacidades multimodales, de audio o vision: no disponibles (pipeline text-generation).

## Casos de uso

- Asistente de codigo en portatil con GPU de 8 GB: el archivo de 6 GB cabe completo en VRAM con hasta 65K de contexto, permitiendo cargar un repositorio pequeno en el prompt y pedir ediciones multi-archivo sin recurrir a la nube.
- Agente de edicion de repositorios en local: con las herramientas `list_files`, `read_file`, `search`, `write_file` y `run_tests`, el modelo puede recorrer un proyecto, localizar el fallo y aplicar un parche, evaluado por el autor con 16/20 tareas resueltas en el conjunto de desarrollo.
- Integracion en pipelines de CI/CD como revisor o generador de parches: la API compatible con OpenAI de `llama-server` permite sustituir llamadas a un endpoint remoto por inferencia local en maquinas con GPU de 6-8 GB.
- Prototipado de agentes con tool calling sin coste de API: el template de chat original conserva el soporte de `tools` / `tool_calls` y `reasoning_content`, de modo que los clientes existentes para el modelo base funcionan sin cambios.
- Entornos con requisitos de privacidad: al ejecutarse integramente en GPU local con llama.cpp, el codigo y los datos del repositorio no salen de la maquina.
- Educacion e investigacion sobre poda de expertos: los dos archivos (128 y 96 expertos) permiten reproducir el compromiso entre numero de expertos, precision y tasa de exito en tareas de codigo.
- Inferencia de bajo presupuesto en servidores pequenos: con 5,84 GB de archivo y ~6,5 GiB de VRAM a 32K, es desplegable en GPUs de gama de entrada o en instancias cloud economicas.

## Benchmarks y rendimiento

Resultados publicados por el autor (conjunto de desarrollo de 20 tareas y conjunto sellado de 12 tareas; grading con tests ocultos; llama-server b12977, contexto 65.536, todas las capas en GPU, thinking activo, presupuesto de razonamiento de 8.192 tokens por turno, temperatura 0,2, semilla 1001):

| Modelo | Expertos | Tamano | Dev (20) | Fresh sealed (12) | Resueltas/hora dev / fresh |
|---|---|---|---|---|---|
| Broke-Man's 6GB | 128 | 5,84 GB | 16/20 | 8/12 | 26,1 / 23,4 |
| bartowski IQ2_M | 160 | 5,81 GB | 13/20 | 6/12 | 18,7 / 15,8 |
| Broke-Man's 5GB | 96 | 4,67 GB | 12/20 | 8/12 | 18,9 / 24,1 |
| mradermacher i1-IQ2_S | 160 | 4,58 GB | 0/8 | 0/12 | 0 / 0 |

Memoria y velocidad (RTX 4060 Laptop, 8 GB, todas las capas en GPU, flash attention):

| Modelo | VRAM 32K | VRAM 65K | Prompt (pp512) | Generacion (tg128) |
|---|---|---|---|---|
| Broke-Man's 6GB | 6.476 MiB | 7.404 MiB | 3.430 tok/s | 96,5 tok/s |
| bartowski IQ2_M | 6.440 MiB | 7.368 MiB | 3.092 tok/s | 104,1 tok/s |
| Broke-Man's 5GB | 5.352 MiB | 6.280 MiB | 3.642 tok/s | 96,8 tok/s |
| mradermacher i1-IQ2_S | 5.430 MiB | 6.358 MiB | 3.088 tok/s | 119,0 tok/s |

Frente a bartowski IQ2_M en las mismas 32 tareas, el archivo de 6 GB resuelve 5 tareas que este falla y no falla ninguna que este resuelva. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6,3 GiB a 32K y 7,2 GiB a 65K para el archivo de 6 GB; 5,2 GiB a 32K y 6,1 GiB a 65K para el de 5 GB (medido con todas las capas en GPU y flash attention).
- GPU recomendadas: RTX 4060 Laptop de 8 GB (medicion del autor); el archivo de 6 GB esta pensado para tarjetas de 8 GB y el de 5 GB para tarjetas de 6 GB. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en GPUs de 6 GB y 8 GB con los archivos correspondientes.
- Opciones de despliegue: llama.cpp (`llama-server` y `llama-bench`); el autor usa `llama-server -m <archivo> -ngl 99 -c 32768 -fa on --jinja --reasoning-budget 8192`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 96,5 tok/s de generacion (tg128) y 3.430 tok/s de prompt (pp512) para el archivo de 6 GB en RTX 4060 Laptop; 96,8 tok/s y 3.642 tok/s para el de 5 GB.

## Comparativa con modelos similares

| Modelo | Expertos | Tamano | Dev (20) | Fresh (12) | VRAM 32K | Licencia |
|---|---|---|---|---|---|---|
| Broke-Man's 6GB | 128 | 5,84 GB | 16/20 | 8/12 | 6.476 MiB | Apache 2.0 |
| Broke-Man's 5GB | 96 | 4,67 GB | 12/20 | 8/12 | 5.352 MiB | Apache 2.0 |
| bartowski IQ2_M | 160 | 5,81 GB | 13/20 | 6/12 | 6.440 MiB | Apache 2.0 (heredada del base) |
| mradermacher i1-IQ2_S | 160 | 4,58 GB | 0/8 | 0/12 | 5.430 MiB | Apache 2.0 (heredada del base) |

Todas las alternativas son cuantizaciones GGUF del mismo modelo base openbmb/MiniCPM5-15B-A2.5B, por lo que comparten arquitectura, contexto de 65.536 tokens e idioma. La diferencia esta en la estrategia de compresion: conservar los 160 expertos con ~2 bits por peso frente a podar expertos y subir la precision. Las cifras de mradermacher i1-IQ2_S en el conjunto de desarrollo se publican sobre 8 tareas, no sobre las 20.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de rendimiento multilingue.
- Los benchmarks son del propio autor, con conjuntos de evaluacion disenados por el mismo y sin revision externa; conviene tratarlos como indicativos.
- La poda de expertos puede degradar capacidades fuera de codigo, herramientas y matematicas, que son las areas usadas para seleccionar los expertos supervivientes.
- El modelo base es de 15B con 2,5B activos; la cuantizacion IQ3_S introduce perdida adicional de precision frente a formatos de mayor bit depth.
- Riesgo de alucinacion inherente a modelos de este tamano, agravado por la cuantizacion agresiva.
- El modo thinking consume tokens de salida; sin un presupuesto de razonamiento adecuado (`--reasoning-budget`) el modelo puede agotar el limite de tokens sin responder.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos; no se anaden restricciones adicionales conocidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- El contexto maximo efectivo depende de la VRAM disponible: 32K en GPU de 6 GB, 65K en GPU de 8 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/banyohavlusu23/MiniCPM5-15B-A2.5B-Broke-Mans-Edition
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Archivo 6GB IQ3_S: https://huggingface.co/banyohavlusu23/MiniCPM5-15B-A2.5B-Broke-Mans-Edition/blob/main/MiniCPM5-15B-A2.5B-Broke-Mans-Edition-6GB-IQ3_S.gguf
- Archivo 5GB IQ3_S: https://huggingface.co/banyohavlusu23/MiniCPM5-15B-A2.5B-Broke-Mans-Edition/blob/main/MiniCPM5-15B-A2.5B-Broke-Mans-Edition-5GB-IQ3_S.gguf
- Graficas de resultados (assets del repositorio): benchmark.png, size_vs_solved.png, per_task.png, episode_endings.png, solved_per_hour.png, memory_speed.png, pipeline.png, en la carpeta `assets/` del repositorio.
