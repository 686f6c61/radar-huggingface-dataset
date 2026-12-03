# ahpah/Nanbeige4.3-33B-RVN-Heretic-GPTQuant-12GB-MTP-GGUF

## Resumen

Nanbeige4.3-33B-RVN-Heretic-GPTQuant-12GB-MTP-GGUF es una cuantizacion GGUF de precision mixta del checkpoint Nanbeige 4.3 33B RVN Heretic Abliterated, publicada por el usuario ahpah. El objetivo es permitir ejecutar un modelo denso de 33.800 millones de parametros en una unica GPU de 12 GB de VRAM, algo que normalmente requeriria al menos 24 GB. El repositorio ocupa 10,6 GB y el archivo GGUF principal pesa 10,63 GB (9,90 GiB).

La innovacion principal es la combinacion de dos tecnicas: GPTQuant, un esquema de cuantizacion tensor a tensor que selecciona codificaciones mixtas minimizando el error de reconstruccion ponderado por activaciones, y una cabeza de prediccion multi-token (MTP) integrada de 390 MB que actua como decodificador especulativo. El runtime verifica cada token propuesto por la cabeza MTP con el modelo objetivo, manteniendo la calidad de salida mientras acelera la decodificacion.

El modelo base es una version abliterated (sin mecanismos de rechazo) del Nanbeige 4.3 33B, orientada a conversacion y generacion de texto en ingles y chino. La licencia de los pesos es Apache 2.0, mientras que el parche de llama.cpp y la DLL incluidos usan licencia MIT. Es relevante para desarrolladores que quieran desplegar un modelo de 33B en hardware de consumo con un rendimiento medido de 42,4 tokens/s a contexto de 8K en una RTX 5070.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (grafo Llama) con cabeza MTP integrada |
| Parametros totales | 33.812.645.888 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens probados de forma estable; 12.288 tokens probados con menor rendimiento |
| Tipos de cuantizacion | GPTQuant mixto (precision mixta tensor a tensor); tensores empaquetados procedentes de variantes GGUF del mismo checkpoint; caches KV Q4_0; cabeza MTP con matrices Q4_K y normalizacion F32 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 (pesos); MIT (parche de runtime llama.cpp y DLL) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer denso con grafo Llama, compuesto por 52 bloques de transformer (54 capas reportadas en el offload). Sobre el modelo base se integra una cabeza de prediccion multi-token (MTP) de 390 MB, entrenada por la comunidad (Applepie69, ronda 3) para el Nanbeige 4.3 33B original. Esta cabeza comparte los embeddings de tokens y los pesos de salida con el modelo objetivo, y el runtime usa el modelo objetivo para verificar cada token propuesto, lo que constituye una forma de decodificacion especulativa con verificacion.

El proceso de cuantizacion GPTQuant evaluo codificaciones candidatas segun el error de reconstruccion ponderado por activaciones sobre filas de referencia muestreadas en los 52 bloques, y selecciono una mezcla bajo un presupuesto de tamano. Los tensores empaquetados provienen de variantes GGUF del mismo checkpoint base. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. El modelo base es una version abliterated, lo que implica que se han eliminado los mecanismos de rechazo del modelo original.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y resolucion de problemas (probado con prompts de matematicas y prosa).
- Generacion de codigo (probado con prompts de codigo en la validacion).
- Recuperacion en contexto largo: recupero correctamente una clave en un prompt de 9.780 tokens con contexto configurado de 12.288 tokens.
- Decodificacion especulativa mediante cabeza MTP con verificacion por el modelo objetivo, manteniendo respuestas identicas a las ejecuciones sin MTP en las pruebas realizadas.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidad de ejecucion en llama.cpp con Flash Attention y caches KV cuantizados Q4_0.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes multi-paso, vision o audio en la informacion proporcionada.
- El modelo es abliterated (sin rechazos), lo que afecta a su comportamiento en contenido sensible.

## Casos de uso

- Despliegue local en GPU de consumo: un desarrollador con una RTX 5070 de 12 GB puede ejecutar un modelo de 33B a 42,4 tokens/s con contexto de 8K, usando el launcher incluido y el runtime parcheado, sin necesidad de hardware de datacenter.
- Asistente de programacion en estacion de trabajo: el modelo genera codigo y puede integrarse en editores o terminales locales mediante llama-server, aprovechando la velocidad de decodificacion para autocompletado y explicacion de codigo en ingles.
- Procesamiento de documentos largos en chino e ingles: con contexto de hasta 12.288 tokens y recuperacion verificada en prompts de casi 10.000 tokens, es adecuado para resumir o extraer informacion de articulos y manuales.
- Chat conversacional sin filtros para investigacion: al ser una version abliterated, se usa en entornos de investigacion sobre comportamiento de modelos sin mecanismos de rechazo, con las precauciones eticas correspondientes.
- Prototipado rapido en Windows con CUDA: el repositorio incluye DLL precompilada para llama.cpp b12777 (commit caea914e9) Windows x64 CUDA 13.5 y un lanzador que configura 8.192 de contexto, MTP de profundidad uno, Flash Attention y caches KV Q4_0, lo que reduce el tiempo de puesta en marcha.
- Evaluacion de tecnicas de cuantizacion: investigadores que comparan GPTQuant frente a IQ2_XS e IQ2_XXS pueden usar el modelo y los datos de validacion incluidos (perplejidad en WikiText-2) para estudiar el compromiso entre tamano y calidad.
- Servicio de inferencia ligero en un solo nodo: con 11.487 MiB de VRAM pico a 8K, se puede desplegar como servidor local con un solo slot para equipos pequenos o demos.

## Benchmarks y rendimiento

Rendimiento de decodificacion medido en RTX 5070 12 GB (Windows, CUDA, cuatro prompts greedy de matematicas, codigo, prosa y recuperacion en contexto largo):

| Contexto configurado | GPTQuant sin MTP | GPTQuant con MTP | VRAM pico total con MTP |
|---|---:|---:|---:|
| 8.192 tokens | 31,1 tok/s | 42,4 tok/s | 11.487 MiB |
| 12.288 tokens | 35,2 tok/s | 38,1 tok/s | 11.772 MiB |

Calidad (perplejidad en una muestra corta de WikiText-2, menor es mejor):

| Variante | Perplejidad |
|---|---:|
| GPTQuant (este modelo) | 27,25 |
| IQ2_XS (mismo checkpoint) | 26,98 |
| IQ2_XXS (mismo checkpoint) | 28,65 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,5 GB a contexto de 8K y 11,8 GB a 12K con MTP y caches KV Q4_0, segun las mediciones del autor.
- GPU recomendadas: RTX 5070 12 GB (probada); cualquier GPU NVIDIA con al menos 12 GB de VRAM y soporte CUDA 13.5 deberia poder ejecutar el runtime incluido.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas (RTX 5070, RTX 4070 Ti, RTX 3090, etc.). No cabe en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp (version b12777, commit caea914e9, con parche especifico para el grafo Llama denso de Nanbeige); llama-server incluido en el paquete; el autor no menciona soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: 42,4 tok/s a 8K y 38,1 tok/s a 12K con MTP en RTX 5070; sin MTP, 31,1 tok/s a 8K y 35,2 tok/s a 12K.
- Nota: el offload completo de las 54 capas reportadas requiere el parche de llama.cpp incluido; la DLL suministrada es solo para Windows x64 CUDA 13.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Nanbeige 4.3 33B GPTQuant MTP) | 33,8B denso | 8K-12K probado | 42,4 tok/s a 8K en RTX 5070; perplejidad 27,25 | Apache 2.0 | GGUF en Hugging Face |
| Nanbeige 4.3 33B RVN Heretic IQ2_XS | 33,8B denso | No disponible | Perplejidad 26,98 en la misma muestra | Apache 2.0 (heredada) | GGUF en Hugging Face |
| Nanbeige 4.3 33B RVN Heretic IQ2_XXS | 33,8B denso | No disponible | Perplejidad 28,65 en la misma muestra | Apache 2.0 (heredada) | GGUF en Hugging Face |

No se dispone de datos de rendimiento (tok/s, VRAM) de las variantes IQ2_XS e IQ2_XXS en la informacion proporcionada, por lo que la comparativa se limita a perplejidad y licencia.

## Limitaciones y advertencias

- El modelo es una version abliterated: no aplica mecanismos de rechazo, lo que puede producir contenido inapropiado o danino; no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La cuantizacion mixta introduce una perdida de calidad medible: la perplejidad (27,25) es ligeramente peor que la de IQ2_XS (26,98), aunque mejor que IQ2_XXS (28,65).
- El contexto maximo probado es de 12.288 tokens con rendimiento degradado (38,1 frente a 42,4 tok/s a 8K); no se garantiza estabilidad mas alla de ese limite.
- El runtime requiere un parche especifico de llama.cpp y una DLL precompilada solo para Windows x64 CUDA 13.5; no hay soporte documentado para Linux, macOS ni otras versiones de CUDA.
- La cabeza MTP es un componente entrenado por la comunidad y verificado por el modelo objetivo; su comportamiento en produccion a gran escala no esta documentado.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero el parche y la DLL del runtime son MIT; conviene revisar el archivo NOTICE para atribuciones y modificaciones.
- El modelo base es una modificacion no oficial del Nanbeige 4.3 33B original; no hay garantias del desarrollador original sobre esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ahpah/Nanbeige4.3-33B-RVN-Heretic-GPTQuant-12GB-MTP-GGUF
- Descarga del GGUF: https://huggingface.co/ahpah/Nanbeige4.3-33B-RVN-Heretic-GPTQuant-12GB-MTP-GGUF/resolve/main/Nanbeige4.3-33B-RVN-Heretic-GPTQuant-12GB-MTP.gguf
- Datos de validacion MTP: validation/mtp.json (en el repositorio)
- Layout por tensor GPTQuant: validation/gptquant-layout.json (en el repositorio)
- Modelo base: https://huggingface.co/0bserverx/Nanbeige4.3-33B-RVN-Heretic-Abliterated-Uncensored
- Cuantizaciones de origen: https://huggingface.co/0bserverx/Nanbeige4.3-33B-RVN-Uncensored-Heretic-Abliterated-RCO-GGUF/tree/84cb647ca6875f66ee1518691bc5aab1da7c83a3
- Checkpoint de la cabeza MTP: https://huggingface.co/applepie69/Nanbeige4.3-33B-MTP-1101/tree/376c8341b19e72754624df1d28de89c99ac8dbab
- Paquete llama.cpp b12777 Windows x64 CUDA 13.5: https://github.com/ggml-org/llama.cpp/releases/download/b12777/llama-b12777-bin-win-cuda-13.5-x64.zip
- Runtime CUDA para llama.cpp: https://github.com/ggml-org/llama.cpp/releases/download/b12777/cudart-llama-bin-win-cuda-13.5-x64.zip
- Parche de runtime: runtime/nanbeige-llama-mtp.patch (en el repositorio)
- Notas de runtime: runtime/README.md (en el repositorio)
- Atribucion y modificaciones: NOTICE (en el repositorio)
