# alphaZimuth/Qwen4-35B-A3B-Uncensored-APEX-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-APEX-GGUF es una coleccion de cuantizaciones GGUF del checkpoint Qwen4-35B-A3B-Uncensored, publicado por el usuario alphaZimuth a partir del modelo BF16 de OpenUncensored. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con capacidad de vision, derivado de la familia Qwen4, y reempaquetado en cinco niveles de cuantizacion (Balanced, Quality, Compact, Mini y Nano) optimizados para llama.cpp.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware de consumo: los pesos originales en BF16 ocupan cientos de gigabytes, mientras que las variantes APEX-I reducen el peso en disco desde 47,98 GB (Balanced) hasta 23,89 GB (Nano). Incorpora ademas un encoder de vision BF16 compartido y un fichero opcional de prediccion multi-token (MTP) para decodificacion especulativa.

Es relevante ahora porque permite ejecutar un modelo multimodal de ~55.500 millones de parametros totales con activacion dispersa en GPUs de consumo como la RTX 5090, manteniendo entrada de imagen y generacion de texto en un unico stack de llama.cpp. La licencia Apache 2.0 facilita su uso comercial, si bien el caracter "uncensored" del checkpoint base exige controles adicionales en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion y expertos enrutados y compartidos, hiper-conexiones y embeddings n-gram por capa (PLE); arquitectura llama.cpp `qwen4exp` |
| Parametros totales | 55.518.065.792 (~55,5 mil millones) |
| Parametros activos | 35B-A3B segun denominacion del modelo base (aproximadamente 3 mil millones activos por token, dato no verificado en la informacion disponible) |
| Longitud de contexto | no disponible (los ejemplos de prueba usan `-c 1024` y `-c 2048`, no el maximo del modelo) |
| Tipos de cuantizacion | Q6_K, Q5_K, Q5_0, Q4_K, Q4_0, IQ4_XS, IQ3_XXS, IQ3_S, Q3_K, IQ2_XXS, Q2_K, Q8_0 (segun nivel APEX-I) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); encoder de vision y MTP en GGUF BF16 y Q8_0 respectivamente |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con expertos enrutados y expertos compartidos, hiper-conexiones y una tabla de embeddings n-gram por capa (PLE). La cuantizacion APEX-I aplica recetas por tensor diferenciadas: los expertos enrutados reciben Q6_K en los bloques iniciales y finales y Q5_K en los intermedios (Balanced), o Q6_K completo (Quality), mientras que las proyecciones de atencion y los expertos compartidos usan Q8_0 y la tabla PLE se reduce a Q5_0 o Q4_0. Los niveles Mini y Nano reservan mayor precision para bloques frontera y para bloques que contienen expertos no observados durante la calibracion.

La calibracion imatrix proceso 546 bloques de 512 tokens (279.552 tokens en total) con prosa multilingue, codigo y 137 conversaciones renderizadas con la plantilla de chat de Qwen4, incluyendo tool calls. Se observaron 10.234 de los 10.240 expertos enrutados (99,94%). El encoder de vision consta de 27 capas y se distribuye como fichero BF16 independiente (0,90 GB), y el modulo MTP se publica como GGUF Q8_0 de 2,01 GB. No se detalla en la informacion disponible el volumen de tokens de preentrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat de Qwen4.
- Entrada de imagen mediante encoder de vision de 27 capas y proyector BF16 (pipeline image-text-to-text).
- Prediccion multi-token (MTP) nativa para decodificacion especulativa con `--spec-type draft-mtp`.
- Soporte de tool calling y function calling, presente en el corpus de calibracion.
- Razonamiento multi-paso y uso como agente en flujos con llama-server.
- Generacion de codigo, segun la composicion del corpus de calibracion (prosa, codigo y conversaciones).
- Capacidades multilingues: el corpus de calibracion incluye prosa multilingue, aunque la lista oficial de idiomas no esta disponible.
- Modo "uncensored": el checkpoint base elimina restricciones de contenido, lo que habilita respuestas sin filtros pero exige salvaguardas propias.

## Casos de uso

- Asistente conversacional autoalojado: el modelo gestiona dialogos multi-turno con contexto ampliable mediante `-c`, adecuado para equipos que quieren evitar dependencias de API externas y mantener los datos en local.
- Analisis de imagenes en local: con `--mmproj` se pueden enviar imagenes via `image_url` para descripcion, extraccion de texto o respuesta a preguntas visuales, sin salir del stack de llama.cpp.
- Generacion de codigo en pipelines internos: su soporte de tool calling y su naturaleza MoE permiten integrarlo en asistentes de IDE o revision de codigo con latencia contenida en GPUs de consumo.
- Agentes multi-paso: la decodificacion especulativa con MTP acelera la generacion de secuencias largas tipicas de bucles de agente (planificacion, llamada a herramienta, sintesis).
- Investigacion sobre modelos sin censura: util para estudiar comportamiento, sesgos y alineacion en modelos sin filtros, comparando variantes Balanced frente a Quality.
- Despliegue en hardware modesto: las variantes Mini (27,84 GB) y Nano (23,89 GB) permiten ejecutar el modelo con offload parcial de expertos a CPU en equipos con una sola GPU de 24 GB.
- Prototipado multimodal en estaciones de trabajo: el par Compact + mmproj BF16 ofrece entrada de imagen con un peso en disco de 32,48 GB, manejable en un SSD NVMe convencional.

## Benchmarks y rendimiento

La model card menciona una comparativa "Strata" de 100 tareas entre las variantes Quality y UD-Q5_K_XL, pero no se publican los resultados numericos en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del nivel. Balanced (47,98 GB) y Quality (43,94 GB) requieren offload de expertos a CPU o multiples GPUs; Compact (32,48 GB) cabe en GPUs de 48 GB o con `-ncmoe 18`; Mini (27,84 GB) y Nano (23,89 GB) son las opciones para GPUs de 24 GB con offload parcial.
- GPU recomendadas: RTX 5090 D v2 (probada por el autor con Quality, Compact, Mini y Nano); A100 80 GB o H100 para ejecucion integra en GPU; RTX 4090 24 GB viable con Mini o Nano y offload.
- Cabe en GPU de consumo: si, con Mini y Nano en RTX 4090 o RTX 5090; Balanced se probo en CPU.
- Opciones de despliegue: llama.cpp (build b12973 o superior con soporte `qwen4exp` y `draft-mtp`), llama-server; no se mencionan vLLM, TGI ni Ollama.
- Ajustes probados: `-ncmoe 30` (Quality), `18` (Compact y Mini), `14` (Nano); Balanced en CPU con `-ngl 0 -ngld 0 -ncmoe 40 --fit off`.
- Latencia y throughput: no disponibles de forma numerica; el autor indica que Balanced decodifica mas rapido que Quality en la comparativa Strata.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-APEX (este) | ~55,5B totales | no disponible | Si (mmproj BF16) | Apache 2.0 | GGUF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~55,5B totales | no disponible | Si | Apache 2.0 | BF16 safetensors |
| Variante UD-Q5_K_XL (mencionada en Strata) | ~55,5B totales | no disponible | no disponible | no disponible | GGUF |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint base es "uncensored": puede generar contenido sin filtros, lo que exige moderacion y politicas de uso en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- La lista de idiomas soportados no esta disponible; el rendimiento fuera de los idiomas del corpus de calibracion puede degradarse.
- Las cuantizaciones Mini y Nano pierden precision de forma notable (IQ2/IQ3) y pueden degradar tareas complejas de razonamiento o codigo.
- Requiere builds recientes de llama.cpp con soporte `qwen4exp` y `draft-mtp`; versiones antiguas no cargaran el modelo.
- La tabla PLE es grande y requiere `--lazy-mode on` para lecturas bajo demanda; sin ello el consumo de memoria crece.
- El autor probo el modelo en Windows con llama.cpp b12973; no hay validacion publicada en otros backends (vLLM, TGI).
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del checkpoint base y las implicaciones legales del contenido sin censura.

## Enlaces

- Hugging Face: https://huggingface.co/alphaZimuth/Qwen4-35B-A3B-Uncensored-APEX-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revision BF16 fijada: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/e347b9c6954e6a2277e6805247cc8497488b2c2a
- Release de llama.cpp probada: https://github.com/ggml-org/llama.cpp/releases/tag/b12973
- Definiciones de perfiles APEX: https://github.com/localai-org/apex-quant/blob/main/scripts/generate_config.sh
- Corpus de calibracion: https://gist.github.com/bartowski1182/e26453c0404e24eb317543ec5360f87a
