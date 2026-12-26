# dots-studio/dots.scribe-fp8

## Resumen

dots.scribe-fp8 es un modelo de reconocimiento automático del habla (ASR) con diarización de hablantes y detección de solapamiento, desarrollado por dots studio y publicado en Hugging Face. Se trata de un fine-tuning del modelo Qwen/Qwen3-Omni-30B-A3B-Instruct, orientado a transcripción de conversaciones multi-hablante en escenarios de "cocktail party", es decir, reuniones y entornos reales donde varias personas hablan a la vez. El checkpoint publicado en esta ficha está cuantizado en FP8 y pertenece a la familia dots.scribe, que también incluye una variante en BF16 y un modelo destilado más pequeño denominado dots.scribe-mini.

El problema que aborda es la transcripción de audio con múltiples hablantes y solapamiento de voces, un caso especialmente difícil para los sistemas ASR tradicionales que dependen de diarizadores externos o de ventanas deslizantes. dots.scribe integra la detección de solapamiento, la diarización y la transcripción en un único modelo end-to-end, con soporte nativo de contexto largo (hasta 20 minutos por petición en el modelo de 30B, según la model card). Su relevancia radica en que ofrece un enfoque "overlap-first" con métricas publicadas sobre el benchmark CHiME-8 NOTSOFAR-1.

La arquitectura subyacente es la del Thinker de Qwen3-Omni, un modelo MoE, y el checkpoint cuenta con aproximadamente 31.700 millones de parámetros totales según los metadatos del Hub, con un tamaño de repositorio de 34,5 GB. Está publicado bajo licencia Apache 2.0 y admite inferencia con vLLM y transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en Qwen3-Omni MoE Thinker (fine-tuning de Qwen/Qwen3-Omni-30B-A3B-Instruct) |
| Parametros totales | 31.719.205.488 (aprox. 31,7 mil millones) |
| Parametros activos | no disponible explicitamente; el modelo base se denomina 30B-A3B, lo que sugiere del orden de 3 mil millones activos, pero no se confirma en la informacion proporcionada |
| Longitud de contexto | no disponible como numero exacto; la model card menciona SFT con contexto de 64K y segmentos recomendados de hasta 20 minutos por peticion en el modelo 30B |
| Tipos de cuantizacion | FP8 (este checkpoint); BF16 disponible en dots.scribe; se menciona conversion a GGUF para la variante mini |
| Idiomas soportados | zh (chino), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

dots.scribe se construye sobre la arquitectura MoE del Thinker de Qwen3-Omni, partiendo del checkpoint Qwen/Qwen3-Omni-30B-A3B-Instruct mediante fine-tuning. El objetivo de diseno es realizar de forma end-to-end la transcripcion, la diarizacion y la deteccion de solapamiento, sin depender de diarizadores externos ni de ventanas deslizantes. La model card menciona una innovacion central denominada TM2S (alineamiento temporal decimal intercalado, "interleaved decimal temporal alignment"), que permite representar marcas temporales dentro del texto generado.

Segun el informe tecnico referenciado (arXiv:2612.37240), el entrenamiento incluye generacion sintetica de datos multi-hablante en dos pistas ("dual-track synthetic multi-party data generation"), ajuste supervisado con contexto de 64K y post-entrenamiento con GSPO-token. Las evaluaciones cubren reuniones bilingues, el benchmark CHiME-8 NOTSOFAR-1, conversaciones fuera de dominio y ASR de hablante unico. La variante mini se obtuvo destilando conocimiento del modelo de 30B sobre Qwen3-ASR-1.7B y aplicando el mismo enfoque de refuerzo.

## Capacidades

- Reconocimiento automatico del habla en chino e ingles.
- Diarizacion de hablantes integrada (tag `speaker-diarization`).
- ASR con atribucion de hablante (tag `speaker-attributed-asr`).
- Deteccion y transcripcion de habla solapada ("overlap-first").
- Generacion de transcripciones con marcas temporales y atribucion de hablante.
- Formatos de salida multiples: JSON, RTTM, SRT y VTT.
- Procesamiento de audio de larga duracion por peticion (hasta 20 minutos en el modelo 30B segun la model card).
- Compatibilidad con inferencia en vLLM (version v0.32.0 mencionada en la model card) y transformers.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).

## Casos de uso

- Transcripcion de reuniones multi-hablante: el modelo detecta y transcribe voces solapadas y atribuye cada intervencion a un hablante, lo que permite generar actas con identificacion de participantes sin un diarizador externo.
- Generacion de subtitulos SRT/VTT para contenido grabado: la salida directa en formatos de subtitulos con marcas temporales simplifica la integracion en pipelines de postproduccion de video.
- Analisis forense o de calidad de grabaciones: la salida RTTM con segmentos por hablante y marcas de solapamiento facilita el analisis posterior de quien hablo y cuando.
- Sistemas de notas para entornos de reunion (salas, conferencias): el enfoque overlap-first es adecuado para escenarios de cocktail party como el benchmark CHiME-8 NOTSOFAR-1, donde otros ASR pierden intervenciones solapadas.
- Transcripcion bilingue chino-ingles: util en reuniones con participantes que alternan entre ambos idiomas, ya que el modelo declara soporte para zh y en.
- Integracion en servicios desplegados con vLLM: al ser compatible con endpoints y vLLM, puede servir peticiones de transcripcion de forma concurrente en infraestructura propia.
- Procesamiento de audio largo por segmentos: la model card propone segmentos de hasta 20 minutos por peticion en el modelo 30B, lo que permite procesar reuniones extensas troceando el audio y consolidando resultados.

## Benchmarks y rendimiento

La model card reporta resultados sobre el benchmark ciego de reuniones de un solo canal CHiME-8 NOTSOFAR-1 (160 sesiones):

| Metrica | Valor | Descripcion |
|---|---|---|
| SOR@0.6s | 91,90% | Recall de habla solapada sostenida (>=600 ms de solapamiento con >=50% de cobertura) |
| DER@0.25s | 5,43% | Tasa de error de diarizacion con tolerancia de 0,25 s |
| tcp@5s | 23,25% | Metrica tcp con tolerancia de 5 s |

No se han publicado en la informacion proporcionada resultados de benchmarks adicionales como MMLU, HumanEval o GSM8K, que no aplican a la tarea de ASR. La model card menciona que la variante mini obtiene una media de 14,88% cpWER/cpCER y 6,26% DER en seis particiones de reunion, pero no se incluyen aqui cifras comparativas completas del modelo de 30B.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 34,5 GB en FP8. Como referencia orientativa, el checkpoint en FP8 requiere del orden de 32 GB de memoria solo para los pesos, mas el overhead de activaciones y KV cache; el checkpoint BF16 de dots.scribe ocuparia aproximadamente el doble. No se dispone de cifras oficiales de VRAM en la informacion proporcionada.
- GPU recomendadas: no se especifican en la informacion disponible. Por el tamano del checkpoint en FP8 (34,5 GB), previsiblemente se necesita una GPU con al menos 40 GB (por ejemplo, A100 40 GB o A100/H100 de 80 GB) o varias GPU para repartir los pesos; esto es una inferencia del editor, no un dato oficial.
- Cabe en GPU de consumo: no hay datos oficiales. Un checkpoint de 34,5 GB en FP8 no cabe en tarjetas consumer de 24 GB (RTX 4090) sin offloading o cuantizacion adicional; no se confirma en la informacion proporcionada.
- Opciones de despliegue: vLLM (la model card menciona la version v0.32.0) y transformers. La model card tambien indica que la variante mini puede convertirse a GGUF y ejecutarse con speech.cpp en Metal o CPU, pero esto aplica a la mini, no al modelo de 30B.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dots.scribe-fp8 | ~31,7 mil millones (MoE) | 20 min por peticion (modelo 30B); SFT con 64K | ASR + diarizacion + solapamiento, FP8 | Apache 2.0 | Hugging Face (esta ficha) |
| dots.scribe (BF16) | ~31,7 mil millones (MoE) | 20 min por peticion segun model card | ASR + diarizacion + solapamiento, BF16 | Apache 2.0 | Hugging Face (misma familia) |
| dots.scribe-mini | 1,7B (basado en Qwen3-ASR-1.7B) | hasta 20 min en speech.cpp; hasta 40 min offline en vLLM | Destilado del modelo 30B | La model card referencia la coleccion dots.scribe; no se detalla en esta ficha | Hugging Face y ModelScope |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | 30B-A3B (MoE) | no disponible | Modelo omni multimodal (modelo base) | no disponible en esta ficha | Hugging Face |

La model card menciona ademas comparaciones con MOSS y Nemotron 3.5 en el contexto de la mini, pero no se incluyen datos numericos de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte para chino e ingles (zh, en); no se confirma soporte para otros idiomas.
- No se dispone de datos sobre sesgos conocidos.
- Como todo modelo de reconocimiento del habla, puede presentar errores con acento marcado, ruido de fondo o terminologia especializada; la model card no reporta tasas de alucinacion.
- La longitud recomendada de segmento es de hasta 20 minutos por peticion en el modelo de 30B; la evaluacion para audio mas largo (hasta 40 minutos en vLLM en la variante mini) esta incompleta segun la model card.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3-Omni-30B-A3B-Instruct y de los pesos derivados.
- El checkpoint FP8 puede degradar la precision frente al BF16; la model card recomienda el BF16 para reproducir los benchmarks.
- El uso en produccion de audio muy largo requiere recetas adicionales (la model card menciona una receta experimental de audio largo con comprobacion de fragmentos incompletos y reconciliacion de turnos solapados).

## Enlaces

- Hugging Face: https://huggingface.co/dots-studio/dots.scribe-fp8
- Coleccion dots.scribe en Hugging Face: https://huggingface.co/collections/dots-studio/dotsscribe
- Checkpoint BF16 dots.scribe: https://huggingface.co/dots-studio/dots.scribe
- Checkpoint BF16 dots.scribe-mini: https://huggingface.co/dots-studio/dots.scribe-mini/tree/main
- ModelScope dots.scribe-mini: https://modelscope.ai/models/dots-studio/dots.scribe-mini
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/dots-studio/dots-scribe
- Demo interactiva: https://studio-dots-ai.github.io/dots.scribe/
- Informe tecnico (PDF): https://arxiv.org/pdf/2612.37240
- Repositorio GitHub: https://github.com/studio-dots-ai/dots.scribe
- Documentacion de uso: https://github.com/studio-dots-ai/dots.scribe/blob/main/docs/USAGE.md
- Sitio de dots studio: https://studio.dots.ai/
- README en chino: https://huggingface.co/dots-studio/dots.scribe-fp8/blob/main/README_zh.md
- Licencia: https://huggingface.co/dots-studio/dots.scribe-fp8/blob/main/LICENSE
