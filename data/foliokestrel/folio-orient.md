# foliokestrel/folio-orient

## Resumen

Folio Orient es un modelo ONNX de 422 KiB desarrollado por foliokestrel que estima la orientación de páginas escaneadas para que el texto impreso quede en posición vertical. No es un modelo generativo ni un LLM: es un clasificador de imagen que lee pequeños parches de tipografía y vota el cuarto de vuelta necesario (0°, 90°, 180° o 270°), tras lo cual un estimador basado en proyecciones mide la inclinación fina dentro de un margen de ±8°. Ambas etapas se ejecutan en CPU y funcionan sin conexión tras la descarga.

El modelo resuelve un problema concreto de los pipelines de digitalización: los escáneres y las cámaras producen páginas giradas o torcidas que degradan el OCR posterior. Folio Orient se integra como paso de preprocesado antes del reconocimiento de texto, con una API mínima en Python (`PageOrienter`, `correct`) y una CLI (`folio-orient`) que emite un giro de cuarto de vuelta más un ajuste fino opcional. Su tamaño reducido (0,0 GB en el repositorio) y su ejecución exclusiva en CPU lo hacen desplegable en entornos sin GPU.

Es relevante ahora por su enfoque de bajo coste frente a detectores de orientación genéricos como Tesseract OSD, aunque la propia model card documenta que rinde peor que OSD en impresión histórica en bengalí. La licencia Apache 2.0 y el formato ONNX facilitan su incorporación a herramientas de digitalización existentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Clasificador de imagen convolucional en ONNX (etapa de votación por parches) más estimador de inclinación por proyecciones |
| Parámetros totales | no disponible (pesos ONNX de 422 KiB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; procesa hasta 24 parches por página) |
| Tipos de cuantización | no disponible (pesos ONNX ya optimizados para CPU) |
| Idiomas soportados | no disponible (independiente del idioma en teoría; validado con material en inglés y bengalí) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecución con onnxruntime); wheel de Python con los modelos incluidos |

## Arquitectura y entrenamiento

La primera etapa es un clasificador de imagen exportado a ONNX que recibe parches de tipografía y produce una votación sobre el cuarto de vuelta. El selector de parches puede operar en modo completo (hasta 24 parches) o en modo `fast`, que lee hasta ocho parches a una sola escala y recurre al escaneo completo si la votación es débil. La segunda etapa es un estimador de inclinación fina basado en proyecciones que mide el ángulo dentro de ±8° tras aplicar el cuarto de vuelta. La salida incluye `quarter_turn_cw`, `deskew_cw`, `agreement` (media del softmax del giro ganador, en escala 0–1) y `patches` (número de parches que contribuyen).

Los datos de entrenamiento no se detallan en la información disponible. La model card cita tres conjuntos de datos: `foliokestrel/scan-recovery-bench` (120 escaneos emparejados con imágenes de referencia, transcripciones y script de evaluación), `finebooks/bhl-impact-gt` y `docling-project/DocLayNet-v1.2`. No se especifica el número de tokens, la composición del dataset ni si hubo ajuste por RLHF o DPO, algo esperable en un modelo de visión de este tipo. La innovación destacable es el esquema de votación por parches con umbral de acuerdo (0,70 por defecto) y el modo `fast` para reducir coste en páginas de orientación clara.

## Capacidades

- Estimación del cuarto de vuelta (0°, 90°, 180°, 270°) de una página escaneada.
- Corrección de inclinación fina dentro de ±8° mediante estimación por proyecciones.
- Votación por parches con puntuación de acuerdo (`agreement`) para decidir si aplicar la corrección.
- Modo `fast` con lectura reducida de parches y retroceso al escaneo completo ante votación débil.
- Opción `--no-deskew` para aplicar solo el cuarto de vuelta.
- Ejecución íntegra en CPU y funcionamiento sin conexión tras la descarga.
- API de Python (`PageOrienter().estimate()`, `correct()`) reutilizable entre páginas y CLI (`folio-orient`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni audio: es un clasificador de orientación especializado.

## Casos de uso

- Preprocesado de digitalización masiva: insertar Folio Orient antes del OCR para enderezar páginas giradas y reducir errores de reconocimiento en lotes de escaneos.
- Corrección de PDF escaneados con capa de texto obsoleta: la model card describe un revisor de capa de texto que permite confirmar el giro propuesto página a página y descargar el PDF corregido.
- Verificación de OCR sobre documentos históricos: usar el inspector de OCR incluido para comparar el texto almacenado con lo que lee el escaneo (por ejemplo, detectar que la búsqueda devuelve 875 donde la imagen dice 124).
- Digitalización de registros manuscritos: el checkpoint específico para manuscritos (`folio-orient-manuscript`) cubre páginas aceptadas y páginas dispersas que requieren revisión.
- Procesamiento en entornos sin GPU: al ejecutarse en CPU y pesar 422 KiB, encaja en servidores modestos, contenedores ligeros o estaciones de trabajo de digitalización.
- Evaluación de pipelines propios: emplear `scan-recovery-bench` (120 escaneos emparejados con transcripciones y script de puntuación) para medir la orientación y el OCR de un sistema completo.
- Aplicaciones interactivas de enderezado: la demo Folio Straighten permite probar un escaneo antes de integrar el modelo en producción.

## Benchmarks y rendimiento

La model card incluye una evaluación sobre 32 páginas de impresión histórica en bengalí de la British Library, con cuatro poses de prueba repetidas por página. Los resultados se presentan como comparación directa con el detector de orientación y escritura de Tesseract (OSD).

| Métrica | Folio Orient (umbral 0,70) | Tesseract OSD (confianza 15) |
|---|---|---|
| Vistas aceptadas | 53 de 128 | 119 de 128 |
| Dirección de lectura correcta | 1 de 53 aceptadas (52 erróneas) | 119 de 119 |
| Error de carácter (15 páginas transcritas, escaneos mostrados) | 61,6 % | no disponible en la misma fila |
| Error de carácter tras corrección | 72,1 % | 22,8 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, algo coherente con un modelo de clasificación de imagen y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo se ejecuta en CPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier equipo consumer: el peso ONNX es de 422 KiB y el repositorio ocupa 0,0 GB.
- Despliegue: onnxruntime (dependencia principal), wheel de Python `folio_orient-0.2.0-py3-none-any.whl`, CLI `folio-orient` y script `folio_orient.py` para ejecución desde un checkout del repositorio.
- Latencia y throughput: no disponibles. El modo `fast` reduce el número de parches leídos (hasta ocho a una escala) y retrocede al escaneo completo si la votación es débil.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Folio Orient | Clasificador ONNX + proyecciones | 422 KiB | Cuarto de vuelta + inclinación fina, CPU | Apache 2.0 | Hugging Face (ONNX, wheel) |
| Tesseract OSD | Detector de orientación y escritura | no disponible | Orientación integrada en el motor OCR | Apache 2.0 | Tesseract OCR |
| Folio Orient for manuscripts | Clasificador ONNX especializado | no disponible | Orientación de registros manuscritos | no disponible en la información | Hugging Face |

En la evaluación publicada por el autor, Tesseract OSD supera a Folio Orient en impresión histórica en bengalí: acepta 119 de 128 vistas frente a 53, y acierta las 119 frente a 1 de 53. Para ese material, la propia model card recomienda usar Tesseract OSD y revisar las páginas de baja confianza. No se dispone de comparativas con otros modelos de orientación de documentos en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento deficiente en impresión histórica en bengalí: con el umbral por defecto de 0,70 seleccionó la dirección de lectura equivocada en 52 de 53 vistas aceptadas.
- El error de carácter empeoró tras la corrección de Folio Orient en la prueba con reconocedor bengalí (72,1 % frente a 61,6 % en los escaneos mostrados), mientras que la corrección con OSD lo redujo al 22,8 %.
- El umbral de acuerdo de 0,70 es un parámetro de decisión: por debajo de ese valor la salida conserva la orientación visible de la entrada, de modo que páginas con poco texto o tipografía atípica pueden quedar sin corregir.
- El estimador de inclinación fina solo cubre ±8°; inclinaciones mayores deben resolverse con el cuarto de vuelta o con otro método.
- `quarter_turn_cw` o `deskew_cw` pueden ser nulos cuando el selector de parches encuentra poca señal o el pico de inclinación es ambiguo; el pipeline debe manejar esos casos.
- El modelo no es multilingüe en el sentido lingüístico: no procesa texto, solo geometría de la página; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinación no aplica (no genera texto), pero sí de falsos positivos en la votación de orientación.
- No se documentan sesgos demográficos ni de otro tipo, ni restricciones adicionales de licencia para uso comercial más allá de las condiciones de Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-orient
- Demo Folio Straighten: https://huggingface.co/spaces/foliokestrel/folio-straighten
- Demo Folio Find: https://huggingface.co/spaces/foliokestrel/folio-find
- Dataset Scan Recovery Bench: https://huggingface.co/datasets/foliokestrel/scan-recovery-bench
- Checkpoint para manuscritos: https://huggingface.co/foliokestrel/folio-orient-manuscript
- Checkpoint y diagnóstico para bengalí: https://huggingface.co/foliokestrel/folio-orient-bengali
- Fuente de la British Library: https://doi.org/10.23636/505
- Wheel versionada: https://huggingface.co/foliokestrel/folio-orient/resolve/e9b74546e85327bb335c6fc9c75208b15a66ceb5/wheels/folio_orient-0.2.0-py3-none-any.whl
- Revisor de PDF con capa de texto (ejemplo Field notes): https://foliokestrel-folio-straighten.static.hf.space/searchable-pdf.html
- Inspector de OCR (instalación y ejemplo del ledger): text-layer/ocr-inspector/releases/0.2.0/README.md (ruta dentro del repositorio)
- Ejemplo de reexportación de OCR (Bear River Canal): text-layer/ocr-inspector/reexports/README.md (ruta dentro del repositorio)
- Revisión de capa de texto en PDF: text-layer/README.md (ruta dentro del repositorio)
