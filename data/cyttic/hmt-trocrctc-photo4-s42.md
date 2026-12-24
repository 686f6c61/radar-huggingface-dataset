# cyttic/hmt-trocrctc-photo4-s42

## Resumen

`cyttic/hmt-trocrctc-photo4-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic` dentro de un estudio de aumento de datos denominado *htr-metrics-transfer*, en su primera oleada. Se trata de un modelo TrOCR con cabeza CTC (`trocrctc`) entrenado sobre el split de entrenamiento del conjunto `cyttic/hhd-optionb-split`, excluyendo a los escritores de validación, y evaluado sobre el test de HHD Option-B con decodificación voraz y sin modelo de lenguaje (CER 0.1186, WER 0.4745).

El modelo tiene 87,28 millones de parámetros y un repositorio de 0,3 GB en formato safetensors, con etiquetas `htr` y `ctc`. Está especializado en escritura manuscrita hebrea (`he`), por lo que su utilidad es acotada: procesamiento de documentos históricos o formularios escaneados en hebreo. Su relevancia es metodológica: forma parte de una matriz de experimentos sobre aumento de datos (`photo4`, semilla 42) más que de un modelo de propósito general.

La licencia CC BY-NC-SA 4.0 restringe el uso comercial y exige atribución y compartir-igual, lo que condiciona cualquier despliegue en producción. El modelo no registra descargas ni likes en el momento de la consulta, por lo que debe considerarse un artefacto de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabeza CTC (encoder-decoder Transformer con salida CTC) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el patrón TrOCR (Transformer-based Optical Character Recognition) con salida CTC, identificado en la model card con el sufijo `trocrctc`. Un vision encoder procesa la imagen de la línea o región de texto y un decoder Transformer genera la secuencia mediante *Connectionist Temporal Classification*, lo que permite alinear caracteres sin segmentación previa a nivel de glifo. El nombre `photo4` indica la variante de aumento de datos aplicada (transformaciones fotográficas de degradación) y `s42` corresponde a la semilla 42 del estudio.

El entrenamiento se realizó sobre el split de train de `cyttic/hhd-optionb-split` tras excluir a los escritores de desarrollo, con evaluación sobre el test de HHD Option-B usando decodificación voraz y sin LM externo. No se dispone de datos sobre número de tokens, composición del dataset, ni sobre si se aplicó RLHF o DPO; el autor remite a `results.json` para detalles adicionales. La innovación principal no es arquitectónica sino metodológica: medir la transferencia de métricas entre configuraciones de aumento de datos e inicializaciones.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imágenes.
- Decodificación CTC de secuencias de caracteres sin modelo de lenguaje auxiliar.
- Evaluación reproducible de métricas de reconocimiento (CER y WER).
- Ninguna capacidad de generación de texto libre, razonamiento, código o matemáticas.
- No hay soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No hay soporte multimodal más allá de la lectura de imagen a texto, ni capacidades de audio o visión general.
- No hay modo de razonamiento (*thinking*) documentado.

## Casos de uso

- Digitalización de manuscritos hebreos históricos: el modelo convierte líneas de texto escaneado en transcripciones, adecuado por su entrenamiento específico en escritura manuscrita hebrea.
- Extracción de datos en formularios manuscritos en hebreo: aplicable a expedientes, actas o registros administrativos escaneados.
- Evaluación de pipelines de aumento de datos: la propia finalidad del experimento, medir cómo `photo4` afecta a CER/WER frente a otras variantes.
- Investigación en HTR de baja huella: con 87,3 M de parámetros es adecuado como línea base en estudios de comparación de arquitecturas CTC.
- Benchmarking de transferencia de métricas: el modelo sirve como referencia en experimentos de transferencia de métricas entre semillas y aumentos.
- Archivística institucional: transcripción asistida de colecciones hebreas para catálogos y búsqueda textual, con revisión humana obligatoria dado el WER de 0,4745.
- Detección de calidad de digitalización: comparar métricas antes y después de aplicar preprocesos fotográficos para calibrar la captura.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| HHD Option-B test (greedy, sin LM) | CER | 0,1186 |
| HHD Option-B test (greedy, sin LM) | WER | 0,4745 |

No se han publicado resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por los 87,28 M de parámetros, el peso en precisión completa ronda el medio GB y en inferencia en fp32/fp16 cabría con holgura en tarjetas de gama media.
- GPU recomendadas: no disponibles por el autor; por tamaño, cualquier GPU consumer con más de 2-4 GB será suficiente para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en modelos como RTX 3060/4060 o superiores, con uso de memoria muy bajo.
- Opciones de despliegue: vLLM no aplica de forma estándar para este tipo de arquitectura; el modelo usa safetensors y requiere un cargador custom de TrOCR/CTC (transformers con cabeza modificada). llama.cpp/Ollama no tienen conversión oficial anunciada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Resultados |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-photo4-s42 | 87,28 M | no disponible | CC BY-NC-SA 4.0 | Hugging Face, solo safetensors | CER 0,1186 / WER 0,4745 (HHD Option-B test) |
| Cyttic hmt-trocrctc (otras variantes de augmentation/seed) | no disponible en esta consulta | no disponible | no disponible | no disponible | no disponible |
| TrOCR base (Microsoft, referencia general) | no disponible en esta consulta | no disponible | no disponible | no disponible | no disponible |
| GT4HistOCR / Kraken (HTR histórico) | no disponible en esta consulta | no disponible | no disponible | no disponible | no disponible |

La comparación es limitada porque solo se dispone de los datos de este modelo; no hay cifras de terceros verificadas en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial derivado; obliga a atribución y a publicar obras derivadas con la misma licencia.
- Idioma único: solo hebreo (`he`), sin soporte multilingüe.
- Alto WER (0,4745) con decodificación voraz y sin LM: no es apto para producción sin revisión humana o sin un LM de corrección.
- Resultados evaluados solo en el test HHD Option-B; no hay datos de generalización a otros escritores, dominios o formatos.
- Riesgo de alucinación presente en HTR: el decoder puede emitir caracteres plausibles no presentes en la imagen.
- Sin cuantizaciones ni formatos GGUF disponibles, lo que limita opciones de despliegue en CPU/edge.
- Artefacto de investigación con 0 descargas y 0 likes: sin validación comunitaria ni soporte.
- No se documenta el rendimiento fuera de la configuración de evaluación declarada (greedy, sin LM).

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-photo4-s42
- Dataset de entrenamiento referenciado: `cyttic/hhd-optionb-split` (en Hugging Face, sin URL directa en la información proporcionada)
- `results.json`: citado en la model card, sin URL directa en la información proporcionada
