# dlsxj101/peridoc-ocr-npu

## Resumen

Peridoc OCR NPU es un conjunto de artefactos compilados anticipadamente (AOT) para ejecutar OCR de PaddleOCR PP-OCRv5 mobile sobre la NPU Hexagon de Qualcomm. Lo publica el usuario dlsxj101 y no es un modelo entrenado desde cero: son los pesos originales de PaddleOCR convertidos a LiteRT y compilados para cada chip Snapdragon, empaquetados en un zip por SoC. Su proposito es permitir OCR en el dispositivo dentro del visor de documentos Android PeriDoc, sin enviar imagenes a ningun servidor.

El paquete contiene ocho modelos TFLite por chip: dos de deteccion de texto (entrada vertical 1536x768 y horizontal 768x1536) y seis de reconocimiento (coreano y chino/japones, con alturas fijas de 48 y anchos de 320, 640 y 1280). La innovacion practica es la compilacion AOT con LiteRT 2.4.1 y QAIRT 2.52.0, que fija formas estaticas y sustituye la salida softmax completa por ArgMax y ReduceMax por paso temporal, manteniendo la decodificacion CTC voraz.

Es relevante para desarrolladores que necesiten OCR local de bajo consumo en moviles Snapdragon recientes, con un tamano de artefacto de unos 56 MB por chip y licencia Apache-2.0. No es un modelo de lenguaje: no genera texto libre ni razona, solo detecta y transcribe texto en imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-OCRv5 mobile (CNN de deteccion y reconocimiento), compilada AOT para NPU Hexagon |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija: 1536x768 o 768x1536 en deteccion; altura 48 y anchos 320/640/1280 en reconocimiento) |
| Tipos de cuantizacion | pesos de convolucion y fully connected en fp16; salidas ArgMax int32 y ReduceMax |
| Idiomas soportados | coreano; chino y japones (segun los modelos de reconocimiento incluidos) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (LiteRT), compilado con QAIRT para NPU; zips por chip |

## Arquitectura y entrenamiento

No hay entrenamiento propio. Los pesos proceden de las versiones ONNX de PaddleOCR publicadas en Hugging Face (`PaddlePaddle/PP-OCRv5_mobile_det_onnx`, `PaddlePaddle/korean_PP-OCRv5_mobile_rec_onnx` y `PaddlePaddle/PP-OCRv5_mobile_rec_onnx`) y se mantienen sin cambios. El pipeline de conversion fija las formas de entrada porque el compilador de NPU exige formas estaticas, convierte a TFLite con onnx2tf y almacena los pesos de convolucion y fully connected en fp16.

La modificacion estructural afecta solo a los modelos de reconocimiento: se anade una cabeza que emite, por paso temporal, el indice de clase mas probable (ArgMax, int32) y su probabilidad (ReduceMax) en lugar de la tabla softmax completa. La decodificacion CTC voraz produce el mismo texto. La compilacion final usa LiteRT 2.4.1 (`ai_edge_litert.aot`) y Qualcomm AI Runtime 2.52.0, y la ejecucion requiere LiteRT `CompiledModel` sobre la NPU con el runtime QNN 2.52.0.

## Capacidades

- Deteccion de regiones de texto en imagenes en orientacion vertical y horizontal.
- Reconocimiento de texto en coreano y en chino/japones, con tres resoluciones de ancho para equilibrar coste y precision.
- Ejecucion integra en la NPU Hexagon, sin envio de datos fuera del dispositivo.
- Integracion en una app Android mediante LiteRT `CompiledModel` y el runtime QNN.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni vision general mas alla de OCR.
- No se documentan capacidades multilingues adicionales fuera de los idiomas de reconocimiento incluidos.

## Casos de uso

- Digitalizacion de documentos en Android: el visor PeriDoc descarga el zip del chip correspondiente y ejecuta deteccion y reconocimiento en local, util para escanear facturas o formularios sin conexion.
- OCR de documentos coreanos: los modelos `rec_korean_48x*` permiten transcribir texto en hangul en moviles Snapdragon 8 Gen 2 o posteriores.
- OCR de documentos chinos y japoneses: los modelos `rec_cj_48x*` cubren caracteres CJK con tres anchos de entrada para adaptarse a lineas cortas o largas.
- Procesamiento con privacidad estricta: al no salir datos del dispositivo, encaja en entornos sanitarios, legales o corporativos con requisitos de confidencialidad.
- Escaneo en tiempo real en camara: la deteccion a 1536x768 o 768x1536 y la ejecucion en NPU permiten previsualizar y extraer texto de fotogramas sin cargar la CPU.
- Aplicaciones de accesibilidad: lectura en voz alta de texto impreso en coreano, chino o japones capturado con la camara del telefono.
- Digitalizacion por lotes en campo: al ser artefactos de unos 56 MB y ejecutarse en NPU, se puede procesar un flujo continuo de imagenes con bajo consumo energetico en dispositivos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU Hexagon de Qualcomm en chips Snapdragon 8 Gen 2 (SM8550), 8 Gen 3 (SM8650), 8 Elite (SM8750) y 8 Elite Gen 5 (SM8850). Cada zip esta compilado para un chip concreto.
- Runtime necesario: LiteRT 2.4.1 con `CompiledModel` y QNN runtime 2.52.0; la compilacion se hizo con QAIRT 2.52.0.
- VRAM: no aplica; el modelo se ejecuta en NPU y el artefacto ocupa unos 56 MB por chip.
- No cabe ni esta pensado para GPU de escritorio (A100, H100, RTX 4090) ni para CPU generica; no se ofrecen builds para esos entornos.
- Despliegue: solo via LiteRT `CompiledModel` sobre NPU Qualcomm; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas de reconocimiento | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Peridoc OCR NPU | PP-OCRv5 mobile compilado para NPU Qualcomm | Coreano, chino, japones | TFLite/QAIRT por chip | Apache-2.0 | Hugging Face, 4 zips por chip |
| PaddleOCR PP-OCRv5 mobile (ONNX) | Modelo original sin compilar | Chino, ingles y variantes; coreano en modelo aparte | ONNX | Apache-2.0 | Hugging Face (PaddlePaddle) |
| PaddleOCR PP-OCRv5 mobile (Paddle) | Modelo original en framework Paddle | Chino, ingles y variantes | Paddle | Apache-2.0 | GitHub/Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre OCR de coreano y chino/japones; no hay modelos de reconocimiento para latin o cirilico en este paquete.
- Las formas de entrada son fijas; no admite imagenes de otras resoluciones sin recompilar.
- Dependencia estricta de versiones: LiteRT 2.4.1 y QNN runtime 2.52.0, y de un chip Snapdragon concreto por zip.
- No es un modelo de lenguaje: no genera texto, no razona y no admite tool calling ni agentes.
- Riesgo de error de reconocimiento en imagenes de baja calidad, rotadas o con tipografias no cubiertas; no se documentan tasas de error.
- No se documentan sesgos especificos, pero al derivar de PaddleOCR hereda las limitaciones de sus datos de entrenamiento.
- Licencia Apache-2.0, que permite uso comercial con atribucion; conviene conservar el aviso de licencia y la referencia a PaddleOCR.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/dlsxj101/peridoc-ocr-npu
- PaddleOCR (GitHub): https://github.com/PaddlePaddle/PaddleOCR
- PaddlePaddle PP-OCRv5 mobile det ONNX: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det_onnx
- PaddlePaddle PP-OCRv5 mobile rec ONNX: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_rec_onnx
- PaddlePaddle korean PP-OCRv5 mobile rec ONNX: https://huggingface.co/PaddlePaddle/korean_PP-OCRv5_mobile_rec_onnx
