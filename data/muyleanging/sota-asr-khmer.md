# muyleanging/Sota-ASR-Khmer

## Resumen

Sota-ASR-Khmer es un modelo de reconocimiento automático del habla (ASR) especializado en jemer (khmer), desarrollado por el usuario muyleanging. Se trata de un modelo de arquitectura Conformer entrenado con pérdida CTC, con 25,9 millones de parámetros, lo que lo sitúa en la categoría de modelos compactos y eficientes para despliegue en producción con requisitos de hardware modestos. El modelo está diseñado para transcribir audio en jemer y, según sus etiquetas, también dispone de capacidades en inglés.

La relevancia del modelo radica en su especialización en un idioma de bajos recursos como el jemer, para el que existen pocos sistemas ASR de calidad publicados abiertamente. El autor declara un CER del 3,33 % sobre un conjunto de test propio de 12 horas con 16 hablantes no vistos, y un CER del 7,81 % sobre el test de FLEURS en jemer, cifras que, de confirmarse, lo situarían entre los sistemas más precisos para este idioma. El modelo se distribuye con acceso restringido (gated) bajo una licencia denominada "sota-preview", lo que condiciona su uso comercial.

La ficha se basa exclusivamente en la información disponible en Hugging Face; los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer con decodificación CTC |
| Parámetros totales | 25.893.780 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | jemer (km), inglés (en) |
| Licencia | sota-preview (licencia personalizada, acceso restringido) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer, que combina bloques de autoatención con convoluciones profundas para capturar dependencias locales y globales en la señal de audio, y se entrena con una función de pérdida CTC (Connectionist Temporal Classification), lo que permite alineamientos sin necesidad de transcripciones a nivel de fotograma. Con 25,9 millones de parámetros, es un modelo compacto orientado a eficiencia computacional. La model card referencia los artículos arXiv 2509.24650 y 2205.12446, este último correspondiente al artículo original de Conformer.

No se dispone de información detallada sobre el volumen de datos de entrenamiento, la composición del corpus ni sobre si se aplicaron técnicas de ajuste fino supervisado o decodificación con modelo de lenguaje externo. El autor menciona una decodificación con beam search de tamaño 5 ("beam 5, v4b") en los resultados declarados, lo que sugiere el uso de un decodificador con búsqueda por haces, aunque no se especifica si incorpora un modelo de lenguaje neuronal.

## Capacidades

- Reconocimiento automático del habla en jemer con salida de texto.
- Soporte declarado de inglés, aunque no se detallan métricas para este idioma.
- Decodificación CTC con beam search (beam 5) para mejorar la precisión de transcripción.
- Procesamiento de audio de hablantes no vistos en entrenamiento (el conjunto de test incluye 16 hablantes no vistos).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio generativo ni modo de razonamiento (thinking mode).
- No se documenta diarización de hablantes ni marcas de tiempo a nivel de palabra.

## Casos de uso

- Transcripción de reuniones y entrevistas en jemer: el modelo puede convertir grabaciones de audio en texto para actas y documentación, aprovechando su bajo CER declarado sobre hablantes no vistos.
- Subtitulado automático de vídeo: integrable en pipelines de generación de subtítulos para contenido en jemer, con la ventaja de un modelo de 25,9 M de parámetros que reduce costes de inferencia.
- Atención al cliente en centros de contacto: transcripción de llamadas en jemer para análisis de calidad, búsqueda de texto completo y cumplimiento normativo.
- Archivado y búsqueda de contenido audiovisual: indexación de archivos de audio y vídeo en jemer para permitir búsquedas textuales sobre el contenido hablado.
- Aplicaciones de accesibilidad: generación de transcripciones en tiempo real o diferido para personas con discapacidad auditiva en entornos de habla jemer.
- Investigación lingüística y corpus: creación de corpus transcritos en jemer para estudios lingüísticos o para el entrenamiento de otros sistemas de procesamiento del lenguaje natural.
- Asistentes de voz y dictado: integración en aplicaciones de dictado o asistentes conversacionales para usuarios jemer, dado el reducido tamaño del modelo que permite despliegue en dispositivos con recursos limitados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Métrica | Valor | Configuración |
|---|---|---|---|
| Sota held-out test (12,0 h, 6.513 clips, 16 hablantes no vistos) | CER | 3,33 % | beam 5, v4b |
| FLEURS Khmer test | CER | 7,81 % | beam 5, v4b |

No se han publicado en la información disponible resultados de benchmarks adicionales ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (25,9 M de parámetros, aproximadamente 100 MB en fp32), por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo no requiere hardware de gama alta.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo actuales e incluso en CPU para cargas moderadas.
- Opciones de despliegue: PyTorch nativo, dado que no se publican variantes GGUF ni integraciones específicas con vLLM, llama.cpp, Ollama o TGI (estas herramientas están orientadas a modelos de lenguaje y no aplican directamente a un ASR CTC).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de ASR en jemer (por ejemplo, variantes de Whisper o MMS) con los que contrastar parámetros, contexto, rendimiento o licencia. Se indica, por tanto, "no disponible".

| Modelo | Parámetros | Contexto | CER jemer | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sota-ASR-Khmer | 25,9 M | no disponible | 3,33 % (test propio) / 7,81 % (FLEURS) | sota-preview | gated |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo "verified": false en el model-index).
- El modelo está especializado en jemer; su rendimiento en inglés no está cuantificado y podría ser limitado.
- No se documentan sesgos conocidos ni la composición del corpus de entrenamiento, lo que dificulta evaluar posibles sesgos de género, dialecto o registro.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos no representados en el entrenamiento o solapamiento de hablantes.
- Licencia "sota-preview" personalizada: es necesario revisar los términos exactos antes de cualquier uso comercial; el acceso es restringido y requiere aceptar condiciones en Hugging Face.
- No se publican variantes cuantizadas ni formatos alternativos de pesos, lo que limita su integración en algunos ecosistemas de despliegue.
- No se especifica la longitud máxima de audio procesable ni la estrategia de segmentación para audios largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muyleanging/Sota-ASR-Khmer
- Dataset de previsualización: https://huggingface.co/datasets/muyleanging/Sota-ASR-Khmer-Data-Preview
- Artículo arXiv 2509.24650: https://arxiv.org/abs/2509.24650
- Artículo arXiv 2205.12446 (Conformer): https://arxiv.org/abs/2205.12446
