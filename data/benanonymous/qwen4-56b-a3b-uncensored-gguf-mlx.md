# benANONYMOUS/Qwen4-56B-A3B-Uncensored-GGUF.MLX

## Resumen

Qwen 4 56B A3B Uncensored es una distribucion comunitaria cuantizada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario benANONYMOUS. Se trata de una variante ablitetada (sin mecanismos de rechazo) y cuantizada en formatos GGUF y MLX, orientada a ejecucion local en llama.cpp y en entornos Apple Silicon. El repositorio combina el peso completo declarado en metadatos (56.376.690.560 parametros) con un etiquetado de "56B A3B" que sugiere una arquitectura de mezcla de expertos con aproximadamente 3.000 millones de parametros activos por token, aunque el propio autor advierte que esa designacion es nominal y que la configuracion real debe consultarse en los ficheros del repositorio.

La relevancia actual del modelo radica en su enfoque de cuantizacion mixta extrema: los ficheros IQ1_M (22,4 GB) e IQ3_M (26,8 GB) permiten cargar un modelo de mas de 56.000 millones de parametros en hardware de consumo con 16 GB de VRAM mas memoria del sistema, mediante una mezcla por capas y por expertos con proteccion selectiva de tensores criticos. El repositorio incluye tambien una disposicion "Strata" alternativa con tronco dividido, tabla PLE compartida, mmproj BF16 para vision y perfiles de residencia de expertos.

El pipeline declarado es image-text-to-text, por lo que el modelo conserva capacidades multimodales de entrada de imagen y texto. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de la familia Qwen4; diagrama de arquitectura no verificado en el repositorio |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | Aproximadamente 3.000 millones segun la designacion "A3B" del nombre; no confirmado en la configuracion |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_M, IQ3_M, IQ3_XXS, Q3_K_XL, Q5_K_XL, BF16 (GGUF y MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF, MLX; mmproj BF16 para vision |
| Tamano del repositorio | 1309,3 GB |
| Etiqueta de pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura MoE de la familia Qwen4. Esta distribucion comunitaria aplica un proceso de abliteracion (eliminacion de direcciones de rechazo en los pesos) seguido de cuantizacion mixta. El autor etiqueta el proceso con referencias a ist-daslab (GSQ, RCO), Unsloth, Huihui y Swift, lo que sugiere el uso de tecnicas de cuantizacion de precision mixta y ajuste posterior, aunque el repositorio no documenta el pipeline de entrenamiento ni el numero de tokens utilizados.

La innovacion tecnica principal de esta distribucion es el esquema de cuantizacion hibrida 1/3/5 clases sobre el modelo BF16: las compuertas (gates) se cuantizan a IQ1_M, los expertos down protegidos y los tensores pequenos a Q3/Q5, el token embedding y la salida a Q5_K, y la tabla PLE (n-gram) a IQ4_NL por una restriccion de forma (128 columnas, incompatible con bloques de 256). Los tensores 1-D de normas y router se copian en F32, `ple_conv1d` en F16, y se fijan en flotante `hc_*_fn` (F32), `engram_kv` e `indexer.proj` (BF16) por requisitos del motor. La copia Strata separa el tronco, comparte un fichero Engram en Q5_0 construido desde el tensor PLE BF16 e incluye un `expert-profile.bin` uniforme que puede recalibrarse.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento eficiente en tokens (etiquetas think, segun las etiquetas "reasoning", "efficient-thinking" y "token-efficient").
- Entrada multimodal imagen-texto (pipeline image-text-to-text y mmproj BF16 en la copia Strata).
- Soporte de agentes y razonamiento multi-paso (etiquetas "agentic" y "terminal-bench").
- Generacion de codigo, con enfasis declarado en tareas de terminal y entornos de linea de comandos.
- Comportamiento sin rechazos (abliterated/uncensored), con menor tasa de negativas.
- Cuantizacion mixta optimizada para inferencia local en llama.cpp y MLX.

## Casos de uso

- Asistente de terminal y automatizacion de shell: el modelo puede generar comandos y scripts para tareas de sistema y agentes de terminal, aprovechando su entrenamiento orientado a "terminal-bench" y su capacidad de razonamiento multi-paso.
- Desarrollo de codigo en local sin conexion: con los ficheros IQ1_M e IQ3_M se puede desplegar en un equipo de escritorio con GPU de 16 GB y RAM abundante, sin depender de APIs externas.
- Analisis de capturas de pantalla y documentos escaneados: la entrada image-text-to-text y el mmproj BF16 permiten extraer texto e interpretar interfaces en flujos de automatizacion.
- Investigacion en seguridad de modelos: al ser una variante abliterada, sirve para estudiar tasas de rechazo, sesgos y comportamientos no filtrados en entornos controlados.
- Prototipado de agentes autonomos: el soporte de razonamiento multi-paso y tool calling implicito en la familia Qwen4 permite construir pipelines de varios agentes en hardware de consumo.
- Despliegue en Apple Silicon para desarrollo de aplicaciones de escritorio: los builds MLX permiten ejecutar el modelo en Mac con memoria unificada, integrandolo en apps nativas.
- Evaluacion de tecnicas de cuantizacion extrema: el esquema 1/3/5 clases y la copia Strata sirven para medir el impacto de IQ1_M frente a IQ3_M en calidad y velocidad.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad de inferencia, no benchmarks de calidad. Hardware: AMD Ryzen 9 5950X (16c/32t), 121 GiB RAM, AMD Radeon RX 6800 XT 16 GB (gfx1030, ROCm/HIP), Ubuntu 26.04.1 LTS, ficheros en espejo ZFS de 2 discos HDD de 16 TB. Prompt de 860 tokens (chat API) o 836 tokens (modo generate Strata, IDs crudos). Generacion de 59-128 tokens, temperatura 0 (greedy), razonamiento desactivado, KV int8 (Q8).

| Build | Motor | Prefill | Decode |
|---|---|---:|---:|
| IQ1_M | Strata (motor nativo q4_lite, `--spec 2`, perfil uniforme) | 364 tok/s | 104 tok/s |
| IQ3_M | Strata | 308 tok/s | 71,5 tok/s |

El autor indica que todas las salidas fueron codigo correcto y completo para los prompts probados, con el modelo residente en RAM/VRAM. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para IQ1_M: 22,4 GB en un unico fichero (con PLE embebido); en la copia Strata, 10,3 GB de tronco mas fichero Engram compartido y mmproj.
- VRAM/RAM para IQ3_M: 26,8 GB en un unico fichero; en Strata, 14,7 GB de tronco mas Engram y mmproj.
- Variantes IQ3_XXS, Q3_K_XL, Q5_K_XL y BF16: no disponibles en cuanto a tamano de fichero exacto en la informacion proporcionada.
- GPU de referencia usada por el autor: AMD Radeon RX 6800 XT 16 GB (gfx1030, ROCm/HIP), con 121 GiB de RAM del sistema.
- Cabe en GPU de consumo si se combina VRAM y RAM del sistema; el autor indica que el conjunto de expertos cabe comodamente en memoria en ese equipo.
- Opciones de despliegue: llama.cpp (GGUF), motor Strata nativo (q4_lite, con `--spec 2`), y MLX para Apple Silicon.
- Latencia y throughput medidos: prefill 308-364 tok/s y decode 71,5-104 tok/s en el hardware indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen 4 56B A3B Uncensored (este) | 56,4 B (aprox. 3 B activos) | No disponible | GGUF, MLX, safetensors | Apache 2.0 | Decode 71,5-104 tok/s (RX 6800 XT, IQ1/IQ3) | Hugging Face, 15.208 descargas |
| Qwen/Qwen4-35B-A3B (base) | No disponible | No disponible | No disponible | Apache 2.0 | No disponible | Hugging Face |
| Repositorio Huihui-AI Qwen4 35B A3B abliterated GGUF | No disponible | No disponible | GGUF | No disponible | No disponible | Hugging Face (referencia del autor) |

La comparativa con otras alternativas de la misma categoria MoE abliterada no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: la reduccion de rechazos no implica que las salidas sean precisas, seguras, legales o apropiadas; es necesario revisar las salidas antes de usarlas.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de calidad publicados.
- La identidad del modelo es incierta: el autor advierte que la designacion "56B A3B" es nominal y que el repositorio Huihui-AI vinculado corresponde a un modelo Qwen4 35B A3B abliterado distinto, no a este build.
- El diagrama de arquitectura del repositorio es un esquema conceptual de inferencia MoE, no una verificacion capa por capa del checkpoint.
- El autor no proporciona comandos de lanzamiento copiables porque los nombres exactos de fichero, la configuracion de contexto y las versiones de runtime compatibles no se han establecido de forma independiente.
- La distribucion de ficheros por variante (IQ3_XXS, Q3_K_XL, Q5_K_XL, BF16) debe confirmarse contra los directorios subidos; no hay garantia de disponibilidad completa.
- La cuantizacion IQ1_M a 1 bit por peso puede degradar la calidad frente a IQ3_M o BF16, aunque no se publican datos cuantitativos al respecto.
- Los idiomas soportados no estan documentados.
- Aunque la licencia declarada es Apache 2.0, el uso comercial de una variante abliterada debe evaluarse frente a politicas de proveedor y requisitos legales del caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/benANONYMOUS/Qwen4-56B-A3B-Uncensored-GGUF.MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Discord comunitario: https://discord.gg/nW6XkHmd3W
- YouTube del autor: https://www.youtube.com/@frozennorthproductions
