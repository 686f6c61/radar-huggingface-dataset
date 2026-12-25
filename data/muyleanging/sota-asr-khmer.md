# muyleanging/Sota-ASR-Khmer

## Resumen

Sota (សោតៈ) Khmer ASR es un modelo de reconocimiento automático del habla (ASR) especializado en jemer (khmer), desarrollado por el usuario muyleanging y publicado en Hugging Face. Emplea una arquitectura conformer con decodificación CTC y está entrenado sobre un corpus propio del autor, con soporte también para inglés en menor medida. Con 25,89 millones de parámetros, es un modelo compacto pensado para despliegues ligeros y precisos en una lengua con recursos limitados.

El modelo declara un CER del 3,33 % sobre un conjunto de test propio (12 horas, 6.513 clips, 16 hablantes no vistos) y un CER del 7,81 % sobre FLEURS Khmer con decodificación beam de tamaño 5. Es relevante ahora porque el jemer dispone de muy pocos modelos ASR abiertos de calidad verificable, y este ofrece pesos en safetensors bajo una licencia propia de uso libre con acceso restringido (gated) en el Hub. El repositorio ocupa 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (CTC) |
| Parametros totales | 25.893.780 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | km (jemer), en (ingles) |
| Licencia | sota-free-use (licencia personalizada, acceso restringido en el Hub) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo utiliza una topología Conformer, que combina bloques de autoconexión tipo transformer con convoluciones para capturar dependencias locales en la señal de audio, y emplea decodificación CTC (Connectionist Temporal Classification). El enlace arxiv:2509.24650 sugiere un artículo asociado al entrenamiento o al diseño del modelo, e incluye referencias al trabajo de Conformer (arxiv:2205.12446).

No se detallan en la información disponible el número de tokens de audio, la composición exacta del dataset ni si se emplearon técnicas de RLHF/DPO o decodificación especulativa. El autor referencia un dataset propio de vista previa (`muyleanging/Sota-ASR-Khmer-Data-Preview`) y publica resultados sobre un conjunto held-out de 12 horas con 6.513 clips y 16 hablantes no vistos.

## Capacidades

- Reconocimiento automático del habla en jemer (idioma principal) con buen rendimiento reportado.
- Reconocimiento de voz en inglés como idioma secundario.
- Decodificación CTC con decodificación beam (beam 5 reportado).
- Adecuado para transcripción de audio en tiempo no real o pipelines de procesado por lotes.
- No se documentan capacidades de tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Transcripción de audio en jemer para medios de comunicación: permite convertir entrevistas, reportajes y programas de radio en texto para archivo y búsqueda, aprovechando su bajo CER (3,33 %) en datos de test controlados.
- Subtitulado y accesibilidad para vídeo en jemer: integración en pipelines de post-procesado para generar subtítulos automáticos en plataformas con contenido en jemer.
- Atención al cliente en jemer: transcripción de llamadas y grabaciones para su análisis posterior, clasificación de incidencias y cumplimiento normativo.
- Digitalización de archivos orales: conversión de grabaciones históricas o administrativas en jemer a texto estructurado con un modelo ligero (25,9 M de parámetros) que cabe en hardware modesto.
- Investigación lingüística y creación de corpus: generación de transcripciones etiquetables manualmente para construir datasets de jemer, un idioma con recursos escasos.
- Integración en asistentes de voz locales: al ser un modelo compacto en safetensors, puede desplegarse en entornos con recursos limitados para transcripción en tiempo casi real en jemer e inglés.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Valor | Verificado |
|---|---|---|---|
| Sota held-out test (12,0 h, 6.513 clips, 16 hablantes no vistos) | CER (beam 5, v4b) | 3,33 % | No verificado |
| FLEURS Khmer test | CER (beam 5, v4b) | 7,81 % | No verificado |

Los datos provienen del model-index de la model card y no están verificados de forma independiente. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas textuales estándar, dado que el modelo es exclusivamente ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, en el orden de cientos de MB en fp32 (0,4 GB de repo) y al menos la mitad en fp16/bf16; no se especifica cuantización.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) es sobrada para este modelo; también puede ejecutarse en CPU con latencia mayor.
- Cabe en GPU consumer y en entornos con GPU integradas, dada su reducida huella.
- Opciones de despliegue: PyTorch directo (library declarada: pytorch); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Idioma | Licencia | Acceso |
|---|---|---|---|---|---|
| Sota-ASR-Khmer (muyleanging) | Conformer CTC | 25,9 M | km, en | sota-free-use | gated, Hugging Face |
| Otros modelos ASR de jemer (p. ej., wav2vec2/XLS-R ajustados) | Transformer / wav2vec2 | no disponible | km | variable | público |
| Whisper (OpenAI) | Transformer encoder-decoder | 39 M - 1,5 B | multilingue (incl. km) | MIT / Apache-2 | público |

No hay en la información proporcionada datos numéricos de modelos comparables para confrontar CER de forma directa; la tabla indica únicamente categoría y disponibilidad general. Para una comparativa rigurosa sería necesario consultar benchmarks independientes de jemer sobre FLEURS u otros datasets comunes.

## Limitaciones y advertencias

- El acceso al modelo está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo.
- La licencia `sota-free-use` es personalizada; conviene revisar sus términos antes de usar comercialmente.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- Capacidad de inglés documentada por los tags, pero no se reportan métricas de evaluación para inglés.
- No se documentan detalles sobre sesgos, robustez a ruido, acentos ni grabaciones de baja calidad.
- No se especifica cuantización ni soporte de herramientas de despliegue estándar.
- Riesgo de alucinación inherente a modelos ASR en segmentos ambiguos o silencios, no cuantificado.
- Contexto de audio máximo no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muyleanging/Sota-ASR-Khmer
- Dataset de vista previa: https://huggingface.co/datasets/muyleanging/Sota-ASR-Khmer-Data-Preview
- Articulo referenciado (arxiv:2509.24650): https://arxiv.org/abs/2509.24650
- Articulo Conformer (arxiv:2205.12446): https://arxiv.org/abs/2205.12446
