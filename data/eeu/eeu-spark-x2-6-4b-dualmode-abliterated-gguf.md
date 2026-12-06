# EEU/EEU-Spark-X2.6-4B-DualMode-Abliterated-GGUF

## Resumen

EEU-Spark-X2.6-4B-DualMode-Abliterated-GGUF es un paquete de cuantizaciones GGUF calibradas con imatrix del modelo EEU/EEU-Spark-X2.6-4B-DualMode-Abliterated, un transformer de 4.112 millones de parametros derivado de XHToken/Spark-X2.6-4B. Lo publica el usuario EEU bajo licencia Apache 2.0 y su proposito es ofrecer una version lista para inferencia local en llama.cpp, con un contexto nativo declarado de 1.048.576 tokens y un modo dual que alterna respuesta directa y razonamiento explicito.

El modelo base incorpora la arquitectura propietaria spark2_5, con 36 capas que combinan atencion deslizante y atencion global (9 capas de atencion completa congeladas). La variante Abliterated ha sido sometida a un proceso de abliteracion con biproyeccion y preservacion de normas (norm-preserving), orientado a eliminar el sesgo de rechazo, y conserva un conmutador de tres estados de pensamiento: directo, pensamiento bajo y pensamiento alto. El paquete GGUF incluye unicamente dos cuantizaciones, Q4_K_M y Q5_K_M, mas la matriz de calibracion imatrix.dat.

Es relevante ahora porque permite ejecutar un modelo de 4B con ventana de contexto de un millon de tokens en hardware de consumo (validado en un Apple M4 de 16 GB con Metal), algo poco habitual en esta franja de tamano, y porque documenta resultados end-to-end de JSON estricto, recuperacion needle-in-a-haystack a 6K tokens y decodificacion especulativa DSpark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer spark2_5 con atencion hibrida deslizante/global (36 capas, 9 de atencion completa) |
| Parametros totales | 4.112.079.360 (4,11B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Q4_K_M (2,42 GiB) y Q5_K_M (2,77 GiB); Q6_K y Q8_0 no publicadas |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con imatrix.dat de calibracion) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 4,11B parametros con arquitectura spark2_5, que organiza 36 capas en un esquema de atencion hibrida: la mayoria de capas usan atencion deslizante y 9 capas mantienen atencion global completa, lo que permite sostener el contexto declarado de 1.048.576 tokens con un coste computacional contenido. La variante Abliterated congela los tensores de embedding, g_proj, q_k_v_proj, las normas y las 9 capas de atencion completa, con divergencias KL de 0,01999 y 0,07096 respecto al modelo original, de modo que la topologia de tensores (290 tensores) coincide con la de XHToken/Spark-X2.6-4B.

El paquete GGUF se ha generado con llama.cpp b12977 y una matriz imatrix calibrada con 48 chunks y c=512 sobre un conjunto bilingue (ingles y chino) que mezcla codigo Python, Rust y JavaScript, JSON estricto, llamadas a herramientas y derivaciones matematicas. La model card no detalla el volumen de tokens de preentrenamiento ni si hubo RLHF o DPO; solo documenta el proceso de abliteracion y el conmutador de pensamiento de tres estados. Como innovacion destacable, el modelo declara compatibilidad con decodificacion especulativa DSpark, aunque su ejecucion requiere el fork XHToken/llama.cpp (commit 22c0ae18) porque llama.cpp upstream b12977 falla al cargar los tensores DSpark.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento explicito con modo dual: respuesta directa (enable_thinking=false) o cadena de pensamiento con esfuerzo bajo o alto (reasoning_effort low/high), usando etiquetas think.
- Salida de JSON estricto verificada end-to-end en Q4_K_M y Q5_K_M (por ejemplo, {"status":"ok","count":3,"tags":["edge","4b"]}).
- Soporte de llamadas a herramientas y function calling, segun la calibracion imatrix y las etiquetas agent y tool calling del autor.
- Capacidades de agente y razonamiento multi-paso, declaradas en las etiquetas del modelo.
- Recuperacion de informacion en contextos largos: prueba needle-in-a-haystack de 6K tokens superada con recuperacion exacta.
- Generacion de codigo en Python, Rust y JavaScript, y resolucion de problemas matematicos paso a paso.
- Compatibilidad declarada con endpoints compatibles (etiqueta endpoints_compatible).

## Casos de uso

- Extraccion de datos estructurados: el modelo genera JSON estricto de forma fiable en modo directo, por lo que puede usarse para convertir texto libre en registros validables dentro de un pipeline ETL o de una API.
- Agente local con llamadas a herramientas: gracias al soporte de function calling y al modo de razonamiento multi-paso, puede orquestar consultas a APIs o bases de datos en un asistente de escritorio que corra en un portatil.
- Analisis de documentos largos: con 1.048.576 tokens de contexto nativo y recuperacion exacta verificada a 6K tokens, es adecuado para resumir o consultar expedientes, contratos o repositorios de codigo extensos.
- Asistencia a la programacion en local: la calibracion incluye codigo Python, Rust y JavaScript, y Q5_K_M esta recomendada por el autor para preservar fidelidad en razonamiento y codigo, lo que encaja en un IDE con servidor llama.cpp.
- Razonamiento matematico guiado: el modo thinking con reasoning_effort high permite resolver problemas paso a paso (por ejemplo, acertijos de logica) mostrando la cadena de razonamiento al usuario.
- Atencion al cliente bilingue: al cubrir ingles y chino, puede gestionar conversaciones multi-turno en un chatbot de soporte desplegado en infraestructura propia sin coste por token.
- Prototipado e investigacion de alineacion: la variante abliterated con preservacion de normas sirve para estudiar el efecto de la abliteracion sobre el comportamiento de rechazo manteniendo la topologia original.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de velocidad en Apple M4 (16 GB, Metal) con llama.cpp b12977:

| Cuantizacion | Tamano | pp512 | tg128 |
|---|---|---|---|
| Q4_K_M | 2,42 GiB | 286,02 ± 9,35 tok/s | 28,68 ± 0,43 tok/s |
| Q5_K_M | 2,77 GiB | 262,72 ± 3,09 tok/s | 22,88 ± 0,41 tok/s |

En la prueba needle-in-a-haystack de 6K tokens con Q4_K_M (-c 16384 -fa on) se obtuvo recuperacion exacta con 237,1 tok/s de prompt y 21,9 tok/s de generacion. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-3 GB para Q4_K_M y 3-3,5 GB para Q5_K_M, incluyendo overhead de contexto y cache KV.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; validado en Apple M4 con 16 GB de memoria unificada. Para contextos muy largos conviene una GPU con 16-24 GB (RTX 4090, A100, H100) por el coste de la cache KV.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090) y en Mac con memoria unificada.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server, version b12977 o superior), con soporte de plantilla Jinja y chat-template-kwargs; tambien es compatible con Ollama y otros frontends basados en llama.cpp. Para decodificacion especulativa DSpark se requiere el fork XHToken/llama.cpp.
- Latencia y throughput: en Apple M4 Metal, 28,68 tok/s de generacion con Q4_K_M y 22,88 tok/s con Q5_K_M; 286,02 y 262,72 tok/s de prefill respectivamente. No hay datos para GPU dedicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EEU-Spark-X2.6-4B-DualMode-Abliterated-GGUF | 4,11B | 1.048.576 | Apache 2.0 | GGUF | Modo dual directo/pensamiento, abliterated |
| XHToken/Spark-X2.6-4B | 4,11B | 1.048.576 | Apache 2.0 | safetensors/GGUF | Modelo base sin abliterar |
| EEU/EEU-Spark-X2.6-4B-DualMode-Abliterated | 4,11B | 1.048.576 | Apache 2.0 | safetensors | Pesos originales del que deriva este GGUF |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo con alternativas de otros autores; la comparativa se limita a la familia Spark-X2.6.

## Limitaciones y advertencias

- El proceso de abliteracion elimina el sesgo de rechazo, lo que puede aumentar la probabilidad de generar contenido que el modelo base rechazaria; requiere filtros y moderacion propios en produccion.
- Riesgo de alucinacion inherente a un modelo de 4B, especialmente en tareas de conocimiento factual y en contextos muy largos.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- El contexto nativo de 1.048.576 tokens no esta validado mas alla de una prueba de 6K tokens; el coste de cache KV a contextos extremos puede superar la VRAM de GPUs de consumo.
- Solo se publican dos cuantizaciones (Q4_K_M y Q5_K_M); no hay Q6_K ni Q8_0, lo que limita el ajuste fino de calidad frente a tamano.
- La decodificacion especulativa DSpark no funciona con llama.cpp upstream b12977; requiere el fork XHToken/llama.cpp.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y 0 likes, por lo que carece de validacion comunitaria.
- El modelo base es XHToken/Spark-X2.6-4B, de un autor independiente; conviene revisar su model card para conocer limitaciones adicionales no recogidas aqui.

## Enlaces

- Repositorio GGUF: https://huggingface.co/EEU/EEU-Spark-X2.6-4B-DualMode-Abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/EEU/EEU-Spark-X2.6-4B-DualMode-Abliterated
- Modelo original: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio DSpark GGUF: https://huggingface.co/XHToken/Spark-X2.6-4B-DSpark-GGUF
- Fork de llama.cpp para DSpark: https://github.com/XHToken/llama.cpp
