# cyttic/hmt-trocrctc-stroke2-s42

## Resumen

`cyttic/hmt-trocrctc-stroke2-s42` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) publicado por el usuario cyttic en Hugging Face, entrenado para hebreo (`he`). Forma parte de un estudio de aumento de datos denominado "htr-metrics-transfer" (oleada 1, semilla 42) con la variante de aumento `stroke2` y arquitectura `trocrctc`, es decir, una variante TrOCR con salida CTC y decodificación voraz.

El modelo resuelve la transcripción de líneas o regiones de texto manuscrito en hebreo, reportando un CER de 0,1103 y un WER de 0,4549 sobre el conjunto de test HHD Option-B. Su relevancia es limitada y experimental: se trata de un punto de control dentro de un barrido sistemático de aumentos y semillas, no de un modelo de producción, y su licencia CC BY-NC-SA 4.0 impide el uso comercial.

Los metadatos del Hub registran 87.279.756 parámetros en los pesos completos, un tamaño de repositorio de 0,3 GB, formato safetensors y cero descargas. No hay pipeline declarado ni información sobre ventana de contexto o idiomas adicionales al hebreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo TrOCR con salida CTC (`trocrctc`), según el nombre del checkpoint y los tags del Hub |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo declara safetensors) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La denominación `trocrctc` indica una arquitectura basada en TrOCR (encoder de imágenes tipo ViT y decoder de texto) adaptada para decodificación CTC, habitual cuando se dispone de transcripciones a nivel de línea sin alineaciones por carácter. El modelo tiene 87,3 millones de parámetros, un tamaño compatible con un encoder visual pequeño más un decoder compacto.

El entrenamiento emplea el split `cyttic/hhd-optionb-split` menos los escritores del dev set, y la evaluación se realiza sobre el test HHD Option-B con decodificación voraz y sin modelo de lenguaje. El experimento se enmarca en un estudio de transferencia de métricas HTR (`htr-metrics-transfer`, oleada 1) con aumento de datos `stroke2` y semilla 42. No se especifican el número de tokens o pasos de entrenamiento, la composición del corpus ni si hubo optimización posterior tipo RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imágenes, orientado a transcripción a nivel de línea o segmento.
- Decodificación CTC voraz (greedy), tal y como reporta la model card.
- Capacidad multilingüe: únicamente hebreo según los metadatos del Hub.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento ("thinking", etiquetas think), visión general más allá de OCR, audio u otras capacidades: no disponibles.

## Casos de uso

- Digitalización de documentos históricos en hebreo: el modelo puede transcribir líneas manuscritas escaneadas y alimentar un pipeline de indexación o búsqueda, con revisión humana posterior dado el WER de 0,45.
- Investigación en transferencia de métricas HTR: sirve como punto de comparación reproducible (aumento `stroke2`, semilla 42) frente a otras variantes del barrido `htr-metrics-transfer`.
- Anotación asistida de corpus manuscritos: puede generar transcripciones preliminares que los anotadores corrigen, reduciendo el coste frente a la transcripción manual desde cero.
- Evaluación comparativa de aumentos de datos: permite medir el efecto de la perturbación `stroke2` sobre CER y WER en el test HHD Option-B.
- Procesamiento por lotes offline de archivos escaneados: con 87,3 millones de parámetros y pesos sin cuantificar, la inferencia es viable para volúmenes moderados en una sola GPU.
- Prototipos académicos de OCR histórico en hebreo: adecuado para demos de investigación o tesis, no para servicios comerciales por la licencia no comercial.

## Benchmarks y rendimiento

| Conjunto | Decodificacion | LM | CER | WER |
|---|---|---|---|---|
| HHD Option-B test | Greedy | No | 0.1103 | 0.4549 |

No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,7 GB de pesos (87,3 M de parámetros × 4 bytes) más las activaciones del encoder visual; en FP16/BF16, en torno a 0,35 GB de pesos.
- GPU recomendadas: no hay datos específicos publicados; por tamaño, el modelo cabe en cualquier GPU consumer con al menos 2-4 GB de VRAM libre, y especialmente en RTX 3060, RTX 4090, A100 o H100 (las dos últimas sobredimensionadas para este tamaño).
- Cabe en GPU consumer: sí, con cuantizaciones reducidas o en precisión media, aunque el repositorio solo publica safetensors.
- Opciones de despliegue: inferencia con la librería `transformers` a partir de los safetensors; no se distribuyen pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión manual. vLLM y TGI no tienen soporte documentado para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER / WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-stroke2-s42 | 87,3 M | no disponible | 0.1103 / 0.4549 (HHD Option-B) | CC BY-NC-SA 4.0 | Hugging Face |
| Otras variantes `hmt-trocrctc-*` de cyttic | no disponible | no disponible | no disponible | presumiblemente CC BY-NC-SA 4.0 | Hugging Face |
| TrOCR original (Microsoft) | ~334 M (base) | no disponible | no disponible para hebreo | MIT (versión original) | Hugging Face |

No se dispone de datos comparativos para modelos HTR de hebreo de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La licencia CC BY-NC-SA 4.0 prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas, lo que limita su aplicabilidad en productos.
- El WER de 0,4549 es alto, por lo que en producción sería necesario un modelo de lenguaje o corrección posterior para obtener transcripciones utilizables.
- El entrenamiento se hizo con el dev set excluido por escritores; el rendimiento fuera de ese dominio de escritores no está verificado.
- Solo cubre hebreo; no hay soporte multilingüe.
- Diseñado para decodificación voraz sin LM; los resultados reportados no reflejan mejoras con reescoring.
- El repositorio tiene cero descargas y no declara pipeline, lo que puede indicar un problema de carga o de configuración en `transformers`.
- Riesgo de sesgo proveniente del corpus histórico HHD no evaluado;水中 sin datos sobre errores por género, estilo o época.
- Riesgo de alucinación en segmentos de escritura degradada o con ruido, típico de los modelos CTC en HTR.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-stroke2-s42
- Dataset citado en la model card (referencia): cyttic/hhd-optionb-split
- Detalles de resultados: `results.json` citado en la model card (no se proporciona URL directa)
- Repositorio del estudio `htr-metrics-transfer`: no disponible
