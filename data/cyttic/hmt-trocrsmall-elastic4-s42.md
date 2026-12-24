# cyttic/hmt-trocrsmall-elastic4-s42

## Resumen

`cyttic/hmt-trocrsmall-elastic4-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) en hebreo, desarrollado por el usuario `cyttic` dentro de un estudio de aumento de datos denominado htr-metrics-transfer. El modelo se basa en una arquitectura CTC (*Connectionist Temporal Classification*) entrenada sobre el conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores de validación, con la variante de aumento de datos `elastic4` y semilla 42.

El modelo cuenta con 22,4 millones de parámetros, un tamaño de repositorio de 0,1 GB y pesos en formato safetensors, lo que lo hace muy ligero y apto para despliegue en hardware modesto. Su relevancia radica en que forma parte de una comparativa sistemática de técnicas de aumento de datos para HTR en hebreo, con métricas publicadas (CER 0,1662 y WER 0,6183 en el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje).

La licencia CC-BY-NC-SA-4.0 restringe el uso comercial, por lo que el modelo está orientado a investigación y experimentación académica más que a producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (reconocimiento de texto manuscrito), detalles internos no disponibles |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de reconocimiento de texto manuscrito con entrenamiento CTC (*Connectionist Temporal Classification*), una técnica que permite alinear secuencias de entrada (imágenes de texto manuscrito) con transcripciones sin necesidad de alineamientos a nivel de carácter. La model card no detalla la arquitectura interna concreta (backbone, capas, mecanismo de atención), por lo que este dato se considera no disponible.

El entrenamiento se realizó sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo a los escritores del conjunto de desarrollo (dev) para evitar fuga de información entre escritores. Se aplicó la estrategia de aumento de datos `elastic4` con semilla 42 (s42), en el marco de un estudio comparativo de transferencia de métricas HTR. La evaluación se realizó con decodificación greedy y sin modelo de lenguaje, lo que explica el WER relativamente alto respecto al CER.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imágenes.
- Segmentación implícita de secuencias mediante CTC, sin necesidad de segmentación previa por caracteres.
- Decodificación greedy directa sobre la salida del modelo.
- Capacidad de servir como punto de partida para experimentos de aumento de datos (elastic4) y comparativas de transferencia de métricas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio o modo de pensamiento.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo puede transcribir líneas o imágenes de texto manuscrito hebreo a texto digital, útil en proyectos de preservación documental y archivos históricos.
- Investigación en aumento de datos para HTR: sirve como referencia reproducible (semilla 42, aumento elastic4) para comparar el impacto de técnicas de elastic distortion en el reconocimiento de escritura hebrea.
- Evaluación de transferencia de métricas: al publicar CER y WER sobre HHD Option-B sin LM, permite contrastar metodologías de evaluación entre distintos modelos y augments.
- Prototipado académico de sistemas OCR/HTR: su tamaño reducido (22,4 M de parámetros) permite iterar rápidamente en entornos de investigación con recursos limitados.
- Análisis de manuscritos históricos en hebreo: aplicable a corpus de textos manuscritos donde se requiera una transcripción automática inicial que luego se revise manualmente.
- Experimentos de comparación de decodificación: al estar entrenado con CTC y sin LM, es adecuado para probar distintos decodificadores (greedy, beam search, con o sin LM) y medir su efecto en CER/WER.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los siguientes, evaluados sobre el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje:

| Metrica | Valor |
|---|---|
| CER | 0,1662 |
| WER | 0,6183 |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros benchmarks estándar no aplican a esta tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: con 22,4 millones de parámetros en safetensors, el peso del modelo ocupa aproximadamente 0,09 GB en fp32 (22,4 M × 4 bytes ≈ 90 MB), por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requieren GPUs de gama alta; cualquier GPU con al menos 1 GB de VRAM es suficiente (GTX 1050, RTX 2060, RTX 4090, A100, H100, etc.).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no disponibles de forma explícita en la información proporcionada; al estar en safetensors, es compatible con frameworks estándar de PyTorch, aunque no se documentan recetas para vLLM, llama.cpp, Ollama o TGI (y estos no son adecuados para un modelo CTC de HTR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de HTR en hebreo con los que contrastar parámetros, contexto, rendimiento y licencia. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; no apta para productos comerciales sin autorización.
- Ámbito lingüístico restringido al hebreo (he); no está entrenado para otros idiomas.
- El WER (0,6183) es elevado en comparación con el CER (0,1662), lo que indica que la decodificación greedy sin modelo de lenguaje produce errores a nivel de palabra; en producción convendría añadir un LM o post-procesado.
- El entrenamiento excluye a los escritores del dev, pero el rendimiento puede degradarse en escritores o estilos no representados en el conjunto de entrenamiento.
- No se documentan sesgos específicos, pero al ser un modelo entrenado sobre un corpus concreto (HHD Option-B), su generalización a otros corpus manuscritos hebreos es incierta.
- Riesgo de alucinación en el sentido de transcripciones erróneas en caracteres mal segmentados o poco legibles; al ser un modelo CTC sin LM, no hay corrección contextual.
- No se han publicado detalles de arquitectura, cuantizaciones ni recetas de despliegue, lo que dificulta su integración directa en pipelines de producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrsmall-elastic4-s42
- Conjunto de datos de entrenamiento: cyttic/hhd-optionb-split (referenciado en la model card, sin URL explícita en la información disponible)
