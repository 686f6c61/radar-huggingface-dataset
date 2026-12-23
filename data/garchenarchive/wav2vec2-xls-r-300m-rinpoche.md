# GarchenArchive/wav2vec2-xls-r-300m-rinpoche

## Resumen

wav2vec2-xls-r-300m-rinpoche es un modelo de reconocimiento automático del habla (ASR) en tibetano, desarrollado por GarchenArchive mediante ajuste fino del modelo multilingüe facebook/wav2vec2-xls-r-300m. Está especializado en la transcripción de enseñanzas budistas del maestro Garchen Rinpoche, un dominio muy concreto de audio con vocabulario religioso y registros oratorios particulares.

El modelo emplea una arquitectura wav2vec2 con 315,6 millones de parámetros y decodificación CTC, complementada con un modelo de lenguaje KenLM para la corrección de hipótesis. Se distribuye en formato safetensors bajo licencia Apache 2.0, aunque el acceso al repositorio está restringido y requiere aceptar condiciones en Hugging Face.

Su relevancia radica en cubrir una lengua con muy pocos recursos computacionales como el tibetano (código `bo`), aplicando transferencia desde XLS-R, que fue preentrenado con datos de más de 120 idiomas. El ajuste se realizó sobre el dataset GarchenArchive/stt-rinpoche-202609.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder, decodificacion CTC) |
| Parametros totales | 315.572.995 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada dependiente de la tasa de muestreo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tibetano (`bo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de facebook/wav2vec2-xls-r-300m, un encoder wav2vec2 preentrenado de forma auto-supervisada sobre audio multilingüe (XLS-R). Sobre esa base se aplicó un ajuste fino supervisado con decodificación CTC para la tarea de ASR en tibetano, orientado específicamente al corpus de enseñanzas de Garchen Rinpoche. La decodificación utiliza un modelo de lenguaje KenLM, según las etiquetas del repositorio, para mejorar la precisión de las transcripciones.

El dataset de entrenamiento es GarchenArchive/stt-rinpoche-202609, con una partición de test utilizada para la evaluación declarada (round-2 rows). No se dispone de información detallada sobre el número de horas de audio, la composición exacta del corpus ni si se aplicaron técnicas de aumento de datos o regularización específicas. Tampoco consta el uso de RLHF u otras técnicas de alineación, algo esperable en un modelo de ASR.

## Capacidades

- Reconocimiento automático del habla en tibetano (`bo`), con salida de texto mediante CTC.
- Transcripción de audio de dominio religioso: enseñanzas budistas, discursos del maestro Garchen Rinpoche.
- Decodificación con modelo de lenguaje KenLM para corregir hipótesis del decoder CTC.
- Integración con la librería `transformers` (pipeline `automatic-speech-recognition`).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, agentes, visión ni audio generativo: es un modelo exclusivamente de ASR.
- Capacidad multilingüe limitada al tibetano; no se declaran otros idiomas.

## Casos de uso

- Archivado y digitalización de enseñanzas budistas: transcripción automática de grabaciones de Garchen Rinpoche para generar subtítulos y transcripciones indexables, aprovechando el ajuste específico al dominio y al vocabulario religioso.
- Búsqueda semántica sobre corpus de audio: convertir horas de audio en texto para habilitar búsqueda por palabras clave en archivos históricos de dharma.
- Generación de subtítulos para vídeos de dharma: el modelo produce transcripciones que pueden sincronizarse con vídeos de enseñanzas para difusión en plataformas.
- Preservación lingüística del tibetano: contribuir a la documentación de una lengua con escasos recursos ASR, sirviendo como base para futuros ajustes en otros dominios.
- Accesibilidad para comunidades tibetanas: facilitar el acceso a contenidos orales mediante transcripciones en texto para personas con discapacidad auditiva.
- Investigación en ASR de bajos recursos: punto de partida para experimentos de transferencia desde XLS-R a lenguas minoritarias, comparando estrategias de ajuste fino y decodificación KenLM.
- Análisis de contenido religioso: extracción de citas y pasajes relevantes de las enseñanzas para estudios académicos o publicaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor | Dataset | Split | Verificado |
|---|---|---|---|---|
| CER | 0.1978 | GarchenArchive/stt-rinpoche-202609 | test | No |
| WER | 0.3987 | GarchenArchive/stt-rinpoche-202609 | test | No |

No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB para los pesos (315,6 M de parámetros). En fp16/bf16, en torno a 0,65 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp16; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1660, RTX 2060 o superiores) con cuantización o fp16.
- Opciones de despliegue: `transformers` (pipeline ASR), vLLM no aplica (no es un modelo generativo de texto), llama.cpp no aplica (no hay soporte GGUF declarado), Hugging Face Inference Endpoints (compatible según metadatos). Para CTC con KenLM se requiere decodificador externo (por ejemplo, pyctcdecode o flashlight).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-xls-r-300m-rinpoche | 315,6 M | no disponible | CER 0,1978 / WER 0,3987 en test propio | Apache 2.0 | Gated en HF |
| facebook/wav2vec2-xls-r-300m | 315,6 M | no disponible | Multilingüe general; no especializado en tibetano | Apache 2.0 | Público en HF |
| Otros ASR para tibetano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas publicadas con otros modelos ASR específicos para tibetano en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Dominio muy específico: el ajuste se realizó sobre enseñanzas de Garchen Rinpoche; el rendimiento fuera de ese dominio (otros hablantes, otros registros, tibetano coloquial) puede degradarse notablemente.
- WER de 0,3987 en el test declarado: la tasa de error por palabra es alta, lo que limita su uso en producción sin revisión humana.
- Métricas no verificadas: los resultados del model-index están marcados como `verified: false`, por lo que deben tomarse con cautela.
- Sesgos: al entrenarse con un único corpus y un único hablante principal, el modelo puede presentar sesgo hacia su voz, acento y vocabulario.
- Riesgo de alucinación en la transcripción: la decodificación CTC con KenLM puede insertar palabras plausibles pero incorrectas en pasajes ambiguos.
- Idioma único: solo tibetano (`bo`); no se declara soporte para otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated añade una condición contractual adicional que debe revisarse antes de uso en producción.
- No se dispone de información sobre el número de horas de entrenamiento ni sobre la validación del modelo en condiciones reales de ruido.

## Enlaces

- Hugging Face: https://huggingface.co/GarchenArchive/wav2vec2-xls-r-300m-rinpoche
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Dataset: https://huggingface.co/datasets/GarchenArchive/stt-rinpoche-202609
- Perfil del autor: https://huggingface.co/GarchenArchive
