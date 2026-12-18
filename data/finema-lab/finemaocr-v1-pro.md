# finema-lab/FinemaOCR-V1-Pro

## Resumen

FinemaOCR-V1-Pro es un modelo OCR especializado en documentos en tailandés e inglés desarrollado por Finema. Se trata de la versión de alta precisión de FinemaOCR-V1, con un reconocedor de texto aproximadamente 19 veces más grande en parámetros (31,6 M frente a 1,64 M) que reduce la tasa de error de caracteres en escritura manual tailandesa real en más de una cuarta parte y en texto impreso en torno a una cuarta parte, a cambio de un tiempo de reconocimiento unas 17 veces mayor en CPU.

El modelo se distribuye en formato ONNX con un pipeline completo de OCR de página: detección de líneas de texto mediante un detector PP-OCRv6 tiny (1,8 MB) y reconocimiento mediante un modelo CTC de 530 clases sobre un conjunto de caracteres tailandeses, ingleses, dígitos y símbolos comunes. Está pensado para integrarse en flujos de digitalización de documentos tailandeses, como expedientes gubernamentales, legales o formularios, donde la precisión en marcas de tono y escritura manual resulta crítica.

La relevancia actual radica en la escasez de modelos OCR open source con buen rendimiento en tailandés, un idioma con alfabeto propio, marcas diacríticas de tono y alta variabilidad en escritura manual. FinemaOCR-V1-Pro ofrece una alternativa desplegable en CPU o GPU vía ONNX Runtime, con licencia propia del fabricante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor CTC (CNN + secuencia, salida por frame) sobre detector PP-OCRv6 tiny (PaddlePaddle) |
| Parametros totales | 31,6 M (reconocedor `model.onnx`); detector `det.onnx` de 1,8 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen por línea, altura 48 px, ancho hasta 3200 px) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX float32) |
| Idiomas soportados | Tailandés, inglés, dígitos tailandeses y árabes, símbolos comunes |
| Licencia | finema-model-license (licencia propia del autor, categoría "other") |
| Formato de pesos | ONNX (`model.onnx` 126 MB, `det.onnx` 1,8 MB) |

## Arquitectura y entrenamiento

El pipeline consta de dos etapas. Primero, un detector de texto PP-OCRv6 tiny (PaddlePaddle, 1,8 MB, sin modificar) predice un mapa de probabilidad de texto sobre la página escalada a 1280 px en su lado largo; las regiones por encima de 0,3 se convierten en cajas rotadas, se descartan las de puntuación inferior a 0,6 y se expanden con un ratio de unclip de 1,5. Después, cada caja se recorta con un warp de perspectiva (las cajas mucho más altas que anchas se tratan como texto vertical y se giran) y se pasa al reconocedor.

El reconocedor (`model.onnx`, 31,6 M de parámetros, 126 MB) es un modelo CTC con 530 clases definidas en `charset.json`. La entrada es `float32 [batch, 3, 48, width]` y la salida `float32 [batch, width/4, 530]` de probabilidades por frame. El preprocesado exige redimensionar a altura 48 manteniendo aspecto, redondear el ancho hacia arriba a múltiplo de 16 (mínimo 16, máximo 3200), convertir a escala de grises y aplanar el fondo para obtener texto oscuro sobre blanco, volver a 3 canales, escalar a `[-1, 1]` con `(pixel/255 - 0.5)/0.5` y usar layout CHW. La decodificación es CTC greedy: argmax por frame, fusionar ids repetidos, eliminar el blank (id 0) y mapear con `charset.json`.

El entrenamiento se realizó exclusivamente con datos sintéticos: aproximadamente 2,84 millones de líneas de texto renderizadas en diez grupos, sin escaneos reales, fotos ni muestras de escritura manual. No se menciona en la información disponible el uso de RLHF, DPO ni ajuste con datos reales. La innovación principal respecto a V1 es simplemente el escalado del reconocedor (19x parámetros) manteniendo el mismo detector, código y conjunto de entrenamiento.

## Capacidades

- OCR de página completa: devuelve el texto en orden de lectura, con una caja (4 esquinas, en sentido horario desde la superior izquierda) y una puntuación de confianza por línea.
- Reconocimiento de líneas sueltas ya recortadas (`ocr.recognize`), saltando la etapa de detección.
- Soporte de tailandés (incluidas marcas de tono ่ ้ ๊ ๋), inglés, dígitos tailandeses y árabes, y símbolos comunes.
- Manejo de texto vertical: las cajas mucho más altas que anchas se giran antes del reconocimiento.
- Normalización de fondo: el preprocesado elimina el fondo estimado por columnas, de modo que el modelo ve siempre texto oscuro sobre blanco independientemente de los colores originales.
- Filtrado por confianza: `page.min_confidence` descarta líneas leídas por debajo de ese umbral (sellos, firmas, ruido).
- Procesamiento por lotes con padding a la derecha para líneas de distinta longitud.
- No dispone de tool calling, razonamiento multi-paso, agentes, visión general ni modo de pensamiento: es un modelo OCR puro de imagen a texto.

## Casos de uso

- Digitalización de expedientes gubernamentales y legales tailandeses: el modelo está evaluado específicamente sobre escaneos reales de documentos gubernamentales y legales en tailandés (CER del 3,23% en 3.108 líneas), por lo que es adecuado para pipelines de archivo y cumplimiento documental donde se requiere preservar marcas de tono.
- Extracción de texto de formularios impresos: con un CER del 2,7% en recortes impresos verificados, puede alimentar sistemas de extracción de campos estructurados tras una etapa de detección de líneas y posterior parseo por reglas o LLM.
- Procesamiento de manuscritos tailandeses: aunque el CER en escritura manual real es del 34,2%, la mejora frente a V1 (47,2%) lo hace utilizable en tareas de indexación o búsqueda aproximada donde no se exige transcripción perfecta.
- Digitalización masiva en CPU sin GPU: al ejecutarse con ONNX Runtime en CPU (46 ms por línea en un CPU de escritorio de 8 núcleos con batch 16), es viable para servidores sin acelerador dedicado que procesen volúmenes moderados de documentos.
- Sistemas de búsqueda documental y RAG sobre corpus tailandeses: el texto devuelto en orden de lectura con confianza por línea permite indexar documentos escaneados y filtrar líneas de baja confianza antes de la indexación.
- Control de calidad de digitalización: la puntuación de confianza por línea (valores por debajo de 0,8 suelen indicar recorte defectuoso o texto ilegible) sirve para marcar páginas que requieren revisión humana.
- Integración en pipelines de OCR multi-idioma: al soportar tailandés e inglés en el mismo modelo, cubre documentos bilingües frecuentes en el sudeste asiático sin cambiar de motor.

## Benchmarks y rendimiento

| Conjunto de prueba | Líneas | CER | Coincidencia exacta de línea |
|---|---:|---:|---:|
| Escaneos reales: documentos gubernamentales y legales tailandeses (held out) | 3.108 | 3,23% | 56,4% |
| Recortes reales con etiquetas verificadas manualmente: impreso y manuscrito (held out) | 584 | 18,0% | 42,0% |
| Conjunto sintético held out (impreso, formularios, fotos, manuscrito) | 48.039 | 0,59% | 92,5% |

Comparativa con FinemaOCR-V1 en los mismos conjuntos y con el mismo `inference.py`:

| Métrica | FinemaOCR-V1 | FinemaOCR-V1-Pro |
|---|---:|---:|
| Escaneos reales, CER (3.108 líneas) | 3,53% | 3,23% |
| Escaneos reales, tasa de error en marcas de tono | 9,45% | 9,05% |
| Recortes verificados impresos (353 líneas), CER | 3,6% | 2,7% |
| Recortes verificados impresos, tasa de error en marcas de tono | 10,2% | 5,5% |
| Recortes verificados de escritura manual tailandesa real (231 líneas), CER | 47,2% | 34,2% |
| Tamaño del reconocedor | 1,64 M params, 6,6 MB | 31,6 M params, 126 MB |
| Tiempo CPU, 3.108 recortes de línea (CPU de escritorio de 8 núcleos, batch 16, ONNX Runtime) | 8 s (2,7 ms/línea) | 142 s (46 ms/línea) |

La tasa de error en marcas de tono se define como ediciones que afectan a una marca de tono tailandesa (่ ้ ๊ ๋) dividida entre el número de marcas de tono en la referencia. Las cifras de escaneos reales se reprodujeron con el `inference.py` del repositorio. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) porque no son aplicables a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: el reconocedor ocupa 126 MB en float32 y el detector 1,8 MB; con lotes grandes de líneas el consumo de memoria crece con el ancho máximo (hasta 3200 px) y el tamaño de batch, pero el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (CUDA o DirectML); no se especifican modelos concretos en la información disponible. El modelo está diseñado para ejecutarse también en CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño de 126 MB del reconocedor.
- Opciones de despliegue: ONNX Runtime en CPU o GPU; el repositorio incluye `inference.py` como implementación de referencia autocontenida (detección, recorte de líneas, orden de lectura, reconocimiento y decodificación CTC greedy) que puede copiarse a un pipeline propio. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo OCR ONNX).
- Latencia y throughput: 46 ms por línea en CPU de escritorio de 8 núcleos con batch 16 (142 s para 3.108 líneas); 2,7 ms por línea para la versión V1. No se proporcionan cifras de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | CER (escaneos reales tailandeses) | Licencia | Formato |
|---|---|---|---|---|---|
| FinemaOCR-V1-Pro | 31,6 M (reconocedor) | th, en | 3,23% | finema-model-license | ONNX |
| FinemaOCR-V1 | 1,64 M (reconocedor) | th, en | 3,53% | finema-model-license | ONNX |
| PP-OCRv6 tiny (detector incluido) | 1,8 M (solo detector) | No disponible | No disponible | No disponible | PaddlePaddle |

No se dispone en la información proporcionada de comparativas con otros modelos OCR tailandeses de terceros (como Tesseract o modelos comerciales); los únicos datos comparativos publicados son frente a FinemaOCR-V1. La elección entre V1 y Pro es explícita en la model card: V1 para velocidad y tamaño, Pro para precisión.

## Limitaciones y advertencias

- El modelo se entrenó exclusivamente con datos sintéticos (2,84 millones de líneas renderizadas); no vio escaneos reales, fotos ni escritura manual durante el entrenamiento, lo que explica la brecha entre el 0,59% de CER sintético y el 18,0% en recortes reales verificados.
- La escritura manual tailandesa real sigue teniendo un CER del 34,2%: no es adecuado para transcripción exacta de manuscritos sin revisión humana.
- La tasa de error en marcas de tono es del 9,05% en escaneos reales y del 5,5% en impresos verificados, lo que puede alterar el significado de palabras tailandesas si no se valida.
- El preprocesado del reconocedor es estricto: si no se replican exactamente los pasos (altura 48, ancho múltiplo de 16, aplanado de fondo, escala `[-1, 1]`, layout CHW), la precisión cae.
- La licencia es `finema-model-license` (categoría "other"): no se detallan en la información disponible las restricciones concretas para uso comercial, por lo que debe revisarse el texto de la licencia antes de desplegar en producción.
- Solo soporta tailandés, inglés, dígitos tailandeses y árabes y símbolos comunes; no cubre otros idiomas.
- El rendimiento en CPU es 17 veces más lento que V1 (46 ms/línea frente a 2,7 ms/línea), lo que puede ser limitante en volúmenes muy altos sin GPU.
- No se han publicado datos de sesgo, robustez frente a imágenes degradadas ni evaluación en dominios distintos de documentos tailandeses.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/finema-lab/FinemaOCR-V1-Pro
- FinemaOCR-V1 (versión rápida): https://huggingface.co/finema-lab/FinemaOCR-V1
- Sitio del autor: https://finema.co
