# htoomyattun/BurVision-SVTR-v0.1

## Resumen
BurVision-SVTR-v0.1 es un modelo de reconocimiento óptico de caracteres (OCR) a nivel de línea para birmano (myanmar) e inglés, desarrollado por el usuario htoomyattun. Se basa en la arquitectura SVTR-Small (`SVTRMobileCTC`), un backbone compacto de 4,00 millones de parámetros entrenado con Guided Training of CTC (GTC) y exportado a un grafo de inferencia CTC puro con decodificación greedy. Su objetivo es resolver el reconocimiento de texto birmano en condiciones reales (impreso estándar, decorativo, manuscrito y formularios) con un coste computacional mínimo apto para CPU y dispositivos edge.

El modelo fue entrenado desde cero sobre el subconjunto piloto de 300 000 líneas del dataset `htoomyattun/burvision-burmese-ocr-lines-2m`, con 121 fuentes tipográficas y 12 dominios textuales. Su relevancia actual reside en que demuestra que es posible obtener un OCR birmano funcional con un modelo de apenas 4 MB en INT8, sin decodificador autorregresivo, lo que lo hace adecuado para aplicaciones de escritorio y móviles donde otros sistemas OCR multilingües fallan con la escritura birmana.

Se distribuye en formato ONNX (FP32 e INT8) y como checkpoint de PyTorch, bajo licencia Apache 2.0, con soporte de ancho dinámico hasta 960 píxeles y un vocabulario de 183 caracteres que cubre Unicode birmano (U+1000–U+109F), ASCII alfanumérico y puntuación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SVTR-Small (`SVTRMobileCTC`, dim=256), CTC puro en inferencia |
| Parametros totales | 4,00 M (3 995 127 en inferencia; 5,67 M en entrenamiento con `SVTRWithGTC`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a texto; ventana de ancho dinámico hasta 960 px, altura fija 48 px) |
| Tipos de cuantizacion | FP32 y INT8 dinámico (ONNX) |
| Idiomas soportados | Birmano (my) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32, INT8) y PyTorch (`best_mobile_svtr.pt`) |

## Arquitectura y entrenamiento
SVTR (Scene Text Recognition with Self-Attention) es una arquitectura de reconocimiento de escena de texto que sustituye el módulo recurrente clásico por atención y bloques de mezcla espacial. En esta implementación, `SVTRMobileCTC` reduce la dimensión a 256 y cuenta con 183 clases de salida. Durante el entrenamiento se utiliza una rama de atención supervisada con Guided Training of CTC (`SVTRWithGTC`, 5,67 M de parámetros), pero en inferencia se emplea únicamente el grafo CTC con decodificación greedy (`argmax`, colapso de repeticiones y eliminación de tokens con id ≤ 3).

El entrenamiento parte de cero sobre el subconjunto piloto de 300 000 líneas del dataset `htoomyattun/burvision-burmese-ocr-lines-2m`, que abarca 121 fuentes (65 estándar, 43 decorativas y 13 manuscritas), 4 subconjuntos (`standard`, `decorative`, `handwritten`, `forms`) y 12 dominios textuales (literatura, noticias, Wikipedia, Wikisource, educación, religión y pali, poesía, conversación, avisos y formularios, recibos comerciales, índice/encabezados e inglés puro). Se entrenó hasta 15 épocas con OneCycleLR y un tamaño de lote de 64. La entrada es una imagen en escala de grises de altura 48 px y ancho arbitrario (múltiplo de 4, hasta 960 px), normalizada con `(píxel / 127.5) - 1.0` y relleno blanco (255 → 1.0).

## Capacidades
- Reconocimiento de texto a nivel de línea en birmano e inglés sobre imágenes en escala de grises de 48 px de alto.
- Vocabulario de 183 tokens con Unicode birmano (U+1000–U+109F), caracteres ASCII alfanuméricos y puntuación.
- Soporte de ancho dinámico de imagen (hasta 960 px), útil para líneas de longitud variable.
- Inferencia CTC greedy sin bucle autorregresivo, lo que minimiza la latencia.
- Robustez entrenada frente a tipografías decorativas y estilos manuscritos, además de formularios y recibos.
- Ejecución en CPU mediante ONNX Runtime (proveedor `CPUExecutionProvider`), apta para entornos sin GPU.
- Cuantización INT8 dinámica para despliegue en dispositivos con restricciones de memoria.
- No dispone de tool calling, capacidades de agente, visión general, audio ni modo de razonamiento.

## Casos de uso
- Digitalización de libros birmanos: el modelo reconoce líneas extraídas por un detector (como PP-OCRv5) y se integra en la pipeline de BurVision OCR Studio para procesar PDFs de libros birmanos, gracias a su cobertura de tipografías estándar y decorativas.
- OCR en dispositivos móviles sin conexión: el archivo INT8 de 4,2 MB cabe en paquetes de aplicaciones móviles y se ejecuta en CPU, lo que permite reconocer texto birmano en capturas de pantalla o fotos sin depender de la nube.
- Procesamiento de formularios y recibos: el entrenamiento incluye los subconjuntos `forms` y dominios de avisos y recibos comerciales, por lo que es adecuado para extraer campos de documentos administrativos birmanos.
- Reconocimiento de texto manuscrito: las 13 fuentes manuscritas del dataset permiten abordar notas y anotaciones en birmano donde los OCR genéricos suelen fallar.
- Archivística y preservación digital: instituciones con fondos en birmano pueden transcribir lotes de imágenes de archivo (como el ejemplo de Internet Archive incluido en la model card) usando una pipeline local sin GPU.
- Integración en editores o visores de documentos: al ser un modelo ONNX ligero y con ancho dinámico, puede incrustarse en herramientas de escritorio (Windows, macOS, Linux) para selección y copia de texto sobre imágenes.
- Procesamiento de corpus mixtos birmano-inglés: el vocabulario bilingüe permite transcribir líneas que mezclan caracteres birmanos y latinos, habituales en prensa y documentación técnica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: no requiere GPU; en CPU el modelo FP32 ocupa 16,0 MB y el INT8 4,2 MB de pesos, más el coste de activaciones para una entrada de hasta `1×1×48×960`.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT) podría ejecutarlo, pero el diseño está orientado a CPU y edge.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU, dado su tamaño de 4–16 MB.
- Opciones de despliegue: ONNX Runtime (proveedor CPU documentado; otros proveedores no documentados), PyTorch mediante `best_mobile_svtr.pt` y la aplicación de escritorio BurVision OCR Studio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurVision-SVTR-v0.1 | 4,00 M | Línea de 48 px de alto, ancho dinámico hasta 960 px | Birmano, inglés | Apache 2.0 | ONNX y PyTorch en Hugging Face |
| PP-OCRv5 | No disponible en la información | No disponible | Multilingüe (incluye birmano según la model card) | No disponible en la información | Usado como detector de líneas en BurVision OCR Studio |
| Modelos OCR genéricos tipo Tesseract | No disponible en la información | No disponible | Varios, incluido birmano | No disponible en la información | Software libre |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias
- El modelo está entrenado únicamente sobre 300 000 líneas sintéticas del piloto; su generalización a dominios no cubiertos (documentos históricos degradados, ruido de escaneo severo) no está verificada.
- Reconocimiento limitado a birmano e inglés: cualquier otro idioma o script producirá salidas incorrectas.
- La decodificación es CTC greedy sin modelo de lenguaje; puede generar errores en líneas con caracteres ambiguos o poco representados.
- Riesgo de alucinación de caracteres en imágenes de baja calidad o con texto muy ornamentado, aunque el entrenamiento incluye fuentes decorativas.
- El ancho máximo de entrada es de 960 px; líneas más largas deben redimensionarse, lo que puede degradar el reconocimiento.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia antes de redistribuir.
- No se han publicado métricas de precisión (CER/WER) ni benchmarks, por lo que la evaluación en producción requiere validación propia.
- La model card figura truncada en la información disponible; pueden existir detalles adicionales no recogidos aquí.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/htoomyattun/BurVision-SVTR-v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/htoomyattun/burvision-burmese-ocr-lines-2m
- BurVision OCR Studio (aplicación de escritorio): https://github.com/marventun/burvision-ocr-studio
- Imagen de ejemplo (Internet Archive, Books in Burmese): https://archive.org/details/booksinburmese/MahathatipatthanaThoteAhnit-choteaggamahapanditaAshinNandamalabhivamsa/page/%E1%81%85/mode/2up
