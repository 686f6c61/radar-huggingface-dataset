# goodbadwolf/Qwythos-27B-v1-NVFP4.Basalt

## Resumen

Qwythos-27B-v1-NVFP4.Basalt es un empaquetado en formato Basalt del modelo Qwythos-27B-v1 de Empero, una cuantizacion NVFP4 de 4 bits realizada por CocaKova y repackeada por goodbadwolf con el conversor de Basalt v0.7.3. El objetivo es ejecutar un modelo denso de 27B parametros con contexto largo en una unica GPU de consumo, en concreto una RTX 4090 de 24 GB, para tareas de escritura academica y revision de textos.

La arquitectura subyacente es Qwen3.5 densa, con cabezal de prediccion multi-token (MTP) nativo restaurado en BF16 por CocaKova y reconvertido a Q8_0 en este empaquetado, y con proyector de vision incluido. El archivo `.basalt` pesa 17,68 GiB e incluye tokenizer, plantilla de chat, proyector de vision y el modelo de decodificacion especulativa, de modo que no hace falta descargar componentes adicionales.

Su relevancia inmediata es practica: el autor reporta 150k de contexto con KV cache INT8 en una RTX 4090 con un pico de 22.694 MiB de VRAM, generando 79,2 tokens/s tras un prompt de 140k tokens. La licencia es Apache 2.0 y el modelo base es `empero-ai/Qwythos-27B-v1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5, transformer denso de 27B (con cabezal MTP y proyector de vision) |
| Parametros totales | 27B (denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 150k en RTX 4090 con KV cache INT8; hasta 262k en RTX PRO 6000 con KV cache FP16 |
| Tipos de cuantizacion | NVFP4 (pesos); KV cache INT8 o FP16; proyecciones MTP en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (archivo unico de 17,68 GiB), derivado de shards safetensors NVFP4 |
| Libreria | basalt |
| Tamano del repo | 19,0 GB |
| Modelo base | empero-ai/Qwythos-27B-v1 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso Qwen3.5 de 27B parametros, sin mezcla de expertos, por lo que todos los parametros se activan en cada token. Sobre esa base, CocaKova aplico cuantizacion NVFP4 (formato de punto flotante de 4 bits de NVIDIA, orientado a GPU Ada y Blackwell) y restauro el cabezal MTP original en BF16. El conversor de Basalt v0.7.3 repackeo los pesos NVFP4 y convirtio las proyecciones del cabezal MTP a Q8_0, todo dentro de un unico archivo `.basalt` junto con tokenizer, plantilla de chat y proyector de vision.

La innovacion tecnica aprovechada en la conversion es el cabezal de prediccion multi-token (MTP) nativo, que actua como mecanismo de decodificacion especulativa para aumentar el throughput sin un modelo draft independiente. Buena parte de la ganancia de velocidad depende de la tasa de aceptacion de los tokens propuestos por ese cabezal. El autor desconoce los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, si hubo RLHF o DPO); la informacion disponible no incluye esos detalles.

## Capacidades

- Generacion de texto en contexto muy largo: el autor valida 140k-150k tokens de prompt en 24 GB de VRAM.
- Escritura academica y revision de textos, el caso de uso declarado por el autor.
- Tool calling y function calling: validado por el autor, aunque sin datos cuantitativos.
- Conversaciones concurrentes: validado por el autor, sin detalles de configuracion.
- Decodificacion especulativa mediante cabezal MTP nativo incluido en el paquete.
- Capacidades de vision: el proyector de vision esta incluido, pero el autor no ha evaluado la calidad de imagen de esta conversion.
- Soporte multilingue: no disponible (no se detallan los idiomas del modelo base).
- Razonamiento en varios pasos y agentes: no disponible como capacidad documentada explicitamente.

## Casos de uso

- **Escritura academica y revision de manuscritos**: uso principal declarado por el autor. La ventana de 150k tokens permite cargar articulos completos, bibliografia y borradores extensos en una sola pasada sobre una RTX 4090, manteniendo coherencia estilistica a lo largo del documento.
- **Analisis de repositorios o documentos tecnicos largos**: con 140k tokens de contexto el modelo puede resumir o responder preguntas sobre conjuntos de archivos extensos sin trocear el input, y a 79,2 tokens/s tras un prompt de 140k la respuesta llega en un tiempo util incluso en GPU de consumo.
- **Asistente local con tool calling**: el autor verifica que el modelo emite llamadas a herramientas; puede montarse un servidor OpenAI-compatible en local (Basalt listen en `http://127.0.0.1:8080`) para integrar agentes o scripts que consulten APIs sin salir de la maquina.
- **Servicio multiusuario de baja cola en hardware propio**: la combinacion de MTP, KV cache INT8 y 22,7 GiB de VRAM permite servir varias conversaciones concurrentes en una RTX 4090 con 150k de contexto, adecuado para equipos pequenos con requisitos de privacidad.
- **Generacion de codigo y documentacion tecnica**: el modelo base Qwen3.5 y el soporte de tool calling lo hacen util para pipelines de asistencia a la programacion, aunque no hay benchmarks publicados de HumanEval en la informacion disponible.
- **Reescritura y correccion de textos largos con tono controlado**: las recomendaciones de muestreo del autor (temperature 0,6, top_p 0,95, top_k 20, penalizacion de repeticion 1,05) estan definidas para escritura y producen salidas estables en tareas de parafraseo y edicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. El autor solo reporta mediciones de inferencia propias, con decodificacion greedy (temperature 0), cache de prompt vacia y ambas GPU limitadas a 300 W:

| GPU | Contexto / KV cache | Prompt | Prefill (tokens/s) | Generacion (tokens/s) | VRAM pico |
|---|---|---|---|---|---|
| RTX 4090, 24 GB (Basalt-RTX40 v0.3.10) | 150k / INT8 | 1k | 1.916 | 111,2 | 22.694 MiB |
| RTX 4090, 24 GB | 150k / INT8 | 80k | 2.705 | 92,8 | 22.694 MiB |
| RTX 4090, 24 GB | 150k / INT8 | 140k | 2.332 | 79,2 | 22.694 MiB |
| RTX PRO 6000 Blackwell Max-Q, 96 GB (Basalt v0.7.3) | 262k / FP16 | 1k | 7.779 | 181,7 | 33.658 MiB |
| RTX PRO 6000 Blackwell Max-Q | 262k / FP16 | 80k | 5.551 | 144,8 | 33.658 MiB |
| RTX PRO 6000 Blackwell Max-Q | 262k / FP16 | 140k | 3.647 | 116,8 | 33.658 MiB |
| RTX PRO 6000 Blackwell Max-Q | 262k / FP16 | 240k | 2.407 | 83,5 | 33.658 MiB |

Advertencia del autor: las dos GPU usan builds de motor y precision de KV cache distintas, por lo que las cifras no son directamente comparables entre si, y la velocidad varia con la tasa de aceptacion del cabezal MTP.

## Requisitos de hardware

- **VRAM minima estimada**: 17,68 GiB para los pesos NVFP4; con KV cache INT8 y 150k de contexto cabe en 24 GB (pico medido de 22.694 MiB).
- **GPU recomendadas**: RTX 4090 (24 GB, build Basalt-RTX40 v0.3.10), RTX PRO 6000 Blackwell Max-Q (96 GB, build Basalt v0.7.3 con contexto 262k y KV cache FP16). Ambos builds estan probados en Linux.
- **GPU de consumo**: si cabe en una RTX 4090 gracias a NVFP4; en GPUs sin soporte nativo de NVFP4 (Ampere, Turing) no hay datos de funcionamiento disponibles.
- **Opciones de despliegue**: unicamente el motor Basalt con el archivo `.basalt` (subcomando `basalt serve`), que expone una API compatible con OpenAI. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- **Arranque recomendado**: `bin/basalt serve <archivo> --alias qwythos-27b-v1 --kv int8 --max-context 8192`, ampliando el contexto segun la VRAM disponible; el servidor escucha por defecto en `http://127.0.0.1:8080`.
- **Latencia y throughput**: 111,2 tokens/s con prompt de 1k y 79,2 tokens/s con prompt de 140k en RTX 4090; 181,7 y 116,8 tokens/s en RTX PRO 6000 para los mismos tamaños de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| goodbadwolf/Qwythos-27B-v1-NVFP4.Basalt | 27B denso | Hasta 150k en 24 GB (262k en 96 GB) | NVFP4, MTP en Q8_0 | Apache 2.0 | 79,2-111,2 tokens/s en RTX 4090 |
| CocaKova/Qwythos-27B-v1-NVFP4 | 27B denso | No disponible | NVFP4, MTP en BF16 | Apache 2.0 (heredada del base) | No disponible |
| empero-ai/Qwythos-27B-v1 | 27B denso | No disponible | BF16 (original) | Apache 2.0 | No disponible |

No se han encontrado en la informacion proporcionada otras alternativas de la misma categoria con datos comparables de benchmarks o rendimiento. La diferencia entre las tres entradas es unicamente el nivel de empaquetado: el original en BF16, la cuantizacion NVFP4 intermedia y el repack en `.basalt` de archivo unico.

## Limitaciones y advertencias

- La calidad de vision no esta evaluada: el proyector esta incluido, pero el autor no ha comprobado la calidad de imagen de esta conversion.
- El rendimiento depende de la tasa de aceptacion del cabezal MTP; las cifras publicadas corresponden a prompts concretos de sintesis en Markdown con decodificacion greedy, no a cargas generales.
- Las mediciones se realizaron sobre dos configuraciones de motor y precision de KV cache distintas, y los resultados no son extrapolables directamente entre GPU.
- No hay datos de entrenamiento, composicion del dataset ni procesos de alineacion; no se puede auditar que sesgos arrastra el modelo base.
- No se detallan los idiomas soportados por el modelo base.
- En el repositorio figuran 0 descargas y 0 likes; es un empaquetado reciente y sin validacion de la comunidad.
- La conversion se probo solo en Linux con builds especificos de Basalt (v0.3.10 para RTX 40 y v0.7.3); otras GPU o versiones del motor no estan verificadas.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base (Qwythos-27B-v1) y de la cuantizacion intermedia deberian revisarse por separado antes de produccion.
- No hay benchmarks estandar publicados, por lo que la eleccion frente a alternativas debe basarse en pruebas propias.
- La exportacion se hizo con un conversor que espera shards safetensors numerados; el autor tuvo que crear enlaces simbolicos por la separacion de pesos principales y cabezal MTP en el checkpoint NVFP4 original.

## Enlaces

- Hugging Face: https://huggingface.co/goodbadwolf/Qwythos-27B-v1-NVFP4.Basalt
- Cuantizacion NVFP4 de CocaKova: https://huggingface.co/CocaKova/Qwythos-27B-v1-NVFP4
- Revision concreta del checkpoint usado: https://huggingface.co/CocaKova/Qwythos-27B-v1-NVFP4/tree/bec0fb515b4e0c836a37cc6e74cc5bf50e8fe5cf
- Modelo base: https://huggingface.co/empero-ai/Qwythos-27B-v1
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Build Basalt v0.7.3: https://github.com/jesdga95/basalt/releases/tag/v0.7.3
- Arbol de codigo del conversor v0.7.3: https://github.com/jesdga95/basalt/tree/fc721dec25adfb0ea7fb1dcbc2bd05c6508599af
- Build Basalt-RTX40 v0.3.10: https://github.com/FahadAlAlawi/Basalt-RTX40/releases/tag/Basalt-RTX40-v0.3.10
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
