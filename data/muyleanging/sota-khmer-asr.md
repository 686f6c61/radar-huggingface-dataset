# muyleanging/sota-khmer-asr

## Resumen

Sota (សោតៈ) Khmer ASR es un modelo de reconocimiento automático del habla (ASR) especializado en jemer (khmer), desarrollado por el usuario muyleanging y publicado en Hugging Face bajo una licencia propia denominada "sota-preview". El modelo resuelve el problema de la transcripción de audio en jemer, un idioma de bajos recursos con escasa representación en los sistemas ASR comerciales, y se distribuye en formato ONNX con cuantización int8 para inferencia en dispositivo (on-device).

La arquitectura es de tipo Conformer con decodificación CTC, una combinación habitual en ASR moderno que equilibra modelado local (convoluciones) y dependencia global (atención). El repositorio ocupa 0,7 GB, lo que sugiere un modelo compacto orientado a despliegues ligeros. Soporta jemer y, según los tags, también inglés, aunque su foco declarado es el jemer.

Es relevante ahora porque aborda un idioma con poca cobertura en herramientas ASR abiertas y porque su formato ONNX int8 facilita la integración en aplicaciones locales sin depender de infraestructura GPU. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con decodificacion CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (formato ONNX) |
| Idiomas soportados | jemer (km), ingles (en) |
| Licencia | sota-preview (licencia propia, acceso restringido) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer, que combina bloques convolucionales y de auto-atención para capturar tanto patrones acústicos locales como dependencias de mayor alcance en la secuencia de audio. La decodificación se realiza mediante CTC (Connectionist Temporal Classification), lo que permite alineamientos sin necesidad de transcripciones a nivel de fotograma y simplifica el pipeline de inferencia. El modelo se distribuye en ONNX con cuantización int8, orientado a ejecución en dispositivo.

No se dispone de información detallada sobre el número de tokens de audio utilizados, la composición exacta del dataset de entrenamiento ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card referencia un dataset propio, `muyleanging/Sota-ASR-Khmer-Data-Preview`, y dos artículos en arXiv (2509.24650 y 2205.12446), que probablemente documentan el corpus y la arquitectura base, respectivamente, aunque los detalles concretos no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en jemer (khmer) con salida de texto.
- Soporte declarado de inglés, aunque el foco principal es el jemer.
- Decodificación CTC con búsqueda por haz (beam search de 5) según los benchmarks declarados.
- Inferencia en dispositivo gracias al formato ONNX int8.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documentan capacidades multimodales más allá del audio de entrada.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y entrevistas en jemer: el modelo convierte audio en texto para actas y documentación, adecuado por su especialización en un idioma con poca cobertura en ASR comerciales.
- Subtitulado automático de vídeo en jemer: integrable en pipelines de postproducción para generar subtítulos con decodificación CTC y beam search.
- Asistentes de voz locales: al distribuirse en ONNX int8, puede ejecutarse en dispositivos sin GPU dedicada, lo que permite asistentes de voz sin conexión para hablantes de jemer.
- Digitalización de archivos sonoros: transcripción de grabaciones históricas o administrativas en jemer para su indexación y búsqueda.
- Atención al cliente en jemer: transcripción de llamadas para análisis de calidad y generación de resúmenes, siempre que se combine con un modelo de lenguaje posterior.
- Accesibilidad: generación de transcripciones en tiempo real para personas con discapacidad auditiva en entornos donde se hable jemer.
- Investigación lingüística: creación de corpus anotados de jemer a partir de audio, aprovechando el bajo CER declarado en el conjunto de evaluación propio.

## Benchmarks y rendimiento

Los resultados proceden de la model card del autor y no están verificados de forma independiente (`verified: false`).

| Benchmark | Metrica | Valor |
|---|---|---|
| Sota held-out test (12,0 h, 6.513 clips, 16 hablantes no vistos) | CER (beam 5, v4b) | 3,33 |
| FLEURS Khmer test | CER (beam 5, v4b) | 7,81 |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, WER, MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,7 GB y la cuantización int8 reduce el consumo, por lo que es probable que quepa en memoria de dispositivos móviles y GPUs de gama baja, aunque no se confirman cifras.
- GPU recomendadas: no disponible. Al ser ONNX int8, puede ejecutarse en CPU y en GPUs consumer; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repositorio, aunque no se confirma.
- Opciones de despliegue: ONNX Runtime es la vía natural; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (orientados a modelos de lenguaje, no a ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sota Khmer ASR | no disponible | no disponible | CER 3,33 (held-out propio), CER 7,81 (FLEURS Khmer) | sota-preview | Acceso restringido (gated) |
| Alternativas ASR para jemer | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- El acceso está restringido: es necesario aceptar las condiciones en Hugging Face, lo que puede limitar su uso en producción automatizada.
- La licencia "sota-preview" es propia y no estándar; deben revisarse las condiciones antes de cualquier uso comercial.
- El modelo está especializado en jemer; su rendimiento en inglés u otros idiomas no está documentado.
- No se dispone de información sobre sesgos, riesgo de alucinación en la transcripción ni robustez ante ruido, acentos o habla espontánea.
- No se documentan limitaciones de longitud de audio ni de segmentación.
- Al ser un modelo ASR, no genera texto libre ni razona; su salida es una transcripción y requiere componentes adicionales para tareas de comprensión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muyleanging/sota-khmer-asr
- Dataset de referencia: https://huggingface.co/datasets/muyleanging/Sota-ASR-Khmer-Data-Preview
- Articulo arXiv 2509.24650: https://arxiv.org/abs/2509.24650
- Articulo arXiv 2205.12446: https://arxiv.org/abs/2205.12446
