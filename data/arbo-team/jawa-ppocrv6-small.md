# arbo-team/jawa-ppocrv6-small

## Resumen

`arbo-team/jawa-ppocrv6-small` es un modelo ligero de reconocimiento óptico de caracteres (OCR) de línea única especializado en escritura javanesa Unicode (Aksara Jawa, rango `U+A980`–`U+A9DF`). Lo desarrolla el equipo ARBO y se obtiene mediante ajuste fino del modelo `medyas/arabic_PP-OCRv6_small_rec`, una arquitectura PaddleOCR PP-OCRv6 de tipo small que combina un backbone `PPLCNetV4`, un cabezal `LightSVTR` y una capa `CTCHead`.

El modelo resuelve un nicho concreto: la digitalización automática de texto en escritura javanesa impresa, un sistema de escritura con clústeres apilados y diacríticos (sandhangan) que los OCR genéricos no cubren. Su relevancia práctica radica en el tamaño reducido (unos 12 MB en ONNX) y en el soporte de inferencia en CPU, móvil y edge, con un demo en navegador ejecutado íntegramente en WebAssembly.

La versión v2 amplía la cobertura a 89/89 caracteres del diccionario javanés y mejora notablemente el rendimiento sobre fuentes no vistas y carteles reales en exteriores, según la evaluación publicada por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PPLCNetV4 (small) + LightSVTR (dims 120, depth 2, mlp_ratio 2.0, local_kernel 7) + CTCHead |
| Parámetros totales | no disponible (peso ONNX FP32 de 12,14 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo imagen-a-texto de línea única; entrada `[N, 3, 48, W]` con ancho dinámico) |
| Tipos de cuantización | FP32 ONNX (opset 14), INT8 dinámico ONNX |
| Idiomas soportados | jv (javanés), id (indonesio); salida en Aksara Jawa Unicode |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32 e INT8), Paddle Inference PIR (`inference.json`, `inference.pdiparams`, `inference.yml`), checkpoint Paddle (`best_accuracy.pdparams`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema de reconocimiento de texto de PaddleOCR PP-OCRv6 en configuración small: backbone `PPLCNetV4`, módulo `LightSVTR` con dimensión 120, profundidad 2, `mlp_ratio` 2.0 y kernel local de 7, y cabezal `CTCHead` con 91 clases (token `<blank>`, 89 puntos de código Unicode javaneses y espacio). La entrada es una imagen recortada de una sola línea en formato BGR normalizado con `(img / 255.0 - 0.5) / 0.5`, de forma `[N, 3, 48, W]` con ancho dinámico rellenado a múltiplo de 8; se recomienda un `x_scale=1.35` para compensar los clústeres apilados del javanés.

El entrenamiento de la v2 emplea 45.000 líneas sintéticas conformadas con HarfBuzz sobre 18 fuentes OpenType javanesas verificadas, con una composición aproximada de 55 % Wikisource javanés nativo, 37 % Wikipedia javanesa corregida y 8 % de cobertura equilibrada de los 89 caracteres. Se cubren cuatro dominios visuales (PDF limpio, caligrafía inclinada, señalética exterior y documentos escaneados) y se añaden recortes reales del dataset `setilanaji/aksara-jawa-ocr` con sobremuestreo 15x. La salida se normaliza en NFC y cubre los 89/89 caracteres del diccionario: Nglegena, Murda, Swara, Rekan, Pa Cerek, Nga Lelet, todos los sandhangan, signos Pada y dígitos javaneses.

## Capacidades

- Reconocimiento de texto de línea única en escritura javanesa Unicode (Aksara Jawa), con cobertura completa de los 89 caracteres del diccionario.
- Salida normalizada en NFC, adecuada para indexación y búsqueda posterior.
- Manejo de diacríticos y clústeres apilados propios del javanés mediante el escalado horizontal recomendado (`x_scale=1.35`).
- Inferencia en CPU, móvil y edge gracias a la exportación ONNX (FP32 e INT8 dinámico).
- Ejecución en navegador mediante WebAssembly en el demo del autor.
- No dispone de tool calling, modo de razonamiento, capacidades de agente ni visión más allá del reconocimiento de texto.
- No es multilingüe en el sentido habitual: está especializado en javanés y no reconoce otras escrituras.

## Casos de uso

- Digitalización de libros y publicaciones impresas en javanés: tras un detector de líneas, el modelo transcribe cada línea recortada a Unicode NFC, lo que permite construir corpus de texto indexables a partir de escaneos de Wikisource o de ediciones modernas.
- Señalética y carteles en exteriores: la evaluación sobre fotos reales de Yogyakarta y Surakarta alcanza una NED media de 0,8322, por lo que resulta adecuado para inventariar rótulos administrativos, nombres de calles o placas municipales en aplicaciones de campo.
- Aplicación móvil de accesibilidad o aprendizaje del alfabeto: con un peso de 12 MB y latencias de 4 a 9 ms por línea en CPU, puede embeberse en apps educativas que muestren la transliteración de texto javanés capturado con la cámara.
- Procesamiento por lotes en servidores sin GPU: el modelo FP32 ONNX corre en CPU con ONNX Runtime, lo que permite pipelines de digitalización masiva de archivos con coste de infraestructura reducido.
- Demo interactivo en navegador: el modelo se ejecuta íntegramente en cliente vía WebAssembly, útil para validar calidad de imagen o para herramientas de consulta sin subir datos a un servidor.
- Integración en archivos y bibliotecas digitales: combinado con un detector de líneas upstream, permite enriquecer catálogos de manuscritos impresos con texto buscable en javanés.
- Verificación de renderizado de fuentes OpenType: el autor lo usa para comprobar la conformación de glifos javaneses en fuentes, un caso de uso técnico de control de calidad tipográfica.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en CPU con ONNX Runtime (FP32, `x_scale=1.35`). La métrica NED (normalized edit distance) se presenta tal cual la reporta la model card; valores más altos indican mayor similitud con la referencia.

| Suite | v1 baseline (NED) | v2 final (NED) | Delta | Latencia media CPU |
|---|---|---|---|---|
| Recortes reales Noto (`val_real_noto`, 30 líneas) | 0,9938 | 0,9747 | -0,0191 | 7,14 ms/línea |
| Fuentes no vistas y 89 caracteres (40 líneas) | 0,5163 | 0,7113 | +0,1950 | 4,15 ms/línea |
| Impresión caligráfica no vista (`Sample UDHR Djoharuddin.png`) | 0,3137 | 0,4118 | +0,0981 | 9,29 ms/línea |
| Carteles reales de Yogyakarta y Surakarta (5 fotos) | 0,5606 | 0,8322 | +0,2716 | 7,19 ms/línea |

Dentro de las fotos reales de Wikimedia Commons, el autor destaca: Kalurahan Banyuraden (Yogyakarta) con coincidencia exacta 1,0000; Kelurahan Baluwarti (Surakarta) con NED 0,9474; Pemerintah Kota Surakarta con NED 0,9130; y Jl. Brigjen Slamet Riyadi (blanco sobre verde oscuro) con NED 0,6207, frente a 0,2400 en la v1.

## Requisitos de hardware

- VRAM/CPU: no requiere GPU; el peso ONNX FP32 ocupa 12,14 MB y el INT8 dinámico 12,23 MB, por lo que cabe en cualquier dispositivo con unos pocos MB de memoria libre.
- GPU recomendadas: no aplica; el modelo está pensado para CPU, móvil y edge. Puede ejecutarse en GPU mediante ONNX Runtime, pero no se publican datos de rendimiento en GPU.
- GPU de consumo: sí, cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (CPU/WebAssembly), Paddle Inference con los artefactos PIR incluidos, y conversión a otros runtimes compatibles con ONNX.
- Latencia y throughput: entre 4,15 y 9,29 ms por línea en CPU según la suite (medidas del autor); no se publica throughput agregado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base `medyas/arabic_PP-OCRv6_small_rec` comparte arquitectura PP-OCRv6 small pero está orientado a árabe, y los OCR genéricos de PaddleOCR no cubren la escritura javanesa; no se han encontrado métricas públicas de alternativas especializadas en Aksara Jawa en la información disponible.

| Modelo | Arquitectura | Cobertura de escritura | Licencia | Disponibilidad |
|---|---|---|---|---|
| `arbo-team/jawa-ppocrv6-small` | PPLCNetV4 + LightSVTR + CTCHead | Javanés (89 caracteres) | Apache 2.0 | Hugging Face, ONNX y Paddle |
| `medyas/arabic_PP-OCRv6_small_rec` | PP-OCRv6 small | Árabe | no disponible | Hugging Face |
| OCR genérico PaddleOCR | PP-OCRv6 | Latino, chino y otros | Apache 2.0 | PaddleOCR |

## Limitaciones y advertencias

- Solo reconoce líneas únicas: manuscritos de página completa, PDF o fotos de calle requieren un detector de líneas upstream.
- Entrenado con fuentes OpenType javanesas impresas modernas y aumentaciones sintéticas; los manuscritos históricos manuscritos del siglo XIX y los textos sobre hoja de lontar necesitan ajuste fino en dominio manuscrito.
- El rendimiento cae en impresión caligráfica no vista (NED 0,4118) y en carteles con bajo contraste (NED 0,6207 en el caso de texto blanco sobre verde oscuro).
- Riesgo de alucinación de caracteres en imágenes degradadas: al ser un modelo CTC, puede emitir secuencias plausibles aunque el texto no sea legible.
- La cobertura se limita a los 89 caracteres del diccionario incluido; caracteres javaneses fuera de ese conjunto no se reconocerán.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base y los datasets de origen deben verificarse por separado antes de un despliegue en producción.
- No se han publicado evaluaciones independientes ni comparativas con otros OCR javaneses; las cifras proceden únicamente del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arbo-team/jawa-ppocrv6-small
- Demo en navegador (WebAssembly): https://arbo-team.github.io/jawa-ppocrv6-small/
- Código de entrenamiento y exportación: https://github.com/ARBO-TEAM/jawa-ppocrv6-small
- Modelo base: https://huggingface.co/medyas/arabic_PP-OCRv6_small_rec
- Dataset de recortes reales: https://huggingface.co/datasets/setilanaji/aksara-jawa-ocr
