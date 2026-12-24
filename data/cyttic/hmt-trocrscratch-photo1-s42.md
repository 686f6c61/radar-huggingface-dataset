# cyttic/hmt-trocrscratch-photo1-s42

## Resumen

`cyttic/hmt-trocrscratch-photo1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) publicado por el usuario `cyttic` en Hugging Face dentro de un estudio de aumentación de datos denominado `htr-metrics-transfer`. Se trata de una instancia concreta de TrOCR entrenado desde cero (`trocrscratch`) sobre el conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores del split de desarrollo, y con la variante de aumentación `photo1` y semilla 42.

El modelo resuelve la transcripción automática de escritura manuscrita en hebreo (`he`), un idioma con alfabeto no latino y escritura de derecha a izquierda, donde los modelos OCR convencionales tienen un rendimiento limitado. Es relevante como artefacto de investigación reproducible: permite comparar el efecto de distintas estrategias de aumentación sobre métricas HTR (CER y WER) bajo un protocolo fijo.

No es un modelo de propósito general: es un checkpoint experimental de unos 22,4 millones de parámetros, con licencia no comercial, y pensado para evaluación comparativa más que para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder-decoder transformer para OCR/HTR), variante "scratch" entrenada desde cero |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en fp32/fp16 presumiblemente; no se documentan cuantizaciones) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 (no comercial, con atribución y share-alike) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR: un encoder de visión (ViT/DeiT, en la variante "scratch" del autor) acoplado a un decoder autorregresivo de tipo transformer que genera la secuencia de caracteres. El tag `ctc` aparece en la model card, aunque TrOCR es habitualmente un modelo seq2seq; la información disponible no aclara si se emplea un auxiliar CTC o si el tag es descriptivo. No se detalla la dimensión del encoder, el número de capas ni el tamaño del vocabulario.

El entrenamiento se realizó sobre `cyttic/hhd-optionb-split` (split de entrenamiento) excluyendo los escritores del conjunto de desarrollo, lo que configura un protocolo de generalización a escritores no vistos. La aumentación aplicada es `photo1`, presumiblemente simulando condiciones fotográficas (iluminación, ruido, perspectiva). La semilla es 42. No se documenta el número de tokens, la composición del dataset ni el uso de RLHF/DPO (no aplica en este tipo de modelo). El autor indica que los detalles completos están en un `results.json` del repositorio.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo sobre imágenes.
- Decodificación greedy sin modelo de lenguaje externo (`no LM`) en la evaluación reportada.
- Transcripción a nivel de caracteres y palabras con métricas CER y WER.
- No soporta tool calling ni function calling (no disponible en la documentación).
- No soporta uso como agente ni razonamiento multi-paso.
- No tiene capacidades multimodales más allá de la entrada de imagen para OCR.
- No documenta modo "thinking" ni etiquetas think.

## Casos de uso

- Investigación comparativa de aumentación: usar este checkpoint como referencia `photo1`/semilla 42 junto a otras variantes del estudio `htr-metrics-transfer` para medir el impacto de la aumentación en CER/WER sobre el test HHD Option-B.
- Digitalización de manuscritos hebreos históricos con fines académicos: transcripción asistida de documentos escaneados, siempre con revisión humana dado el CER de 0,3893.
- Validación de pipelines HTR en hebreo: servir como baseline reproducible al evaluar nuevas arquitecturas o post-procesado lingüístico.
- Extracción de texto en formularios manuscritos en hebreo para proyectos de archivo no comerciales.
- Docencia y reproducción científica: ilustrar protocolos de partición por escritor (writer-disjoint) y métricas estándar CER/WER.
- Generación de datos sintéticos o pares imagen-texto de perfil fotográfico: usar el modelo para obtener etiquetas gruesas en corpus no anotados antes de filtrar manualmente.

Ninguno de estos casos debe asumirse como apto para producción sin validación adicional, dado el rendimiento reportado.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| HHD Option-B test (greedy, sin LM) | CER | 0,3893 |
| HHD Option-B test (greedy, sin LM) | WER | 0,9828 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no corresponde a un modelo de propósito general. La comparativa numérica con otras variantes del estudio no está disponible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~22,4 M de parámetros (≈ 90 MB en fp32, ≈ 45 MB en fp16), la inferencia cabe holgadamente en cualquier GPU consumer reciente; el cuello de botella real es el encoder de visión y el tamaño de las imágenes de entrada.
- GPU recomendadas: cualquier GPU con ≥ 4 GB de VRAM es suficiente (GTX 1650, RTX 3060, RTX 4090, A100, H100). En CPU también es viable para procesamiento por lotes pequeño.
- Cabe en GPU consumer: sí.
- Opciones de despliegue: `transformers` (VisionEncoderDecoderModel estándar de TrOCR); exportación a ONNX; `vLLM`, `llama.cpp` y `Ollama` no son aplicables a este tipo de modelo (no es un LLM de texto).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento HTR hebreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/hmt-trocrscratch-photo1-s42` | 22,4 M | no disponible | CER 0,3893 / WER 0,9828 (HHD Option-B) | CC BY-NC-SA 4.0 | Hugging Face |
| Otras variantes `cyttic/hmt-trocrscratch-*` (otras aumentaciones/semillas) | ~22,4 M | no disponible | no disponible en esta ficha | CC BY-NC-SA 4.0 | Hugging Face (según estudio) |
| TrOCR base disponible públicamente (Microsoft) | ~334 M (base) | no disponible | orientado a latín impreso/manuscrito, no hebreo | según el upstream | Hugging Face |

La comparativa con modelos HTR en hebreo alternativos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El WER reportado (0,9828) es muy alto: la utilidad práctica directa de este checkpoint es limitada salvo para investigación o transcripción con revisión humana exhaustiva.
- El CER de 0,3893 implica que aproximadamente 4 de cada 10 caracteres son erróneos en el test HHD Option-B; no apto para producción sin fine-tuning o post-procesado.
- Modelo entrenado y evaluado solo en hebreo; no se garantiza ningún comportamiento en otros idiomas.
- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial, requiere atribución y share-alike de obras derivadas, lo que condiciona su integración en productos o servicios.
- Sin documentación sobre sesgos: al tratarse de escritura manuscrita, puede mostrar sesgo hacia los estilos de escritura presentes en el corpus de entrenamiento y degradarse con caligrafías fuera de distribución.
- Riesgo de alucinación de caracteres en decoder autorregresivo: puede generar texto plausible pero ausente en la imagen, especialmente en regiones degradadas.
- El tag `ctc` sin aclaración en una arquitectura tipo TrOCR introduce ambigüedad sobre el esquema de decodificación.
- Repositorio sin descargas ni likes y con fecha de actualización reciente: ausencia de validación por la comunidad; conviene reproducir los resultados antes de confiar en las cifras.
- No hay información sobre longitud máxima de secuencia, resolución de imagen de entrada ni preprocesado esperado, lo que dificulta la integración fiel en otros pipelines.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratch-photo1-s42
- Dataset referenciado: `cyttic/hhd-optionb-split` (en Hugging Face, según la model card)
- Fichero de resultados: `results.json` del repositorio del modelo
- Paper de TrOCR (referencia de arquitectura): no disponible en la información proporcionada
