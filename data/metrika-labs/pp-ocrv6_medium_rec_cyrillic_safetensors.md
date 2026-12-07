# metrika-labs/PP-OCRv6_medium_rec_cyrillic_safetensors

## Resumen

PP-OCRv6_medium_rec_cyrillic_safetensors es un modelo de reconocimiento optico de caracteres (OCR) especializado en texto cirilico, desarrollado por Metrika Labs como un ajuste fino (fine-tuning) del reconocimiento de PP-OCRv6 Medium de PaddlePaddle. Resuelve el problema de la transcripcion de texto impreso y manuscrito en alfabeto cirilico, un nicho tradicionalmente mal cubierto por los modelos OCR genericos, que suelen estar optimizados para latin, chino o ingles.

El modelo es un reconocedor de texto (etapa de recognition dentro de un pipeline OCR de dos fases: deteccion + reconocimiento) con 15.729.524 parametros, un tamano muy contenido que lo hace apto para inferencia en CPU y en GPUs de consumo. Se distribuye en formato safetensors con licencia Apache 2.0 y se integra con la libreria PaddleOCR, ademas de disponer de una variante ONNX para RapidOCR.

Es relevante ahora porque cubre once idiomas cirilicos (ruso, kazajo, bielorruso, uzbeko, tayiko, ucraniano, bulgaro, serbio, tatar, kirguis y mongol) con un unico modelo ligero, entrenado sobre 27 millones de ejemplos de documentos reales e imagenes sinteticas. Esto lo convierte en una pieza practica para digitalizacion documental en entornos de habla rusa y de Asia Central sin depender de APIs comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto PP-OCRv6 (familia PaddleOCR); detalles internos de capas no disponibles |
| Parametros totales | 15.729.524 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje; procesa imagenes de linea de texto) |
| Tipos de cuantizacion | no disponible en esta variante; existe variante ONNX para inferencia en CPU |
| Idiomas soportados | ru, kk, be, uz, tg, uk, bg, sr, tt, ky, mn (la model card menciona ademas macedonio, bashkir, osetio, chuvasio, checheno, yakuto, avar y otras lenguas cirilicas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tambien disponible en ONNX en otro repositorio) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia PP-OCRv6 de PaddlePaddle, una linea de reconocedores de texto ligeros y rapidos disenados para OCR de produccion. Se trata de un ajuste fino del checkpoint PaddlePaddle/PP-OCRv6_medium_rec sobre un corpus cirilico, por lo que hereda la arquitectura del reconocedor base (no se detalla en la informacion disponible el tipo exacto de backbone ni el numero de capas). El modelo opera sobre recortes de linea de texto ya detectados por un modelo de deteccion separado (PP-OCRv6_medium_det en el pipeline de ejemplo).

El entrenamiento lo realizo Metrika Labs sobre 27 millones de ejemplos variados de texto impreso y manuscrito, combinando escaneos de documentos reales e imagenes sinteticas. La model card no especifica el desglose exacto del dataset, el numero de tokens (no aplica a un modelo de vision) ni si se emplearon tecnicas de RLHF o DPO (no disponibles). Como innovacion practica, el pipeline de ejemplo incluye un ajuste del preprocesado de redimensionado (ReisizeNorm) para mejorar la relacion de aspecto de las lineas de texto antes de la inferencia.

## Capacidades

- Reconocimiento de texto impreso en alfabeto cirilico para once idiomas declarados y otras lenguas cirilicas adicionales.
- Reconocimiento de texto manuscrito, actualmente solo en ruso; funciona bien con escritura clara pero puede fallar con cursiva o trazos poco legibles.
- Salida de texto con puntuacion de confianza (score) por linea reconocida.
- Integracion con el pipeline completo de PaddleOCR (deteccion + reconocimiento) mediante la opcion engine="transformers".
- Inferencia en CPU mediante la variante ONNX con RapidOCR.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: es un modelo puramente perceptivo de imagen a texto.
- No dispone de modo thinking, vision general, audio ni generacion de lenguaje libre.

## Casos de uso

- Digitalizacion de documentos administrativos en ruso y lenguas de Asia Central: el modelo transcribe lineas de texto escaneado con alta fidelidad y devuelve scores de confianza, lo que permite marcar lineas dudosas para revision humana.
- Procesamiento de facturas y formularios en cirilico: integrado en un pipeline de deteccion + reconocimiento, extrae los campos textuales de documentos estructurados antes de pasarlos a un extractor de entidades.
- Archivado masivo de prensa historica: su tamano reducido (0,1 GB) y su capacidad de ejecucion en CPU permiten procesar grandes volumenes de escaneos sin coste de GPU.
- OCR en dispositivos con recursos limitados: al tener unos 15,7 millones de parametros, puede desplegarse en servidores modestos o entornos edge para lectura de texto en imagenes.
- Digitalizacion de manuscritos en ruso: aunque con cautela por las limitaciones en cursiva, resulta util para transcribir notas y formularios manuscritos claros.
- Normalizacion de texto multilingue para busqueda y recuperacion: convertir imagenes de documentos en texto indexable para motores de busqueda internos en organizaciones con documentacion en varias lenguas cirilicas.
- Preprocesado para pipelines de NLP: servir de etapa OCR previa a modelos de lenguaje o clasificadores que operen sobre texto ruso o kazajo, evitando depender de servicios OCR comerciales.

## Benchmarks y rendimiento

La model card publica graficas de benchmark (benchmark multilingue cirilico y benchmark en ruso) y enlaza el dataset ru-ocr-benchmark-hard, pero no se incluyen en la informacion proporcionada los valores numericos de esas tablas. El unico dato cualitativo concreto es un ejemplo de muestra: para la imagen de ejemplo, PP-OCRv6 Medium reconoce "Мир меняется быстро" con score 0,9882, frente a PP-OCRv6 Tiny que produce "Пир меняется быстро" con score 0,8412.

No se han publicado resultados numericos de benchmarks (tipo MMLU, HumanEval o GSM8K, no aplicables a un modelo OCR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de MB para un modelo de 15,7 millones de parametros en precision FP32; no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se especifican modelos concretos en la informacion disponible.
- Cabe holgadamente en GPUs de consumo (por ejemplo, gama RTX consumer) e incluso en CPU.
- Opciones de despliegue: PaddleOCR con engine="transformers" (GPU recomendada), RapidOCR con la variante ONNX (CPU recomendada), y el ecosistema PaddlePaddle.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| PP-OCRv6_medium_rec_cyrillic (este) | 15,7 M | 11 cirilicos | safetensors / ONNX | Apache 2.0 | Fine-tune cirilico de PP-OCRv6 Medium |
| PP-OCRv6_medium_rec (base PaddlePaddle) | no disponible | Multilingue generico | PaddlePaddle | Apache 2.0 | Modelo base sin especializacion cirilica |
| PP-OCRv6_tiny_rec_cyrillic (Metrika Labs) | no disponible | Cirilico | safetensors / ONNX | Apache 2.0 | Variante mas pequena y rapida, menor precision (ver ejemplo de muestra) |

No se dispone de datos de benchmarks comparativos numericos ni de otros modelos OCR cirilicos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El reconocimiento de texto manuscrito solo esta soportado en ruso y puede fallar con cursiva o escritura poco legible.
- Es un modelo de reconocimiento, no de deteccion: requiere un modelo de deteccion separado (PP-OCRv6_medium_det) para localizar las lineas de texto.
- No es un modelo de lenguaje: no genera texto libre, no razona y no admite tool calling ni agentes.
- Posibles sesgos derivados del corpus de entrenamiento (documentos reales y sinteticos), con cobertura desigual entre los distintos idiomas cirilicos.
- Riesgo de errores de transcripcion en imagenes de baja calidad, con distorsiones o defectos de impresion; conviene usar los scores de confianza para filtrar.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base PaddlePaddle/PP-OCRv6_medium_rec.
- La model card no documenta el desglose del dataset ni evaluaciones numericas publicas, lo que limita la validacion independiente del rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic_safetensors
- Variante ONNX para CPU (RapidOCR): https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic_onnx
- Variante Tiny ONNX: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic_onnx
- Variante Medium para GPU (PaddlePaddle): https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic
- Variante Tiny para GPU: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic
- Coleccion Cyrillic OCR: https://huggingface.co/collections/metrika-labs/cyrillic-ocr
- Repositorio GitHub: https://github.com/metrika-labs/PP-OCRv6_rec_cyrillic
- Dataset de benchmark en ruso: https://huggingface.co/datasets/metrika-labs/ru-ocr-benchmark-hard
- Dataset de manuscritos HWR200: https://huggingface.co/datasets/AntiplagiatCompany/HWR200
- Repositorio original PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio RapidOCR: https://github.com/RapidAI/RapidOCR
