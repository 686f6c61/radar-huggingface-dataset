# cyttic/hmt-trocrctc-photo4-s43

## Resumen

`cyttic/hmt-trocrctc-photo4-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face, orientado a hebreo (`he`). Forma parte de un estudio de aumento de datos denominado `htr-metrics-transfer`, en el que se evalúa cómo distintos tipos de *augmentation* afectan a la transferencia de métricas de reconocimiento. En concreto, este punto de control corresponde a la variante `trocrctc` entrenada con el aumento `photo4` y la semilla 43.

El modelo se construye sobre un esquema TrOCR con cabeza CTC: un *encoder* visual seguido de una cabeza de clasificación CTC para decodificación greedy, sin modelo de lenguaje externo en la inferencia. Según la model card, se entrenó sobre el conjunto `cyttic/hhd-optionb-split` (partición de entrenamiento menos los escritores de *dev*) y se evaluó sobre el test HHD Option-B, obteniendo CER 0,1225 y WER 0,4886.

Su relevancia es acotada pero clara: es un artefacto de investigación reproducible para estudiar robustez de HTR frente a variaciones fotográficas, no un modelo listo para producción. El repositorio ocupa 0,3 GB, usa formato `safetensors` y se distribuye bajo licencia CC BY-NC-SA 4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabeza CTC (encoder visual + decodificacion CTC) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como `trocrctc`, lo que apunta a una variante de TrOCR en la que la salida se resuelve mediante *Connectionist Temporal Classification* (CTC) en lugar de una decodificación seq2seq autoregresiva completa. La inferencia se realiza con decodificación greedy y sin modelo de lenguaje, tal como se indica en la descripción del experimento. El recuento de parámetros registrado en los metadatos del Hub es de 87.279.756.

El entrenamiento se realizó sobre el conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores de la partición de desarrollo. El experimento pertenece a un estudio de transferencia de métricas (`htr-metrics-transfer`) y aplica el aumento de datos `photo4` con semilla 43. No se detallan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de ajuste con RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imágenes.
- Decodificación CTC greedy sin modelo de lenguaje auxiliar.
- Entrenamiento y evaluación orientados a robustez frente a aumentos de tipo fotográfico (`photo4`).
- Evaluación con métricas CER y WER sobre el conjunto HHD Option-B.
- No se dispone de información sobre soporte de *tool calling*, agentes, razonamiento multietapa, visión general, audio u otras modalidades.

## Casos de uso

- Investigación en robustez de HTR: el modelo sirve como punto de comparación dentro del estudio `htr-metrics-transfer` para medir el efecto del aumento `photo4` frente a otras variantes y semillas.
- Evaluación comparativa de métricas: al estar entrenado con una partición concreta de `hhd-optionb-split`, permite reproducir el CER 0,1225 y el WER 0,4886 y contrastarlos con otros puntos de control del mismo estudio.
- Prototipado de digitalización de manuscritos hebreos: puede integrarse en un *pipeline* de OCR/HTR para procesar imágenes de documentos y obtener transcripciones preliminares.
- Análisis de sensibilidad a condiciones fotográficas: útil para estudiar cómo degradaciones de cámara afectan al reconocimiento antes de elegir un modelo definitivo.
- Base para *fine-tuning* experimental: al ser un checkpoint con pesos en `safetensors`, puede partirse de él en experimentos académicos con el mismo esquema TrOCR-CTC.
- Validación de metodologías de partición por escritor: el diseño de entrenamiento (excluyendo escritores de *dev*) permite estudiar generalización a escritores no vistos.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Decodificacion | CER | WER |
|---|---|---|---|
| HHD Option-B (test) | Greedy, sin LM | 0,1225 | 0,4886 |

No se han publicado en la información disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 87,3 M de parámetros, los pesos en fp32 ocupan aproximadamente 0,35 GB y en fp16 unos 0,17 GB, a lo que hay que sumar memoria para activaciones y el *encoder* visual.
- GPU recomendadas: no disponible; por tamaño, el modelo es compatible con GPUs de consumo, aunque no se especifica ninguna en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de parámetros, sin datos confirmados en la model card.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de HTR en hebreo ni con otras variantes del estudio `htr-metrics-transfer`.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Modelo de investigación: es un punto de control de un estudio de aumento de datos, no un modelo optimizado para producción.
- WER elevado (0,4886) pese al CER moderado (0,1225), lo que indica errores frecuentes a nivel de palabra.
- Sin modelo de lenguaje en la decodificación: no hay corrección contextual de las transcripciones.
- Cobertura lingüística limitada al hebreo (`he`).
- Entrenado sobre una partición específica (`hhd-optionb-split` sin escritores de *dev*); el rendimiento puede degradarse fuera de ese dominio.
- Riesgo de alucinación y errores de reconocimiento en imágenes degradadas o con caligrafías no representadas en el entrenamiento.
- Descargas y *likes* nulos en el Hub en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.
- No se documentan sesgos conocidos ni detalles sobre composición del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-photo4-s43
- Dataset referenciado en la model card: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
