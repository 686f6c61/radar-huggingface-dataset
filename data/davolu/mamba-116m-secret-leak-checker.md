# davolu/mamba-116m-secret-leak-checker

## Resumen

El modelo `davolu/mamba-116m-secret-leak-checker` es un clasificador de líneas de código disenado para detectar credenciales hard-coded (claves de API, contrasenas, tokens, cadenas de conexion) en repositorios de software. Lo desarrolla el usuario davolu y se construye mediante fine-tuning del modelo base Mamba de 116 millones de parametros sobre un dataset de credenciales (Samsung/CredData), anadiendo una cabeza de clasificacion binaria de dos clases.

Su relevancia practica radica en que distingue credenciales reales de valores que solo lo parecen, como placeholders (`your_api_key_here`), valores de test o UUIDs, algo que los escaneres basados en expresiones regulares no consiguen con precision. A diferencia de un transformer, emplea una arquitectura de espacio de estados (SSM) Mamba-1 de 24 capas con dimension de modelo 768 y embeddings atados, lo que le permite procesar lineas de codigo con un coste computacional lineal en la longitud de la secuencia.

El proyecto incluye un runtime nativo en C con soporte AVX-512 que ejecuta el modelo cuantizado a 4 bits en CPU sin depender de PyTorch, alcanzando 26,97 lineas por segundo con 4 hilos y un pico de 94,1 MB de RAM. Esta orientacion a despliegue ligero lo hace adecuado para integrarse en pipelines de integracion continua o escaneos locales de repositorios sin infraestructura GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-1 (state-space model), 24 capas, d_model 768, embeddings atados |
| Parametros totales | 116 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 tokens (capa de entrada: ruta de fichero + 2 lineas antes y despues) |
| Tipos de cuantizacion | 11 tamanos exportados, desde fp32 (462,8 MB) hasta 4-bit group-64 (63,1 MB); el tamano elegido es 4-bit group-64 con escalas fp16 |
| Idiomas soportados | codigo (Python, YAML, JSON, Go, Java, segun tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), `.sl4` (runtime nativo C), tokenizer JSON |

## Arquitectura y entrenamiento

El backbone es Mamba-1 puro en PyTorch (`mamba_pure.py`), con 24 capas, dimension de modelo 768 y embeddings atados, sobre el que se anade una cabeza de clasificacion binaria de dos clases. La tarea es clasificacion de texto a nivel de linea: para cada linea se construye una entrada con la ruta del fichero, dos lineas de contexto previas y dos posteriores, truncada a 192 tokens.

El fine-tuning se realizo sobre el dataset Samsung/CredData. El modelo base es un Mamba de 116M preentrenado en codigo Python. No se proporcionan datos sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO. El tokenizador es un BPE a nivel de byte propio, con vocabulario de 32.768 tokens, compartido por ambos runtimes.

## Capacidades

- Deteccion de credenciales hard-coded a nivel de linea: claves de API, contrasenas, claves privadas, tokens y cadenas de conexion.
- Distincion entre credenciales reales y falsos positivos como placeholders, valores de test y UUIDs.
- Clasificacion binaria con probabilidad calibrada y umbral por defecto de 0,5.
- Soporte de multiples lenguajes de codigo y configuracion: Python, YAML, JSON, Go y Java.
- Entrada enriquecida con contexto: ruta de fichero y dos lineas antes y despues de la linea evaluada.
- Salida con enmascarado de fragmentos: los valores sospechosos conservan los primeros 4 caracteres y el resto se sustituye por asteriscos.
- Dos modos de ejecucion: runtime nativo C en CPU (AVX-512, OpenMP) y fallback en PyTorch puro.
- No dispone de tool calling, modo de razonamiento, capacidades de vision ni audio.

## Casos de uso

- Escaneo de secretos en integracion continua: el modelo puede ejecutarse en cada pull request para detectar credenciales introducidas en el codigo, con un coste de 63 MB de modelo y 94 MB de RAM pico que cabe en cualquier runner.
- Pre-commit hook local: gracias al runtime nativo en C y a los 0,07 segundos de carga del modelo, se puede invocar antes de cada commit para bloquear fugas de credenciales sin anadir latencia perceptible.
- Auditoria de repositorios existentes: `sl4scan.py` recorre ficheros y marca lineas sospechosas con fragmentos enmascarados, util para revisiones de seguridad sobre bases de codigo heredadas.
- Analisis de ficheros de configuracion: el soporte para YAML y JSON permite revisar `settings.py`, `config.yaml` o ficheros de entorno en busca de valores reales frente a plantillas.
- Triaje de alertas de seguridad: al reducir falsos positivos (11,90 por cada 1.000 lineas no secretas), el modelo puede priorizar hallazgos reales en colas de revision humana.
- Escaneo en entornos sin GPU ni PyTorch: el runtime C con AVX-512 permite desplegar la deteccion en contenedores minimos o maquinas de desarrollador con requisitos de memoria muy bajos.
- Clasificacion por lotes en pipelines de datos: con 26,97 lineas por segundo en 4 hilos, puede procesar conjuntos de repositorios en tareas de investigacion sobre prevalencia de credenciales.

## Benchmarks y rendimiento

Resultados sobre un subconjunto fijo de 2.500 lineas de test no vistas en entrenamiento (484 secretos, 1.352 falsos positivos de aspecto similar, 664 lineas ordinarias), umbral 0,5:

| Metrica | Valor |
|---|---|
| Precision | 95,03% |
| Recall | 94,83% |
| F1 | 0,949 |
| Secretos detectados | 459 de 484 |
| Falsas alarmas | 11,90 por 1.000 lineas no secretas |
| Velocidad (4 hilos, runtime nativo) | 26,97 lineas/s (2.794 tokens/s) |
| Velocidad (1 hilo, runtime nativo) | 6,94 lineas/s |
| RAM pico (4 hilos) | 94,1 MB |
| RAM pico (1 hilo) | 73,5 MB |
| Tiempo de carga | 0,07 s (4 hilos) / 0,08 s (1 hilo) |
| Paridad con PyTorch 4-bit | 0 de 2.500 decisiones distintas; diferencia maxima de probabilidad 7,9e-6 |

Medido en un Intel Xeon de 8 vCPU con AVX-512. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Runtime nativo: CPU x86-64 con AVX-512, Linux, `gcc` con OpenMP, Python 3 con `numpy` y `tokenizers`.
- Memoria: 94,1 MB de RAM pico con 4 hilos y 73,5 MB con 1 hilo para el modelo 4-bit.
- Almacenamiento del modelo 4-bit: 63,0 MB (`secretleak_int4g64.sl4`).
- Fallback PyTorch: 11 tamanos exportados, desde 462,8 MB en fp32 hasta 63,1 MB en 4-bit; todos se descomprimen a fp32 al cargar.
- GPU: no requiere GPU; el fallback PyTorch puede ejecutarse en CPU o GPU, sin kernels CUDA especificos.
- Cabe en cualquier CPU de consumo con AVX-512; no se especifican modelos de GPU recomendados.
- Opciones de despliegue: runtime C nativo (`sl4run` + `sl4scan.py`) o PyTorch puro (`secret_leak.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 26,97 lineas/s y 2.794 tokens/s en 4 hilos con AVX-512.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el modelo comparte backbone con el Mamba de 116M para codigo Python, pero no se dispone de cifras de rendimiento de ese modelo base en esta tarea ni de otros clasificadores de secretos para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo solo clasifica a nivel de linea; no detecta credenciales fragmentadas en varias lineas ni secretos ofuscados.
- La ventana de entrada esta limitada a 192 tokens (ruta de fichero + 2 lineas de contexto antes y despues); contextos mas amplios no se consideran.
- El runtime nativo requiere AVX-512, lo que excluye CPUs sin esa extension; en esos casos hay que usar el fallback PyTorch.
- La tasa de falsas alarmas es de 11,90 por 1.000 lineas no secretas, por lo que en bases de codigo grandes puede generar un volumen apreciable de alertas a revisar.
- Los idiomas cubiertos se limitan a codigo y configuracion (Python, YAML, JSON, Go, Java); no se garantiza su comportamiento en otros lenguajes.
- No se documentan sesgos especificos ni datos sobre el numero de tokens de entrenamiento o la composicion del dataset.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y el autor no documenta evaluacion en produccion.
- El umbral de 0,5 se eligio sobre un subconjunto de validacion en fp32; en dominios muy distintos puede requerir recalibracion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davolu/mamba-116m-secret-leak-checker
- Dataset de entrenamiento: https://huggingface.co/datasets/Samsung/CredData
