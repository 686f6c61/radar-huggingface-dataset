# BFuzed/Muse-Glimmer-1.5-30B-BFuzed

## Resumen

Muse-Glimmer-1.5-30B-BFuzed es una cuantizacion empaquetada del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por BFuzed para su propio motor de inferencia (BFuzed, gratuito, para GPU NVIDIA en Windows y Linux). Se distribuye en siete niveles de cuantizacion que van desde la copia sin perdida de los pesos BF16 originales (40,6 GB, 33,6 GiB de VRAM) hasta 16,6 GB (4,46 bits por peso en promedio), todos con la misma arquitectura densa: los 30 000 millones de pesos participan en cada token.

El modelo es de tipo denso y multimodal (pipeline image-text-to-text), lo que implica entrada de imagen y texto y salida de texto. Su relevancia practica esta en la combinacion de un modelo de 30B con niveles cuantizados que caben en GPU de consumo (11,3 GiB en el nivel inferior) manteniendo una fidelidad numerica muy alta frente a la aritmetica FP32 exacta (KLD de 0,0122 y 97,0 % de coincidencia Top-1 en el nivel mas agresivo; 99,8 % en el nivel 8,73).

La ficha se centra en el paquete publicado por BFuzed: el propietario del modelo base es Meta, el repositorio ocupa 201,9 GB (los siete niveles mas el modelo borrador), la licencia declarada es Apache 2.0 y el acceso se hace a traves de una API local compatible con OpenAI y Anthropic en `http://127.0.0.1:8816/v1` con el nombre de modelo `muse1.5-30b`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B, multimodal imagen-texto); empaquetado con el formato BFuzed y cuantizacion EXL3 en los niveles reducidos |
| Parametros totales | 30 000 millones (30B); todos activos en cada token |
| Parametros activos | no procede (arquitectura densa) |
| Longitud de contexto | no disponible en la informacion proporcionada (los benchmarks de prefill se miden con prompts de 28K y 32K tokens) |
| Tipos de cuantizacion | Siete niveles BFuzed: BFuzed16 (lossless, ~16 bits/peso), 8,73, 8,19, 7,87, 7,33, 6,42 y 4,46 bits por peso promedio; el nivel lossless comprime los exponentes BF16; los niveles menores usan asignacion de bits por matriz con formato EXL3 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (modelo base de Meta); aplica tambien la politica de uso de Meta; el borrador usa Apache 2.0; EXL3 es MIT |
| Formato de pesos | Ficheros `.bfuzed` (propietario del motor BFuzed), mas `config.json`, `SHA256SUMS.txt` y, opcionalmente, un borrador `Muse-Glimmer-1.5-30B-DFlash2.bfuzed` de 1,2 GB |

Detalle de los niveles (tamano en GB, VRAM en GiB, KLD y coincidencia Top-1 frente a FP32 exacto):

| Nivel | Fichero (GB) | VRAM (GiB) | KLD | Top-1 match |
|---|---:|---:|---:|---:|
| BFuzed16 | 40,6 | 33,6 | lossless | lossless |
| BFuzed8.73 | 32,5 | 26,1 | 0,00007 | 99,8 % |
| BFuzed8.19 | 30,5 | 24,2 | 0,00010 | 99,7 % |
| BFuzed7.87 | 29,3 | 23,1 | 0,00017 | 99,7 % |
| BFuzed7.33 | 27,3 | 21,2 | 0,00025 | 99,6 % |
| BFuzed6.42 | 23,9 | 18,1 | 0,00078 | 99,3 % |
| BFuzed4.46 | 16,6 | 11,3 | 0,0122 | 97,0 % |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B de Meta es un transformer denso de 30 000 millones de parametros con capacidad multimodal (entrada de imagen y texto, salida de texto). Al ser denso, no hay enrutado condicional de expertos: los 30B participan en el calculo de cada token, lo que determina tanto los requisitos de VRAM como la latencia. No se dispone en la informacion proporcionada de datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni sobre etapas de ajuste (RLHF, DPO o similares).

El empaquetado de BFuzed introduce dos innovaciones tecnicas concretas. La primera es la compresion sin perdida del nivel BFuzed16: almacena los exponentes de los pesos BF16 en menos bits y deja signo y fraccion intactos, de modo que la GPU reconstruye cada peso bit a bit durante el calculo (resultado a 0,000007 de la aritmetica FP32 exacta). La segunda es la asignacion de bits por matriz en los niveles inferiores: cada matriz recibe un numero de bits proporcional a su importancia en la salida, y los pesos cuantizados usan el formato EXL3 de ExLlamaV3 (licencia MIT). Ademas, el motor suministra un modelo borrador opcional (DFlash2, 1,2 GB) para decodificacion especulativa: el borrador propone tokens y el modelo los verifica, acelerando la respuesta sin cambiar el resultado token a token.

## Capacidades

- Generacion de texto en modo conversacional y de codigo (hay pruebas separadas de "Conversation" y "Code" en los benchmarks del autor).
- Entrada multimodal imagen-texto (`pipeline_tag: image-text-to-text`).
- Razonamiento de multiples pasos y generacion de codigo, segun las pruebas de codigo incluidas por el autor.
- Despliegue mediante API compatible con OpenAI y Anthropic, lo que habilita el uso con clientes que hablan ese protocolo.
- Decodificacion especulativa integrada mediante un borrador opcional (`Muse-Glimmer-1.5-30B-DFlash2.bfuzed`).
- Prefill de prompts largos: se reportan mediciones con prompts de 28K y 32K tokens.
- No hay informacion disponible sobre soporte de tool calling, function calling, capacidades de agente, modo de razonamiento explicito, audio ni cobertura linguistica.

## Casos de uso

- Asistente de programacion local: el nivel BFuzed8.19 cabe en 24,2 GiB (cabe en una RTX 3090/4090 de 24 GB) y ofrece 208 tokens/s en tareas de codigo sobre una RTX 5090; se conecta a clientes de codigo como Claude Code, Codex, Continue, Cline u OpenCode mediante la API local compatible con OpenAI/Anthropic.
- Edicion de ficheros de codigo asistida: el modelo alcanza hasta 1 995 tokens/s en generacion en el nivel BFuzed4.46 sobre RTX 5090 (cambio pequeno en un fichero a temperatura 0), adecuado para ediciones iterativas de poca longitud en un bucle de desarrollo.
- Procesamiento de documentos largos con imagen y texto: el modo multimodal y las pruebas de prefill con prompts de 28K-32K tokens permiten resumir o extraer informacion de documentos extensos que incluyan imagenes, con uniques de prefill de unos 3 685 tokens/s (28K) en RTX 5090 con BFuzed16.
- Asistente conversacional de escritorio: la ventana de contexto amplia medida experimentalmente (28K-32K tokens) y la instalacion en Windows/Linux con un solo comando permiten mantener conversaciones multi-turno con historial extenso en una workstation con dos GPU.
- Inferencia en equipos con una RTX 5090 o RTX 5080: los niveles BFuzed16 (RTX 5090, 33,6 GiB de VRAM) y BFuzed4.46 (RTX 5080, 11,3 GiB) ofrecen alternativas de maxima fidelidad o de maxima velocidad sin salir de una GPU de consumo.
- Analisis de imagenes con requisitos de fidelidad numerica: los niveles BFuzed8.19 y superiores mantienen el 99,7-100 % de coincidencia Top-1 con el original en FP32, lo que los hace adecuados cuando la cuantizacion agresiva no es aceptable y aun asi se necesita reducir el uso de VRAM a la mitad (30,5 GB frente a 40,6 GB del lossless).
- Servicio local con multiples GPUs: en configuracion 2 x RTX 4090 con BFuzed16 se reportan 44 tokens/s en conversacion y 94 desde tokens/s en codigo, con 4 886 tokens/s de prefill a 32K, adecuado para un servidor de desarrollo compartido por un equipo pequeno.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad (tokens/s, una peticion, temperatura 0,6) y de fidelidad de cuantizacion, pero no resultados de benchmarks academicos (MMLU, HumanEval, GSM8K y similares). Por tanto, para estos ultimos: no se han publicado resultados de benchmarks en la informacion disponible.

Fidelidad de cuantizacion frente a FP32 exacto:

| Nivel | KLD | Top-1 match | Referencia |
|---|---:|---:|---|
| BFuzed16 | lossless | lossless | A 0,000007 de FP32 exacto |
| BFuzed8.73 | 0,00007 | 99,8 % | El original en BF16 de PyTorch tiene KLD 0,000121 |
| BFuzed8.19 | 0,00010 | 99,7 % | Tan cercano como el BF16 original a mitad de tamano |
| BFuzed7.87 | 0,00017 | 99,7 % | — |
| BFuzed7.33 | 0,00025 | 99,6 % | — |
| BFuzed6.42 | 0,00078 | 99,3 % | — |
| BFuzed4.46 | 0,0122 | 97,0 % | — |

Velocidad (tokens/s, temperatura 0,6):

| GPU | Nivel | Conversacion | Codigo | Prefill 32K |
|---|---|---:|---:|---:|
| RTX 5090 | BFuzed16 | 65 | 103 | 3 685 (prompt de 28K) |
| RTX 5090 | BFuzed8.19 | 114 | 208 | 3 891 |
| 2 x RTX 4090 | BFuzed16 | 44 | 94 | 4 886 |
| RTX 4090 | BFuzed6.42 | 82 | 158 | 3 196 |
| RTX 3090 | BFuzed6.42 | 59 | 104 | 1 342 |
| RTX 5080 | BFuzed4.46 | 98 | 226 | 3 921 |

Maximos reportados en RTX 5090 con BFuzed4.46: 1 995 tokens/s en generacion y 6 258 tokens/s en prefill con prompt de 32K.

## Requisitos de hardware

- VRAM por nivel (en GiB, como las cuentan las tarjetas graficas): 33,6 (BFuzed16), 26,1 (8,73), 24,2 (8,19), 23,1 (7,87), 21,2 (7,33), 18,1 (6,42) y 11,3 (4,46).
- Unos 4 GB de cada nivel permanecen siempre en RAM. Un nivel que no cabe funciona igualmente, pero mucho mas despacio porque parte se sirve desde RAM.
- Recomendacion del autor segun VRAM: 16 GB -> BFuzed4.46; 24 GB -> BFuzed6.42; 32 GB -> BFuzed8.19; 48 GB en dos GPU -> BFuzed16.
- GPU de consumo compatibles segun los benchmarks publicados: RTX 3090, RTX 4090, RTX 5080 y RTX 5090. No se mencionan A100, H100 ni otras GPU de datacenter.
- Despliegue: exclusivamente mediante el motor BFuzed (NVIDIA GPU, Windows y Linux), con servidor HTTP/API compatible con OpenAI y Anthropic en `http://127.0.0.1:8816/v1` y nombre de modelo `muse1.5-30b`. No se ofrece version en GGUF ni soporte declarado para vLLM, llama.cpp, Ollama o TGI.
- Descarga e instalacion: `bfuzed download muse1.5-30b:8.19` y `bfuzed load muse1.5-30b:8.19`; el motor descarga lo que necesita y verifica los pesos al cargar y durante la ejecucion (`SHA256SUMS.txt`).
- Latencia y throughput: los valores de la seccion de benchmarks (por ejemplo, 114 tokens/s en conversacion y 3 891 tokens/s de prefill en RTX 5090 con BFuzed8.19) son la referencia disponible para dimensionar el hardware.

## Comparativa con modelos similares

| Aspecto | Muse-Glimmer-1.5-30B (BF16 original) | Muse-Glimmer-1.5-30B-BFuzed (8,19) | Muse-Glimmer-1.5-30B-BFuzed (4,46) |
|---|---|---|---|
| Parametros | 30B densos | 30B densos | 30B densos |
| Tamano en disco | no disponible (base) | 30,5 GB | 16,6 GB |
| VRAM | no indicada (mayor) | 24,2 GiB | 11,3 GiB |
| Fidelidad frente a FP32 | KLD 0,000121 en BF16 de PyTorch | KLD 0,00010, Top-1 99,7 % | KLD 0,0122, Top-1 97,0 % |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Disponibilidad | Hugging Face (Meta) | Hugging Face (BFuzed) | Hugging Face (BFuzed) |

No es una comparativa entre familias distintas: las tres columnas son el mismo modelo en distintos empaquetados. No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada, ni de resultados de benchmarks que permitan comparar calidad con alternativas de 30B. Respecto a otros formatos de cuantizacion (GGUF, EXL2, AWQ, etc.), no hay cifras publicadas en esta informacion que permitan comparar KLD, tamano o velocidad frente a este empaquetado.

## Limitaciones y advertencias

- El repositorio (201,9 GB) contiene los siete niveles y el borrador; hay que descargar solo el nivel necesario o se consumira espacio en disco muy por encima del tolerado en una estacion de trabajo convencional.
- Dependencia de un motor propietario y de formato cerrado: los ficheros `.bfuzed` no cargan en vLLM, llama.cpp, Ollama, TGI ni en runtime generico de safetensors. Solo esta disponible para GPU NVIDIA en Windows y Linux.
- Requisito minimo practico de 16 GB de VRAM para el nivel mas pequeno (BFuzed4.46, 11,3 GiB mas ~4 GB de RAM intermedios). En 16 GB el autor recomienda BFuzed4.46, que es el nivel con mayor degradacion (KLD 0,0122, 97,0 % Top-1).
- No hay informacion sobre el contexto maximo real del modelo; las pruebas llegan a 32K tokens de prompt, pero no se confirma cual es la ventana oficial ni el comportamiento frente a la perdida de atencion en documentos largos.
- No hay datos de soporte de tool calling, agentes, razonamiento explicito ni cobertura multilingue; no se recomienda asumir esas capacidades sin verificarlas.
- Riesgo de alucinacion no evaluado en la informacion disponible; los resultados de KLD y Top-1 miden fidelidad numerica respecto al modelo base, no veracidad del contenido.
- Sesgos: no hay documentacion en la informacion proporcionada sobre sesgos del modelo base ni sobre los criterios de evaluacion de seguridad de Meta pendientes de revision en el paquete de BFuzed.
- Licencia: Apache 2.0 con la politica de uso de Meta como restriccion adicional; el uso comercial esta permitido, pero conviene revisar las restricciones de contenido en `USAGE_POLICY.md`.
- Los benchmarks de velocidad publicados son del autor del empaquetado (una peticion, temperatura 0,6 en conversacion/codigo, temperatura 0 en el pico de 1 995 tokens/s) y no incluyen cargas concurrentes ni escenarios de produccion con varias peticiones simultaneas.
- El borrador de decodificacion especulativa es opcional; sin el no se aplica la aceleracion, y con el aumenta el uso de VRAM en 1,2 GB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BFuzed/Muse-Glimmer-1.5-30B-BFuzed
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo borrador: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Web del autor: https://bfuzed.com
- Descarga del motor: https://bfuzed.com/download
- Documentacion para conectar clientes: https://bfuzed.com/docs/connect
- Benchmarks completos: https://bfuzed.com/benchmarks
- Compresion sin perdida: https://bfuzed.com/research/lossless-compression
- Niveles menores: https://bfuzed.com/research/smaller-levels
- Dentro del motor: https://bfuzed.com/research/inside-the-engine
- Significado de las cifras KLD y Top-1: https://bfuzed.com/research/smaller-levels
- Codigo del motor: https://github.com/BFuzed/BFuzed
- ExLlamaV3 (formato EXL3): https://github.com/turboderp-org/exllamav3
