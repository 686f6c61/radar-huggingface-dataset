# abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-SNAP-GGUF

## Resumen
`abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-SNAP-GGUF` es una exportación en GGUF (arquitectura `gemma4`, librería llama.cpp) derivada del checkpoint `2.5 bpw` FITQ 2.0 de `google/gemma-4-12B-it`, el modelo multimodal de Google de 11,96 mil millones de parámetros con ventana de contexto de 262.144 tokens y entrada de texto, imagen y audio. El repositorio lo publica abliter8-ai, no Google, y está pensado para ejecutarse con el motor snapFIT en máquinas con Snapdragon X.

Técnicamente es una cadena de cuantización en dos saltos: primero un FITQ 2.0 a 2,5 bits por peso (extremo, con KLD medio de 0,6411 frente al BF16 de referencia y PPL 25,6430 frente a 20,8800), y después una exportación derivada en `Q8_0` de solo texto (4 shards, 13,74 GB), con 338 tensores en F32 y 330 en Q8_0. Es relevante para desarrolladores que quieran correr un modelo de 12B de contexto muy largo en hardware ARM64 con memoria unificada, dentro de un presupuesto de unos 14,5 GB de pico de memoria.

La ficha cubre el artefacto tal como está publicado: hay un único run registrado en un Snapdragon X X1-26-100 con 32 GB de memoria unificada y contexto de 36.864 tokens, y una verificación de carga en CPU x86-64. No hay datos de benchmarks de idioma, código o razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4` (modelo base Google Gemma 4 12B it; arquitectura exacta del transformer no detallada en la información disponible) |
| Parametros totales | 11,96 mil millones (metadatos del Hub: 12.913.983.536) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base; 36.864 tokens en el run registrado de snapFIT |
| Tipos de cuantizacion | Exportación derivada en `Q8_0` con mezcla de tensores F32 (338 × F32, 330 × Q8_0); padre FITQ 2.0 a 2,5 bpw (KLD medio 0,6411) |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | apache-2.0 en los metadatos del repo; la model card enlaza la licencia de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`) |
| Formato de pesos | GGUF dividido en 4 shards con Git LFS (12,80 GiB, 13.739.189.504 bytes, 14 ficheros en total) |

## Arquitectura y entrenamiento
El artefacto no es un entrenamiento nuevo: es una cuantización y exportación. El checkpoint de partida es `google/gemma-4-12B-it` (revisión `43c9d014b2`) con 11,96B parámetros, entrada multimodal de texto, imagen y audio y 262.144 tokens de contexto. Sobre ese modelo, abliter8-ai aplica su esquema FITQ 2.0 hasta un nivel de 2,5 bits por peso y después genera una exportación `Q8_0` de texto (arquitectura `gemma4`) fijada al hash de la traza del padre `2,5 bpw`. La model card indica explícitamente que esta versión es la variante estándar, no abliterada.

Los datos de entrenamiento (composición del dataset, número de tokens, si hubo RLHF o DPO) no se detallan en la información disponible, porque corresponden al modelo base de Google y no al repositorio de cuantización. La innovación técnica destacable es el propio pipeline snapFIT: kernels FITQ2 sin derrames de registros, repack de CPU con filtrado de prioridad y compuerta Vulkan para la caché KV, con ficheros `SHA256SUMS` y `measurements.json` para verificación offline de integridad. El nivel de 2,5 bpw es una compresión agresiva: el KLD medio sube de 0,0703 (4,5 bpw) a 0,6411, es decir, aproximadamente nueve veces peor, con PPL 25,6430 frente a 20,8800 del BF16 de referencia, mediana de KLD 0,3382 y p90 de 1,5514.

## Capacidades
- Generación de texto y conversación en formato instruct (`conversational`, pipeline `image-text-to-text`).
- Entrada multimodal en el modelo base: texto, imágenes y audio según la model card del padre; esta exportación concreta consigna ser un GGUF "de solo texto" en la versión derivada.
- Contexto largo: 262.144 tokens en el modelo base, verificado en producción local a 36.864 tokens en el run registrado.
- Aritmética básica verificada: chequeo greedy `37 + 25` devolviendo `62`.
- Compatibilidad con `endpoints_compatible` según los metadatos del repositorio, orientado a despliegues tipo API.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible (no se documenta en la información proporcionada).
- Capacidades específicas de `think` o modo razonamiento: no disponible en la información proporcionada.

## Casos de uso
- Asistente local en portátiles ARM64 con Snapdragon X: es el escenario para el que está construido el repositorio; con 14,47 GB de pico medido en 32 GB de memoria unificada permite un asistente conversacional local sin GPU dedicada, usando snapFIT o llama.cpp.
- Resumen y análisis de documentos largos: el modelo base admite 262.144 tokens de contexto, así que en el hardware disponible (36.864 tokens en el run registrado) puede procesar informes, actas o normativa extensa en una sola pasada sin trocear.
- Procesamiento de entrada multimodal desde el modelo base: al ser un export del checkpoint `gemma-4-12B-it` que acepta texto, imagen y audio, puede alimentar pipelines de extracción de información de capturas, documentos escaneados o transcripciones, siempre que el runtime empleado exponga esas modalidades.
- Prototipos de desktop edge AI sin NVIDIA: el runtime soporta x86-64 y ARM64 en CPU; útil para demos offline en equipos sin acelerador o para validar productos en Windows-on-ARM/Linux ARM antes de invertir en hardware.
- Punto de partida para cuantizaciones adicionales: al incluir shards QQ8_0 con hashes de traza y manifiesto SHA256, el repo sirve como base reproducible para derivar otras cuantizaciones GGUF compatibles con llama.cpp.
- Integración vía endpoints compatibles: los metadatos del repo marcan `endpoints_compatible`, de modo que puede exponerse como servidor HTTP de inferencia en entornos internos para pruebas de Conversational AI con presupuesto de memoria contenido.
- Verificación de integridad en despliegues descentralizados: `SHA256SUMS` y `measurements.json` permiten a un equipo comprobar que los pesos descargados son exactamente los del run registrado antes de servir el modelo.

## Benchmarks y rendimiento
Las métricas publicadas son de fidelidad respecto al modelo original, no benchmarks típicos como MMLU o HumanEval.

| Metrica | Valor |
|---|---|
| Perplejidad (padre 2,5 bpw FITQ 2.0) | 25,6430 |
| Perplejidad BF16 de referencia | 20,8800 |
| KLD media / mediana / p90 | 0,6411 / 0,3382 / 1,5514 |
| Chequeo greedy x86-64 CPU | `37 + 25` → `62` (superado) |
| Runs registrados | 1 (Snapdragon X X1-26-100, 32 GB, snapfit-build12-vk con llama.cpp 1.2.0-dev, contexto 36.864) |
| Memoria pico registrada | 14,47 GB |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Tamaño de descarga: 12,80 GiB (13,74 GB en 4 shards); el pico de memoria medido en el run es de 14,47 GB, más el coste de la caché KV.
- Cabe en memoria unificada de 32 GB: un uso real con KV para 36.864 tokens ya consume 14,47 GB.
- Plataforma probada: Qualcomm Snapdragon X X1-26-100 Oryon (32 GB), Ubuntu 26.04.1 LTS con kernel 7.2.2-jg1-memlat, motor `snapfit-build12-vk` con Vulkan KV gate.
- CPU x86-64: carga completa de los 4 shards y chequeo greedy superado; no se documenta throughput ni latencia.
- GPU NVIDIA: la propia model card indica que para una RTX de 16 GB (`5070 Ti`) hay que usar el repo hermano `-BASALT`; este repo no está marcado como probado en NVIDIA.
- Despliegue: llama.cpp (arquitectura `gemma4`), motor snapFIT de abliter8-ai; vLLM, Ollama o TGI no se mencionan para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compresion / fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Gemma-4-12B-it FITQ2 2.5 bpw → Q8_0 SNAP-GGUF) | 11,96B | 262.144 (base); 36.864 verificado | KLD medio 0,6411; PPL 25,6430; 12,80 GiB | apache-2.0 (metadatos); enlace a licencia Gemma 4 | Hugging Face, 1.148 descargas, 0 likes |
| `abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw` (padre) | 11,96B | 262.144 | Padre a 2,5 bpw FITQ 2.0, KLD 0,6411 | no disponible | Referenciado como `base_model` del repo |
| Variante 4,5 bpw del mismo esquema FITQ 2.0 | 11,96B | 262.144 | KLD medio 0,0703 (≈9× mejor), mayor tamaño en memoria | no disponible | Mencionada en la model card |
| `google/gemma-4-12B-it` (original) | 11,96B | 262.144 | BF16 de referencia, PPL 20,8800 | licencia Gemma 4 | Hugging Face, revisión `43c9d014b2` |
| Hermano `-BASALT` (para RTX 16 GB) | no disponible | no disponible | no disponible | no disponible | Familia de abliter8-ai |

## Limitaciones y advertencias
- Degradación agresiva: el nivel de 2,5 bpw multiplica por aproximadamente nueve el KLD medio respecto a 4,5 bpw (0,6411 frente a 0,0703) y sube la perplejidad un 22,8 % respecto a BF16; es previsible una mayor tasa de errores en razonamiento y coherencia de larga distancia frente al modelo original.
- Riesgo de alucinación incrementado por la cuantización extrema; el único chequeo demostrado es una suma de dos enteros.
- Entrada multimodal: el modelo base acepta texto, imagen y audio, pero esta exportación concreta se describe como GGUF de solo texto; la model card del autor no confirma si las entradas de imagen y audio funcionan en snapFIT.
- Conflictos de licencia: los metadatos del repositorio declaran `apache-2.0`, mientras que la model card enlaza la licencia Gemma 4 de Google (`ai.google.dev/gemma/docs/gemma_4_license`); conviene revisar las condiciones de uso comercial de Gemma antes de desplegar en producción.
- Generalización limitada de la evidencia: hay un único run registrado, en un solo dispositivo (Snapdragon X X1-26-100) y un solo motor; el resto de hardware está "no probado", no necesariamente incompatible.
- Idiomas soportados: no documentados en el repositorio.
- Sin soporte NVIDIA verificado en este repo: para RTX se remite a los ficheros hermanos `-BASALT`.
- No se documentan tool calling, agentes ni modo de razonamiento explícito; no conviene asumirlos en un pipeline de producción sin verificarlos.
- Atención a la ruta de referencia: el ID contiene `Gemma-4-12B-it`, pero el repo es una cuantización de terceros (abliter8-ai), no una publicación oficial de Google.
- Sin resultados de benchmarks estándar, es arriesgado comparar este modelo con alternativas en tareas de código, matemáticas o conocimiento.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-SNAP-GGUF
- Modelo base del quant: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it (revisión `43c9d014b2`)
- Colección FITQ2 · Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Motor snapFIT: https://github.com/abliter8-ai/snapFIT
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Ficheros del repo en revisión `207ad0b27b9a`: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-SNAP-GGUF/tree/207ad0b27b9a94e7dceab3a04448395f688143fa
