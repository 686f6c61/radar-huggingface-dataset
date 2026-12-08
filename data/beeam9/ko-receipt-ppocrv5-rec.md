# Beeam9/ko-receipt-ppocrv5-rec

## Resumen

`ko-receipt-ppocrv5-rec` es un modelo de reconocimiento de texto (OCR) especializado en líneas de recibos térmicos coreanos fotografiados con smartphone. Lo desarrolla el usuario Beeam9 como un ajuste fino (fine-tuning) del reconocedor oficial `PaddlePaddle/korean_PP-OCRv5_mobile_rec`, parte de la familia PP-OCRv5 de PaddleOCR/PaddleX. El problema que aborda es concreto: los modelos OCR coreanos genéricos, e incluso los ajustados sobre datasets públicos de recibos limpios, fallan de forma severa ante las condiciones reales de captura móvil (bajo contraste térmico, papel arrugado, espaciado estrecho entre hangul y dígitos, maquetación multicolumna).

La versión 2.0 del modelo se entrena sobre 6.175 líneas verificadas manualmente procedentes de 326 recibos, sin fuga de datos entre particiones, y aplica técnicas como ausencia de aumentación de distorsión (`No-RecAug`), congelación de BatchNorm (`BN_L2 = 0.0`) y un ajuste posterior `WiSE-FT` con `alpha = 0.50`. El resultado es una reducción del error de extremo a extremo en recibos de tiendas no vistas hasta un CER sin espacios del 3,62 %, frente al 3,96 % de la versión anterior.

Es relevante ahora porque demuestra que la adaptación de dominio sobre un reconocedor móvil pequeño (13,34 MB de pesos) puede igualar o superar el rendimiento de modelos genéricos mucho más pesados en una tarea vertical muy específica, manteniendo despliegue en CPU mediante ONNX Runtime. El modelo está pensado para integrarse en pipelines de digitalización de tickets y facturas coreanas, no como OCR de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Reconocedor OCR PP-OCRv5 mobile (CNN + CTC), exportado a ONNX opset 17 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo image-to-text por línea; no hay ventana de tokens) |
| Tipos de cuantización | FP32 (ONNX incluido); no se documentan otras variantes |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`), PaddlePaddle (`inference.pdiparams`, 13,34 MB); diccionario en `inference.yml` |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto basado en la arquitectura PP-OCRv5 mobile de PaddleOCR, que combina un extractor de características convolucional ligero con una cabeza de decodificación CTC. No es un transformer generativo ni un modelo de lenguaje: procesa un recorte de imagen de una sola línea de texto y emite la secuencia de caracteres correspondiente. La exportación a ONNX (opset 17) permite ejecución en CPU con ONNX Runtime, y el autor reporta una coincidencia exacta del 100 % (880/880) entre las transcripciones de Paddle Inference 3.2.2 y ONNX Runtime 1.23.2 sobre recortes generales, de validación de recibos y sintéticos.

El entrenamiento de la v2.0 parte del checkpoint `wise_round2/alpha_90/calibrated` (ya adaptado a recibos) y se ejecuta sobre 6.175 líneas verificadas manualmente de 326 recibos, sin fuga de ráfagas entre particiones. Las innovaciones técnicas declaradas son la eliminación de la aumentación de distorsión implícita (`RecAug: null`, etiquetada como `No-RecAug`), la congelación de las capas BatchNorm (`BN_L2 == 0.0`) y la aplicación posterior de `WiSE-FT` con `alpha = 0.50`, que combina los pesos ajustados con los del modelo base para preservar capacidades generales. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo OCR.

## Capacidades

- Reconocimiento de texto en recortes de línea de imágenes de recibos térmicos coreanos capturados con smartphone.
- Manejo de texto mixto coreano-inglés, incluyendo dígitos, signos de puntuación y símbolos monetarios (por ejemplo, `공급가액 12,345원`).
- Lectura de líneas con espaciado estrecho entre hangul y dígitos, típico de recibos térmicos.
- Funciona como componente de un pipeline mayor: el autor lo combina con el detector `PP-OCRv6_medium_det` y tiling SAHI para procesar fotos completas de recibos.
- Inferencia en CPU con latencia baja (p50 de 10,00 ms y p95 de 35,19 ms por línea en un Ryzen 7 7800X3D).
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking: es un modelo puramente perceptivo de imagen a texto.
- No tiene capacidades de visión general, audio ni comprensión semántica del documento.

## Casos de uso

- Digitalización de tickets de compra coreanos: el modelo lee cada línea recortada por el detector y extrae importes, nombres de producto e impuestos; su especialización en recibos térmicos móviles reduce los errores en importes, críticos para contabilidad.
- Automatización de gastos de empresa: integrado en un pipeline OCR + extracción de campos, permite procesar lotes de fotos de recibos enviadas por empleados y volcar los importes a un sistema de gestión de gastos, con la ventaja de que corre en CPU sin GPU dedicada.
- Verificación de facturas y tickets en aplicaciones móviles: el modelo puede embeberse en el backend de una app de escaneo para transcribir líneas en el servidor con latencia de decenas de milisegundos por línea, suficiente para experiencia interactiva.
- Conciliación bancaria y auditoría: al mejorar la coincidencia exacta de importes (amount exact match), el modelo sirve para cruzar tickets con extractos bancarios en procesos de auditoría interna o herramientas de finanzas personales.
- Procesamiento por lotes en servidores modestos: al ser un modelo ONNX de 13,34 MB y FP32, puede desplegarse en contenedores sin GPU y escalar horizontalmente para digitalizar archivos históricos de recibos coreanos.
- Investigación en adaptación de dominio OCR: el modelo y su model card documentan una progresión por etapas (modelo general, ajuste en dataset público, ajuste en dominio móvil) que sirve como referencia metodológica para fine-tuning de reconocedores en otros dominios verticales.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan generaciones del propio modelo y su base. No se han publicado comparaciones con modelos de terceros.

| Etapa / modelo | KORIE val (1.785 recortes): CER / Line EM / Amount EM | Recortes reales de smartphone (1.444 líneas): CER / Line EM | E2E en recibos completos (OOD-Guard-25): CER sin espacios |
|---|---|---|---|
| Modelo general coreano sin ajustar (`korean_PP-OCRv5_mobile_rec`) | 30,87 % / 54,57 % / 50,82 % | no disponible | no disponible |
| Ajustado en recibos públicos (KORIE Round-2) | 23,35 % / 74,34 % / 78,14 % | 6,35 % / 68,28 % | no disponible |
| Primera adaptación a smartphone (`v1.0`) | 9,14 % (con enrutado por líneas) | 2,28 % / 84,63 % | 3,96 % (559 ediciones) |
| `v2.0` (este modelo) | no disponible (especializado al 100 % en smartphone) | 2,43 % bruto / ~1,0 % sin espacios; 85,9 % EM estricto / 97,6 % precisión por carácter | 3,62 % (511 ediciones) |

Métricas de despliegue ONNX en CPU (Ryzen 7 7800X3D, ONNX Runtime 1.23.2, FP32, batch 1, dos hilos intra-op, 160 líneas tras 12 calentamientos): coincidencia exacta Paddle-ONNX del 100 % (880/880), latencia p50 de 10,00 ms y p95 de 35,19 ms por línea, excluyendo preprocesado, detección y decodificación CTC.

## Requisitos de hardware

- VRAM estimada: no aplica en despliegue CPU; el modelo ONNX pesa 13,34 MB en FP32, por lo que en GPU ocuparía una fracción mínima de memoria (no documentada).
- GPU recomendadas: no se documentan; el modelo está optimizado para CPU. Cualquier GPU consumer moderna podría ejecutarlo, pero no hay cifras publicadas.
- Cabe en cualquier CPU de consumo: el benchmark se realizó en un AMD Ryzen 7 7800X3D sin GPU.
- Opciones de despliegue: ONNX Runtime (versión validada 1.23.2) con el script `recognize_onnx.py` incluido; Paddle Inference 3.2.2 para los pesos PaddlePaddle; integración con el detector `PP-OCRv6_medium_det` y tiling SAHI para fotos completas.
- Latencia y throughput: 10,00 ms p50 y 35,19 ms p95 por línea en CPU (batch 1, dos hilos). El throughput agregado no está publicado; con paralelización por hilos o procesos puede estimarse a partir de estas cifras, pero no hay medición oficial.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ko-receipt-ppocrv5-rec` (este) | OCR especializado en recibos coreanos móviles | ko, en | Línea de texto; pipeline con detector externo | Apache 2.0 | Hugging Face, ONNX + Paddle |
| `PaddlePaddle/korean_PP-OCRv5_mobile_rec` | OCR general coreano | ko, en | Línea de texto | Apache 2.0 (según modelo base) | Hugging Face, Paddle |
| `PaddlePaddle/PP-OCRv5_mobile_rec` (multilingüe) | OCR general multilingüe | varios | Línea de texto | Apache 2.0 (según modelo base) | Hugging Face, Paddle |
| Tesseract coreano | OCR clásico | ko, en | Línea o bloque | Apache 2.0 | Repositorio upstream |

La comparación cuantitativa solo está disponible frente al modelo base y a las versiones previas del propio autor (ver tabla de benchmarks). No se han publicado resultados frente a Tesseract ni frente a otros reconocedores coreanos en la información disponible.

## Limitaciones y advertencias

- Modelo altamente especializado: solo reconoce líneas de texto; no detecta regiones ni comprende la estructura del recibo. Requiere un detector externo (por ejemplo, `PP-OCRv6_medium_det`) y lógica de enrutado para fotos completas.
- Dominio restringido a recibos térmicos coreanos capturados con smartphone; su rendimiento en otros tipos de documento (facturas formales, formularios, carteles) no está evaluado y probablemente sea inferior al de un OCR general.
- Idiomas limitados a coreano e inglés; no soporta otros alfabetos.
- Riesgo de error en importes y dígitos: aunque el amount exact match es alto, sigue habiendo un CER sin espacios de aproximadamente el 1 % en líneas y un 3,62 % en extremo a extremo sobre tiendas no vistas; en producción conviene validar campos monetarios con comprobaciones adicionales.
- El benchmark E2E se realizó sobre 25 recibos de tiendas no vistas (OOD-Guard-25), una muestra pequeña; la generalización a otros mercados, impresoras térmicas o calidades de cámara no está garantizada.
- No se documentan sesgos demográficos ni lingüísticos más allá del dominio; al ser un modelo perceptivo, el riesgo principal es la alucinación de caracteres en imágenes de baja calidad, no sesgos sociales.
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige conservar el aviso de licencia y no ofrece garantías; conviene revisar las condiciones del modelo base `korean_PP-OCRv5_mobile_rec` de PaddlePaddle.
- El repositorio tiene un tamaño de 0,0 GB según Hugging Face y muy pocas descargas (44), lo que sugiere poca validación por parte de la comunidad; el autor es individual (Beeam9), no una organización consolidada.
- La fecha de creación (2026-11-26) y actualización (2026-12-07) son futuras respecto a la fecha habitual de consulta; verificar la vigencia de los artefactos antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beeam9/ko-receipt-ppocrv5-rec
- Modelo base: https://huggingface.co/PaddlePaddle/korean_PP-OCRv5_mobile_rec
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio PaddleX: https://github.com/PaddlePaddle/PaddleX
- Documentación de PP-OCRv5: https://www.paddleocr.ai/
