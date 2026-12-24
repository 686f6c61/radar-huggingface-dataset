# luluw/Gemma-4-26B-A4B-NVFP4-en-ne-latin_ne-80k-trim

## Resumen

`luluw/Gemma-4-26B-A4B-NVFP4-en-ne-latin_ne-80k-trim` es una variante de `nvidia/Gemma-4-26B-A4B-NVFP4` (a su vez derivada de `google/gemma-4-26B-A4B-it`) en la que se ha recortado el vocabulario del tokenizador de 262.144 a 81.920 tokens, eliminando 507.510.784 parametros del embedding y de la cabeza de salida. El modelo base es un Gemma 4 de 26.000 millones de parametros totales y 4.000 millones activos (arquitectura MoE, segun la nomenclatura A4B) cuantizado en NVFP4 con NVIDIA ModelOpt.

El autor (luluw) no reentrena los pesos: copia las filas de embedding supervivientes y mantiene bit a bit identicos los expertos NVFP4, las escalas, el router, la atencion y la torre de vision. El objetivo es reducir el checkpoint de 18,78 GB a 17,77 GB y recortar el coste de la capa de embedding, manteniendo cobertura completa de ingles, nepali (devanagari y romanizado), codigo, matematicas y emoji, a costa de descartar CJK, cirilico, arabe y otros sistemas de escritura.

Es relevante porque demuestra una tecnica de optimizacion de inferencia poco habitual: el recorte de vocabulario aplicado sobre un modelo ya cuantizado en FP4, con verificacion de fertilidad (tokens por cada 1.000 caracteres) y de preservacion de tokens especiales, de plantilla de chat y de etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4, variante A4B) con torre de vision; cuantizacion NVFP4 via NVIDIA ModelOpt |
| Parametros totales | 26B (segun denominacion del modelo base; recuento no verificado) |
| Parametros activos | 4B (segun denominacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits de punto flotante, formato NVIDIA); el repo se etiqueta tambien como 8-bit |
| Idiomas soportados | Ingles y nepali (devanagari y romanizado); codigo y matematicas como dominios adicionales |
| Licencia | Apache 2.0 (license_link: ai.google.dev/gemma/apache_2) |
| Formato de pesos | safetensors (libreria Model Optimizer; config de cuantizacion `hf_quant_config.json`) |
| Tamano del repositorio | 17,8 GB (checkpoint recortado: 17,77 GB frente a 18,78 GB del original) |
| Vocabulario | 81.920 tokens (original: 262.144); embedding atado `[81920, 2816]` |
| Tokenizador | BPE estilo SentencePiece con byte fallback, sin `<unk>`; vocabulario y merges podados |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de Google DeepMind, con 26B de parametros totales y 4B activos por token, e incluye torre de vision (se conservan los tokens de imagen y audio en el vocabulario). La cuantizacion NVFP4 la realiza NVIDIA con ModelOpt sobre la variante instruct (`google/gemma-4-26B-A4B-it`); el autor de esta ficha no aporta datos sobre el entrenamiento original (tokens, composicion del dataset, RLHF/DPO), por lo que esos detalles deben consultarse en el informe tecnico de Gemma 4.

La innovacion de esta variante es el recorte de vocabulario. Se seleccionan primero de forma forzada los tokens especiales, los identificadores referenciados en las configuraciones, los 256 tokens de byte, ASCII corto, runs de espacios y operadores, una lista semilla de palabras clave de codigo/SQL/shell/LaTeX, todos los emoji (1.691 tokens, incluidos ZWJ, tonos de piel, banderas, keycaps y piezas de tag) y todos los tokens vistos en renders de la plantilla de chat. El resto se rellena por frecuencia ponderada (cierre de merges) con un filtro que solo admite ASCII, Latin-1, griego, devanagari, puntuacion, simbolos matematicos y emoji.

Las fuentes y pesos usados para el recuento son: ingles 0,25 (FineWeb-2 trimming), nepali 0,20 (FineWeb-2) y 0,15 (archivo propio), Python 0,10 (codeparrot-clean), codigo multilenguaje 0,10 (Magicoder-OSS-Instruct-75K), instrucciones de codigo 0,05 (CodeFeedback-Filtered-Instruction), razonamiento de codigo 0,10 (OpenCodeReasoning), stack 0,05 (markdown), codigo local 0,07, matematicas 0,04 (MetaMathQA) y 0,06 (OpenR1-Math-220k), y chat 0,05. Los identificadores de tokens especiales, chat, think, tool-call, imagen y audio se conservan todos y se reasignan en `config.json` y `generation_config.json`; la plantilla de chat no cambia.

## Capacidades

- Generacion de texto conversacional en ingles y nepali (devanagari y romanizado).
- Razonamiento y matematicas: se preservan tokens de LaTeX, operadores ASCII, griego y simbolos matematicos, flechas y dibujo de cajas.
- Generacion y razonamiento sobre codigo en Python, JS/TS, C/C++, Java, Go, Rust, shell, SQL, HTML/CSS, JSON/YAML y Markdown.
- Soporte de tool calling / function calling: se conservan todos los tokens de tool-call del modelo base.
- Modo de razonamiento con etiquetas think, preservadas integramente.
- Capacidades multimodales heredadas del base: se mantienen los tokens de imagen y audio (torre de vision intacta bit a bit).
- Soporte de emoji completo (1.691 tokens) para conversacion informal.
- Byte fallback activo: cualquier texto fuera del vocabulario recortado (CJK, cirilico, arabe, tailandes, hebreo, otros indicos, acentos mas alla de Latin-1) sigue siendo codificable, pero con muchos mas tokens.

## Casos de uso

- Atencion al cliente bilingue ingles-nepali: el modelo conserva el 98,17 % de las ocurrencias de tokens en ingles y el 99,47 % en nepali devanagari, de modo que las conversaciones multi-turno no degradan su eficiencia de tokenizacion (ratio de fertilidad 1,030 en ingles y 1,001 en nepali).
- Asistentes de codigo en produccion: con tool calling y tokens de codigo preservados (99,44 % en Python, 99,48 % en codigo multilenguaje), puede integrarse en pipelines de CI/CD para revision, generacion de tests o explicacion de errores.
- Razonamiento matematico asistido: la preservacion de LaTeX y simbolos (99,81 % en MetaMath, 99,76 % en OpenR1) permite resolver problemas paso a paso con etiquetas think y salida verificable.
- Despliegue en GPU Blackwell con VRAM limitada: el checkpoint de 17,77 GB en NVFP4 y los 4B de parametros activos lo hacen apto para servidores con una sola GPU de nueva generacion, reduciendo el coste de la capa de embedding al recortar 507,5 M de parametros.
- Analisis de documentos con imagenes: la torre de vision y los tokens de imagen se conservan bit a bit, por lo que se puede usar para OCR, extraccion de tablas o descripcion de capturas en ingles y nepali.
- Agentes multi-paso con herramientas: los tokens de tool-call y de plantilla de chat son identicos al original (129/129 renders de plantilla verificados), lo que permite reutilizar los mismos prompts y parsers del modelo base.
- Traduccion y normalizacion de nepali romanizado a devanagari: el vocabulario cubre ambos registros (99,57 % de ocurrencias en el archivo propio de nepali).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos aportados son de eficiencia de tokenizacion y preservacion de vocabulario:

| Fuente | Ocurrencias conservadas | Tokens unicos conservados | Tokens/1.000 car. (original -> recortado) | Ratio |
|---|---|---|---|---|
| Ingles (FineWeb) | 98,17 % | 58.612 / 93.203 | 229,5 -> 236,4 | 1,030 |
| Nepali devanagari (FineWeb-2) | 99,47 % | 24.832 / 37.088 | 344,6 -> 344,8 | 1,001 |
| Nepali archivo propio | 99,57 % | 38.889 / 45.335 | 291,9 -> 294,3 | 1,008 |
| Python | 99,44 % | 43.381 / 57.794 | 291,4 -> 296,3 | 1,017 |
| Codigo multilenguaje | 99,48 % | 33.728 / 41.444 | 246,4 -> 250,1 | 1,015 |
| Instrucciones de codigo | 99,76 % | 23.545 / 26.663 | 256,5 -> 259,0 | 1,010 |
| Razonamiento de codigo | 99,94 % | 13.378 / 14.244 | 265,6 -> 267,3 | 1,006 |
| Shell / JSON / YAML / Markdown | 93,54 % | 35.579 / 58.460 | 308,4 -> 384,0 | 1,245 |
| Codigo local | 99,64 % | 29.496 / 33.748 | 309,3 -> 312,0 | 1,009 |
| Matematicas (MetaMath) | 99,81 % | 12.489 / 13.573 | 334,2 -> 338,6 | 1,013 |
| Matematicas (OpenR1) | 99,76 % | 11.291 / 12.730 | 363,2 -> 366,7 | 1,010 |
| Renders de plantilla de chat | 100,00 % | 228 / 228 | 257,0 -> 257,4 | 1,001 |

Verificaciones declaradas: 24/24 tokens anadidos/especiales preservados, 129/129 renders de plantilla identicos al original, round-trip de decodificacion identico en todas las fuentes, y todas las fuentes por debajo del limite de fertilidad 1,15 excepto shell/JSON/YAML/Markdown (donde se descartan a proposito los comentarios no ingleses).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,8 GB solo para pesos (el checkpoint ocupa 17,77 GB), mas overhead de activaciones y cache KV; no se especifica la longitud de contexto, por lo que el margen adicional depende de la ventana usada.
- GPU recomendadas: NVIDIA Blackwell, requisito explicito del modelo base NVFP4 (los kernels NVFP4 de ModelOpt solo estan disponibles en esa generacion). En GPUs anteriores (Hopper, Ada, Ampere) no hay soporte nativo NVFP4 y seria necesario de-cuantizar o usar otro checkpoint.
- No cabe en GPUs de consumo convencionales (RTX 4090, 24 GB) por el requisito de arquitectura Blackwell, aunque el tamano de pesos encajaria teoricamente en 24 GB.
- Opciones de despliegue: la model card solo indica "Same as the base model (NVIDIA Blackwell...)", sin detallar frameworks. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| luluw/Gemma-4-26B-A4B-NVFP4-en-ne-latin_ne-80k-trim | 26B totales / 4B activos | no disponible | 81.920 | NVFP4 | Apache 2.0 | Hugging Face (0 descargas, 1 like) |
| nvidia/Gemma-4-26B-A4B-NVFP4 | 26B totales / 4B activos | no disponible | 262.144 | NVFP4 | Apache 2.0 | Hugging Face (NVIDIA) |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | 262.144 | BF16 (presumible, no confirmado) | Apache 2.0 | Hugging Face (Google) |

La variante recortada reduce el checkpoint en unos 1,01 GB y elimina 507,5 M de parametros de embedding respecto a la version de NVIDIA, manteniendo identicos los expertos cuantizados. Frente al modelo original de Google, el ahorro de memoria es mayor al estar en NVFP4, a cambio de perder cobertura de escrituras no latinas. No se dispone de datos de rendimiento comparativo entre las tres versiones.

## Limitaciones y advertencias

- Perdida de cobertura de escrituras: CJK, cirilico, arabe, tailandes, hebreo, otros sistemas indicos y acentos mas alla de Latin-1 quedan fuera del vocabulario; siguen siendo codificables por byte fallback, pero con un aumento notable del numero de tokens y, previsiblemente, de coste y latencia.
- Degradacion en shell/JSON/YAML/Markdown: el ratio de fertilidad sube a 1,245 (por encima del limite objetivo de 1,15) porque se descartan comentarios no ingleses.
- Segmentacion distinta: cuando todos los tokens sobreviven, el split no siempre coincide con el original (aproximadamente un 1 % mas de tokens, sin perdida de texto).
- Sin reentrenamiento: las filas de embedding se copian, no se reajustan; el impacto en calidad tras el recorte no se ha medido con benchmarks.
- Requisito de hardware restrictivo: NVFP4 solo es eficiente en NVIDIA Blackwell; en otras GPUs el modelo no es directamente desplegable.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; heredados del modelo base de Google.
- Longitud de contexto no disponible, lo que impide planificar el uso en tareas de contexto largo.
- Licencia Apache 2.0 con enlace a los terminos de Gemma de Google; conviene revisar las condiciones de uso comercial del modelo base antes de produccion.
- Repositorio con 0 descargas y 1 like: sin validacion de la comunidad ni evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luluw/Gemma-4-26B-A4B-NVFP4-en-ne-latin_ne-80k-trim
- Modelo base cuantizado: https://huggingface.co/nvidia/Gemma-4-26B-A4B-NVFP4
- Modelo base original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license y https://ai.google.dev/gemma/apache_2
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
