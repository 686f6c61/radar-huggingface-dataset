# mikan-919/Qwen4-35B-A3B-MES-KV

## Resumen

Qwen4-35B-A3B-MES-KV es un adaptador de memoria de clave-valor publicado por el usuario mikan-919 sobre el modelo base Qwen/Qwen4-35B-A3B. Su proposito es sustituir las 10 capas de Qwen Sparse Attention (QSA) del modelo original por un mecanismo denominado MES-KV, de particion disjunta y memoria constante O(1), que elimina el crecimiento lineal del cache KV con la longitud de la secuencia. El resultado declarado es un contexto efectivo de mas de 1 millon de tokens ejecutable en una unica GPU de 16 GB.

El adaptador se distribuye como un sidecar de 10,80 MiB con 140 tensores BF16 sin rotar, disenado para funcionar sin modificaciones tanto con el runtime qwenling (Rust + CUDA Blackwell, con decodificacion especulativa DFly2 de 7 tokens) como con el modelo original en BF16 o FP8 mediante el parcheador mes_kv_patcher.py. Las 30 capas Gated DeltaNet, los bloques MoE de 256 expertos (10.240 expertos enrutados) y la tabla PLE de n-gramas de 20,48B de parametros permanecen congelados.

La relevancia del proyecto radica en que aborda uno de los cuellos de botella principales de la inferencia de contexto largo: el coste de memoria del cache KV, que en el modelo original asciende a 20,00 GiB en BF16 a 1M de tokens. Segun el autor, el adaptador reduce esa cifra a 396,6 MiB fijos. La ficha se basa unicamente en la model card publicada; no hay resultados independientes de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 30 capas Gated DeltaNet + 10 capas MES-KV (sustituyendo las QSA del modelo base), con bloques MoE y tabla PLE de n-gramas |
| Parametros totales | 35B (heredados del modelo base Qwen/Qwen4-35B-A3B) |
| Parametros activos | 3B (heredados del modelo base, segun la nomenclatura A3B) |
| Longitud de contexto | Mas de 1M de tokens declarados; el autor indica O(1) hasta 16M |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en BF16; el modelo base soporta BF16 y FP8) |
| Idiomas soportados | Ingles, japones y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (sidecar mes_kv.safetensors de 10,80 MiB, 140 tensores BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina 30 capas Gated DeltaNet (estado recurrente fijo de 63,1 MiB, incluyendo convolucion e historial PLE) con 10 capas de atencion dispersa QSA en los indices 3, 7, 11, 15, 19, 23, 27, 31, 35 y 39. El adaptador MES-KV sustituye estas 10 capas por un esquema de particion disjunta: los tokens antiguos residen en un banco de 4096 slots con 2 cabezas KV nativas de GQA y acumuladores maestros FP32 con espejos de lectura BF16, mientras que los recientes se conservan textualmente en un anillo local circular BF16 de 2560 slots (W_loc = 2048) mas 256 tokens de staging. La compuerta Union-LSE de softmax unico pondera el banco frente al anillo local preservando la compuerta sigmoide post-atencion nativa de 256 dimensiones. Para prompts de menos de 2304 tokens, bank_end es 0 y la salida es identica bit a bit al modelo original.

La seleccion de tokens evictados usa una puntuacion de saliencia invariante en el tiempo (Value RMS x Key Novelty x Local Query-Alignment) con proteccion de tramos contiguos de 12 tokens para identificadores y numeros multi-token, evitando la amnesia FIFO en contextos muy largos. El entrenamiento se realizo conjuntamente sobre las 10 capas QSA con datos de licencia abierta (ODC-BY, Apache-2.0, CC-BY-SA-3.0 y MIT: web y QA en japones, codigo de sistemas y matematicas), sin datos sinteticos de LLM cerrados, mediante destilacion en cascada de Hyper-Connection de 4 ramas con cancelacion de deriva en forma cerrada y optimizacion con RC-Muon (Newton-Schulz-5) y AdamW.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de mas de 1M de tokens y memoria de estado constante.
- Razonamiento y matematicas: el autor reporta 37/40 en GSM8K con esfuerzo bajo.
- Seguimiento de instrucciones: 34/50 en prompt y 58/76 en instruccion en IFEval.
- Tool calling y function calling con json_schema: 17/20 en la evaluacion del autor.
- Recuperacion de informacion en contexto largo: 9/9 en passkey multi-profundidad a 2K, 4K y 8K.
- Decodificacion especulativa DFly2 de 7 tokens (MTP) integrada en qwenling, con tasas de aceptacion tau de 2,59 en contexto corto y 2,13 a 12K.
- Multilingue en ingles, japones y chino.
- Servidor HTTP/SSE compatible con OpenAI en qwenling, con soporte de tools, reasoning_content, json_schema y checkpoints de prefijo por DMA.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Analisis de repositorios completos: el modelo puede ingerir codebases de cientos de miles de tokens en una sola pasada gracias al contexto de 1M+ con memoria constante, sin fragmentar el contexto en trozos que pierdan referencias cruzadas entre ficheros.
- Atencion al cliente con historial largo: conversaciones multi-turno de dias o semanas que caben integras en el banco MES-KV, manteniendo el estado en 396,6 MiB en lugar de crecer con cada turno.
- Procesamiento de documentos legales o contractuales extensos: comparacion de clausulas entre documentos de gran tamano sin truncamiento, con la proteccion de tramos contiguos de 12 tokens para numeros de referencia e identificadores.
- Agentes autonomos con tool calling: el soporte de json_schema y el servidor compatible con OpenAI permiten integrar el modelo en bucles de agentes que acumulan observaciones de herramientas a lo largo de muchas iteraciones sin agotar la VRAM.
- Inferencia en hardware de consumo: despliegue en una unica RTX 5060 Ti de 16 GB con qwenling, habilitando casos de uso de contexto largo que en el modelo original requeririan GPUs de centro de datos.
- Generacion de codigo asistida en pipelines de CI/CD: el modelo puede revisar diffs y ficheros de contexto amplio dentro de un flujo automatizado, con cuantizacion del modelo base a FP8 o BF16 segun el presupuesto de memoria.
- Analisis de registros y trazas: ingestion de logs de sistemas extensos donde la memoria constante evita el OOM que el autor reporta en el modelo original por encima de 64K tokens.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, comparando el modelo original (Teacher, QSA BF16 con limite de 64K) y el adaptado (Student, MES-KV O(1) con limite de 1M), ambos con decodificacion especulativa DFly2 en una RTX 5060 Ti de 16 GB:

| Eje de evaluacion | Teacher (QSA BF16, 64K) | Student (MES-KV O(1), 1M) |
|---|---|---|
| VRAM asignada del motor (con DFly2) | 12,96 GB | 11,85-12,07 GB |
| Memoria GPU total viva (2K a 128K) | 13.939-13.952 MiB (>64K OOM) | 12.473-12.885 MiB (0,0 B/token de crecimiento) |
| Perplejidad held-out (2K) | 17,2889 | 17,2889 (delta 0,0000, identico bit a bit) |
| Perplejidad held-out (8K / 16K) | 6,3243 / 11,2240 | 6,3149 / 11,1566 |
| Perplejidad held-out (post-2304) | 10,4164 | 10,3433 |
| GSM8K (n=40, effort=low) | 38/40 (95,0%) | 37/40 (92,5%) |
| IFEval (n=50, prompt / instruccion) | 38/50 (76,0%) / 62/76 (81,6%) | 34/50 (68,0%) / 58/76 (76,3%) |
| Tool calling + json_schema (n=20) | 18/20 (90,0%) | 17/20 (85,0%) |
| Passkey multi-profundidad (2K/4K/8K) | 9/9 (100,0%) | 9/9 (100,0%) |
| Decodificacion DFly2 (corto / 12K) | 188,1 tok/s (tau=2,46) / 103,5 tok/s (tau=1,67) | 200,1 tok/s (tau=2,59) / 113,1 tok/s (tau=2,13) |

Ahorro de memoria KV declarado frente a QSA BF16: de 1,28 GiB a 396,6 MiB a 64K (-69,7%), de 5,00 GiB a 396,6 MiB a 256K (-92,3%) y de 20,00 GiB a 396,6 MiB a 1M (-98,1%). No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11,85-12,07 GB de VRAM asignada al motor con DFly2 en el runtime qwenling (configuracion Compact), con memoria total viva de 12,4-12,9 GB en el rango de 2K a 128K tokens.
- GPU recomendadas: RTX 5060 Ti de 16 GB (sm_120, Blackwell) es la unica configuracion evaluada por el autor. No hay datos publicados para A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, segun el autor, en una RTX 5060 Ti de 16 GB; no se declaran pruebas en tarjetas de 8 o 12 GB.
- Opciones de despliegue: qwenling (CLI interactiva y servidor HTTP/SSE compatible con OpenAI, Rust + CUDA Blackwell), y PyTorch/transformers con el modelo base Qwen/Qwen4-35B-A3B en BF16 o FP8 aplicando mes_kv_patcher.py. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 200,1 tok/s en contexto corto (tau=2,59) y 113,1 tok/s a 12K (tau=2,13) con DFly2 en la RTX 5060 Ti de 16 GB.
- Estado de memoria del adaptador: 63,1 MiB fijos en las 30 capas Gated DeltaNet y 396,6 MiB fijos en las 10 capas MES-KV, sin crecimiento por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MES-KV | 35B totales / 3B activos | Mas de 1M | O(1), 396,6 MiB fijos | Apache-2.0 | Hugging Face (repo del adaptador) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible en la informacion | O(T), 20,00 GiB a 1M en BF16 | Apache-2.0 | Hugging Face |
| Modelos comparables de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye otros modelos de la misma categoria con los que establecer una comparativa detallada; la unica comparacion disponible es la del adaptador frente a su propio modelo base, cuyos datos figuran en la seccion de benchmarks.

## Limitaciones y advertencias

- El repositorio tiene 0,0 GB de tamano y 0 descargas y 0 likes en el momento de la consulta; el sidecar de 10,80 MiB no aparece listado en el tamano del repo, por lo que conviene verificar la integridad de los ficheros antes de su uso.
- Todos los benchmarks y cifras de rendimiento proceden del autor; no hay evaluacion independiente.
- El adaptador solo se ha evaluado con el runtime qwenling en una RTX 5060 Ti de 16 GB (sm_120); el soporte en otras GPU o en transformers mediante mes_kv_patcher.py se describe pero no se acompana de resultados.
- Caida de rendimiento frente al modelo base en tareas de instrucciones y tool calling: IFEval baja de 76,0% a 68,0% en prompt y de 81,6% a 76,3% en instruccion; tool calling baja de 90,0% a 85,0%; GSM8K de 95,0% a 92,5%.
- La identidad bit a bit con el modelo base solo esta garantizada para prompts de menos de 2304 tokens; por encima de ese umbral entra en juego el banco MES-KV y las diferencias de perplejidad, aunque el autor reporta que mejora al Teacher en 8K, 16K y post-2304.
- Idiomas limitados a ingles, japones y chino; no se declara soporte de castellano.
- Riesgo de alucinacion no cuantificado en la informacion disponible; no hay datos de sesgos.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El modelo depende de un runtime especifico (qwenling) para el modo O(1) de 1M de contexto; en transformers el comportamiento del parche no esta cuantificado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/mikan-919/Qwen4-35B-A3B-MES-KV
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio qwenling: https://github.com/mikan-919/qwenling
