# HanzoHuang/PP-OCRv4-zh-en-RKNN3

## Resumen

PP-OCRv4-zh-en-RKNN3 es una conversión a formato RKNN3 del detector y el reconocedor móviles de PP-OCRv4 (chino e inglés), preparada por HanzoHuang para ejecutarse en la NPU nativa del SoC Rockchip RK3572. El paquete incluye dos grafos separados —`det.rknn` para localización de texto y `rec.rknn` para reconocimiento— con sus ficheros de pesos correspondientes (`.weight`), generados a partir de las conversiones ONNX publicadas por RapidOCR del modelo original de PaddleOCR/Baidu.

El flujo de inferencia es en dos etapas: el detector procesa una imagen de 320 × 320 píxeles en BGR normalizada y devuelve un mapa de probabilidad; cada región detectada se recorta, se reescala a un lienzo de 48 × 320 con relleno de ceros y se pasa al reconocedor, que emite puntuaciones CTC de forma `(1, 40, 6625)`. El alfabeto de 6 625 clases debe extraerse del ONNX `ch_PP-OCRv4_rec_mobile.onnx` de RapidOCR (verificable por hash SHA-256), ya que el orden de caracteres determina la salida.

Su relevancia es acotada pero práctica: permite ejecutar OCR en placas Rockchip RK3572 sin dependencias de CPU pesadas, usando el runtime RKNN3 1.1. Es un artefacto recién creado (31 de diciembre de 2026), con 0 descargas y 0 likes en el momento de la ficha, y una verificación empírica muy limitada (cinco etiquetas en inglés reconocidas correctamente y el chino sin evaluar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos etapas de red convolucional (detector DBNet mobile + reconocedor CRNN/SVTR mobile de PP-OCRv4), convertidas a grafos RKNN3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin ventana de contexto textual) |
| Tipos de cuantizacion | no cuantizada (variante `nonquantized`); no se publican variantes int8/i8 |
| Idiomas soportados | chino e inglés (según el título; el chino no fue evaluado en la prueba descrita) |
| Licencia | Apache 2.0 (pesos originales de Baidu/PaddleOCR; conversión ONNX de RapidOCR) |
| Formato de pesos | RKNN3 (`det.rknn` + `det.weight`, `rec.rknn` + `rec.weight`) |
| Entrada | Imagen BGR float32 NCHW, píxeles/127.5 - 1; detector 320 × 320 con relleno blanco, reconocedor 48 × 320 con relleno cero |
| Salida | Mapa de probabilidad (canal 0) para el detector; puntuaciones CTC `(1, 40, 6625)` para el reconocedor |
| Runtime | Rockchip RKNN3 1.1, ejecutable `rknn3_model_test` |
| Hardware objetivo | Rockchip RK3572 (NPU nativa) |

## Arquitectura y entrenamiento

PP-OCRv4 es la familia de OCR de PaddleOCR; en esta publicación se emplean exclusivamente las variantes *mobile* (detector y reconocedor). El detector produce un mapa de probabilidad de píxeles de texto, del que se extraen contornos con umbral 0.3 y filtros de área y tamaño mínimo; cada caja se expande con un margen proporcional a sus dimensiones. El reconocedor es un modelo secuencial entrenado con pérdida CTC que entrega 40 pasos temporales sobre 6 625 clases (0 = *blank*, último índice = espacio).

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO (no aplica al ser un modelo discriminativo). No hay innovaciones técnicas propias del autor más allá de la conversión a RKNN3 con grafos y pesos separados para la NPU del RK3572. La conversión garantiza la correspondencia entre grafos y pesos por revisión, pero no se publican métricas de precisión global ni de *throughput*: la model card declara explícitamente que "general accuracy and throughput were not measured".

## Capacidades

- Detección de texto horizontal sobre imágenes etiquetadas (segmentación por contorno, sin orden de lectura de página).
- Reconocimiento de texto incluido en regiones recortadas mediante CTC, con vocabulario de 6 625 clases para chino e inglés.
- Ejecución de ambas etapas en la NPU del RK3572 usando el runtime RKNN3 1.1.
- Sin detección de orientación específica (no maneja documentos rotados ni desesgado), sin análisis de maquetación (tablas, columnas) y sin lectura de etiquetas verticales.
- No dispone de *tool calling*, *function calling*, razonamiento multi-paso ni modo *thinking*; es un pipeline de visión puro.
- Sin capacidades de audio, vídeo, generación de texto ni estructuración automática de salida (la salida son cajas y cadenas planas).

## Casos de uso

- **Digitalización de etiquetas de producto en línea de producción**: el pipeline detector + reconocedor se ejecuta en la NPU del RK3572 a 320 × 320 para leer etiquetas horizontales de envases o paneles; la validación descrita en la model card (`EDGE`, `2026`, `ROBOT`, `RK1820`, `Seeed`) cubre justamente este tipo de etiquetado.
- **Lectura de paneles e indicadores en dispositivos embebidos**: al ejecutarse sin CPU pesada y con un detector de 320 × 320, encaja en cámaras de inspección industrial donde se necesita leer números y palabras clave sin depender de la nube.
- **Control de acceso o registro con carteles impresos**: reconocimiento de placas o carteles horizontales en quioscos basados en Rockchip; el recortado por contorno con margen proporcional reduce el riesgo de cortar caracteres en texto alineado.
- **Preprocesado de capturas para postprocesado en inglés**: los cinco resultados verificados (`EDGE`, `2026`, `ROBOT`, `RK1820`, `Seeed`) demuestran utilidad en identificadores cortos y números, adecuados para inventario o tickets.
- **Automatización de inventario con etiquetas impresas**: la combinación de `det.rknn` y `rec.rknn` en un único directorio permite desplegar el pipeline completo con dos llamadas a `rknn3_model_test` y un script Python con NumPy y OpenCV.
- **Integración en prototipos sobre Rockchip RK1820/RK3572**: al usar un único runtime RKNN3 y pesos separados, el modelo se puede empaquetar junto con `demo.py` en imágenes base de placa, siempre que el binario `rknn3_model_test` esté presente en `PATH`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta una prueba cualitativa sobre seis llamadas al detector (cinco recortes de texto más un control en blanco) y la coincidencia exacta de los cinco textos en inglés; no incluye precisión sobre datasets como ICDAR, no mide latencia ni *throughput* en RK3572, y el chino no fue evaluado. Las referencias disponibles a PP-OCRv4 corresponden al modelo original de PaddleOCR, no a esta conversión RKNN3, y no se aportan en el material.

## Requisitos de hardware

- **NPU objetivo**: Rockchip RK3572 con runtime RKNN3 1.1 (versión probada según la model card).
- **VRAM/ancho de banda**: no disponible; no se publican cifras de memoria. La variante no cuantizada (float) implica mayor consumo de memoria que una int8, pero no hay dato cuantificado.
- **GPU consumer**: no aplica; los grafos RKNN3 no se ejecutan sobre GPUs estándar. Para usar PP-OCRv4 en GPU convencional habría que acudir a los ONNX originales de RapidOCR/PaddleOCR (fuera del alcance de esta conversión).
- **CPU de referencia**: la model card menciona que las fronteras de recorte coinciden con la referencia en CPU sobre entradas 320 × 320, pero no mide rendimiento de CPU.
- **Opciones de despliegue**: exclusivamente el ejecutable `rknn3_model_test` invocado desde Python 3 con NumPy, OpenCV y ONNX; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles; la model card explícitamente indica que no se midieron.

## Comparativa con modelos similares

| Modelo | Naturaleza | Soporte hardware | Licencia | Estado |
|---|---|---|---|---|
| HanzoHuang/PP-OCRv4-zh-en-RKNN3 | Detector + reconocedor PP-OCRv4 convertidos a RKNN3 | NPU Rockchip RK3572 (RKNN3 1.1) | Apache 2.0 | Recién publicado (0 descargas, 0 likes) |
| PP-OCRv4 mobile (PaddleOCR) | Detector + reconocedor originales | CPU/GPU genéricas (PaddlePaddle) | Apache 2.0 | Ampliamente usado |
| RapidOCR v3.10.0 (ONNX `ch_PP-OCRv4_rec_mobile.onnx`) | Reconocedor PP-OCRv4 en ONNX | ONNX Runtime con múltiples backends | Apache 2.0 | Repositorio estable |
| PP-OCRv4 mobile en RKNN (versión int8) | Conversión cuantizada de PP-OCRv4 a RKNN | NPU Rockchip | Apache 2.0 | No se referencia en la información disponible |

## Limitaciones y advertencias

- **Alfabeto obligatorio**: el orden de las 6 625 clases debe provenir exactamente de `ch_PP-OCRv4_rec_mobile.onnx` de RapidOCR (hash SHA-256 `48fc40f2...`); usar otro diccionario produce texto plausible pero incorrecto.
- **Sin desesgado ni orden de lectura**: la model card advierte que el ejemplo solo maneja etiquetas horizontales y no corrige documentos rotados ni determina el orden de lectura de la página.
- **Verificación insuficiente**: solo se validaron cinco textos en inglés; el chino no se evaluó, y no se midieron precisión general ni rendimiento.
- **Dependencia de un binario externo**: `rknn3_model_test` debe instalarse aparte y estar en `PATH`; no forma parte del repositorio de pesos.
- **Solo RKNN3/RK3572**: los grafos no son portables a GPU o CPU; si la placa cambia de runtime o de NPU, hay que reconvertir.
- **Riesgo de alucinación**: el reconocedor CTC puede generar cadenas verosímiles en texto pobre; conviene imponer umbrales de confianza sobre las puntuaciones de salida.
- **Licencias y atribución**: los pesos derivan de PaddleOCR/Baidu y de las conversiones ONNX de RapidOCR; se requiere respetar Apache 2.0 y las atribuciones de `MODEL_LICENSES.md`.
- **Estado del repositorio**: creado el 31 de diciembre de 2026 con tamaño de 0.0 GB, sin descargas ni likes; la disponibilidad de ficheros y mantenimiento no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/HanzoHuang/PP-OCRv4-zh-en-RKNN3
- Directorio de modelos no cuantizados RK3572: https://huggingface.co/HanzoHuang/PP-OCRv4-zh-en-RKNN3/tree/main/RK3572/nonquantized
- RapidOCR recognizer ONNX (ModelScope): https://www.modelscope.cn/models/RapidAI/RapidOCR/resolve/v3.10.0/onnx/PP-OCRv4/rec/ch_PP-OCRv4_rec_mobile.onnx
- RapidOCR registry de modelos: https://github.com/RapidAI/RapidOCR/blob/main/python/rapidocr/default_models.yaml
- Licencia Apache 2.0: referenciada en el repositorio como `LICENSE`
- Atribución de modelos: referenciada en el repositorio como `MODEL_LICENSES.md`
- Hojas de modelo, papers, blogs o demos adicionales: no disponible
