# bertholomus/Hy4-flash-exlr8-k2-k3-k4

## Resumen
Hy4-flash EXLR8 (K2/K3/K4) es una cuantización multi-ancho del modelo multimodal tencent/Hy4-flash, publicada por el usuario bertholomus bajo la receta y el motor de inferencia de KindlingAI. El artefacto no es un modelo entrenado desde cero, sino un conjunto de pesos cuantizados con un códec de trellis (EXLR8 v2) que reducen el peso del modelo base para hacer viable el despliegue en hardware Blackwell de gama profesional y de borde, manteniendo la torre de visión nativa en BF16.

El objetivo declarado es servir el contexto completo de 1.048.576 tokens en configuraciones concretas: una RTX PRO 6000 de 96 GB, una DGX Spark (GB10, 128 GB) o dos DGX Spark en paralelo de tensores. Para ello el repositorio incluye 17 manifiestos de ancho distintos, desde 2.25 hasta 4.00 bits por peso en los expertos enrutados, y un motor (gr8) capaz de cargar solo los fragmentos necesarios para cada perfil.

La relevancia actual es doble: por un lado demuestra técnicas de cuantización guiada por divergencia KL sobre arquitecturas MoE multimodales; por otro, empaqueta decodificación especulativa (DFly2), atención con KV en INT4/FP8 y un modo de visión nativo en una receta reproducible con Docker Compose. El modelo base es un MoE de Tencent con 41 capas de expertos, 512 expertos enrutados por capa y una ventana de 1M tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (base tencent/Hy4-flash) con torre de visión nativa HYV4Flash y capas Engram; cuantización trellis EXLR8 v2 |
| Parametros totales | no disponible (el repo pesa 251.18 GiB en 208 ficheros; el base no declara recuento en la informacion disponible) |
| Parametros activos | no disponible (41 capas MoE con 512 expertos enrutados + experto compartido por capa; no se indica el numero activo) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Trellis EXLR8 v2 en expertos (perfiles k2, k3, k4 y anchos 2.25–4.00 bpw); densos en MXFP8 o BF16; KV en FP8, INT4 o BF16; Engram en FP8-E4M3FN con escalas BF16; visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License, Version 1.0 (license: other) |
| Formato de pesos | safetensors por shards (`pmcgx` trellis para expertos, safetensors densos, vocabulario, drafter y visión), mas `processor_config.json` y `chat_template.jinja` |

## Arquitectura y entrenamiento
El modelo base Hy4-flash es un transformer con mezcla de expertos: 41 capas MoE, cada una con 512 expertos enrutados y un experto compartido, más atención con mecanismo MLA, capas densas y un componente denominado iHC. La versión publicada añade cuatro capas Engram almacenadas como rowstores en NVMe en FP8-E4M3FN con escalas BF16, lo que permite descargar memoria de pesos a disco sin pérdida apreciable. La torre de visión es nativa, de 27 capas en BF16 con merger/proyector, y se acompaña de su `processor_config.json` para entrada image-text-to-text.

La cuantización no entrena el modelo: aplica un códec de trellis con códecs de ancho variable (K2, K3, K4) sobre los expertos y calibra con 2.000.896 tokens sin solapamiento documental con el conjunto de evaluación, formado por 64 documentos completos (131.008 tokens). Los manifiestos `v3` están guiados por divergencia KL. El paquete incorpora además un drafter DFly2 de 0,85B y 5 capas para decodificación especulativa, y el motor gr8 soporta grafos CUDA, paralelismo de tensores TP=1 y TP=2, KV en INT4 en tiempo de ejecución y un dialecto de chat Hy4 con llamadas a herramientas estructuradas.

## Capacidades
- Generación de texto conversacional multi-turno con ventana de hasta 1.048.576 tokens.
- Razonamiento y respuesta sobre documentos largos completos, incluidos libros o bases de código extensas.
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante torre de visión BF16 de 27 capas.
- Llamadas a herramientas estructuradas mediante el dialecto de chat Hy4 incluido en `chat_template.jinja`.
- Decodificación especulativa integrada con el drafter DFly2 de 0,85B para acelerar la generación.
- Cuantización adaptable en carga: selección de perfil de ancho (k2, k3, k4, bit225–bit375) según VRAM disponible.
- Despliegue en paralelo de tensores TP=2 para repartir el modelo entre dos DGX Spark.
- Soporte de KV en FP8, INT4 y BF16, lo que permite priorizar calidad o concurrencia.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Análisis de repositorios completos: con 1M de contexto, el modelo puede ingerir una base de código entera en una sola pasada y responder preguntas de arquitectura o dependencias sin trocear el código.
- Atención al cliente con historial largo: el contexto de 1M tokens permite mantener conversaciones multi-turno muy extensas y adjuntar documentación de producto sin resumir.
- Procesamiento de documentos legales o financieros: ingesta de contratos y expedientes completos junto con imágenes escaneadas, gracias a la torre de visión nativa y al contexto largo.
- Despliegue en estación de trabajo única: el perfil k4 con MXFP8 y KV FP8 cabe en una RTX PRO 6000 de 96 GB y sirve 1M de contexto, lo que permite prototipar agentes multimodales en local.
- Inferencia en borde con DGX Spark: el perfil k4 con KV INT4 permite varias sesiones de 1M simultáneas en un solo GB10, útil para despliegues en oficina o laboratorio sin centro de datos.
- Escalado horizontal con dos DGX Spark: TP=2 con perfil k4 y KV INT4 habilita hasta 12 sesiones de 1M concurrentes, adecuado para equipos pequeños que comparten un servicio interno.
- Agentes con herramientas: la plantilla de chat con llamadas estructuradas y el drafter DFly2 permiten construir pipelines de razonamiento multi-paso con latencia reducida.
- Evaluación de cuantizaciones: los 17 manifiestos y el conjunto de 64 documentos permiten medir el impacto de distintos anchos sobre perplejidad y NLL antes de fijar un perfil de producción.

## Benchmarks y rendimiento
Los datos publicados en la model card son de calidad de cuantización (NLL y perplejidad sobre 64 documentos completos, 131.008 tokens), no benchmarks estándar como MMLU o HumanEval.

| Perfil | BPW enrutado / compartido | Denso / KV | VRAM pesos (TP=1) | NLL medio | Perplejidad |
|---|---|---|---:|---:|---:|
| k4 (MXFP8 + FP8-KV) | 4.00 / K4 | MXFP8 / FP8 | 77.39 GiB (+0.87 visión) | 3.3035 | 27.21 |
| k4 (MXFP8 + INT4-KV) | 4.00 / K4 | MXFP8 / INT4 | 77.39 GiB (+0.87 visión) | 3.3165 | 27.56 |
| bit350-v2 (MXFP8 + FP8-KV) | 3.50 / K4 | MXFP8 / FP8 | 68.74 GiB (+0.87 visión) | 3.3197 | 27.65 |
| bit375 (MXFP8 + FP8-KV) | 3.75 / K4 | MXFP8 / FP8 | 73.06 GiB (+0.87 visión) | 3.3303 | 27.95 |
| bit325-v2 (MXFP8 + FP8-KV) | 3.25 / K4 | MXFP8 / FP8 | 64.42 GiB (+0.87 visión) | 3.3315 | 27.98 |
| k4 (BF16 + BF16-KV) | 4.00 / K4 | BF16 / BF16 | 81.63 GiB | 3.3430 | 28.30 |
| k3 (BF16 + BF16-KV) | 3.00 / K4 | BF16 / BF16 | 64.34 GiB | 3.3976 | 29.89 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM de pesos por perfil: entre 64.34 GiB (k3 con BF16) y 81.63 GiB (k4 con BF16); el perfil k4 con MXFP8 ocupa 77.39 GiB más 0.87 GiB de visión.
- GPU validadas en la receta: 1× RTX PRO 6000 (96 GB, `sm_120a`), 1× NVIDIA DGX Spark / GB10 (128 GB, `sm_121a`) y 2× DGX Spark con TP=2.
- El perfil k4 con MXFP8 y KV FP8 sirve 1M de contexto en una sola RTX PRO 6000; con KV INT4 permite 2 sesiones de 1M en la misma GPU.
- En un solo DGX Spark, k4 con KV FP8 da 3–4 sesiones de 1M y con KV INT4 da 5–6; con dos DGX Spark en TP=2 se alcanzan 8 y 12 sesiones respectivamente.
- No cabe en GPU de consumo tipo RTX 4090 (24 GB) en ningún perfil publicado; el mínimo de pesos es de 64.34 GiB.
- Motor de despliegue: gr8 en la imagen `ghcr.io/bertholomus/gr8:beta-hy4-vision-d94b307a` (multi-arquitectura `linux/amd64` y `linux/arm64`), con receta Docker Compose, script de descarga y smoke test en el repositorio `bertholomus/hy4-flash-exlr8-gr8`.
- Variables de entorno destacadas: `GR8_HY4_VISION=1` para visión nativa y `GR8_HY4_MX8_DENSE=1` para densos en MXFP8 (ahorra ~5.05 GiB de VRAM).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Hy4-flash EXLR8 (este) | no disponible (MoE, 41 capas, 512 expertos/capa) | 1.048.576 | Trellis EXLR8 v2, MXFP8, FP8/INT4 KV | Tencent Hy License 1.0 | Empaquetado para gr8 en Blackwell; visión nativa y drafter DFly2 |
| tencent/Hy4-flash (base) | no disponible | 1.048.576 (heredado) | BF16 | Tencent Hy License 1.0 | Referencia de calidad; requiere mucho mas VRAM que los perfiles cuantizados |
| Versiones stock de gr8 v1.5.0+ | no disponible | no disponible | solo texto | no disponible | Solo sirven texto; no incluyen visión ni DFly2 en la configuracion publicada |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- La licencia Tencent Hy License 1.0 es distinta de las licencias open source habituales; es imprescindible revisar sus términos antes de cualquier uso comercial.
- Al ser una cuantización, introduce pérdida de calidad medible: la perplejidad pasa de 27.21 (k4 MXFP8) a 29.89 (k3 BF16), y los perfiles de menor ancho no publican NLL en la información disponible.
- El modelo puede alucinar, especialmente en contextos de 1M tokens donde la recuperación de información distante es más frágil; no se han publicado evaluaciones específicas de fidelidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera de los idiomas del modelo base.
- El despliegue depende de una imagen de motor concreta (fork de gr8 en estado beta) y de un commit fijado; no hay garantía de compatibilidad con versiones posteriores.
- El repositorio completo ocupa 251.18 GiB, aunque el motor descarga solo los shards del perfil y TP elegidos; el almacenamiento y el ancho de banda de descarga deben planificarse.
- El soporte de visión y DFly2 no está en gr8 stock v1.5.0; usarlo requiere la imagen específica indicada.
- No se han publicado resultados de benchmarks estándar ni latencias, por lo que la idoneidad para producción debe validarse con pruebas propias.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/bertholomus/Hy4-flash-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Receta de despliegue (Docker Compose, fetch y smoke test): https://github.com/bertholomus/hy4-flash-exlr8-gr8
- Motor de inferencia gr8 (fork): https://github.com/bertholomus/gr8
- Motor gr8 original de KindlingAI: https://github.com/kindlingai/gr8
- Organización KindlingAI: https://github.com/kindlingai
- Imagen de contenedor: `ghcr.io/bertholomus/gr8:beta-hy4-vision-d94b307a`
- Licencia: fichero LICENSE del repositorio en Hugging Face
