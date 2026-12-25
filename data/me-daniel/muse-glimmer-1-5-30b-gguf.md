# Me-Daniel/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es una cuantizacion en formato GGUF de Muse Glimmer 1.5 30B, el modelo abierto de Meta de 30.000 millones de parametros orientado a programacion y trabajo con agentes. Este repositorio, mantenido por Me-Daniel, publica tres ficheros GGUF de precision mixta (9,1 GB, 9,8 GB y 12,4 GB) junto con un proyector multimodal en INT4 de 1,7 GB, pensados para ejecutar el modelo en Macs y GPUs de consumo mediante llama.cpp. El modelo acepta texto, imagenes y video, y genera texto.

Su relevancia practica radica en que los pesos originales rondan los 27.854.794.240 parametros y no caben en hardware de consumo: estas cuantizaciones DMix (mezcla de precisiones por capa) permiten ejecutar el modelo completo en 24 GB de memoria en un Mac o 16 GB de VRAM en GPU, y una version menor en GPUs de 10-12 GB. El repo acumula 21.888 descargas y 33,0 GB de tamano total, con licencia Apache 2.0.

No se dispone de informacion detallada sobre la arquitectura interna, datos de entrenamiento o licencias del modelo base, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen, video); detalles de arquitectura no disponibles |
| Parametros totales | 27.854.794.240 (aproximadamente 30B); 52 capas segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens gestionados con cuantizaciones (documentados en la model card); contexto maximo nativo no disponible |
| Tipos de cuantizacion | IQ3_M (12,4 GB), IQ2_M (9,8 GB), IQ2_S (9,1 GB), mezcla de precisiones por capa; proyector multimodal INT4 (1,7 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card indica que el modelo base es Muse Glimmer 1.5 de Meta, un modelo multimodal de 30B que procesa texto, imagenes y video y genera texto. La cuantizacion se realizo mediante una mezcla de precisiones por capa ("DMix") en la que cada tensor proviene sin modificar de los ficheros GGUF de Unsloth y la asignacion de precision a cada capa se decidio mediante mediciones. Segun la model card, las capas iniciales usan IQ2_S e IQ3_XXS, la mayoria IQ3_S, las capas 32-35 Q4_K y las proyecciones descendentes de las capas 28-31 Q5_K; solo 13 de las 52 capas conservan el contexto completo, lo que reduce el coste de los contextos largos.

La model card menciona un modo de "razonamiento" configurable en cuatro niveles (low, medium, high y xhigh), con xhigh como valor por defecto. No se aportan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni sobre etapas de RLHF o DPO.

## Capacidades

- Generacion de texto, razonamiento y programacion, segun la model card.
- Entrada multimodal: imagenes y video (requiere el proyector `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf`; el video necesita `ffmpeg` y `ffprobe` en el PATH).
- Esfuerzo de razonamiento configurable: low, medium, high y xhigh (valor por defecto; high o xhigh recomendados para programacion, agentes y problemas dificiles).
- Orientado a flujos agenticos y de codigo, segun la model card.
- Soporte de conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ajustes de muestreo recomendados por Meta: temperatura 1.0, top-p 0.95, top-k 64 y min-p 0.
- No se documentan capacidades de audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistente de programacion en local: desplegar el fichero de 12,4 GB en un Mac de 24 GB o una GPU de 16 GB para autocompletar y revisar codigo con razonamiento en nivel high o xhigh, sin enviar codigo a servicios externos.
- Analisis de capturas y diagramas: con el proyector INT4 se pueden pasar imagenes de interfaces, diagramas de arquitectura o errores de consola para que el modelo explique el problema.
- Revision de video para extraccion de informacion: con el proyector y `ffmpeg`, el modelo puede resumir o responder preguntas sobre clips de video en procesos locales, util para materiales de formacion o grabaciones.
- Agentes de desarrollo semi-automaticos: aprovechar el modo de razonamiento configurable y la orientacion a agentes para ejecutar tareas de varios pasos (buscar en el repositorio, proponer cambios, revisar resultados) con el modelo en un servidor `llama-server`.
- Documentacion tecnica local: procesar documentacion extensa en contextos de 32K tokens, con un coste de memoria adicional de aproximadamente 13 MB por cada 1.000 tokens segun la model card.
- Investigacion sobre cuantizacion: el repo ofrece tres tamanos comparables y mediciones de divergencia KL frente a Q8_0, lo que permite estudiar la relacion entre tamano, precision y calidad en modelos multimodales de 30B.
- Atencion al cliente tecnica en local: conversaciones multi-turno con contexto largo en infraestructura propia, usando el fichero de 9,8 GB o 9,1 GB en GPUs pequenas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K), pero si mediciones de divergencia KL frente a la version Q8_0 sobre 72 prompts retenidos y 6 prompts de contexto largo:

| Fichero | Tamano | KL divergencia (72 prompts) |
|---|---|---|
| Este repo, IQ3_M | 12,44 GB | 0,025 |
| UD-IQ2_M (Unsloth) | 12,25 GB | 0,030 |
| UD-Q2_K_XL (Unsloth) | 12,44 GB | 0,029 |
| UD-IQ3_XXS (Unsloth) | 13,12 GB | 0,024 |
| IQ3_XS (bartowski) | 12,32 GB | 0,065 |
| IQ3_S (AtomicChat) | 12,52 GB | 0,051 |
| KLDQ-v4 IQ3_S (Akahsizrr) | 12,52 GB | 0,042 |
| Q4_K (Meta INT4) | 15,69 GB | 0,027 |

En contexto largo (6 prompts), la divergencia KL de este fichero es 0,066 frente a 0,084, 0,157 y 0,066 de UD-IQ2_M, IQ3_XS y otros, segun el texto de la model card (parte de la tabla esta truncada en el README). Ademas, la model card afirma que tres conjuntos de tareas publicos no mostraron perdida frente a UD-Q2_K_XL. No se aportan cifras de benchmarks de tareas.

## Requisitos de hardware

- Mac de 24 GB o GPU de 16 GB: fichero de 12,4 GB, aproximadamente 11,6 GiB de VRAM/BVRAM a 32K solo texto y 13,4 GiB con proyector.
- GPU de 12 GB: fichero de 9,8 GB, 9,3 GiB a 32K solo texto y 11,1 GiB con proyector.
- Mac de 16 GB o GPU de 10 GB: fichero de 9,1 GB, aproximadamente 8,4 GiB a 32K; en GPU de 10 GB el proyector debe quedarse en memoria normal (10,2 GiB serian demasiado).
- Los embeddings de tokens ocupan otros 0,7 GiB de memoria normal (0,5 GiB en el fichero de 9,8 GB).
- En Macs, el limite de memoria de GPU se puede subir con `sudo sysctl iogpu.wired_limit_mb=12800` (ejemplo para 16 GB).
- Despliegue: llama.cpp con una build del 18 de diciembre de 2026 o posterior (PR 35153), mediante `llama-server -hf Me-Daniel/Muse-Glimmer-1.5-30B-GGUF`. Opciones utiles: `-ngl 99`, `-np 1`, `-c 32768`, `--no-mmproj-offload`, `--no-mmproj`, `--reasoning-effort`.
- No se documentan opciones de vLLM, Ollama o TGI, ni cifras de latencia o throughput.

## Comparativa con modelos similares

| Fichero/modelo | Tamano | KL divergencia | Licencia |
|---|---|---|---|
| Este repo, IQ3_M | 12,44 GB | 0,025 | Apache 2.0 |
| UD-IQ2_M (Unsloth) | 12,25 GB | 0,030 | no disponible |
| UD-Q2_K_XL (Unsloth) | 12,44 GB | 0,029 | no disponible |
| IQ3_S (AtomicChat) | 12,52 GB | 0,051 | no disponible |
| Q4_K (Meta INT4) | 15,69 GB | 0,027 | no disponible |

No se dispone de comparativas con modelos de otro origen de tamano equivalente en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de la model card sobre sesgos, idiomas o alucinaciones no estan disponibles; al ejecutar cuantizaciones IQ2/IQ3 es esperable cierta degradacion respecto al modelo completo, mitigada aqui segun las mediciones KL del autor.
- Las cifras de memoria y KL provienen del autor del repo cuantizado; las medidas en GPU se calcularon a partir de pesos y buffers medidos en Mac, no se verificaron en todas las plataformas.
- Requiere una version reciente de llama.cpp (18 de diciembre de 2026 o posterior con PR 35153); versiones anteriores no cargaran los ficheros.
- En GPU de 10 GB con proyector hay que mantenerlo en memoria normal (`--no-mmproj-offload`), con mayor latencia al leer imagenes.
- La entrada de video exige `ffmpeg` y `ffprobe` instalados.
- Algunos Macs limitan por defecto la memoria de GPU; si el fichero no carga hay que ajustar `iogpu.wired_limit_mb`.
- No se documenta el comportamiento multilingue ni el contexto maximo nativo; no asumir 32K como limite absoluto del modelo base.
- La licencia Apache 2.0 se aplica a este repo cuantizado; las condiciones del modelo base de Meta no se detallan en la informacion disponible y deberian verificarse antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (referenciado como base_model)
- llama.cpp PR 35153: https://github.com/ggml-org/llama.cpp/pull/35153
