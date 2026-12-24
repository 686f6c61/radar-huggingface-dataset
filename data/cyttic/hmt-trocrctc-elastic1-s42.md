# cyttic/hmt-trocrctc-elastic1-s42

## Resumen

cyttic/hmt-trocrctc-elastic1-s42 es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) basado en la arquitectura TrOCR con cabecera CTC, desarrollado por el usuario cyttic. Forma parte de un estudio de aumentación de datos denominado htr-metrics-transfer, en su primera ola, y corresponde a la variante entrenada con aumentación "elastic1" y semilla 42. Su tarea es transcribir texto manuscrito en hebreo (código de idioma `he`) a texto digital.

El modelo cuenta con 87.279.756 parámetros y un tamaño de repositorio de 0,3 GB en formato safetensors. Se entrenó sobre el conjunto `cyttic/hhd-optionb-split` (partición de entrenamiento sin los escritores de desarrollo) y se evaluó sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje, obteniendo un CER de 0,1092 y un WER de 0,4479. Es relevante como referencia reproducible para estudiar cómo distintas estrategias de aumentación afectan a la transferencia de métricas en HTR.

La licencia es CC BY-NC-SA 4.0, lo que restringe el uso comercial. El modelo no registra descargas ni "likes" en el Hub en el momento de la consulta, y su pipeline no está declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabecera CTC (vision encoder + decoder CTC) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR (Transformer-based Optical Character Recognition) con salida CTC, tal como indica el identificador `trocrctc`. Combina un codificador visual con un decodificador Transformer entrenado de forma supervisada sobre pares imagen-texto. La decodificación empleada en la evaluación es greedy y sin modelo de lenguaje externo.

El entrenamiento se realizó sobre el conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores de desarrollo, con la estrategia de aumentación `elastic1` y semilla 42, dentro de un estudio de transferencia de métricas HTR. No se dispone de información sobre el número de tokens, la composición detallada del dataset, ni sobre el uso de RLHF o DPO; tampoco se documentan innovaciones técnicas adicionales más allá de la propia aumentación elástica aplicada a las imágenes de entrada.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo a partir de imágenes.
- Transcripción con decodificación greedy y cabecera CTC.
- Evaluación reproducible mediante métricas CER y WER.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la lectura de imágenes de texto manuscrito.
- No se documenta modo de razonamiento ni capacidades de audio o visión general.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo transcribe imágenes de documentos históricos o administrativos a texto plano, adecuado para proyectos de preservación documental con CER de referencia en torno a 0,11.
- Investigación en aumentación de datos para HTR: sirve como punto de comparación reproducible (aumentación `elastic1`, semilla 42) frente a otras variantes del mismo estudio.
- Evaluación de transferencia de métricas: permite medir cómo cambios en el pipeline de entrenamiento afectan a CER y WER sobre el test HHD Option-B.
- Línea base para modelos de HTR en hebreo: al estar entrenado sin los escritores de desarrollo, es útil como referencia para medir generalización a escritores no vistos.
- Prototipado académico de OCR manuscrito: su tamaño (87 M de parámetros, 0,3 GB) facilita experimentos en entornos de investigación con recursos limitados.
- Análisis de errores en transcripción: los valores de CER y WER publicados permiten comparar el impacto de un modelo de lenguaje posterior o de técnicas de post-procesado.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1092 | Test HHD Option-B, greedy, sin LM |
| WER | 0,4479 | Test HHD Option-B, greedy, sin LM |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de HTR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,35 GB solo para pesos, más memoria de activaciones para el codificador visual; en la práctica, menos de 2 GB para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 funcionan sin problemas.
- Cabe en GPU de consumo: sí, en tarjetas consumer de gama media y baja con 4 GB o más.
- Opciones de despliegue: al estar en safetensors, requiere un runtime compatible con TrOCR (por ejemplo, Transformers); no se documenta soporte GGUF, llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-elastic1-s42 | 87,3 M | no disponible | CER 0,1092 / WER 0,4479 (HHD Option-B) | cc-by-nc-sa-4.0 | Hugging Face |
| Otras variantes del estudio htr-metrics-transfer | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos TrOCR estándar (Microsoft) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la única referencia directa son las demás variantes del mismo estudio, cuyos resultados no se incluyen en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Entrenado exclusivamente en hebreo (`he`); no se garantiza su funcionamiento en otros idiomas.
- El WER (0,4479) es alto en comparación con el CER (0,1092), lo que indica errores frecuentes a nivel de palabra completa pese a una tasa de error por carácter moderada.
- Evaluado con decodificación greedy y sin modelo de lenguaje; el rendimiento en producción con post-procesado o LM no está documentado.
- Posible sesgo hacia el estilo de escritura y la distribución del conjunto `cyttic/hhd-optionb-split`; la generalización a otros corpus no está verificada.
- No se documentan requisitos de contexto, cuantización ni pipeline de despliegue, lo que dificulta su integración directa en producción.
- Riesgo de alucinación de caracteres o palabras en imágenes de baja calidad no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-elastic1-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/cyttic/hhd-optionb-split (referenciado en la model card)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
