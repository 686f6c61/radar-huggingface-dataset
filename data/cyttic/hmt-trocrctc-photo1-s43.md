# cyttic/hmt-trocrctc-photo1-s43

## Resumen
`cyttic/hmt-trocrctc-photo1-s43` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) desarrollado por el usuario `cyttic`. Está basado en TrOCR con una cabeza de decodificación CTC (el nombre `trocrctc` lo indica) y forma parte de un estudio de aumento de datos denominado `htr-metrics-transfer`, en el que se ha entrenado con una configuración concreta de aumentación de imagen (`photo1`) y una semilla fija (`43`).

El problema que resuelve es la transcripción automática de texto manuscrito en hebreo (`he`), un caso de uso con menos modelos disponibles que el reconocimiento de texto impreso. El modelo se ha entrenado sobre el conjunto `cyttic/hhd-optionb-split` (partición de entrenamiento sin los escritores del conjunto de desarrollo) y se ha evaluado sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje, obteniendo un CER de 0,1255 y un WER de 0,5064.

Es relevante ahora como muestra reproducible de un experimento de transferencia de métricas en HTR: el registro de la configuración exacta (arquitectura `trocrctc`, aumentación `photo1`, semilla 43) y de los resultados permite comparar sistemáticamente cómo afectan distintos esquemas de aumento de datos al rendimiento en escritura manuscrita, con un tamaño de pesos de aproximadamente 87,3 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabeza CTC (`trocrctc`, basada en transformer visión-texto) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo con pesos safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura TrOCR (encoder de visión tipo transformer para la imagen y decoder de texto con decodificación CTC, según la denominación `trocrctc` del experimento). Con 87.279.756 parámetros totales, el tamaño es coherente con la variante base de TrOCR. La decodificación empleada en la evaluación es greedy, sin modelo de lenguaje, lo que maximiza la reproducibilidad del experimento a costa de no aprovechar correcciones léxicas.

El entrenamiento corresponde al estudio `htr-metrics-transfer`: se entrenó sobre el conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores del split de desarrollo, con aumentación de imagen etiquetada como `photo1` y semilla 43. No se dispone de información sobre el número de tokens o muestras de entrenamiento, la composición del dataset, ni sobre el uso de RLHF/DPO. El autor indica que los detalles completos están en `results.json` dentro del repositorio.

## Capacidades
- Reconocimiento de texto manuscrito (HTR) en hebreo a partir de imágenes.
- Transcripción entrenada con decodificación CTC, apta para pipelines de OCR/HTR con salida en formato de caracteres alineados.
- Robustez frente a perturbaciones de imagen derivadas del aumento `photo1` (variaciones fotográficas sobre el conjunto de entrenamiento).
- Evaluación reproducible con decodificación greedy sin modelo de lenguaje.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: limitadas al hebreo (`he`).
- Capacidades especiales: no se documentan modo thinking, visión general ni audio; el modelo es específico para OCR/HTR.

## Casos de uso
- Digitalización de documentos históricos manuscritos en hebreo: el modelo transcribe líneas o fragmentos escaneados y permite construir archivos digitales consultables a partir de colecciones fotografiadas.
- Extracción de texto de formularios manuscritos escaneados: uso en pipelines de ingestión documental donde sea necesario recuperar campos escritos a mano para su posterior indexación.
- Preprocesamiento para búsqueda y NLP en hebreo: la salida del modelo puede alimentar sistemas de búsqueda full-text o modelos de lenguaje hebreos, dado que se trata de un paso HTR que convierte imágenes en texto plano.
- Análisis de investigación en HTR: el modelo sirve como punto de comparación reproducible (configuración `photo1`, semilla 43) para medir el impacto de distintos esquemas de aumento de datos sobre CER y WER.
- Aplicaciones educativas o de accesibilidad: transcripción de apuntes y cuadernos manuscritos en hebreo para personas con dificultades de lectura del texto original.
- Evaluación de pipelines OCR: al haberse publicado métricas sobre el test HHD Option-B (CER 0,1255, WER 0,5064), puede usarse como baseline interno en pruebas de regresión de sistemas de digitalización.

## Benchmarks y rendimiento

| Metrica | Valor | Configuracion |
|---|---|---|
| CER | 0,1255 | Test HHD Option-B, decodificacion greedy, sin LM |
| WER | 0,5064 | Test HHD Option-B, decodificacion greedy, sin LM |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, no aplicables a una tarea HTR) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con ~87,3 millones de parámetros en precisión fp32 se requieren aproximadamente 350 MB de pesos, y alrededor de 175 MB en fp16; el pico real dependerá del tamaño de las imágenes de entrada, no cuantificado en la documentación.
- GPU recomendadas: para inferencia de este tamaño, cualquier GPU con al menos 2-4 GB de VRAM es suficiente; GPUs de gama alta como A100, H100 o RTX 4090 no son necesarias, aunque pueden usarse para procesar lotes grandes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer reciente (RTX 3060/4060 o superiores, y modelos de gama de entrada con VRAM suficiente); también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: al publicarse pesos en safetensors, es compatible con cargas mediante `transformers`/PyTorch; no se documentan artefactos GGUF, ONNX ni integración directa con Ollama, llama.cpp o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/hmt-trocrctc-photo1-s43` | 87.279.756 | no disponible | CER 0,1255 / WER 0,5064 (HHD Option-B, greedy, sin LM) | cc-by-nc-sa-4.0 | Hugging Face |
| TrOCR (variantes base publicadas por Microsoft) | ~334M (base) / ~558M (large) | no disponible | no disponible | MIT | Hugging Face |
| Otros HTR para hebreo en Hugging Face | no disponible | no disponible | no disponible | variables | Hugging Face |

La comparación detallada con alternativas concretas no está disponible en la información proporcionada; TrOCR se incluye como referencia de familia arquitectónica, no como comparación de rendimiento verificada.

## Limitaciones y advertencias
- Sesgos conocidos: el entrenamiento excluye los escritores del split de desarrollo, por lo que puede degradarse con estilos de escritura no representados en el conjunto de entrenamiento; no se han publicado análisis de sesgo.
- Riesgo de alucinación: como modelo CTC greedy sin modelo de lenguaje, la salida es más conservadora, pero puede producir transcripciones incorrectas en trazos ambiguos; el WER de 0,5064 indica una tasa alta de errores a nivel de palabra.
- Limitaciones de contexto o idioma: el modelo está orientado exclusivamente a hebreo (`he`); no se documenta soporte multilingüe ni límite de longitud de secuencia.
- Restricciones de licencia: la licencia `cc-by-nc-sa-4.0` prohíbe el uso comercial y exige compartir bajo la misma licencia, por lo que no es apta para productos comerciales sin autorización adicional del autor.
- Caveats para producción: no se documentan cuantizaciones, artefactos de despliegue estándar ni pruebas de latencia; el repositorio no tiene descargas ni likes registrados y la model card es mínima, por lo que conviene validar su comportamiento con imágenes propias antes de usarlo en un pipeline crítico.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-photo1-s43
- Dataset de entrenamiento citado: `cyttic/hhd-optionb-split` (referenciado en la model card)
- Detalles del experimento: `results.json` del repositorio (referenciado en la model card)
- Paper, blog, repos adicionales o demos: no disponibles en la informacion proporcionada.
