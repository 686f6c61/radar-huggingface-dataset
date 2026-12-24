# bukuroo/OpenOCRv2-ONNX

## Resumen
OpenOCRv2-ONNX es una exportación a formato ONNX del modelo de reconocimiento óptico de caracteres OpenOCRv2, publicada por el usuario bukuroo el 16 de diciembre de 2026 bajo licencia Apache 2.0. No se trata de un fine-tune ni de un modelo entrenado desde cero, sino de una conversión de los pesos oficiales de Yesianrohn/OpenOCRv2 a grafos ONNX (opset 18) en precisión FP32, junto con los diccionarios de tokens originales.

El paquete incluye un detector de texto compartido con entradas dinámicas (alto y ancho en múltiplos de 32), un export de detección de tamaño fijo 1600 × 1600 por compatibilidad, y dos modos de reconocimiento: uno CTC que produce probabilidades directamente a partir de recortes de tamaño dinámico y otro autorregresivo (AR) que separa encoder visual y decoder con KV cache explícito. Está pensado para ejecutarse con ONNX Runtime mediante la librería ezonnx, que añade soporte para este modelo a través de la PR #30.

Su relevancia radica en ofrecer una vía de despliegue estandarizada y dependiente únicamente del ecosistema ONNX para pipelines de OCR que necesitan ejecutarse en entornos sin PyTorch, con un tamaño de repositorio de 0,3 GB y acceso tanto a decodificación CTC rápida como a decodificación autorregresiva de mayor calidad potencial.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de OCR con detector de texto y reconocedor en dos variantes: CTC y autorregresiva encoder-decoder con KV cache. Exportado a grafos ONNX (opset 18) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (exclusivamente; el modelo está exportado en precisión completa y la etiqueta base_model:quantized refleja únicamente que los pesos originales se exportaron a ONNX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18) acompañado de ficheros JSON con los diccionarios de caracteres por modo (CTC y AR) |

## Arquitectura y entrenamiento
El modelo deriva de los pesos oficiales de OpenOCRv2 y conserva su arquitectura completa, pero la exportación descompone el pipeline en cuatro grafos ONNX principales. El detector existe en dos variantes: `openocrv2_det_dynamic.onnx` acepta alto y ancho arbitrarios en múltiplos de 32, mientras que `openocrv2_det.onnx` mantiene la exportación original de 1600 × 1600 por compatibilidad. Ambos devuelven logits densos y dispersos junto con coeficientes de polígono y la base del polígono, lo que permite construir las cajas de detección en el postprocesado. Para el reconocimiento, la variante CTC expone probabilidades directamente sobre recortes de tamaño dinámico, y la variante autorregresiva se divide en un encoder visual (`openocrv2_rec_ar_encoder.onnx`) y un paso de decoder (`openocrv2_rec_ar_decoder.onnx`) con KV cache explícito.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni la existencia de etapas de RLHF o DPO en la información proporcionada. La model card aclara explícitamente que se trata de conversiones de formato y no de reentrenamientos, por lo que todas las decisiones de entrenamiento provienen del modelo base Yesianrohn/OpenOCRv2.

## Capacidades
- Detección de regiones de texto mediante un detector que devuelve logits densos y dispersos, coeficientes de polígono y base de polígono, apto para texto en escenas complejas.
- Reconocimiento de texto en dos modos: CTC, que produce probabilidades de caracteres de forma directa, y autorregresivo, con encoder visual y decoder con KV cache explícito.
- Entrada de imagen desde ruta de fichero o bien array BGR de OpenCV, integrando detección y reconocimiento en una sola llamada.
- Salida estructurada tipo `OCRResult` con textos reconocidos, cajas delimitadoras, puntuaciones, recortes de regiones y visualización.
- Control del tamaño del detector en tiempo de inferencia (parámetro `det_size`, por ejemplo 384 para recortes pequeños) para reducir el coste en imágenes de entrada pequeñas.
- Selección de modo de reconocimiento mediante el parámetro `identifier` (`ar` para la variante autorregresiva, CTC como defecto).
- Soporte de tooling: no aplica (modelo de visión, sin llamadas a funciones ni agentes).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta soporte de thinking mode, audio, vídeo ni razonamiento simbólico.

## Casos de uso
- Digitalización de documentos escaneados: el pipeline completo detector más reconocedor permite recuperar texto y coordenadas en facturas, contratos y formularios. La variante CTC ofrece la vía rápida y la AR permite optar por un decoder más expresivo cuando la precisión tipográfica importa.
- Extracción de texto en fotografías de escenas naturales: el detector con tallas dinámicas en múltiplos de 32 se adapta a resoluciones variables y devuelve polígonos, lo cual es útil para cartelería, matrículas o señalética.
- Automatización de lectura de tickets y recibos en servidores sin PyTorch: al ser ONNX puro, el despliegue depende únicamente de ONNX Runtime, reduciendo el peso de la imagen Docker y facilitando el empaquetado para entornos regulados.
- Integración en pipelines de visión por computador en producción: gracias a la separación entre encoder y decoder con KV cache se puede implementar decodificación por lotes o cachear representaciones visuales cuando varios turnos de reconocimiento comparten el mismo recorte.
- OCR de alta velocidad en CPU o dispositivos periféricos: el detector reducido (`det_size=384`) y el modo CTC permiten ejecutar extracción de texto en entornos con recursos limitados donde una pila de deep learning completa no es viable.
- Análisis de archivos históricos o digitalizaciones masivas: la combinación de detector con tamaños dinámicos y salida con puntuaciones permite filtrar por confianza y derivar solo las regiones dudosas a revisión manual o a la variante autorregresiva.
- Preprocesado para motores de búsqueda documental: las coordenadas y el texto devueltos permiten indexar contenido junto con su posición, útil para resaltar coincidencias en visores de PDF o sistemas de gestión documental.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,3 GB en FP32 y se ejecuta en ONNX Runtime, por lo que el pico de memoria depende de la resolución de entrada y del tamaño del detector elegido.
- GPU recomendadas: no disponible; al ser un modelo ONNX de pequeño tamaño es plausible su ejecución en GPU consumer (por ejemplo RTX 4090, RTX 3090) y en servidores (A100, H100), así como en CPU, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: no disponible la confirmación; por tamaño del repositorio (0,3 GB) en principio sí, aunque depende de la resolución del detector.
- Opciones de despliegue: ONNX Runtime como vía principal vía la librería `ezonnx`; también puede cargarse directamente con cualquier runtime compatible con ONNX (por ejemplo ONNX Runtime en Python, C++ o servidores de inferencia que acepten ONNX). No hay soportes documentados para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Tipo | Tamaño de repo | Licencia | Estado | Observaciones |
|---|---|---|---|---|---|
| bukuroo/OpenOCRv2-ONNX | Exportación ONNX de OpenOCRv2 | 0,3 GB | Apache 2.0 | Publicado (16-12-2026) | Pipeline detector más reconocedor (CTC y AR), ejecutable con ONNX Runtime |
| Yesianrohn/OpenOCRv2 | Modelo base original | no disponible | no disponible | Publicado | Pesos originales usados como fuente de la conversión; código en GitHub |
| Alternativas OCR open source del mismo rango | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas cuantitativas fiables en la información proporcionada |

## Limitaciones y advertencias
- Es una conversión de formato, no un modelo afinado: cualquier sesgo o defecto de reconocimiento del modelo base Yesianrohn/OpenOCRv2 se traslada íntegro. No se documentan correcciones específicas añadidas por el autor de la exportación.
- Riesgo de alucinación y errores de lectura: los modelos OCR autorregresivos pueden producir caracteres plausibles pero incorrectos en regiones de baja calidad, desenfoque o tipografías inusuales. La variante CTC reduce este riesgo al no decodificar de forma generativa, pero no lo elimina.
- Sin información de idiomas soportados: no se especifica qué alfabetos o idiomas están cubiertos, por lo que su uso multilingüe no está garantizado.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos de licencia, pero conviene verificar que los pesos originales de Yesianrohn/OpenOCRv2 mantienen la misma licencia en su model card.
- Dependencia de `ezonnx` en su rama git: el uso propuesto por el autor instala `ezonnx` desde el repositorio en la rama principal vía la PR #30, lo que implica que no hay versión estable publicada en PyPI para este soporte en el momento de creación del modelo.
- Repositorio joven: creado el 16 de diciembre de 2026, con 0 descargas y 3 likes; escasa validación comunitaria y sin benchmarks propios verificables.
- Entrada de imagen en FP32: no se han publicado cuantizaciones (INT8, FP16) de estos grafos ONNX, por lo que el rendimiento puede quedar por debajo de lo esperable en hardware con aceleración de baja precisión.
- El nombre de la etiqueta "quantized" en la metadata no debe interpretarse como una cuantización real del modelo: se refiere a la transformación de los pesos originales al formato ONNX.

## Enlaces
- Hugging Face: https://huggingface.co/bukuroo/OpenOCRv2-ONNX
- Modelo base: https://huggingface.co/Yesianrohn/OpenOCRv2
- Revisión concreta de los pesos usados: https://huggingface.co/Yesianrohn/OpenOCRv2/tree/e315659c76f611c02b1062e11cc95d4d71aab605
- Código original: https://github.com/YesianRohn/OpenOCRv2
- Librería ezonnx: https://github.com/ikeboo/ezonnx
- PR de soporte OpenOCRv2 en ezonnx: https://github.com/ikeboo/ezonnx/pull/30
- Notebook de ejemplo de OCR: https://github.com/ikeboo/ezonnx/blob/b81a00a446613505fd2cf7fc1a2885113d7b97d4/examples/ocr.ipynb
