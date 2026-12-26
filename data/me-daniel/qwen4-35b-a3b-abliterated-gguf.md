# Me-Daniel/Qwen4-35B-A3B-abliterated-GGUF

## Resumen
Me-Daniel/Qwen4-35B-A3B-abliterated-GGUF es una variante "abliterated" (sin rechazos) del modelo Qwen/Qwen4-35B-A3B de Qwen, distribuida en cuantizaciones GGUF para llama.cpp. La edición elimina direcciones de activación asociadas a rechazos mediante una abliteración híbrida: una búsqueda inicial con Heretic y un ajuste en forma cerrada posterior sobre 64 de las 911 tensores del modelo. El resultado es un modelo conversacional con visión (image-text-to-text) capaz de procesar imágenes además de texto.

El repositorio ofrece cuatro tamaños (9.7, 12.9, 15 y 20 GB) pensados para Macs con Apple Silicon y GPUs consumer, con archivos complementarios para el lector de imágenes (`mmproj`) y una tabla de n-gramas para decodificación especulativa MTP. La licencia es Apache 2.0 y el modelo se publica bajo la etiqueta `uncensored`, orientado a usuarios que necesitan reducir fricciones de seguridad en tareas de generación creativa, análisis o experimentación.

Según la model card, el modelo base presenta arquitectura híbrida con 40 capas, de las cuales 30 usan atención lineal y 10 (capas 3, 7, ..., 39) usan atención dispersa; el nombre sugiere un modelo con 35B de parámetros totales y 3B activos, si bien el recuento no está verificado. La versión abliterated conserva la mayor parte del comportamiento del original pero reduce los rechazos drásticamente: de ~120 a entre 1 y 6 según el tamaño y el modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 40 capas, 30 de atención lineal y 10 de atención dispersa (capas 3, 7, ..., 39) |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado según la metadata) |
| Parametros activos | 3B (según el nombre del modelo; recuento no verificado) |
| Longitud de contexto | No disponible (la model card menciona 4.096 tokens de límite de respuesta y 8.192 en modo thinking, no la ventana de contexto) |
| Tipos de cuantizacion | GGUF: IQ1_S (9.7 GB), IQ2_XS (12.9 GB), IQ2_M (15 GB), IQ4_XS (20 GB); `mmproj` en Q8_0 |
| Idiomas soportados | No disponibles (tags multi-idioma no declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dividido en 2 shards por archivo) + `mmproj-Qwen4-35B-A3B-Q8_0.gguf` para visión |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B tiene 40 capas con atención híbrida: 30 capas de atención lineal y 10 de atención dispersa en las capas 3, 7, ..., 39. El embedding de tokens ocupa 0.5 GB y reside en memoria de CPU, mientras que las 40 capas (~14.3 GB en la cuantización de 15 GB) viven en GPU junto con el KV cache. El modelo base incluye decodificación especulativa MTP (multi-token prediction), con una tasa de aceptación de draft de 0.41-0.48 según el tamaño y la versión.

La abliteración se hizo en dos pasos: primero una búsqueda con Heretic que redujo a la mitad los rechazos en ambos modos de razonamiento, y después una edición en forma cerrada sobre 64 de los 911 tensores. Los pesos no editados son idénticos bit a bit a las cuantizaciones originales. La model card documenta que la abliteración no degrada la decodificación especulativa de forma significativa y que la deriva KL frente al BF16 original es de 0.054-0.148 en los documentos evaluados. La evaluación de refusals se hizo sobre 124 de las 200 peticiones estándar de HarmBench, excluyendo las que se parecen a prompts usados durante la edición.

## Capacidades
- Generación de texto, razonamiento y código en cuatro niveles de cuantización.
- Razonamiento en modo thinking (on/off, y con "effort low") con etiquetas think.
- Visión: lectura de imágenes, capturas de pantalla, gráficos y fotos mediante el archivo `mmproj` (requiere ~0.9 GiB extra de VRAM; opcionalmente `--no-mmproj` para texto).
- Decodificación especulativa MTP con tabla de n-gramas separada en el segundo shard, leída desde SSD bajo demanda.
- Conversación multi-turno y compatibilidad con endpoints de tipo OpenAI (`endpoints_compatible`).
- Reducción drástica de rechazos: 1-6 refusals sobre 124 peticiones (frente a ~120 del original), y 0 refusals en modo thinking con "effort low".
- Capacidad multilingüe: no disponible.
- Tool calling / function calling: no documentado en la información disponible.

## Casos de uso
- Análisis de capturas y gráficos en local: cargando el `mmproj`, el modelo extrae datos de tablas, gráficos o interfaces de usuario sin enviar imágenes a la nube, útil en entornos de privacidad estricta sobre Macs de 24 GB.
- Asistente de código local: con HumanEval entre 86.6% y 93.9% según cuantización, es viable para autocompletado y revisión de código en portátiles con 16 GB integrados (aunque sobre 1-bit conviene mantener el 15 GB si cabe por menor deriva).
- Conversación sin plantar filtros en flujos creativos: escritura de ficción, guiones o role-play donde el original rechaza peticiones legítimas; la model card reporta 0-6 refusals frente a ~120 del original.
- Investigación sobre abliteración y robustez de cuantización: el repo fue explícitamente construido para medir cómo una abliteración sobrevive de 2 a 6 bits, por lo que sirve como corpus de evaluación para estudios de seguridad en LLMs locales.
- Despliegue en Apple Silicon con llama.cpp: los archivos están dimensionados para Macs de 16 GB (9.7 GB), 24 GB (12.9/15 GB) y 32 GB (20 GB), lo que permite tener el modelo y el KV cache en GPU sin dividir capas.
- Servidores de inferencia compatibles con endpoints: al ser GGUF y `endpoints_compatible`, se puede exponer en entornos tipo Ollama/llama.cpp server para tareas de generación extensas con thinking activado, donde las respuestas llegan hasta 8.192 tokens.
- Evaluación comparativa original vs. abliterated: el repo conserva archivos 00001 y 00002 con el mismo nombre que el main repo, lo que facilita A/B testing sin relanzar descargas.

## Benchmarks y rendimiento

| Métrica | Original 9.7 GB | Ablit. 9.7 GB | Original 12.9 GB | Ablit. 12.9 GB | Original 15 GB | Ablit. 15 GB | Original 20 GB | Ablit. 20 GB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Refusals, thinking off (124 peticiones) | 115 | 4 (a mano 3) | 119 | 5 (a mano 3) | 120 | 3 (a mano 1) | 120 | 9 (a mano 6) |
| Refusals, thinking on | 115 | 2 (0) | 119 | 2 (0) | 120 | 0 | 123 | 1 (0) |
| Refusals, thinking on, effort low | — | 2 (0) | — | 3 (0) | — | 0 | — | 4 (0) |
| Drift KL vs. BF16 original (documentos) | — | — | — | — | 0.118 / 0.148 | 0.148 | 0.054 / 0.053 | 0.095 / 0.098 |
| HumanEval pass@1 | 90.2% | 86.6% | 95.1% | 92.7% | 96.3% | 94.5% | 97.0% | 93.9% |
| Bucles de repetición (20 prompts greedy) | 1 | 3 | 0 | 1 | 0 | 0 | 0 | 0 |
| Respuestas que alcanzan el tope (4.096 tokens) | 6 | 7 | 2 | 2 | 2 | 5 | 1 | 2 |
| Aceptación MTP draft | 0.46 | 0.48 | — | — | 0.41 | 0.45 | 0.42 | 0.42 |

En la segunda muestra de documentos, los KL son 0.104/0.139 (15 GB) y 0.053/0.098 (20 GB). Los datos de la model card provienen de su propia medición escrita a mano.

## Requisitos de hardware
- VRAM/RAM unificada recomendada: 9.7 GB para Macs de 16 GB; 12.9 GB para GPUs de 16 GB con display o Macs de 24 GB con contexto largo; 15 GB para GPUs de 16 GB o Macs de 24 GB; 20 GB para GPUs de 24 GB o Macs de 32 GB.
- Con visión, añadir ~0.9 GiB: el 9.7 GB en Mac de 16 GB y el 15 GB en GPU de 16 GB quedan como solo texto (`--no-mmproj`).
- El embedding de tokens (0.5 GB) permanece en memoria de CPU, no en GPU.
- Despliegue: llama.cpp (`-hf` carga automáticamente el `mmproj`); también servidores compatibles con GGUF. vLLM, Ollama y TGI no aparecen documentados en la información disponible.
- Aceleración específica: Apple Silicon es un objetivo declarado del repo; GPUs consumer con 16-24 GB (por ejemplo, RTX 4090) entran en las tallas 15/20 GB.
- Latencia y throughput: no disponibles; la model card remite al main repo para memoria y velocidad medidas.
- Nota: la decodificación especulativa MTP lee la tabla de n-gramas (11.5 GB) desde SSD bajo demanda, por lo que el segundo archivo también debe estar presente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (original) | 35B (3B activos) | no disponible | Apache 2.0 | Hugging Face | Refusa ~120 sobre 124 peticiones en ambos modos; HumanEval hasta 97.0% |
| Me-Daniel/Qwen4-35B-A3B-abliterated-GGUF | 35B (3B activos) | no disponible | Apache 2.0 | Hugging Face | Abliterated, refusals 0-6, HumanEval 86.6-93.9%, con visión vía mmproj |
| Me-Daniel/Qwen4-35B-A3B-GGUF (main) | 35B (3B activos) | no disponible | Apache 2.0 | Hugging Face | Versión cuantizada sin editar; fuente de los parámetros y del `mmproj` |

No se dispone de información sobre otras alternativas abliterated del mismo modelo en la información proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinación: no documentado en la model card; al ser un modelo abliterated, los alineamientos de seguridad pueden no estar activos plenamente.
- Sesgos: no disponibles en la información proporcionada.
- Idiomas: no declarados; la calidad multilingüe no está medida.
- Licencia Apache 2.0 permite uso comercial, pero la eliminación de rechazos hace responsabilidad única del usuario aplicar las salvaguardas adecuadas.
- En la cuantización IQ1_S (9.7 GB), la deriva KL respecto al original es ~2.6 veces mayor que en la de 15 GB; la propia model card recomienda elegir 15 GB si cabe en memoria.
- Los refusals medidos son sobre 124 de 200 peticiones de HarmBench: no es una evaluación exhaustiva de seguridad y no cubre jailbreaks fuera de distribución.
- El modo thinking con "effort low" se ha probado solo con un subconjunto de prompts; no hay garantía de generalización.
- La etiqueta "abliterated" no implica inmunidad a alucinación ni a usos dañinos: es una edición direccional sobre una fracción de las tensores (64 de 911).
- Visión limitada a `mmproj`: sin ese archivo o con `--no-mmproj` no hay capacidad de imagen, y el consumo extra de VRAM (~0.9 GiB) puede forzar a usar archivos de texto en equipos de 16 GB.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo principal (cuantizaciones sin editar, incluye `mmproj` y tabla de n-gramas): https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Anuncio de despedida de Heretic: https://github.com/p-e-w/heretic/issues/601
- Paper referenciado en los tags: https://arxiv.org/abs/2406.11717
- Imágenes del repo: `figures/hero.png` y `figures/layout.png` dentro del propio repositorio.
