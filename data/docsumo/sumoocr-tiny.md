# docsumo/sumoOCR-tiny

## Resumen

SumoOCR tiny es un modelo de reconocimiento de texto (OCR) para líneas de texto en documentos de negocio, desarrollado por Docsumo. Se trata de un fine-tuning del reconocedor PP-OCRv6 tiny de PaddlePaddle sobre documentos públicos y de empresa, empaquetado como dos ficheros ONNX (detector y reconocedor) que suman 1,04 millones de parámetros y 1,8 MB. Su propuesta de valor es radical: ejecutar un pipeline OCR completo en un solo núcleo de CPU, sin PyTorch ni PaddlePaddle, con una precisión que supera a alternativas del mismo tamaño y a Tesseract en los benchmarks publicados.

El modelo forma parte de SumoOCR, el motor OCR de Docsumo, y se distribuye con licencia Apache-2.0. Está pensado para lenguajes de escritura latina europeos (15 idiomas declarados) y para documentos estructurados como facturas, recibos y formularios. La relevancia actual radica en que demuestra que un OCR de calidad razonable puede desplegarse en entornos con recursos mínimos (edge, contenedores ligeros, servidores sin GPU) manteniendo velocidades de 3,55 páginas por segundo en un Apple M4.

Arquitectónicamente es un pipeline en dos etapas: un detector de líneas de texto (PP-OCRv6 tiny, INT8 QDQ, 0,43 M de parámetros) y un reconocedor CTC (0,61 M de parámetros) que opera sobre recortes de 40 px de altura con un vocabulario de 758 caracteres. No es un modelo generativo ni un VLM: es un OCR clásico especializado y optimizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline OCR en dos etapas: detector de líneas (PP-OCRv6 tiny, INT8 QDQ) + reconocedor CTC (INT8 QDQ) |
| Parámetros totales | 1,04 M (0,43 M detector + 0,61 M reconocedor) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a texto por líneas; detector limita el lado largo a 1280 px, con escalado adaptativo hasta 2400 px en texto denso) |
| Tipos de cuantización | INT8 QDQ (los pesos distribuidos ya están cuantizados) |
| Idiomas soportados | 15: en, de, fr, es, it, pt, nl, pl, sv, da, nb, cs, hu, tr, ro |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (det.onnx, rec.onnx) + rec.classes.json; runtime ONNX Runtime u OpenVINO |

## Arquitectura y entrenamiento

El sistema combina un detector de líneas de texto basado en PP-OCRv6 tiny (0,43 M de parámetros, cuantizado a INT8 QDQ) y un reconocedor CTC de 0,61 M de parámetros que procesa cada recorte de línea a 40 px de altura. El reconocedor emite una secuencia sobre un vocabulario de 758 caracteres (índice 0 reservado para el blank de CTC) y se decodifica con CTC greedy. La entrada del reconocedor es una imagen BGR normalizada a 1×3×40×W y la salida tiene forma W/4 × 758.

El reconocedor es un fine-tuning del PP-OCRv6 tiny rec de PaddlePaddle sobre documentos públicos y de negocio, según indica la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF/DPO (no aplica en un OCR discriminativo). La innovación técnica destacable es el empaquetado: ambos modelos se distribuyen como ONNX cuantizados que corren en CPU sin necesidad de PyTorch ni PaddlePaddle, con backend alternativo OpenVINO.

El pipeline completo escala la página para el detector, recorta las cajas a resolución completa y las lee una a una. Incluye heurísticas de robustez: reintenta la página invertida si las líneas se leen mal y corrige páginas rotadas 90°, 180° o 270°.

## Capacidades

- Reconocimiento de texto impreso en escritura latina sobre imágenes de página completas (PNG, JPEG, TIFF, BMP, WebP, cualquier tamaño).
- Detección y lectura de líneas de texto con salida de caja (4 puntos en píxeles de la imagen de entrada), texto y confianza media por carácter (0-1).
- Lectura de recortes de línea individuales sin detección (`read_line`).
- Ordenación de lectura: de arriba abajo y de izquierda a derecha dentro de cada fila.
- Corrección automática de orientación (90°, 180°, 270°).
- Escalado adaptativo hasta 2400 px en el lado largo para texto denso (periódicos, letra pequeña).
- Filtrado por umbral de confianza configurable (por defecto descarta líneas por debajo de 0,85).
- Multilingüe en 15 idiomas de escritura latina (europeos y nórdicos).
- No soporta: layout, tablas, orden de lectura complejo, detección de casillas o firmas, texto manuscrito, escrituras no latinas.

## Casos de uso

- Digitalización masiva de facturas y recibos en servidores sin GPU: el pipeline completo procesa 3,55 páginas por segundo en un núcleo de CPU, lo que permite ingerir lotes grandes en contenedores ligeros sin aprovisionar GPUs.
- Extracción de campos en pipelines de contabilidad: tras el OCR, un extractor posterior (reglas o LLM) consume el texto con cajas y confianzas para poblar campos como importe, fecha o proveedor; la confianza por línea permite enrutar a revisión humana las lecturas dudosas.
- Procesamiento en el edge o en dispositivos de bajos recursos: con 1,8 MB de pesos y ONNX Runtime, cabe en entornos embebidos, navegadores o funciones serverless con límites estrictos de memoria y latencia.
- Indexación y búsqueda full-text de archivos escaneados: `read_text` devuelve la página en orden de lectura, apto para alimentar un índice de búsqueda sobre documentos históricos o contratos.
- Preprocesado de documentos para pipelines de IA generativa: el OCR ligero extrae el texto de PDFs e imágenes antes de pasarlo a un LLM, reduciendo el coste frente a modelos multimodales de OCR.
- Cumplimiento y auditoría documental: el despliegue íntegro en CPU y la licencia Apache-2.0 permiten ejecutar el OCR on-premise sin dependencias de terceros ni envío de documentos a la nube.
- Procesamiento multilingüe europeo: con 15 idiomas latinos, cubre expedientes de clientes en mercados como Alemania, Francia, Italia, Polonia o los países nórdicos con un único modelo.

## Benchmarks y rendimiento

Word F1 (×100) sobre páginas completas, todos los motores sobre las mismas imágenes en CPU con un hilo; velocidad medida en un Mac mini M4 con un núcleo de CPU.

| Sistema (CPU) | FUNSD | SROIE | XFUND | OmniDocBench (EN) | Business Docs | páginas/s | Licencia |
|---|---|---|---|---|---|---|---|
| SumoOCR tiny | 83,8 | 91,3 | 95,2 | 91,9 | 98,9 | 3,55 | Apache-2.0 |
| SumoOCR (completo) | 85,6 | 94,5 | 96,0 | 90,9 | 99,0 | 0,91 | No publicada |
| Paddle tiny rec (pipeline propio) | 79,0 | — | — | — | — | — | — |

Según la model card, SumoOCR tiny es más preciso que el reconocedor PP-OCRv6 tiny del mismo tamaño, la configuración tiny de PaddleOCR, OCRia-nano-1 y Tesseract en los cuatro benchmarks, y que Indra en SROIE, XFUND y OmniDocBench (FUNSD es un empate estadístico). En velocidad es 1,65× más rápido que OCRia-nano-1, 1,72× que Indra 1.2.0, 3,3× que Tesseract y 8,7× que la configuración tiny de PaddleOCR. Los intervalos de confianza y el método detallado están en el informe de benchmarks del repositorio.

## Requisitos de hardware

- VRAM: no aplica; el modelo corre exclusivamente en CPU (ONNX Runtime por defecto, OpenVINO opcional).
- Memoria RAM: mínima; los pesos suman 1,8 MB y el pipeline opera con imágenes de hasta 1280-2400 px de lado largo.
- GPU: no necesaria ni soportada según la información disponible; el diseño es CPU-only.
- Cabe en cualquier CPU consumer, incluidas Raspberry Pi y entornos serverless; el benchmark se ejecutó en un Apple M4 con un solo núcleo.
- Despliegue: paquete `sumoocr` (pip), ONNX Runtime, OpenVINO (`sumoocr[openvino]`), o uso directo de los ficheros ONNX con `onnxruntime`.
- Rendimiento: 0,28 s por página (3,55 páginas/s) en Mac mini M4 con un hilo de CPU, pipeline completo.
- Latencia por línea: no publicada de forma desagregada en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Word F1 (SROIE) | Velocidad (pág/s, 1 hilo CPU) | Licencia |
|---|---|---|---|---|---|
| SumoOCR tiny | 1,04 M | 15 latinos | 91,3 | 3,55 | Apache-2.0 |
| PP-OCRv6 tiny rec (PaddleOCR tiny) | ~0,6 M (reconocedor) | Multi (no detallado) | No disponible | ~0,41 (8,7× más lento) | Apache-2.0 |
| OCRia-nano-1 | No disponible | No disponible | No disponible | ~2,15 (1,65× más lento) | No disponible |
| Indra 1.2.0 | No disponible | No disponible | Inferior a SumoOCR tiny | ~2,06 (1,72× más lento) | No disponible |
| Tesseract | No aplica (motor clásico) | Muy amplio | Inferior a SumoOCR tiny | ~1,08 (3,3× más lento) | Apache-2.0 |

La comparativa se limita a los datos publicados en la model card; no se dispone de parámetros ni licencias de OCRia-nano-1 e Indra en la información proporcionada.

## Limitaciones y advertencias

- Solo reconoce escritura latina; no cubre cirílico, árabe, CJK ni otras escrituras.
- No produce layout, bloques, tablas ni orden de lectura complejo; para páginas con estructura compleja requiere un componente posterior.
- No detecta casillas, firmas ni texto manuscrito; la model card remite a Docsumo para esos casos.
- Es un modelo de reconocimiento de líneas: para páginas completas necesita el detector incluido en el paquete.
- Riesgo de errores en texto denso, tipografías inusuales o imágenes de baja calidad; el umbral de confianza por defecto (0,85) descarta líneas, lo que puede omitir contenido si se configura de forma agresiva.
- No se han publicado análisis de sesgos ni evaluaciones por idioma individual; el rendimiento puede variar entre los 15 idiomas declarados.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base PP-OCRv6 tiny (también Apache-2.0 según la model card).
- El repositorio figura con 0 descargas y 2 likes en el momento de la consulta; es un modelo reciente y poco validado por la comunidad.
- No hay datos publicados sobre latencia por línea ni sobre comportamiento en documentos de muy baja resolución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/docsumo/sumoOCR-tiny
- Modelo base PP-OCRv6 tiny: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec
- Blog de presentación de SumoOCR: https://www.docsumo.com/blog/introducing-sumoocr
- Informe de benchmarks (REPORT.md, referenciado en la model card): incluido en el repositorio del modelo
- Docsumo: https://www.docsumo.com
