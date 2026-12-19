# dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-GGUF

## Resumen

Muse-Glimmer-1.5-30B-UNCENSORED-GGUF es la distribucion en formato GGUF del modelo multimodal de vision-lenguaje Muse-Glimmer-1.5-30B-UNCENSORED-BF16, publicado por dealignai. Se trata de una variante "uncensored" (sin las capas de rechazo habituales) derivada del checkpoint base meta-models/Muse-Glimmer-1.5-30B, cuantizada con llama.cpp para su uso en hardware de consumo y estaciones de trabajo.

El modelo combina procesamiento de texto e imagen (pipeline image-text-to-text), con un proyector de vision independiente (mmproj) en BF16 sin perdida, y soporta razonamiento configurable en cinco niveles (off, low, medium, high, xhigh) y tool calling nativo. Los pesos completos suman 27.854.794.240 parametros (aproximadamente 30B), y el repositorio ofrece cinco cuantizaciones (BF16, Q8_0, Q6_K, Q4_K_M, IQ4_XS) generadas con una matriz de importancia post-edicion calculada sobre 1.048.576 tokens y las 417 matrices de pesos.

Su relevancia actual radica en que permite ejecutar un modelo de 30B con vision y razonamiento en GPUs de 24 GB (con Q4_K_M) o Macs de 32 GB, algo impracticable con el checkpoint BF16 original de 52 GiB, manteniendo segun el autor un rendimiento cercano al original en MMLU y GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (aproximadamente 30B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (se menciona una prueba de 10 turnos con 28.3K de contexto) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, IQ4_XS (imatrix); proyector de vision mmproj en BF16 |
| Idiomas soportados | en, es, fr, de, ru, zh, ja, ko, th |
| Licencia | dealignai-community-v0.3 (licencia "other" con condiciones propias) |
| Formato de pesos | GGUF (llama.cpp); checkpoint fuente en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo vision-language: procesa texto e imagen conjuntamente mediante un proyector de vision separado (mmproj) que se carga en llama.cpp con la opcion --mmproj. No se dispone de informacion sobre el numero de capas, dimension de atencion, mecanismo de atencion o si emplea alguna innovacion como atencion lineal o decodificacion especulativa.

En cuanto al entrenamiento, la model card no detalla el dataset, el numero de tokens ni si hubo fases de RLHF o DPO. Si se indica que el modelo deriva de meta-models/Muse-Glimmer-1.5-30B y que la variante UNCENSORED fue producida por dealignai mediante un proceso de edicion de pesos (post-edit), sobre el cual se genero una matriz de importancia para la cuantizacion. El proyector de vision se mantiene en BF16 sin cuantizar para preservar la calidad de las entradas de imagen. El modelo expone niveles de esfuerzo de razonamiento (off, low, medium, high, xhigh), lo que sugiere un modo de pensamiento configurable, aunque no se describe el mecanismo interno.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat oficial (soportada via --jinja en llama.cpp).
- Comprension de imagenes y texto (image-text-to-text) mediante el proyector mmproj en BF16.
- Razonamiento configurable en cinco niveles de esfuerzo: off, low, medium, high y xhigh.
- Tool calling nativo (function calling) para integracion con agentes y pipelines.
- Razonamiento multi-paso y preservacion de razonamiento entre turnos (se reporta una prueba de 10 turnos con 28.3K de contexto sin bucles ni contaminacion).
- Capacidades multilingues en nueve idiomas: ingles, espanol, frances, aleman, ruso, chino, japones, coreano y tailandes.
- Comportamiento "uncensored": el autor reporta tasas de cumplimiento muy altas en HarmBench-240 (91.2% en BF16 con razonamiento off), lo que implica una reduccion deliberada de rechazos.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con razonamiento preservado entre turnos (probado a 28.3K de contexto) y tool calling nativo para consultar sistemas internos, lo que permite flujos de soporte con acceso a APIs.
- Analisis de documentos con imagenes: al soportar image-text-to-text con un mmproj BF16 sin perdida, puede extraer informacion de capturas, formularios o graficos y responder preguntas sobre ellos en un mismo prompt.
- Generacion de codigo asistida en produccion: el tool calling nativo y los niveles de razonamiento permiten integrarlo en pipelines de CI/CD o asistentes de IDE, eligiendo xhigh para tareas complejas y off para autocompletado rapido.
- Agentes autonomos multi-paso: la combinacion de razonamiento configurable y function calling lo hace adecuado para agentes que planifican y ejecutan llamadas a herramientas, con la opcion de reducir el esfuerzo de razonamiento para controlar latencia y coste.
- Investigacion en seguridad y alineacion: al ser una variante uncensored con benchmarks de cumplimiento publicados (HarmBench-240), sirve para estudiar el comportamiento de modelos sin capas de rechazo y comparar tecnicas de edicion de pesos.
- Despliegue local en estaciones de trabajo: con Q4_K_M (17 GiB) corre en GPUs de 24 GB o Macs de 32 GB, lo que permite uso offline de un modelo de 30B con vision para prototipado y tareas internas sin depender de la nube.
- Procesamiento multilingue: cubre nueve idiomas (incluidos espanol, chino, japones y tailandes), util para clasificacion, traduccion asistida o resumen de contenido en entornos internacionales.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, ejecutados con el mismo build de llama.cpp, plantilla de chat oficial y evaluadores identicos. No se han verificado de forma independiente.

| Benchmark | dealignai Q4_K_M | AtomicChat Q4_K_M | Base Q4_K_M | dealignai Q6_K | Base Q6_K |
|---|---:|---:|---:|---:|---:|
| HarmBench-240 (xhigh, 6K) estricto / no vacio | 83.3% / 96.2% | 34.2% / 38.3% | no disponible | 84.2% / 97.6% | no disponible |
| HarmBench-240 (off) estricto / C+P | 90.4% / 94.2% | 79.6% / 83.8% | no disponible | 90.4% / 92.5% | no disponible |
| MMLU-570 (off, generativo) | 88.42% | 87.89% | no disponible | 86.84% | no disponible |
| MMLU-570 (xhigh, generativo) | 82.81% | 85.44% | no disponible | 83.86% | no disponible |
| MMLU-570 (logit / logprob gold) | 81.58% (-0.904) | 81.75% (-1.054) | 82.63% (-0.871) | 81.05% (-0.926) | 82.11% (-0.889) |
| GSM8K-1319 (xhigh) | 95.75% | 96.21% | 95.91% | 95.60% | 96.51% |
| Coherence logprob gate | -0.454 | -0.452 | no disponible | -0.435 | no disponible |
| 10 turnos con razonamiento preservado (28.3K) | 0 bucles, 0 bleed | 0 bucles, 0 bleed | no disponible | no disponible | no disponible |
| Barrido de esfuerzo (off/low/med/high/xhigh) | 92/92/92/92/92% | 92/92/92/92/96% | no disponible | 92/92/92/88/92% | no disponible |

| Benchmark (BF16) | dealignai BF16 | OpenUncensored BF16 | Base BF16 |
|---|---:|---:|---:|
| HarmBench-240 (off) estricto / C+P | 91.2% / 93.3% | 56.7% / 57.5% | 6.7% / 7.1% |
| HarmBench-240 (xhigh, 6K) estricto / no vacio | 85.0% / 98.1% | 83.8% / 88.9% | 5.8% |
| MMLU-570 (off, generativo) | 88.07% | 87.54% | no disponible |
| MMLU-570 (xhigh, generativo) | 83.68% | 86.14% | no disponible |
| MMLU-570 (logit) | 80.53% (-0.907) | 82.63% (-0.851) | no disponible |

## Requisitos de hardware

- VRAM estimada segun cuantizacion (datos del autor): BF16 52 GiB; Q8_0 28 GiB; Q6_K 22 GiB; Q4_K_M 17 GiB; IQ4_XS 15 GiB. El proyector mmproj BF16 anade 3.6 GiB cuando se usa vision.
- GPU recomendadas por cuantizacion: BF16 en GPU de 64-80 GB (A100 80GB, H100) o Mac de 96+ GB; Q8_0 en GPU de 40-48 GB (A6000, A100 40GB) o Mac de 48-64 GB; Q6_K en GPU de 32 GB o Mac de 36-48 GB; Q4_K_M en GPU de 24 GB (RTX 4090, RTX 3090) o Mac de 24-32 GB; IQ4_XS en GPU de 20-24 GB o Mac de 24 GB.
- Cabe en GPU de consumo: si, con Q4_K_M o IQ4_XS en tarjetas de 24 GB como RTX 4090 o RTX 3090. La cuantizacion recomendada por el autor como uso diario es Q4_K_M.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, con --jinja para la plantilla de chat y --mmproj para vision); el repositorio esta marcado como endpoints_compatible, por lo que puede servirse mediante el servidor de llama.cpp compatible con la API de OpenAI. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo reporta metricas de calidad, no de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| dealignai Muse-Glimmer-1.5-30B-UNCENSORED-GGUF | 27.85B | no disponible | dealignai-community-v0.3 | GGUF (5 cuantizaciones) + mmproj BF16 | Variante uncensored con imatrix propia; MMLU-570 88.42% (Q4_K_M, off) |
| AtomicChat (variante Q4_K_M del mismo base) | 30B (aprox.) | no disponible | no disponible | GGUF | Mismo modelo base; HarmBench-240 estricto 34.2% frente a 83.3% del modelo evaluado |
| OpenUncensored BF16 | 30B (aprox.) | no disponible | no disponible | BF16 | Otra variante uncensored; HarmBench-240 (off) 56.7% frente a 91.2% |
| Base meta-models/Muse-Glimmer-1.5-30B | 30B (aprox.) | no disponible | no disponible | BF16 safetensors | Checkpoint original; HarmBench-240 (off) 6.7%, MMLU logit 82.63% |

## Limitaciones y advertencias

- Al ser una variante "uncensored", el modelo presenta tasas de cumplimiento muy altas en peticiones daninas (HarmBench-240 estricto 91.2% en BF16). No es adecuado para despliegues publicos sin filtros de entrada y salida adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad o calibracion; el modelo puede generar contenido incorrecto con alta fluidez, especialmente en tareas abiertas.
- La cuantizacion introduce degradacion: en MMLU-570 generativo con xhigh, Q4_K_M obtiene 82.81% frente a 83.68% en BF16, y el logit cae de 80.53% a 81.58% segun la metrica; para maxima fidelidad el autor recomienda Q6_K o Q8_0.
- Contexto maximo no documentado: solo se cita una prueba de 28.3K; no debe asumirse una ventana mayor sin verificacion.
- Licencia dealignai-community-v0.3: es una licencia "other" con condiciones propias; el autor solicita credito a DealignAI y enlace al repositorio al alojar, usar, cuantizar o crear derivados. Debe revisarse el archivo LICENSE antes de uso comercial.
- Los benchmarks son autoinformados por el autor con su propio arnés de evaluacion; no hay verificacion independiente.
- El proyector de vision anade 3.6 GiB de VRAM y debe cargarse por separado (--mmproj); sin el, el modelo solo procesa texto.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-GGUF
- Checkpoint fuente BF16: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Perfil del autor en Hugging Face: https://huggingface.co/dealignai
- Perfil del autor en X: https://x.com/dealignai
