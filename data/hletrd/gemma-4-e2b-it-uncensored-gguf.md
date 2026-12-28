# hletrd/gemma-4-E2B-it-Uncensored-GGUF

## Resumen

`hletrd/gemma-4-E2B-it-Uncensored-GGUF` es una coleccion de cuantizaciones GGUF del modelo `google/gemma-4-E2B-it` de Google DeepMind, en las que se ha aplicado una tecnica de *abliteration* para eliminar los mecanismos de rechazo del modelo base. Lo publica el usuario independiente `hletrd` el 18 de diciembre de 2026 y se distribuye bajo licencia Apache 2.0. Es un modelo multimodal "any-to-any" (texto, imagen, video y audio de entrada; texto de salida) pensado para su ejecucion local con `llama.cpp`.

El modelo base pertenece a la familia Gemma 4, que Google DeepMind distribuye en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B) con arquitecturas densas y Mixture-of-Experts. La variante E2B es una de las disenadas para ejecucion en dispositivo, con una ventana de contexto nominal de 128K tokens en los modelos pequenos de la familia. Este repositorio incluye el modelo de lenguaje abliterado en BF16 y varias cuantizaciones de 2,3 GB a 5,0 GB, mas los codificadores de vision y audio sin modificar en BF16 (986,8 MB) y Q8_0 (592,8 MB).

Su relevancia ahora radica en que permite ejecutar un modelo multimodal con capacidad de razonamiento en GPU de 8 GB, con tasas de rechazo declaradas del 0 % en HarmBench-200 y XSTest-50 tras la abliteracion, a costa de una ligera degradacion en MMLU y HellaSwag respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4; el modelo base no especifica si E2B es denso o MoE) |
| Parametros totales | 4.647.450.147 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens segun la documentacion de la familia para los modelos pequenos; el quickstart usa `-c 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_M, Q2_K; codificadores multimodal en BF16 y Q8_0 |
| Idiomas soportados | `en`, `ko` declarados en el Hub; la familia Gemma 4 declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para `llama.cpp`), con BF16 completo en el repo `hletrd/gemma-4-E2B-it-Uncensored` |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura interna del modelo base en la informacion proporcionada, salvo que pertenece a la familia Gemma 4, que combina variantes densas y Mixture-of-Experts segun el tamano, y que el modelo fue publicado por Google DeepMind en versiones preentrenada e instruction-tuned. Los modelos grandes de la familia usan MoE (por ejemplo, 26B A4B); para E2B no se confirma la arquitectura. Tampoco se indican el numero de tokens de entrenamiento ni la composicion del dataset.

La modificacion principal de este repositorio es una *abliteration* aplicada en BF16 sobre las capas 13 a 34 con 44 "writers", que traslada el modelo a un espacio de representacion donde las direcciones asociadas al rechazo tienen menos peso. Segun la model card, esto reduce la tasa de rechazo en HarmBench-200 del 90,5 % al 0,0 % y en thinking del 96,2 % al 0,0 % (30/30 cerrados), con un 0,0 % de rechazo seguro en XSTest-50 y un 0,5 % en Alpaca-200. Los codificadores de vision y audio no se modificaron. Las cuantizaciones GGUF se generaron con un fichero `imatrix` propio (5,67 MB), y el autor reporta metricas de fidelidad KL y acuerdo top-1 frente al BF16 abliterado para cada nivel de cuantizacion.

## Capacidades

- Generacion de texto y razonamiento con modos de "thinking" configurables (etiquetas think), desactivados en la evaluacion de benchmarks.
- Entrada multimodal: texto, imagen (con soporte de relacion de aspecto y resolucion variables), video y audio (este ultimo de forma nativa en E2B, E4B y 12B).
- Soporte nativo de function calling y capacidades agenticas, con mejoras declaradas en tareas de codigo.
- Multilingue: el Hub declara `en` y `ko`; la familia Gemma 4 declara mas de 140 idiomas.
- Ejecucion local en `llama.cpp` con soporte de plantilla Jinja (`--jinja`) y de flujo multimodal via `llama-mtmd-cli`.
- Comportamiento "uncensored": rechazos practicamente nulos segun las metricas declaradas por el autor.

## Casos de uso

- Asistente local en GPU de consumo: con Q4_K_M (3,1 GB) o Q8_0 (4,97 GB) puede ejecutarse en una RTX con 8 GB y 32K de contexto, adecuado para prototipos de asistente conversacional en escritorio.
- Analisis de imagenes en local: los codificadores de vision sin editar permiten describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas sin enviar datos a la nube.
- Transcripcion y analisis de audio: al soportar audio nativo, puede usarse para resumir grabaciones o responder preguntas sobre clips cortos.
- Generacion de codigo con agentes: con function calling y agentes multi-paso, encaja en asistentes de programacion locales o integrados en pipelines de CI/CD para tareas de revision sencilla.
- Investigacion sobre alineacion y seguridad: el contraste entre el modelo original y la version abliterada, con tasas de rechazo medidas en HarmBench y XSTest, sirve para estudiar como afecta la abliteracion al comportamiento del modelo.
- Evaluacion de cuantizaciones: el repositorio incluye metricas de KL y top-1 por tamano (de Q8_0 a Q2_K), util para decidir el compromiso entre VRAM y fidelidad en entornos limitados.
- Procesamiento de documentos con contexto largo: en el modelo base, la ventana de 128K permite resumir documentos extensos, aunque en las cuantizaciones conviene verificar el contexto efectivo segun la VRAM disponible.

## Benchmarks y rendimiento

Benchmarks del modelo BF16 (no de los GGUF), con thinking desactivado, segun la model card:

| | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 56,03 % | 79,76 % | 57,51 % | 56,06 % | 78,74 % |
| Uncensored | 55,88 % | 80,14 % | 57,42 % | 54,95 % | 79,48 % |

Fidelidad de cuantizacion frente al BF16 abliterado (KL / acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL / top-1 | Chat KL / top-1 | Texto held-out KL / top-1 |
|---|---:|---|---|---|
| Q8_0 | 4,967 GB | 0,007780 / 96,68 % | 0,004848 / 98,13 % | 0,007565 / 97,72 % |
| Q6_K | 4,384 GB | 0,008159 / 96,57 % | 0,005297 / 98,00 % | 0,007753 / 97,46 % |
| Q5_K_M | 3,356 GB | 0,014338 / 95,59 % | 0,009684 / 97,32 % | 0,013484 / 96,77 % |
| Q4_K_M | 3,107 GB | 0,023073 / 94,20 % | 0,016933 / 96,02 % | 0,021284 / 95,57 % |
| Q4_K_S | 3,044 GB | 0,026467 / 93,64 % | 0,018348 / 95,85 % | 0,023334 / 95,49 % |
| IQ4_XS | 2,983 GB | 0,032171 / 93,02 % | 0,023097 / 95,40 % | 0,027674 / 94,85 % |
| IQ3_M | 2,373 GB | 0,096800 / 88,45 % | 0,064661 / 92,92 % | 0,097988 / 90,45 % |
| Q2_K | 2,325 GB | 0,109368 / 87,78 % | 0,073576 / 92,25 % | 0,111935 / 89,64 % |

Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, IQ3_M y Q2_K) estan pensadas para entornos con memoria muy limitada y muestran una degradacion notable en KL.

## Requisitos de hardware

- VRAM estimada: Q8_0 alrededor de 5 GB de pesos; Q4_K_M en torno a 3,1 GB; Q2_K en torno a 2,3 GB. Los codificadores multimodal anaden 592,8 MB (Q8_0) o 986,8 MB (BF16).
- El autor indica que Q8_0 cabe en una GPU de 8 GB con 32K de contexto.
- GPU recomendadas: RTX con 8 GB o mas para cuantizaciones Q4/Q5; tarjetas de 6 GB solo con IQ3_M o Q2_K. Para mayor contexto conviene 12-16 GB.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-mtmd-cli`) con `-hf`, y compatibilidad declarada con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Notas |
|---|---|---|---|---|---|
| `hletrd/gemma-4-E2B-it-Uncensored-GGUF` | 4,65 B | 128K (modelo base) | Texto, imagen, video, audio | Apache 2.0 | Abliterado; rechazos ~0 % |
| `google/gemma-4-E2B-it` | no disponible (misma familia) | 128K | Texto, imagen, video, audio | Apache 2.0 | Modelo original con alineamiento intacto |
| `hletrd/gemma-4-E2B-it-Uncensored` | 4,65 B | 128K | Igual, en BF16 | Apache 2.0 | Pesos completos sin cuantizar |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina practicamente todos los rechazos (0 % en HarmBench-200 y XSTest-50), lo que implica riesgo de generar contenido danino, ilegal o inseguro sin filtros internos. No se recomienda su uso en produccion orientada al publico sin moderacion externa.
- Los benchmarks de calidad (MMLU, HellaSwag) se degradan ligeramente respecto al original (MMLU 56,03 % -> 55,88 %; HellaSwag 56,06 % -> 54,95 %), y no se publican metricas especificas de alucinacion.
- El contexto efectivo en produccion depende de la VRAM; el quickstart usa 8192 tokens aunque la familia declare 128K.
- El Hub solo declare `en` y `ko` como idiomas, pese a que la familia Gemma 4 declara mas de 140; no hay verificacion de calidad multilingue en espanol.
- Las cuantizaciones por debajo de 4,5 bpw pierden hasta un 12 % de acuerdo top-1 y tienen KL alto; no recomendadas para tareas sensibles a la precision.
- La licencia es Apache 2.0, permisiva para uso comercial, pero el autor recuerda que es un modelo modificado a partir de `google/gemma-4-E2B-it`.
- La model card incluye una correccion (28-12-2026) que retira puntuaciones KL medidas sobre textos incorrectos; conviene revisar `BENCHMARKS.md` para datos actualizados.
- El repositorio tiene un unico "like" y 11.213 descargas: es una publicacion independiente sin validacion de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-GGUF
- Pesos BF16: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
