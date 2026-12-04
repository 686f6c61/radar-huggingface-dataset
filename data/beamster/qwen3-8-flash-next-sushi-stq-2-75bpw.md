# beamster/Qwen3.8-Flash-Next-Sushi-STQ-2.75bpw

## Resumen

Qwen3.8-Flash-Next-Sushi-STQ-2.75bpw es un empaquetado cuantizado del modelo Qwen/Qwen3.8-Flash-Next, publicado por el usuario beamster para el motor de inferencia sushi, un fork de mlx-serve orientado de forma nativa a Apple Silicon. El modelo base es un transformer de tipo mezcla de expertos (MoE) multimodal con capacidad de entrada imagen-texto y vídeo-texto, desarrollado por el equipo Qwen. El pack contiene 24.892.950.419 parámetros totales en safetensors y ocupa 130,1 GB en el repositorio, de los cuales unos 75 GiB corresponden a la instalación en disco (45,2 GiB de pesos más 29,8 GiB de tabla n-gram).

La relevancia de este artefacto no reside en el modelo en sí, sino en la técnica de compresión: la revisión 2.0 del pack introduce cuantización STQ (Sushi Trellis Quant) con la tabla de códigos SPEC1, con tasas mixtas por banco de expertos de 2 a 4 bits y una media de 2,75 bits por peso, mientras que el tronco denso pasa a 6 bits. Esto permite ejecutar un modelo MoE multimodal de casi 25.000 millones de parámetros en un Mac con memoria unificada, con una divergencia KLD de 0,0250 frente al checkpoint BF16.

El pack incluye torre de visión Qwen3-VL, cabeza MTP (multi-token prediction), tabla de embeddings n-gram leída desde SSD y un adaptador de razonamiento en bucle (looped reasoning) de aproximadamente 150 MiB desactivado por defecto. Es un artefacto de nicho: solo carga en sushi v1.5.1 o superior sobre macOS 26.2 o posterior, y no es compatible con transformers, vLLM, mlx-lm ni exllamav3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (base Qwen3.8-Flash-Next) con GatedDeltaNet, torre de vision Qwen3-VL ViT y cabeza MTP; cuantizacion STQ con tabla SPEC1 |
| Parametros totales | 24.892.950.419 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (YaRN x4 sobre 262.144 nativos, segun config.json) |
| Tipos de cuantizacion | STQ 2-4 bits en expertos enrutados (media 2,75 bpw), STQ 6 bits en tronco denso, affine 8 bits en embeddings/hyper-connections/gates GDN, affine 4 bits grupo 32 en tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0), con condiciones para servicios comerciales a gran escala |
| Formato de pesos | safetensors empaquetados para sushi; no compatible con GGUF ni con otros formatos estandar |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es una arquitectura MoE con 48 capas y 512 expertos enrutados por capa, complementada con proyecciones GatedDeltaNet (GDN), un indexador y expertos compartidos. El pack cuantiza cada banco de expertos con tasas mixtas de 2 a 4 bits, el tronco denso (atención, proyecciones GDN, indexador, expertos compartidos y lm_head) a 6 bits con STQ, y deja en affine 8 bits los embeddings, las hyper-connections, las proyecciones de puerta GDN y la parte densa de la capa MTP. La tabla de embeddings n-gram se guarda en affine 4 bits con grupo 32 en un fichero separado (ngram_table.bin) que se lee desde el SSD sin cargarse en memoria de GPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo base. Como innovaciones técnicas destacables del pack: la cuantización STQ con tabla de códigos compartida SPEC1 reduce el KLD frente a la revisión 1.0 en todas las categorías evaluadas, la cabeza MTP permite decodificación especulativa, y el adaptador de razonamiento en bucle (default_t3, 3 pasadas entrenadas sobre las capas 16-31 con capas coda 32-39) habilita profundidad recurrente opcional. Este adaptador procede de los trabajos de Jason Titus y Alexey sobre GSPO RLVR, ambos bajo licencia MIT.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 1.048.576 tokens mediante YaRN x4.
- Entrada multimodal imagen-texto y vídeo-texto gracias a la torre de visión Qwen3-VL ViT incluida en el pack.
- Razonamiento multi-paso con modo thinking configurable (el benchmark de tool calling se ejecuta con thinking en nivel medio).
- Tool calling y function calling: puntuación de 94/100 en tool-eval-bench 3.0.0 en modo hard (182 de 194 puntos sobre 97 escenarios).
- Razonamiento en bucle opcional mediante el adaptador `default_t3` (3 pasadas, activable con `--loop`, `--loop-depth` y `--loopcd-omega`).
- Decodificación especulativa vía cabeza MTP incluida.
- Capacidades multilingües: no se detallan los idiomas concretos en la información disponible, aunque el pack reporta métricas KLD en la categoría multilingual.
- Capacidades de código, matemáticas y ciencia evaluadas mediante KLD contra el checkpoint BF16.

## Casos de uso

- Asistente conversacional local en Mac: el pack cabe en memoria unificada de un Apple Silicon de gama alta (48,5 GB de pico en la evaluación) y permite conversaciones multi-turno con contexto de hasta 1M tokens, útil para analizar documentos extensos o bases de código completas sin salir del equipo.
- Automatización de agentes con tool calling: la puntuación de 94/100 en tool-eval-bench 3.0.0 hard lo hace adecuado para orquestar llamadas a APIs, ejecutar pipelines de varios pasos y encadenar herramientas en flujos de trabajo autónomos sobre macOS.
- Análisis de imágenes y vídeo en local: la torre Qwen3-VL ViT incluida permite describir imágenes, extraer información de capturas o resumir clips de vídeo sin enviar datos a servicios externos, relevante para sectores con requisitos de privacidad.
- Prototipado de investigación en razonamiento recurrente: el adaptador de bucle permite comparar inferencia de una pasada frente a 2 o 3 pasadas sobre las mismas capas, facilitando experimentos sobre profundidad efectiva sin reentrenar.
- Generación de código asistida en el IDE: con contexto de 262.144 tokens nativos puede indexar repositorios medianos y sostener conversaciones sobre múltiples ficheros, siempre que el IDE se conecte al servidor local de sushi.
- Evaluación de técnicas de cuantización: el pack publica KLD por categoría (código, matemáticas, razonamiento, diseño, wikitext, multilingüe, relato, ciencia) frente a BF16 y frente a oQ4e, lo que lo convierte en referencia para estudiar el impacto de STQ a 2,75 bpw en modelos MoE multimodales.
- Despliegue de bajo consumo en estaciones de trabajo Apple: al no requerir GPU dedicada, encaja en entornos donde el consumo energético o la ausencia de CUDA son restrictivos.

## Benchmarks y rendimiento

Los datos publicados son de divergencia KLD contra el checkpoint BF16 (menor es mejor), medidos por sushi sin pasos con pérdida propios (KV en bf16, estado GatedDeltaNet en f32, MTP desactivado), sobre 8 categorías, 2 prompts de 512 tokens cada uno, puntuados hasta el primer EOS.

| Pack | KLD | Acuerdo top-1 | Memoria pico GPU |
|---|---|---|---|
| Sushi-STQ-2.75bpw rev. 2.0 | 0,0250 | 94,73% | 48,5 GB |
| Sushi-STQ-2.75bpw rev. 1.0 | 0,0295 | 94,73% | 49,5 GB |
| oQ4e (oMLX) repack para sushi | 0,0279 | 95,19% | 74,1 GB |

| Pack | code | math | reasoning | design | wikitext | multilingual | story | science |
|---|---|---|---|---|---|---|---|---|
| Sushi-STQ-2.75bpw 2.0 | 0,0050 | 0,0063 | 0,0198 | 0,0156 | 0,0948 | 0,0226 | 0,0438 | 0,0164 |
| Sushi-STQ-2.75bpw 1.0 | 0,0059 | 0,0086 | 0,0239 | 0,0188 | 0,0987 | 0,0260 | 0,0576 | 0,0196 |
| oQ4e | 0,0067 | 0,0049 | 0,0191 | 0,0162 | 0,1502 | 0,0233 | 0,0332 | 0,0117 |

Tool calling: tool-eval-bench 3.0.0 en modo hard (seed 42, sin herramientas en vivo), greedy, thinking en medio, valores por defecto de sushi. La revisión 2.0 obtiene 94/100 (182 de 194 puntos sobre 97 escenarios), frente a 91/100 (176 de 194) de la revisión 1.0 sobre sushi 1.4.0.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: pico de 48,5 GB durante la evaluación de KLD; en disco el pack ocupa unos 75 GiB (45,2 GiB de pesos más 29,8 GiB de tabla n-gram).
- Plataforma: exclusivamente Apple Silicon con macOS 26.2 o posterior; requiere sushi v1.5.1 o superior, y sushi 1.9.0-dev3 o superior para el adaptador de bucle.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas; el pack no carga en transformers, vLLM, mlx-lm ni exllamav3.
- Cabe en consumer GPU: no aplica; el requisito es un Mac con memoria unificada suficiente (orientativamente 64 GB o más para margen sobre los 48,5 GB de pico).
- Opciones de despliegue: únicamente el motor sushi (CLI con `sushi pull` y flags `--loop`, `--loop-depth`, `--loopcd-omega`, o la interfaz web de sushi).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sushi-STQ-2.75bpw rev. 2.0 (este pack) | 24,89 B totales | 1.048.576 | STQ 2,75 bpw media | qwen-community-1.0 | Solo sushi / Apple Silicon |
| Sushi-STQ-2.75bpw rev. 1.0 | 24,89 B totales | 1.048.576 | STQ, tronco 8 bits | qwen-community-1.0 | Solo sushi, tag `v1.0` |
| oQ4e (oMLX) repack para sushi | 24,89 B totales | 1.048.576 | 4 bits | qwen-community-1.0 | Solo sushi |
| Qwen/Qwen3.8-Flash-Next (BF16) | 24,89 B totales | 262.144 nativos | BF16 | qwen-community-1.0 | Ecosistema estándar |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el pack solo carga en sushi sobre Apple Silicon con macOS 26.2 o posterior; no funciona en transformers, vLLM, mlx-lm ni exllamav3, lo que descarta su uso en infraestructura CUDA convencional.
- Degradación por cuantización: la media de 2,75 bits por peso introduce divergencia medible frente a BF16 (KLD 0,0250 global, con picos de 0,0948 en wikitext y 0,0438 en relato), superior a oQ4e en matemáticas, razonamiento, relato y ciencia.
- Muestra limitada en la evaluación: cada categoría de KLD se basa en solo 2 prompts de 512 tokens, por lo que las medias por categoría deben interpretarse con cautela.
- Licencia Qwen Community License 1.0: impone condiciones específicas para servicios comerciales a gran escala; es necesario revisar el fichero LICENSE antes de un despliegue comercial.
- Idiomas soportados no documentados: la model card no detalla la cobertura lingüística, solo reporta métricas en la categoría multilingual.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de sesgos en la información disponible.
- Dependencia de la tabla n-gram en SSD: los 29,8 GiB de ngram_table.bin se leen desde disco y nunca se cargan en memoria de GPU, por lo que el rendimiento depende de la velocidad del almacenamiento.
- Adaptador de bucle desactivado por defecto y con requisito de versión: requiere sushi 1.9.0-dev3 o superior y añade coste computacional al activarse.
- Actualización de revisión: migrar de la 1.0 a la 2.0 implica descargar unos 45 GB adicionales mediante `sushi pull`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beamster/Qwen3.8-Flash-Next-Sushi-STQ-2.75bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor sushi: https://github.com/beamivalice/sushi
- Documentación de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- mlx-serve (proyecto del que deriva sushi): https://github.com/ddalcu/mlx-serve
- Adaptador de razonamiento en bucle (Jason Titus): https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next
- Adaptador de razonamiento en bucle (Alexey): https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
