# ducphamhoang/panel-ocr-latin-ocr-onnx

## Resumen

`panel-ocr-latin-ocr-onnx` es un repositorio de conversión de formato que contiene dos modelos ONNX derivados de los modelos oficiales PP-OCR de PaddlePaddle: un detector de líneas de texto PP-OCRv3 mobile (arquitectura DB, differentiable binarization) y un reconocedor PP-OCRv5 mobile para escritura latina con cabeza CTC. Lo publica el usuario `ducphamhoang` y su propósito es permitir la inferencia de estos modelos mediante ONNX Runtime sin depender del runtime de PaddlePaddle. No se trata de un modelo entrenado desde cero ni de un ajuste fino: las ponderaciones son idénticas a las originales y el único cambio es la serialización a formato ONNX con opset 11.

La relevancia práctica es la portabilidad: al estar en ONNX, el pipeline de OCR puede desplegarse en entornos donde PaddlePaddle no está disponible (aplicaciones .NET, Java, Rust, navegador con onnxruntime-web, dispositivos embebidos) o integrarse en un grafo de inferencia más amplio. El reconocedor cubre 838 clases (blank, 836 entradas del diccionario `ppocrv5_latin_dict.txt` y espacio) con entrada de altura 48 píxeles, lo que lo sitúa en la gama móvil de PP-OCR: bajo coste computacional a cambio de una precisión inferior a las variantes server.

El repositorio tiene un tamaño declarado de 0.0 GB y cero descargas en el momento de la consulta, lo que sugiere un artefacto reciente o de uso interno. La licencia es Apache 2.0, heredada de PaddlePaddle, y el autor exige conservar el fichero de licencia y el aviso de atribución al redistribuir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector: DB (differentiable binarization) PP-OCRv3 mobile. Reconocedor: CNN + cabeza CTC PP-OCRv5 mobile (entrada altura 48) |
| Parametros totales | no disponible (no declarados en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se distribuyen ficheros ONNX en precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | Escritura latina (diccionario `ppocrv5_latin_dict.txt`, 836 entradas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 11), generado con paddle2onnx 2.1.0 y paddlepaddle 3.3.1 |

## Arquitectura y entrenamiento

El repositorio agrupa dos etapas independientes del pipeline clásico de detección y reconocimiento de texto. El detector `PP-OCRv3_mobile_det.onnx` implementa la arquitectura DB, que segmenta regiones de texto produciendo un mapa de probabilidad por píxel y un mapa de umbrales aprendido; es la variante mobile de PP-OCRv3, pensada para bajo coste. El reconocedor `latin_PP-OCRv5_mobile_rec.onnx` es una red convolucional con cabeza CTC que recibe recortes de línea de texto normalizados a altura 48 y emite una secuencia de 838 clases (blank + 836 caracteres del diccionario latino + espacio).

No hay entrenamiento propio ni ajuste fino: la model card especifica que las ponderaciones no se han reentrenado, modificado ni ajustado, y que la única transformación es la conversión de formato. El autor documenta las revisiones exactas de origen (`PaddlePaddle/PP-OCRv3_mobile_det` en el commit `58f4e5b1...` y `PaddlePaddle/latin_PP-OCRv5_mobile_rec` en el commit `ab2cd5cc...`) y los hashes SHA-256 de los ficheros `inference.json` e `inference.pdiparams` de entrada, lo que permite reproducir la conversión con un único comando `paddle2onnx` por modelo. El repositorio incluye un fichero `SHA256SUMS` con los hashes de los dos ONNX y recomienda fijar la dependencia por commit, no por nombre de rama.

## Capacidades

- Detección de líneas de texto en imágenes mediante el modelo DB (PP-OCRv3 mobile).
- Reconocimiento de texto en escritura latina con el reconocedor PP-OCRv5 mobile (CTC, 838 clases).
- Ejecución en ONNX Runtime, sin dependencia de PaddlePaddle en tiempo de inferencia.
- Portabilidad a múltiples lenguajes y plataformas con bindings de ONNX Runtime (Python, C++, C#, Java, Rust, JavaScript).
- Integración como etapas separadas en un pipeline OCR propio (detección, recorte, reconocimiento).
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la visión para OCR.
- No se documentan capacidades multilingües más allá del diccionario latino incluido.

## Casos de uso

- Digitalización de documentos en aplicaciones .NET o Java: al estar en ONNX, el pipeline puede ejecutarse con ONNX Runtime en entornos corporativos donde no se permite instalar PaddlePaddle, procesando facturas o formularios escaneados con el detector y el reconocedor en secuencia.
- OCR en el navegador con onnxruntime-web: útil para aplicaciones de captura de documentos en cliente donde los datos no deben salir del dispositivo; el tamaño mobile de ambos modelos facilita la descarga inicial.
- Extracción de texto en dispositivos embebidos o de borde: la variante mobile de PP-OCRv3 y PP-OCRv5 reduce el coste computacional, lo que permite ejecutar OCR en CPUs de baja potencia o en placas tipo Raspberry Pi con ONNX Runtime.
- Preprocesamiento de corpus para NLP: convertir imágenes de libros o prensa histórica en escritura latina a texto plano antes de indexar en un motor de búsqueda o entrenar modelos de lenguaje.
- Automatización de lectura de matrículas, carteles o etiquetas en escritura latina: el detector localiza la línea y el reconocedor la transcribe, integrándose en un servicio de visión existente.
- Verificación de pipelines OCR propios: al estar fijados los hashes de origen y conversión, el repositorio sirve como referencia reproducible para comparar implementaciones o validar una migración desde PaddlePaddle a ONNX Runtime.
- Procesamiento por lotes en servidores sin GPU: ambos modelos son ligeros y pueden ejecutarse en CPU con ONNX Runtime, lo que abarata el coste de digitalización masiva frente a alternativas de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, latencia ni throughput para los ficheros ONNX, ni comparaciones con los modelos PaddlePaddle originales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser modelos mobile, es esperable que quepan en GPUs de gama baja, pero el autor no publica cifras.
- GPU recomendadas: no disponible. Por el perfil mobile, cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT) debería ser suficiente; no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada por el autor; el tamaño reducido de los modelos mobile sugiere que sí, pero no se aportan mediciones.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, DirectML), onnxruntime-web para navegador, y cualquier framework con soporte ONNX (por ejemplo OpenCV DNN). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| panel-ocr-latin-ocr-onnx (este) | Detector DB + reconocedor CTC mobile | Latino | ONNX | Apache 2.0 | Conversión no oficial de PP-OCR; sin métricas publicadas |
| PaddlePaddle/PP-OCRv3_mobile_det y latin_PP-OCRv5_mobile_rec | Mismos modelos en formato original | Latino | Paddle inference | Apache 2.0 | Origen oficial; requiere PaddlePaddle |
| PP-OCR server (variantes no mobile) | Detector + reconocedor de mayor tamaño | Multi-idioma | Paddle inference | Apache 2.0 | Mayor precisión a mayor coste; no incluido en este repositorio |
| Tesseract OCR | Motor OCR clásico | Muchos | Propio | Apache 2.0 | Alternativa madura en CPU; enfoque y arquitectura distintos, sin comparación directa disponible |

No se dispone de datos de rendimiento que permitan una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- No es una versión oficial de PaddlePaddle; el autor lo declara explícitamente y no ofrece soporte ni garantías más allá de la licencia Apache 2.0.
- Solo cubre escritura latina; no se debe esperar reconocimiento de cirílico, árabe, CJK ni otros alfabetos con estos ficheros.
- Al ser variantes mobile, la precisión será inferior a las variantes server de PP-OCR en documentos complejos, texto manuscrito o imágenes de baja calidad; no hay métricas publicadas que cuantifiquen esta diferencia.
- Riesgo de errores de reconocimiento en caracteres ambiguos (O/0, l/1, I) y en texto muy pequeño o con ruido, inherente a los modelos CTC mobile.
- No se documentan sesgos específicos, pero al derivar de un corpus de entrenamiento no especificado en la model card, no puede evaluarse su comportamiento en dominios concretos.
- El repositorio declara 0.0 GB de tamaño, lo que puede indicar que los ficheros ONNX no están efectivamente alojados o que la medición no se ha actualizado; conviene verificar la descarga antes de integrarlo en producción.
- Al redistribuir, es obligatorio conservar el fichero `LICENSE` y el aviso de atribución a PaddlePaddle Authors.
- Fijar la dependencia por commit, no por rama, tal como recomienda el autor, para garantizar la integridad de los ficheros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ducphamhoang/panel-ocr-latin-ocr-onnx
- Modelo original detector: https://huggingface.co/PaddlePaddle/PP-OCRv3_mobile_det
- Modelo original reconocedor: https://huggingface.co/PaddlePaddle/latin_PP-OCRv5_mobile_rec
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Herramienta de conversión paddle2onnx: https://github.com/PaddlePaddle/paddle2onnx
- ONNX Runtime: https://onnxruntime.ai/
