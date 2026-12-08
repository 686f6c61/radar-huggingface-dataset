# junmo-k/Qwen4-35B-A3B-UNCENSORED-JANG_6M-MLX

## Resumen

Qwen4-35B-A3B-UNCENSORED-JANG_6M-MLX es un repack en formato MLX de la variante "uncensored" (abliterated) del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. El autor del repack, junmo-k, ha reempaquetado los pesos cuantizados de dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M para que carguen de forma nativa en oMLX y mlx-vlm sobre Apple Silicon, sin necesidad de un cargador JANG personalizado. El resultado es un checkpoint de 43,94 GB en disco que se ejecuta cómodamente en un Apple M5 Ultra con unos 31 GB de huella de memoria viva.

El modelo es un transformer MoE (mixture of experts) con arquitectura qwen4_moe, 56.823.261.843 parámetros totales según safetensors y aproximadamente 35B parámetros activos por token (según la nomenclatura A3B). Incorpora atención híbrida con Gated DeltaNet, hyper-connections, un módulo MTP (multi-token prediction) y una torre de visión que lo habilita como modelo image-text-to-text con soporte de vídeo. El contexto declarado alcanza 1M de tokens según los tags del repositorio.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: despliegue nativo en Apple Silicon vía MLX, capacidades multimodales (imagen y vídeo) con tool calling y razonamiento, y una licencia comunitaria propia (dealignai-community-v0.3) que difiere de la Apache 2.0 del modelo base. Es un artefacto orientado a investigadores y desarrolladores que quieran ejecutar un MoE multimodal de gran contexto en hardware de Apple sin depender de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención híbrida Gated DeltaNet, hyper-connections y módulo MTP |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | ~35B (nomenclatura A3B del modelo base; no se detalla el reparto exacto en la información disponible) |
| Longitud de contexto | 1M de tokens (según tag 1m-context; no verificado en la model card) |
| Tipos de cuantizacion | MLX affine 6-bit (expertos MoE enrutados, group_size=64), 8-bit (atención, Gated DeltaNet, shared experts, embeddings, lm_head, MTP, group_size=64), 4-bit (tabla PLE/Engram, group_size=32), BF16 sin cuantizar (hyper-connections, in_proj_a/b, shared_expert_gate, normas, torre de visión) |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | dealignai-community-v0.3 (el modelo base Qwen4-35B-A3B es Apache 2.0, preservado en LICENSE.upstream) |
| Formato de pesos | safetensors (MLX affine, 2.558 tensores en 11 shards, 43,94 GB / 40,92 GiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con 40 capas y 256 expertos enrutados por capa (switch_mlp), complementado con shared experts. Incorpora Gated DeltaNet en el bloque de atención, hyper-connections para el mezclado de representaciones y un módulo MTP (multi-token prediction) que permite decodificación especulativa. La torre de visión (vision_tower) procesa parches con una Conv3d cuyo kernel es (2, 16, 16) sobre entradas de 3 canales, y permanece en BF16 sin cuantizar, bit-exacta respecto al Qwen4 oficial. El modelo incluye además una tabla PLE/Engram de n-gramas de 20,5B parámetros, cuantizada a 4-bit, que se puede descargar bajo demanda desde SSD mediante la opción qwen4_ple_ssd_offload de oMLX.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base Qwen4-35B-A3B, más allá de lo que la model card del repack menciona. El proceso de "uncensoring" (abliteration) lo realizó DealignAI sobre el modelo base, y OsaurusAI aplicó la cuantización JANG_6M. El repack de junmo-k no recuantiza: solo remapea claves de pesos al layout estándar de mlx-vlm qwen4_moe, transpone el eje de la Conv3d de visión, reforma la Conv1d de PLE, alinea la convención de RMSNorm (revirtiendo runtime_plus1_applied en 273 tensores), homogeneiza scales/biases a BF16 (1.050 tensores) y genera un config.json estándar de MLX con 528 claves de cuantización remapeadas.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo modo de razonamiento (reasoning) según los tags del repositorio.
- Procesamiento de imagen y vídeo como modelo image-text-to-text (pipeline declarado).
- Tool calling y function calling, orientado a flujos agénticos.
- Capacidades multilingües en siete idiomas: inglés, chino, japonés, coreano, alemán, francés y español.
- Decodificación especulativa mediante MTP (multi-token prediction) para acelerar la inferencia.
- Contexto largo de hasta 1M de tokens (según tag; no verificado empíricamente en la información disponible).
- Variante "uncensored"/abliterated: se ha eliminado parte de los rechazos alineados del modelo original, lo que amplía el rango de respuestas pero incrementa el riesgo de contenido no deseado.
- Soporte de visión de alta resolución mediante parches Conv3d con kernel temporal (2 frames) y espacial (16×16).

## Casos de uso

- Análisis de documentos largos con imágenes intercaladas: el contexto de 1M de tokens permite procesar informes, contratos o expedientes completos con figuras y tablas, manteniendo coherencia entre páginas.
- Asistente de investigación multimodal en local: investigadores pueden ejecutar el modelo en un Mac Studio o MacBook con M5 Ultra para analizar vídeo experimental o imágenes de microscopía sin enviar datos a la nube.
- Generación de código en pipelines agénticos: el soporte de tool calling y MTP permite integrarlo en agentes que consultan APIs, ejecutan tests y corrigen errores en varios pasos.
- Transcripción y descripción de vídeo para accesibilidad: el modelo puede generar descripciones textuales de clips cortos (kernel temporal de 2 frames) para subtitulado o resúmenes.
- Atención al cliente multilingüe en producción: con siete idiomas y contexto largo, puede gestionar conversaciones multi-turno con historial extenso, aunque la licencia comunitaria exige revisión legal previa.
- Prototipado rápido en Apple Silicon: desarrolladores que trabajan en macOS pueden cargar el modelo con oMLX o mlx-vlm en 4,29 s en frío (según la model card) y validar ideas sin infraestructura CUDA.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin rechazos y comparar con el Qwen4 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de carga y verificación estructural: carga en frío de 4,29 s, huella de memoria viva de ~31 GB en Apple M5 Ultra con oMLX v0.8.6rc1, 2.558 tensores cargados con 0 claves faltantes o inesperadas y 0 tensores float16 residuales. No hay datos de MMLU, HumanEval, GSM8K ni comparativas de calidad.

## Requisitos de hardware

- VRAM/RAM estimada: ~29,0 GiB de pesos con SSD PLE Offload activado; ~31 GB de phys_footprint en vivo incluyendo runtime y buffers KV en Apple M5 Ultra.
- GPU recomendadas: Apple Silicon de gama alta (M5 Ultra verificado; se requiere memoria unificada suficiente, idealmente 64 GB o más para margen). No hay soporte CUDA documentado para este checkpoint MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no está pensado para GPUs NVIDIA de consumo.
- Opciones de despliegue: oMLX v0.8.5 / v0.8.6rc1+ y mlx-vlm estándar. Requiere trust_remote_code: true por los ficheros Python del tokenizador y procesador de chat.
- Latencia y throughput: solo se reporta carga en frío de 4,29 s; no hay datos de tokens por segundo en la información disponible.
- Almacenamiento: 43,94 GB en disco para el checkpoint completo; la tabla PLE ocupa ~11,92 GiB en SSD si se descarga bajo demanda.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-UNCENSORED-JANG_6M-MLX (este) | 56,8B | 1M (según tag) | dealignai-community-v0.3 | Hugging Face, formato MLX |
| Qwen/Qwen4-35B-A3B (base) | ~35B activos (total no disponible) | no disponible | Apache 2.0 | Hugging Face |
| dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M | no disponible | no disponible | dealignai-community-v0.3 | Hugging Face |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | no disponible | no disponible | no disponible | Hugging Face, formato MLX |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks para comparar rendimiento con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado rechazos de alineación, por lo que puede generar contenido dañino, sesgado o NSFW sin filtros. No apto para aplicaciones orientadas a menores o entornos sin moderación.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; al ser una variante sin alineación, la tasa de afirmaciones falsas puede ser mayor que en el modelo base.
- Licencia dealignai-community-v0.3: no es Apache 2.0 como el modelo base; revisar los términos antes de uso comercial, ya que puede imponer restricciones adicionales.
- Requiere trust_remote_code: true, lo que implica ejecutar código Python del repositorio (encoding_qwen4.py, processing_qwen4.py, tokenization_qwen4.py, qwen4_detector.py). Aunque el autor afirma que son bit-idénticos a los oficiales de Qwen, conviene verificar hashes en producción.
- Soporte limitado a Apple Silicon vía MLX: no hay pesos GGUF ni compatibilidad con vLLM, TGI o llama.cpp en este repositorio.
- Contexto de 1M de tokens no verificado empíricamente en la información disponible; el rendimiento real en ventanas muy largas puede degradarse.
- Idiomas: aunque declara siete, no hay evaluación de calidad por idioma; el español puede tener menor cobertura que el inglés o el chino.
- Fecha de creación del repositorio (2026-12-08) y cero descargas/likes: modelo muy reciente y sin validación comunitaria.
- El repack no está endorsado por DealignAI, OsaurusAI ni Alibaba Cloud; posibles errores en el remapeo de pesos son responsabilidad del autor del repack.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/junmo-k/Qwen4-35B-A3B-UNCENSORED-JANG_6M-MLX
- Modelo base no censurado: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M
- Modelo base original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización JANG de referencia: https://huggingface.co/OsaurusAI/Qwen4-35B-A3B-JANG_6M
- Referencia MLX de verificación: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
- Perfil del autor del repack: https://huggingface.co/junmo-k
- Perfil de DealignAI: https://huggingface.co/dealignai
- Perfil de OsaurusAI: https://huggingface.co/OsaurusAI
