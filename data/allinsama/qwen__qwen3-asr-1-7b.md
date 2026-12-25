# Allinsama/Qwen__Qwen3-ASR-1.7B

## Resumen

Qwen3-ASR-1.7B es un modelo de reconocimiento automático del habla (ASR) y identificación de idioma desarrollado por el equipo Qwen (Alibaba). Forma parte de la familia Qwen3-ASR, junto con la variante Qwen3-ASR-0.6B y el modelo auxiliar Qwen3-ForcedAligner-0.6B para alineamiento forzado con marcas de tiempo. El modelo deriva de Qwen3-Omni y aprovecha su capacidad de comprensión de audio, entrenado con datos de voz a gran escala.

La propuesta diferencial es cubrir 30 idiomas y 22 dialectos chinos en un único modelo que une identificación de idioma y transcripción, con soporte de inferencia tanto en modo offline como en streaming y capacidad de transcribir audio largo. Según la model card, la versión de 1,7B alcanza rendimiento de estado del arte entre modelos ASR de código abierto y resulta competitiva con las API comerciales propietarias más fuertes.

La relevancia práctica es doble: por un lado, el modelo se publica bajo licencia Apache 2.0 con pesos en safetensors, lo que permite uso comercial sin restricciones de tipo copyleft; por otro, se acompaña de un framework de inferencia (`qwen-asr`) con backend vLLM, servir asíncrono y streaming, lo que lo hace desplegable en producción sin montar un pipeline propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo se construye sobre el modelo base Qwen3-Omni y pertenece a la clase `qwen3_asr` |
| Parametros totales | 2.349.217.408 (según metadatos del Hub); la model card lo denomina Qwen3-ASR-1.7B |
| Parametros activos | No aplica; no se describe como MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (el repositorio publica pesos en safetensors; no se enumeran cuantizaciones) |
| Idiomas soportados | 30 idiomas (chino, inglés, cantonés, árabe, alemán, francés, español, portugués, indonesio, italiano, coreano, ruso, tailandés, vietnamita, japonés, turco, hindi, malayo, neerlandés, sueco, danés, finés, polaco, checo, filipino, persa, griego, húngaro, macedonio, rumano) y 22 dialectos chinos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | automatic-speech-recognition |
| Tamaño del repositorio | 4,7 GB |
| Tipos de audio | Voz, voz cantada y canciones con música de fondo |
| Modos de inferencia | Offline y streaming unificados en un solo modelo |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que la familia Qwen3-ASR se apoya en la capacidad de comprensión de audio del modelo fundacional Qwen3-Omni y en datos de entrenamiento de voz a gran escala. No se especifica el número de tokens de entrenamiento, la composición del corpus, ni si hubo etapas de ajuste con RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal.

Sí se documenta el ecosistema técnico asociado: un único modelo cubre identificación de idioma y transcripción, admite inferencia offline y en streaming, y transcribe audio largo. La familia se complementa con Qwen3-ForcedAligner-0.6B, un modelo de alineamiento forzado no autorregresivo (NAR) que predice marcas de tiempo para unidades arbitrarias en hasta 5 minutos de audio en 11 idiomas (chino, inglés, cantonés, francés, alemán, italiano, japonés, coreano, portugués, ruso y español). La model card afirma que la precisión de sus marcas de tiempo supera a la de modelos de alineamiento forzado E2E, aunque no aporta las cifras de dicha evaluación.

## Capacidades

- Reconocimiento automático del habla en 30 idiomas y 22 dialectos chinos.
- Identificación automática de idioma integrada en el mismo modelo (todo en uno, sin pipeline separado).
- Transcripción robusta en entornos acústicos complejos y con patrones de texto difíciles, según la model card.
- Transcripción de audio largo.
- Inferencia unificada en modo offline y streaming con un único modelo.
- Procesamiento de voz, voz cantada y canciones con música de fondo (BGM).
- Reconocimiento de acentos de inglés de distintos países y regiones.
- Tooling de producción: paquete `qwen-asr` en PyPI con backend transformers y backend vLLM, inferencia por lotes, servir asíncrono, streaming y predicción de marcas de tiempo (mediante el ForcedAligner).
- No se documentan capacidades de generación de texto libre, razonamiento general, código, matemáticas ni tool calling; el pipeline declarado es exclusivamente de reconocimiento del habla.

## Casos de uso

- Subtitulado automático de vídeo en múltiples idiomas: el modelo transcribe audio largo y cubre 30 idiomas y 22 dialectos chinos, de modo que un mismo pipeline sirve para catálogos multilingües sin cambiar de modelo. El ForcedAligner-0.6B aporta las marcas de tiempo necesarias para sincronizar subtítulos.
- Transcripción de reuniones y llamadas en tiempo real: el soporte de streaming con el backend vLLM permite emitir texto parcial mientras se captura el audio, útil para actas vivas y búsqueda inmediata sobre la conversación.
- Atención al cliente telefónica: la identificación de idioma integrada permite enrutar y transcribir llamadas entrantes en el idioma detectado sin un paso previo de clasificación; el modo de servicio asíncrono cubre picos de concurrencia.
- Generación de actas y resúmenes a partir de grabaciones largas: al transcribir audio largo en un solo modelo, se evita fragmentar la grabación manualmente antes de pasar el resultado a un LLM de resumen.
- Accesibilidad y documentación para personas con discapacidad auditiva: transcripción de clases, conferencias y eventos, incluyendo intervenciones en español y otros idiomas europeos de la lista de soporte, con la ventaja de la licencia Apache 2.0 para uso institucional.
- Indexación de archivos de audio y podcast: transcripción en lote mediante `qwen-asr` con backend vLLM para construir un índice de búsqueda sobre grabaciones históricas, incluyendo canciones con música de fondo.
- Análisis de contenido musical y karaoke: al aceptar voz cantada y canciones con BGM, permite extraer letras y marcas de tiempo por unidad para sincronización de karaoke.
- Transcripción de contenido en dialectos chinos: los 22 dialectos soportados (Wu, Minnan, cantonés con acento de Hong Kong y de Guangdong, entre otros) cubren casos que los modelos ASR generalistas suelen fallar.

## Benchmarks y rendimiento

La model card afirma que Qwen3-ASR-1.7B alcanza rendimiento de estado del arte entre modelos ASR de código abierto y resulta competitivo con las API comerciales propietarias más fuertes, tanto en benchmarks públicos como internos. Sin embargo, no se han publicado resultados numéricos de benchmarks en la información disponible, por lo que no se incluye tabla comparativa de métricas.

El único dato cuantitativo de rendimiento disponible es de la variante de 0,6B: alcanza 2000 veces throughput con una concurrencia de 128, según la model card. No se aportan cifras equivalentes para la versión de 1,7B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 2.349 millones de parámetros en safetensors (repositorio de 4,7 GB), una inferencia en precisión de 16 bits requiere en torno a 4,7 GB solo para pesos, más el estado de atención y las activaciones, que no se documentan.
- GPU recomendadas: no especificadas. La model card recomienda FlashAttention 2 para reducir el uso de memoria de GPU y acelerar la inferencia, especialmente con entradas largas y lotes grandes.
- Encaje en GPU de consumo: no se indica de forma explícita. El tamaño de pesos (≈4,7 GB en 16 bits) sugiere que es viable en GPUs de consumo de gama alta, pero esta afirmación no está respaldada por datos de la model card.
- Opciones de despliegue: paquete `qwen-asr` con backend transformers (instalación mínima) y backend vLLM para inferencia más rápida y soporte de streaming; imagen Docker oficial; también disponible la descarga de pesos vía ModelScope y Hugging Face CLI.
- Entorno: se recomienda un entorno Python 3.12 aislado; la instalación de FlashAttention requiere `MAX_JOBS=4` en máquinas con menos de 96 GB de RAM y muchos núcleos de CPU.
- Latencia y throughput estimados: no disponibles para el 1.7B. Para el 0.6B se cita un throughput de 2000 veces a concurrencia 128.
- Alineamiento con marcas de tiempo: requiere además el modelo Qwen3-ForcedAligner-0.6B, no autorregresivo (NAR).

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas / dialectos | Modos de inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B | 2,349 M (pesos en safetensors) | 30 idiomas y 22 dialectos chinos | Offline y streaming unificados | Apache 2.0 | Hugging Face y ModelScope |
| Qwen3-ASR-0.6B | No disponible (denominación 0,6B) | 30 idiomas y 22 dialectos chinos | Offline y streaming unificados | Apache 2.0 (según la licencia de la familia) | Hugging Face y ModelScope |
| Qwen3-ForcedAligner-0.6B | No disponible (denominación 0,6B) | 11 idiomas, sin dialectos | NAR (alineamiento forzado) | Apache 2.0 (según la licencia de la familia) | Hugging Face y ModelScope |

No se dispone de datos de rendimiento numérico ni de modelos comparables de otros autores en la información proporcionada, por lo que la comparativa entre familias queda como no disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evalúa riesgos de alucinación en la transcripción; los errores de reconocimiento en audio degradado o musical no están cuantificados.
- No se especifica la longitud de contexto ni el límite máximo de duración de audio por segmento en modo offline; la única duración documentada es de 5 minutos, y corresponde al ForcedAligner-0.6B, no al modelo ASR.
- No se enumeran cuantizaciones ni formatos de despliegue ligero (GGUF, Ollama, llama.cpp) en la información disponible, lo que limita las opciones de despliegue en entornos sin GPU.
- El idioma de la lista de soporte se declara en la model card (30 idiomas, 22 dialectos chinos), pero los metadatos del Hub no declaran idiomas; conviene verificar el comportamiento real en los idiomas de menor representación.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio concreto (Allinsama/Qwen__Qwen3-ASR-1.7B) figura con 0 descargas y 0 likes y no está verificado como espejo oficial del modelo Qwen/Qwen3-ASR-1.7B; para producción conviene descargar los pesos desde el repositorio oficial.
- El modelo está orientado exclusivamente a ASR e identificación de idioma: no debe asumirse soporte de razonamiento, generación libre ni tool calling.
- El uso de marcas de tiempo requiere desplegar un segundo modelo (Qwen3-ForcedAligner-0.6B), con el coste de memoria y complejidad operativa asociado.
- La afirmación de rendimiento "estado del arte" es una declaración del autor sin cifras publicadas que la respalden en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Allinsama/Qwen__Qwen3-ASR-1.7B
- Repositorio oficial de referencia en Hugging Face: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio de código: https://github.com/QwenLM/Qwen3-ASR
- Referencia arXiv: arXiv:2601.21337 (https://arxiv.org/abs/2601.21337)
- Imagen de introducción de la familia: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/qwen3_asr_introduction.png
- Diagrama de arquitectura: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/overview.jpg
- ModelScope: modelos Qwen3-ASR-1.7B, Qwen3-ASR-0.6B y Qwen3-ForcedAligner-0.6B
- Paquete Python: `qwen-asr` en PyPI (con extra `[vllm]`)
