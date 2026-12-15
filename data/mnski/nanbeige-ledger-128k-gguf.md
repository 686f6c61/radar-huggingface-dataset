# mnski/Nanbeige-Ledger-128K-GGUF

## Resumen

Nanbeige-Ledger-128K-GGUF es un adaptador de decodificacion (LoRA r8, F32) junto con un runtime de inferencia independiente en Python/PyTorch + Triton, publicado por el usuario mnski sobre el modelo base Nanbeige/Nanbeige4.3-3B. No es un modelo autonomo: requiere descargar los GGUF oficiales del modelo base (Q4_K_M o Q6_K) y aplicar una politica de cache KV denominada Ledger que comprime el estado de atencion para permitir contextos de hasta 131.072 tokens con un consumo de memoria muy reducido.

El problema que aborda es el coste de memoria del KV cache en contextos largos. Segun las mediciones del autor, el KV residente a 128K ocupa unos 6,03 GiB frente a los 22 GiB de un KV BF16 completo (calculado como 44 x 4096 bytes por token), lo que supone un ahorro aproximado del 72,6 %. El proyecto es experimental, esta etiquetado como "experimental" y "long-context", y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que demuestra una via practica para ejecutar ventanas de 128K en una GPU consumer de gama profesional (NVIDIA L4, 23.034 MiB) sin reentrenar pesos: reutiliza los GGUF oficiales del base y anade un adaptador de decodificacion que se desactiva durante el prefill. El soporte de idiomas declarado es chino (zh) e ingles (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion causal (Flash SDPA) y grouped-query attention; runtime Python/PyTorch + Triton con cache KV comprimida (Ledger) |
| Parametros totales | No disponible (el modelo base se denomina Nanbeige4.3-3B, pero el recuento no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (entrada: pregunta + plantilla + documento; generacion adicional de 1-512 tokens) |
| Tipos de cuantizacion | Q4_K_M y Q6_K (GGUF oficiales del base); adaptador LoRA r8 en F32 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (base) + adaptador LoRA separado (F32); runtime Python/PyTorch, no es un parche de llama.cpp estandar |

## Arquitectura y entrenamiento

El componente principal es un runtime de inferencia en Python/PyTorch con kernels Triton, no un modelo nuevo. Las 154 matrices lineales del transformer permanecen empaquetadas en CUDA entre usos; Triton reconstruye los operandos BF16 de la capa activa durante el prefill y por proyeccion en decodificacion. No se trata de un GEMM fusionado de bajo bit: embedding, output head y normas permanecen en BF16. Para ambos modelos, 17 filas muestreadas de cada proyeccion empaquetada coincidieron con la referencia independiente de gguf-py a precision BF16.

La politica de cache (Ledger) procesa bloques de 4096 tokens con atencion causal Flash SDPA, alineacion inferior derecha para bloques posteriores y grouped-query attention. Cada capa logica ve la atencion completa del prompt antes de compactar su cache. De las 32 capas logicas, 12 (definidas en `policy.json`) conservan todas las posiciones y 32 usan las primeras cuatro posiciones, la ultima aparicion de cada token ID y las 256 posiciones mas recientes. El adaptador r8 se desactiva durante el prefill. No hubo reentrenamiento ni fusion de pesos: se reutilizan los GGUF oficiales del base y el adaptador de decodificacion de la version v0.3. La inferencia es de una sola peticion a la vez y no reutiliza automaticamente el contexto de peticiones anteriores.

## Capacidades

- Generacion de texto autoregresiva en chino e ingles con decodificacion codiciosa libre (sin restricciones numericas).
- Recuperacion y respuesta sobre documentos largos de hasta 131.072 tokens (archivos UTF-8 de texto o Markdown; no parsea PDF, Word ni imagenes).
- Modos de uso en el notebook: `demo` (prueba de recuperacion en chino a 131.072 tokens), `drive` (lectura desde Google Drive), `upload` (subida de archivo) y `chat` (sin documento adjunto).
- Razonamiento multi-turno limitado: cada ronda es independiente, sin reutilizacion automatica de contexto previo.
- Gestion de memoria: transferencia parcial de capas de KV a CPU cuando el presupuesto de VRAM es insuficiente (con ralentizacion significativa).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito segun la informacion disponible.

## Casos de uso

- Recuperacion de informacion en documentos muy largos: el runtime permite cargar un libro o informe de hasta 131.072 tokens y responder preguntas concretas sobre el, con una ventana suficiente para incluir el documento completo sin troceado ni RAG.
- Analisis de contratos o normativa extensa: al mantener el texto integro en contexto, el modelo puede localizar clausulas o referencias especificas sin depender de un sistema de recuperacion externo.
- Procesamiento de registros o logs en texto plano: con 128K de contexto se pueden volcar lotes de eventos y pedir resumenes o extraccion de campos concretos en ingles o chino.
- Demostracion de tecnicas de compresion de KV cache: el proyecto sirve como banco de pruebas reproducible para investigar politicas de retencion de posiciones en atencion de largo alcance.
- Evaluacion de despliegue en GPU consumer: permite validar el consumo real de memoria (unos 11,72 GiB de pico con Q4 a 128K) en tarjetas como la L4 antes de escalar a produccion.
- Traduccion o resumen bilingue zh-en de documentos largos: aprovecha el soporte declarado de ambos idiomas y la ventana extendida para mantener coherencia terminologica a lo largo del texto.
- Notebook educativo en Colab: el flujo `Colab-128K.ipynb` facilita la reproduccion de experimentos de contexto largo en un entorno gratuito con L4, util para formacion y validacion de hipotesis.

## Benchmarks y rendimiento

Mediciones del autor en Colab NVIDIA L4 (23.034 MiB, 52 GiB de RAM host, Python 3.13, PyTorch 2.14.1+cu130, Triton 3.8.0, Transformers 4.51.3, PEFT 0.15.2). Son resultados de una sola ejecucion con decodificacion codiciosa libre, no promedios.

| Entrada (tokens) | Configuracion | Prefill (s) | Pico PyTorch (GiB) | Resultado |
|---:|---|---:|---:|---|
| 16.384 | Q4 expandido, ingles | 7,3 | 9,15 | 508464 |
| 32.768 | Q4 expandido, ingles | 19,9 | 10,06 | 980848 |
| 65.536 | Q4 expandido, ingles | 61,3 | 11,87 | 103127 |
| 131.072 | Q4 expandido, ingles | 203,6 | 15,50 | 962444 |
| 16.384 | Q4 comprimido residente, ingles | 7,6 | 5,37 | 528277 |
| 131.072 | Q4 comprimido residente, ingles | 204,4 | 11,72 | 631892 |
| 131.072 | Q6 comprimido residente, ingles | 204,3 | 12,35 | 528277 |
| 131.072 | Q4 comprimido residente, chino | 204,2 | 11,72 | 568378 |
| 131.072 | Q4 comprimido residente, chino, tres consultas | 205,9 | 11,72 | 林雪, 每周三, 月湖图书馆 |

Notas del autor: el KV residente a 128K es de unos 6,03 GiB frente a 22 GiB de KV BF16 completo (ahorro aproximado del 72,6 %); el pico corresponde a `max_memory_allocated`, no al total del proceso. Las muestras son sinteticas y repetitivas, por lo que no garantizan precision en novelas arbitrarias, codigo, razonamiento complejo ni preguntas entre documentos. Las distintas cuantizaciones se probaron en posiciones diferentes, por lo que no deben compararse por calidad linguistica. La generacion de 59 tokens en la prueba de tres consultas tardo 12,52 s.

## Requisitos de hardware

- VRAM estimada: pico de 5,37 GiB (Q4 comprimido a 16K) hasta 15,50 GiB (Q4 expandido a 128K); 11,72 GiB con Q4 comprimido a 128K y 12,35 GiB con Q6 comprimido a 128K.
- GPU recomendada: NVIDIA L4 (23.034 MiB) validada por el autor; se sugiere L4 o superior. Requiere NVIDIA CUDA en Linux o WSL2.
- GPU consumer: no hay datos de ejecucion en RTX 4090 u otras consumer; el requisito de CUDA y el runtime Triton limitan el despliegue a GPUs NVIDIA.
- Opciones de despliegue: runtime propio Python/PyTorch + Triton (`long_chat.py`); llama.cpp estandar no aplica esta politica de cache. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: prefill de 203,6-205,9 s a 131.072 tokens en L4 (unos 3 min 25 s segun el autor); generacion de 59 tokens en 12,52 s en la prueba de tres consultas. El texto largo se prefija de nuevo en cada ronda.
- Almacenamiento: los GGUF oficiales (Q4_K_M o Q6_K) y el adaptador r8 F32 se colocan en `weights/`; el tamano del repo publicado es 0,0 GB porque no incluye los pesos base.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, el proyecto se apoya en el modelo base Nanbeige/Nanbeige4.3-3B (GGUF oficiales) y en el runtime Ledger (github.com/Mr-Skeleton-Max/Ledger), pero no se ofrecen cifras de rendimiento frente a alternativas de contexto largo.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige-Ledger-128K (este) | Base 3B (no verificado) | 131.072 | Apache 2.0 | Hugging Face (adaptador + runtime) |
| Nanbeige4.3-3B (base) | ~3B (segun nombre) | No disponible | No disponible en la informacion | GGUF oficial en Hugging Face |
| Alternativas de contexto largo | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar el base oficial con `fetch_base.py` y aplicar el adaptador; el runtime no es un parche de llama.cpp estandar.
- Solo funciona con NVIDIA CUDA en Linux o WSL2; no hay soporte para CPU, macOS ni GPUs AMD.
- Inferencia de una sola peticion a la vez, sin reutilizacion automatica de contexto entre peticiones y sin soporte de entrenamiento para las matrices empaquetadas.
- Las pruebas de 128K se basan en muestras sinteticas y repetitivas; no garantizan precision en documentos reales, codigo, razonamiento complejo ni preguntas entre documentos.
- La compresion de KV reduce el espacio de cache, no el coste cuadratico del prefill: a 128K el prefill ronda los 204 s en L4.
- Alta diversidad lexica reduce la tasa de compresion; si falta VRAM, parte del KV se transfiere a CPU y la ejecucion puede ralentizarse de forma significativa.
- Idiomas limitados a chino e ingles; no hay datos sobre otros idiomas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el autor no publica tasas de error.
- El notebook requiere revisar el codigo fijado antes de ejecutarlo, especialmente con Google Drive montado; el repositorio publico no incluye pesos base ni adaptador duplicados.
- Licencia Apache 2.0 en el adaptador y el runtime; el autor declara no contar con el respaldo de los proyectos upstream (Ledger, llama.cpp).
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/mnski/Nanbeige-Ledger-128K-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF oficiales del base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF/tree/fe50591c889c2beeb957f0bc39a9bec23783846f
- Codigo Python fijado del base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Ledger: https://github.com/Mr-Skeleton-Max/Ledger
- llama.cpp: https://github.com/ggml-org/llama.cpp
