# metrika-labs/PP-OCRv6_medium_rec_cyrillic_safetensors

## Resumen

PP-OCRv6_medium_rec_cyrillic_safetensors es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto cirílico, tanto impreso como manuscrito. Lo desarrolla Metrika Labs como un ajuste fino (fine-tuning) del modelo base PaddlePaddle/PP-OCRv6_medium_rec, y se distribuye en formato safetensors para su uso con PaddleOCR y la librería Transformers. Resuelve el problema de la baja cobertura de los OCR genéricos en alfabetos cirílicos de Asia Central y Europa del Este, un nicho con pocos modelos de calidad disponibles.

El modelo es un reconocedor de texto (rec), no un pipeline completo: recibe recortes de líneas de texto y devuelve la cadena reconocida junto con una puntuación de confianza. Con 15,7 millones de parámetros y un repositorio de apenas 0,1 GB, está diseñado para inferencia rápida tanto en CPU como en GPU. Se entrenó con 27 millones de ejemplos variados de texto impreso y manuscrito procedentes de escaneos reales e imágenes sintéticas.

Su relevancia actual radica en la combinación de licencia Apache 2.0, tamaño reducido y cobertura de once idiomas cirílicos declarados (ruso, kazajo, bielorruso, uzbeco, tayiko, ucraniano, búlgaro, serbio, tártaro, kirguís y mongol), lo que lo convierte en una pieza práctica para digitalización documental en esos mercados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor de texto PP-OCRv6 (CNN + capas de secuencia, familia PaddleOCR); detalles internos no disponibles |
| Parametros totales | 15.729.524 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen con forma 3x48x640 por defecto) |
| Tipos de cuantizacion | No disponible en esta versión safetensors; existen variantes ONNX para CPU (RapidOCR) |
| Idiomas soportados | ru, kk, be, uz, tg, uk, bg, sr, tt, ky, mn (la model card menciona además macedonio, bashkir, osetio, chuvasio, checheno, yakuto y avar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia PP-OCRv6 de PaddlePaddle, compuesta por reconocedores de texto ligeros orientados a velocidad. La arquitectura exacta (número de capas, tipo de backbone, mecanismo de decodificación CTC o attention) no se detalla en la información disponible; la model card solo indica que es un reconocedor de texto de la familia PP-OCRv6 y que se usa a través de PaddleOCR con el motor de Transformers.

El ajuste fino lo realizó Metrika Labs sobre 27 millones de ejemplos variados de texto impreso y manuscrito, procedentes de escaneos reales de documentos e imágenes sintéticas. No se especifica en la información proporcionada si hubo etapas de RLHF, DPO ni la composición exacta del dataset. Un detalle relevante: el soporte de texto manuscrito se limita actualmente al ruso, y funciona bien con escritura clara pero puede fallar con cursiva o caligrafía poco legible.

## Capacidades

- Reconocimiento de texto impreso en once idiomas cirílicos declarados, con cobertura adicional de otras lenguas que usan alfabeto cirílico.
- Reconocimiento de texto manuscrito en ruso (solo escritura clara; la cursiva es propensa a errores).
- Salida de texto con puntuación de confianza por línea reconocida (rec_texts y rec_scores).
- Integración con el pipeline completo de PaddleOCR (detección + reconocimiento) mediante el modelo de detección PP-OCRv6_medium_det.
- Ejecución en CPU mediante variantes ONNX con RapidOCR, y en GPU con PaddlePaddle.
- Preprocesado configurable de la imagen de entrada (redimensionado y normalización a 3x48x640, con relación de aspecto adaptativa).
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni multimodalidad más allá de la lectura de imagen a texto.

## Casos de uso

- Digitalización de archivos y documentos históricos en ruso y otras lenguas cirílicas: el modelo reconoce líneas de texto escaneadas y devuelve la transcripción con confianza, adecuado para pipelines de preservación documental donde el texto impreso predomina.
- Procesamiento de facturas y formularios en mercados de Asia Central (Kazajistán, Uzbekistán, Kirguistán): con 15,7 M de parámetros puede ejecutarse en CPU dentro de servidores modestos y procesar lotes de recortes de líneas a bajo coste.
- Extracción de matrículas, direcciones y campos de texto en aplicaciones móviles: la variante ONNX con RapidOCR permite inferencia en CPU en dispositivos sin GPU, con latencia baja gracias al tamaño reducido del modelo.
- Análisis de correspondencia manuscrita en ruso: útil para digitalizar notas y formularios rellenados a mano con escritura legible, con la advertencia de que la cursiva compleja genera errores.
- Enriquecimiento de corpus para NLP en lenguas cirílicas de bajos recursos (tártaro, kirguís, mongol): permite convertir imágenes de texto en datos textuales para entrenar o evaluar otros modelos.
- Moderación y búsqueda en archivos fotográficos: indexación de texto contenido en imágenes (capturas, fotos de documentos) para búsqueda posterior, ejecutable en infraestructura sin GPU.
- Integración en pipelines de PaddleOCR existentes: sustituye el reconocedor por defecto por uno especializado en cirílico sin cambiar la lógica de detección, lo que reduce el coste de migración.

## Benchmarks y rendimiento

La model card incluye gráficas de resultados en benchmarks de OCR cirílico multilingüe y en ruso (conjunto ru-ocr-benchmark-hard), pero los valores numéricos no se recogen en la información textual proporcionada. Por tanto:

No se han publicado resultados de benchmarks numéricos en la información disponible; solo se referencian gráficas comparativas en la model card y el dataset de evaluación ru-ocr-benchmark-hard.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamaño del modelo (15,7 M de parámetros, ~63 MB en fp32); en la práctica, el consumo lo domina el framework, no los pesos.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo es tan pequeño que una RTX 4090, A100 o H100 quedan sobredimensionadas para una sola instancia. Es más eficiente agrupar peticiones en lote.
- Cabe en cualquier GPU de consumo, e incluso en CPU: la model card recomienda explícitamente las variantes ONNX con RapidOCR para CPU y PaddlePaddle para GPU.
- Opciones de despliegue: PaddleOCR con motor Transformers (esta versión safetensors), PaddlePaddle nativo, y ONNX Runtime mediante RapidOCR para CPU.
- Latencia y throughput: no se proporcionan cifras en la información disponible; por el tamaño del modelo se espera un throughput alto en lote, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas cirílicos | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| PP-OCRv6_medium_rec_cyrillic (este) | 15,7 M | 11 declarados + otros | safetensors, ONNX | Apache 2.0 | Ajuste fino de Metrika Labs sobre PP-OCRv6 |
| PP-OCRv6_medium_rec (base) | No disponible | No especificado | PaddlePaddle | Apache 2.0 (PaddleOCR) | Modelo base sin especialización cirílica |
| PP-OCRv6_small_rec_cyrillic | No disponible | Mismos idiomas | safetensors, ONNX | Apache 2.0 | Variante más ligera de la misma familia |
| PP-OCRv6_tiny_rec_cyrillic | No disponible | Mismos idiomas | safetensors, ONNX | Apache 2.0 | Variante mínima para CPU |

No se dispone de datos de benchmarks numéricos para comparar el rendimiento relativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El reconocimiento de texto manuscrito solo está soportado en ruso; para el resto de idiomas el modelo está pensado para texto impreso.
- Incluso en ruso, la escritura cursiva o poco legible puede producir errores; la model card lo advierte explícitamente.
- Es un reconocedor de líneas, no un pipeline completo: requiere un modelo de detección (PP-OCRv6_medium_det) y preprocesado adecuado para funcionar sobre documentos completos.
- Riesgo de alucinación en OCR: en imágenes de baja calidad, con defectos de impresión o distorsiones, el modelo puede generar texto plausible pero incorrecto; conviene usar el umbral de rec_scores para filtrar.
- No se documentan sesgos específicos por idioma ni evaluaciones por lengua individual; la cobertura de lenguas de bajos recursos (tártaro, kirguís, mongol) puede ser desigual.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias de PaddleOCR deben revisarse por separado.
- La fecha de creación del repositorio (2026-11-08) y actualización (2026-12-13) son posteriores a la fecha de esta ficha; verificar el estado actual del repositorio antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic_safetensors
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
- Variante ONNX media (recomendada para CPU): https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic_onnx
- Variante ONNX small: https://huggingface.co/metrika-labs/PP-OCRv6_small_rec_cyrillic_onnx
- Variante ONNX tiny: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic_onnx
- Variante PaddlePaddle media (GPU): https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic
- Variante PaddlePaddle small: https://huggingface.co/metrika-labs/PP-OCRv6_small_rec_cyrillic
- Variante PaddlePaddle tiny: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic
- Colección Cyrillic OCR: https://huggingface.co/collections/metrika-labs/cyrillic-ocr
- Repositorio GitHub: https://github.com/metrika-labs/PP-OCRv6_rec_cyrillic
- Dataset de benchmark ruso: https://huggingface.co/datasets/metrika-labs/ru-ocr-benchmark-hard
- Dataset de manuscritos HWR200: https://huggingface.co/datasets/AntiplagiatCompany/HWR200
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio RapidOCR: https://github.com/RapidAI/RapidOCR
