# hf-index-slots/receipt-fields-kassenbon-r351d104d

## Resumen

`receipt-fields-kassenbon-r351d104d` es una solución de extracción de campos estructurados a partir de fotografías de tickets alemanes (Kassenbons), publicado por el usuario `hf-index-slots` en Hugging Face. No se trata de un modelo neuronal entrenado con pesos publicados, sino de un pipeline determinista que combina preprocesado de imagen con OpenCV, OCR mediante Tesseract y un parser basado en reglas para identificar hasta ocho campos del ticket.

El pipeline ejecuta OpenCV para conversión a escala de grises, reescalado 2x y umbralización adaptativa, después pasa la imagen por Tesseract con el modo `--psm 6` y finalmente aplica un analizador de reglas específico para el formato de recibos alemanes. La ejecución se realiza mediante el script `predict.py` con parámetros de entrada y salida en formato JSONL.

Su relevancia es limitada pero concreta: cubre un caso de uso de extracción documental en alemán (contabilidad, gestión de gastos, digitalización de tickets) sin necesidad de GPU ni de modelos de visión-lenguaje pesados. No obstante, la ausencia de metadatos (licencia, idiomas, pipeline) y de benchmarks públicos obliga a tratarlo como un experimento o utilidad interna más que como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline determinista: OpenCV (preprocesado) + Tesseract OCR (`--psm 6`) + parser basado en reglas |
| Parametros totales | No aplica (no es un modelo neuronal con pesos publicados) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Alemán (por el dominio declarado: Kassenbons); no disponible confirmación oficial |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio expone un script `predict.py`, no pesos) |

## Arquitectura y entrenamiento

La solución no emplea una red neuronal entrenada ni pesos publicados. El flujo descrito en la model card es una cadena de tres etapas: preprocesado de imagen con OpenCV (escala de grises, ampliación 2x y umbralización adaptativa), reconocimiento óptico de caracteres con Tesseract configurado en modo `--psm 6` (asume un bloque uniforme de texto), y un parser de reglas que extrae ocho campos de recibos alemanes.

No hay información sobre datos de entrenamiento, ajuste fino, RLHF/DPO ni innovaciones técnicas adicionales, porque no existe un modelo entrenado en el sentido habitual. La precisión depende íntegramente de la calidad del OCR y de la cobertura de las reglas implementadas para el formato de los Kassenbons.

## Capacidades

- Extracción de ocho campos estructurados a partir de fotografías de recibos alemanes (Kassenbons).
- Preprocesado de imagen: conversión a escala de grises, reescalado 2x y umbralización adaptativa con OpenCV.
- OCR sobre texto en bloque mediante Tesseract con `--psm 6`.
- Análisis basado en reglas para interpretar el texto OCR y producir campos estructurados.
- Salida en formato JSONL mediante `python predict.py --input <dir> --output <file.jsonl>`.
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, visión semántica ni tool calling.
- Sin soporte multilingüe declarado más allá del dominio alemán.
- Sin modo de razonamiento (no hay etiquetas think en la model card).

## Casos de uso

- Digitalización de gastos de empresa: procesar lotes de fotografías de tickets alemanes para extraer campos contables y volcarlos en JSONL consumible por un ERP o herramienta de notas de gasto.
- Automatización contable en PYMEs: integrar el script en un flujo nocturno que recorre un directorio de imágenes y genera un archivo JSONL con los campos extraídos para conciliación bancaria.
- Preprocesado para auditoría fiscal: generar representaciones estructuradas de tickets que luego se revisan manualmente, reduciendo el tiempo de transcripción.
- Aplicaciones de reembolso de gastos: alimentar una interfaz interna que recibe la imagen del ticket y muestra los campos detectados para validación del empleado.
- Archivado documental: extraer campos clave de Kassenbons escaneados para indexarlos en un sistema de búsqueda o gestor documental sin depender de servicios en la nube.
- Prototipado de OCR específico de dominio: servir como línea base reproducible frente a la que comparar soluciones basadas en modelos de visión-lenguaje para extracción de recibos alemanes.
- Investigación sobre parsers de reglas: analizar el comportamiento de reglas heurísticas sobre tickets alemanes reales antes de invertir en modelos entrenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el pipeline usa OpenCV y Tesseract, por lo que no requiere GPU dedicada.
- VRAM estimada: 0 GB; el coste reside en CPU y memoria RAM para procesar imágenes.
- GPU recomendadas: no aplica; cualquier CPU moderna con Tesseract instalado es suficiente.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU.
- Opciones de despliegue: ejecución directa con `python predict.py --input <dir> --output <file.jsonl>`; no se documentan contenedores, servidores de inferencia (vLLM, TGI, Ollama) ni APIs.
- Latencia y throughput: no disponibles; dependen del tamaño de las imágenes, del número de páginas y de la versión de Tesseract instalada.

## Comparativa con modelos similares

| Solución | Enfoque | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| receipt-fields-kassenbon-r351d104d | OpenCV + Tesseract + reglas | No aplica | No aplica | No disponible | Hugging Face (`hf-index-slots`) |
| Tesseract OCR (uso directo) | OCR genérico | No aplica | No aplica | Apache 2.0 (según proyecto Tesseract) | Ampliamente disponible |
| Modelos de visión-lenguaje para extracción documental (p. ej. familia Qwen-VL, LLaVA) | Red neuronal multimodal | Desde ~2B hasta decenas de miles de millones | Miles de tokens | Variables por modelo | Hugging Face y otros |
| Soluciones comerciales de IDP (Document AI) | Servicios gestionados | No disponible | No aplica | Propietaria | Servicios en la nube |

La comparativa se limita a enfoques metodológicos: no hay datos públicos de precisión, latencia ni cobertura de campos para este repositorio que permitan una comparación numérica con alternativas.

## Limitaciones y advertencias

- No es un modelo entrenado: es un script con dependencias externas (OpenCV, Tesseract), por lo que la calidad depende de la instalación y versión de dichas herramientas.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- El parser basado en reglas es frágil frente a formatos de ticket no contemplados, tipografías inusuales, tickets arrugados o fotografías de baja calidad.
- La umbralización adaptativa y el reescalado 2x pueden degradar la lectura si la imagen original ya está sobreexpuesta o desenfocada.
- Tesseract en modo `--psm 6` asume un bloque de texto uniforme; tickets con columnas múltiples o disposiciones irregulares pueden producir errores de segmentación.
- El dominio declarado es alemán; no hay confirmación de soporte para otros idiomas ni de robustez frente a tickets con caracteres especiales o multilingües.
- No se documenta manejo de errores, validación de campos extraídos ni tasas de acierto.
- Riesgo de alucinación de campos: el parser de reglas puede rellenar campos con valores incorrectos si el OCR devuelve texto ambiguo; se recomienda validación humana o reglas de consistencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de mantenimiento activo.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/receipt-fields-kassenbon-r351d104d
- No se han encontrado otros enlaces (paper, blog, repositorio adicional o demo) en la información disponible.
