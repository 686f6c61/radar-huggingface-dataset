# finema-lab/FinemaOCR-V1-Pro

## Resumen
FinemaOCR-V1-Pro es un modelo de OCR (reconocimiento óptico de caracteres) especializado en documentos en tailandés e inglés, desarrollado por Finema (finema-lab). Combina un detector de texto PP-OCRv6 tiny (1,8 MB) con un reconocedor CTC propio de 33,2 millones de parámetros en formato ONNX, diseñado para devolver texto en orden de lectura junto con la caja delimitadora y la puntuación de confianza de cada línea.

El modelo surge como versión de alta precisión de FinemaOCR-V1: mantiene el mismo detector, ficheros y código, pero sustituye el reconocedor por uno aproximadamente 19 veces mayor, lo que mejora la precisión en escritura manual, líneas largas, texto en escena y marcas de tono tailandesas a costa de un tiempo de reconocimiento unas 26 veces superior en CPU. La versión v10.4-pro del reconocedor se entrenó con 1.000.000 de actualizaciones adicionales sobre 6,35 M de líneas renderizadas (frente a 2,84 M en la versión previa).

Es relevante para pipelines de digitalización de documentos tailandeses donde la precisión prima sobre la latencia: el formato ONNX permite ejecución con ONNX Runtime en CPU o GPU y el reconocedor puede invocarse de forma aislada sobre recortes de línea.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto (recognizer) con decodificación CTC + detector de texto PP-OCRv6 tiny (PaddlePaddle) |
| Parametros totales | 33,2 M (recognizer `model.onnx`); detector `det.onnx` de 1,8 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de reconocedor con altura 48 px y anchura hasta 3200 px) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el modelo card no detalla cuantizaciones) |
| Idiomas soportados | tailandés (th), inglés (en), dígitos tailandeses y árabes, símbolos comunes |
| Licencia | finema-model-license (licencia propietaria "other") |
| Formato de pesos | ONNX (`model.onnx`, `det.onnx`) |

## Arquitectura y entrenamiento
El sistema procesa una página en cuatro pasos: detección con `det.onnx` (PP-OCRv6 tiny de PaddlePaddle, mapa de probabilidad de texto, umbral 0,3, descarte de cajas por debajo de 0,6 y expansión con DB unclip ratio 1,5), recorte con warp de perspectiva, reconocimiento por lotes agrupados por anchura similar y ordenación de líneas de arriba abajo agrupando filas cuyos centros estén dentro de media altura de línea.

El reconocedor `model.onnx` consume entradas `float32 [batch, 3, 48, width]` (redimensionando a altura 48 con anchura redondeada al alza a múltiplo de 16, entre 16 y 3200), aplana el fondo convirtiendo el texto siempre en oscuro sobre blanco, normaliza a `[-1, 1]` y produce salidas `float32 [batch, width/4, 530]` con decodificación CTC codiciosa sobre 530 clases definidas en `charset.json`. La versión v10.4-pro añade una rama de detalle que alimenta al head características de mayor resolución del backbone (1,6 M de parámetros extra). El entrenamiento se realizó sobre 6,35 M de líneas sintéticas renderizadas, incorporando escaneos de archivo antiguos, 59 familias tipográficas impresas adicionales, tailandés impreso arcaico, símbolos raros, líneas largas y notas manuscritas. No se detalla si hubo RLHF o DPO (no disponible).

## Capacidades
- OCR de página completa a texto en orden de lectura, con caja de cuatro esquinas y confianza por línea.
- Reconocimiento aislado sobre recortes de línea ya extraídos (omitiendo la detección).
- Manejo de texto tailandés con marcas de tono, inglés, dígitos tailandeses y árabes y símbolos comunes.
- Buena tolerancia a escritura manual, líneas largas, texto en escena y documentos escaneados.
- Filtrado de ruido mediante umbral de confianza configurable (`page.min_confidence`).
- Ejecución en lotes dinámicos y tamaños variables en ONNX Runtime, tanto en CPU como en GPU.
- No incluye soporte de tool calling, agentes, visión general ni modo de razonamiento.

## Casos de uso
- Digitalización de archivos legales tailandeses escaneados: el modelo muestra mejor rendimiento en el conjunto `wikisource` (CER 6,51), lo que lo hace adecuado para extraer texto de documentos legales históricos o administrativos.
- Lectura de formularios manuscritos: el entrenamiento incluye notas manuscritas y valores de formulario, por lo que las cajas y puntuaciones de confianza permiten validar campos críticos automáticamente.
- Extracción de texto en escenas reales (carteles, anuncios): el conjunto `tems` de texto en escena mejora su CER de 4,40 a 3,26, lo que aporta fiabilidad en capturas fotográficas.
- Procesamiento de líneas pre-recortadas en pipelines existentes: la API `ocr.recognize()` permite sustituir un reconocedor anterior sin cambiar la detección ya implementada.
- Indexación y búsqueda de documentos tailandeses: la salida por línea con caja y confianza se integra en bases de datos de búsqueda o sistemas de gestión documental.
- Preservación de prensa histórica: el reconocedor incluye tailandés impreso arcaico y archivos antiguos escaneados, útil para digitalizar colecciones de periódicos o publicaciones antiguas.
- Auditoría de calidad mediante `page.min_confidence`: permite descartar automáticamente sellos, firmas y ruido antes de pasar el texto a etapas posteriores.

## Benchmarks y rendimiento
La model card menciona el benchmark `benchmark-ocr-v4` de Finema a nivel de página, pero la tabla queda truncada en la información disponible. Los datos explícitos son:

| Métrica | Valor |
|---|---|
| CER global (benchmark-ocr-v4, v10.4-pro vs versión previa) | 17,62 vs 18,21 |
| Filas mejoradas | 15 de 17 |
| CER conjunto `tems` (texto tailandés en escena) | 4,40 → 3,26 |
| CER conjunto `wikisource` (escaneos legales tailandeses) | 7,48 → 6,51 |
| Filas ligeramente peores | `saraban` (+0,03) y `omni` (+0,26) |

No se han publicado resultados de benchmarks completos (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es específico de OCR.

## Requisitos de hardware
- Repo total de 0,3 GB; el reconocedor ocupa 133 MB en ONNX y el detector 1,8 MB.
- Inferencia en CPU viable por tamaño, aunque el reconocedor es aproximadamente 26 veces más lento que el de FinemaOCR-V1 en CPU.
- GPU recomendada para procesar documentos completos según la model card; no se especifica modelo concreto (no disponible).
- Cabe en GPU de consumo (memoria inferior a 1 GB para los pesos), aunque no se detallan modelos concretos.
- Despliegue mediante ONNX Runtime (CPU o GPU) con `inference.py` como implementación de referencia autocontenida.
- Latencia y throughput concretos no disponibles; solo se indica que es ~3 % más lento en un hilo de CPU y ~9 % más lento en cuatro hilos respecto a la versión previa.

## Comparativa con modelos similares
| Modelo | Parámetros recognizer | Tamaño | Precisión | Licencia | Notas |
|---|---|---|---|---|---|
| FinemaOCR-V1-Pro (v10.4-pro) | 33,2 M | 133 MB (recognizer) | CER global 17,62 en benchmark-ocr-v4 | finema-model-license | Alta precisión, ~26× más lento en CPU que V1 |
| FinemaOCR-V1-Pro-pre-release | no disponible | no disponible | CER global 18,21 | finema-model-license | Reconocedor previo, incluido en esta ficha como referencia |
| FinemaOCR-V1 | no disponible (reconocedor ~19× menor) | no disponible | menor precisión | finema-model-license | Orientado a velocidad y tamaño |
| PP-OCRv6 tiny detector | no aplica (detector) | 1,8 MB | no disponible | PaddlePaddle | Usado como detector en este mismo sistema |

No se dispone en la información proporcionada de benchmarks de modelos OCR de terceros comparables (por ejemplo preparados para tailandés) con los que contrastar.

## Limitaciones y advertencias
- Licencia propietaria (`finema-model-license`, marcada como "other"): es necesario revisar los términos antes de cualquier uso comercial en producción.
- Error carácter residual (CER global 17,62): no adecuado para extracción literal sin revisión humana en contextos legales o financieros.
- Rendimiento ligeramente peor en los conjuntos `saraban` y `omni` respecto a la versión previa.
- El reconocedor es sensible al preprocesado: si no se replican exactamente la altura 48, el redondeo de anchura a múltiplo de 16 y el aplanado de fondo, la precisión cae.
- Confianzas por debajo de ~0,8 suelen indicar recortes defectuosos o texto ilegible; conviene filtrarlas.
- Idiomas limitados a tailandés e inglés con dígitos tailandeses y árabes; no cubre otros alfabetos.
- Uso recomendado en GPU para documentos completos; en CPU el reconocedor puede ser demasiado lento para volúmenes altos.
- Riesgo de alucinación no evaluado específicamente en OCR, pero errores de reconocimiento pueden propagarse aguas abajo.
- Sesgos conocidos: no se documentan en la información disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/finema-lab/FinemaOCR-V1-Pro
- FinemaOCR-V1: https://huggingface.co/finema-lab/FinemaOCR-V1
- FinemaOCR-V1-Pro-pre-release: https://huggingface.co/finema-lab/FinemaOCR-V1-Pro-pre-release
- Sitio de Finema: https://finema.co
