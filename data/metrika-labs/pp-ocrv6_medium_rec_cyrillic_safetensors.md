# metrika-labs/PP-OCRv6_medium_rec_cyrillic_safetensors

## Resumen

PP-OCRv6_medium_rec_cyrillic_safetensors es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto cirílico, tanto impreso como manuscrito. Lo desarrolla Metrika Labs a partir del modelo base PaddlePaddle/PP-OCRv6_medium_rec, sobre el que se ha realizado un ajuste fino con 27 millones de ejemplos de texto real y sintético. El modelo resuelve la transcripción de líneas de texto en imágenes de documentos escaneados para un conjunto amplio de lenguas que emplean el alfabeto cirílico.

Con 15.729.524 parámetros y un tamaño de repositorio de 0,1 GB, es un modelo deliberadamente ligero orientado a inferencia rápida en CPU y GPU. Su relevancia actual radica en cubrir un nicho poco atendido por los grandes modelos multimodales: el OCR de alta precisión en ruso y otras diez lenguas cirílicas, con pesos publicados en formato safetensors y licencia Apache 2.0, lo que facilita su integración en pipelines de digitalización documental.

El modelo forma parte de una familia (variantes tiny y medium) publicada por Metrika Labs, que también distribuye versiones ONNX para RapidOCR y pesos nativos para PaddlePaddle. Se integra en el ecosistema PaddleOCR mediante el motor de inferencia `transformers`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Reconocimiento de texto PP-OCRv6 (CNN + capas de secuencia, familia PaddleOCR) |
| Parámetros totales | 15.729.524 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento por línea de imagen, no de texto) |
| Tipos de cuantización | no disponible en la información proporcionada; existe variante ONNX para RapidOCR |
| Idiomas soportados | ru, kk, be, uz, tg, uk, bg, sr, tt, ky, mn (y otras lenguas cirílicas según la model card: macedonio, bashkir, osetio, chuvasio, checheno, yakuto, avar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también disponible en ONNX en otro repositorio) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto de la familia PP-OCRv6 de PaddlePaddle, una arquitectura ligera compuesta por un extractor de características convolucional seguido de un módulo de secuencia para la decodificación de la línea de texto. No es un transformer generativo ni un modelo multimodal: recibe una imagen de línea de texto recortada y devuelve la cadena reconocida junto con una puntuación de confianza por línea.

El ajuste fino lo realizó Metrika Labs sobre el modelo base PP-OCRv6_medium_rec, con un corpus de 27 millones de ejemplos variados de texto impreso y manuscrito procedentes de escaneos reales de documentos e imágenes sintéticas. La model card no detalla la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de OCR). El modelo reconoce manuscrito únicamente en ruso; para el resto de lenguas el soporte es de texto impreso.

## Capacidades

- Reconocimiento de texto impreso en once lenguas cirílicas declaradas: ruso, kazajo, bielorruso, uzbeko, tayiko, ucraniano, búlgaro, serbio, tártaro, kirguís y mongol.
- Reconocimiento de texto manuscrito en ruso (solo esta lengua), con buen rendimiento en escritura clara y posibles errores en cursiva o escritura poco legible.
- Salida de texto con puntuación de confianza por línea reconocida (`rec_scores`).
- Funcionamiento sobre imágenes con distorsiones, defectos de impresión y baja calidad, según los benchmarks publicados por el autor.
- Integración en pipeline completo de detección + reconocimiento con PaddleOCR.
- Inferencia en CPU mediante la variante ONNX y RapidOCR.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto libre: es un modelo puramente discriminativo de imagen a texto.

## Casos de uso

- Digitalización masiva de documentos escaneados en ruso y otras lenguas cirílicas: el modelo transcribe líneas de texto de facturas, contratos y formularios con alta precisión y bajo coste computacional, adecuado para procesar lotes grandes en CPU.
- Extracción de datos de archivos históricos y administrativos: al tolerar distorsiones y defectos de impresión, resulta útil para OCR de documentos envejecidos o de baja calidad de escaneo.
- Procesamiento de correspondencia y manuscritos en ruso: permite transcribir notas y formularios manuscritos claros, con la advertencia de que la cursiva puede degradar la precisión.
- Automatización de entrada de datos en sistemas de gestión documental (ERP, CRM): el modelo se integra en PaddleOCR para convertir imágenes de documentos en texto estructurado antes de su indexación.
- Indexación y búsqueda full-text de corpus multilingües cirílicos: la salida de texto permite alimentar motores de búsqueda o bases de datos documentales en kazajo, ucraniano, búlgaro, serbio, etc.
- Digitalización de publicaciones y prensa: reconocimiento de líneas de texto impreso en múltiples alfabetos cirílicos para proyectos de archivo digital o preservación.
- Despliegue en dispositivos con recursos limitados: con 15,7 millones de parámetros y una variante ONNX, puede ejecutarse en CPU sin GPU dedicada, lo que lo hace apto para edge computing o servidores modestos.

## Benchmarks y rendimiento

La model card incluye gráficas de benchmarks (benchmark cirílico multilingüe y benchmark en ruso sobre el dataset `ru-ocr-benchmark-hard`), pero los valores numéricos no están disponibles en el texto proporcionado; solo se muestra un ejemplo cualitativo de reconocimiento ("Мир меняется быстро" con puntuación 0,9989 para la variante medium frente a un error de la variante tiny con puntuación 0,8984).

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 15,7 millones de parámetros, el modelo ocupa del orden de decenas de MB en precisión FP32 y menos aún en FP16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier tarjeta moderna (RTX 3060, RTX 4090, A100, H100) es más que suficiente y el cuello de botella será el pipeline de detección de texto.
- Cabe en cualquier GPU consumer, e incluso en CPU y dispositivos de borde mediante la variante ONNX.
- Opciones de despliegue: PaddleOCR con motor `transformers` (recomendado para GPU), RapidOCR con ONNX (recomendado para CPU), y el ecosistema PaddlePaddle.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de 15,7 M de parámetros, se espera latencia de milisegundos por línea en CPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| PP-OCRv6_medium_rec_cyrillic (este) | 15,7 M | 11+ cirílicos | safetensors, ONNX | Apache 2.0 | Ajuste fino de Metrika Labs sobre PP-OCRv6 medium |
| PP-OCRv6_tiny_rec_cyrillic (Metrika Labs) | no disponible (menor) | 11+ cirílicos | safetensors, ONNX | Apache 2.0 | Variante más ligera y rápida, menor precisión (ejemplo: 0,8984 frente a 0,9989) |
| PaddlePaddle/PP-OCRv6_medium_rec (base) | no disponible | multilingüe general | PaddlePaddle | Apache 2.0 | Modelo base sin ajuste específico cirílico |
| Modelos OCR multimodales genéricos (p. ej. basados en VLM) | miles de millones | amplio | safetensors | variable | Mayor coste computacional; no comparables en eficiencia para OCR de línea |

No se dispone de datos numéricos de benchmarks para establecer una comparación cuantitativa con alternativas; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El reconocimiento de manuscrito solo está soportado en ruso; en el resto de lenguas el modelo está pensado para texto impreso.
- La escritura cursiva o poco legible puede producir errores de transcripción, incluso en ruso.
- Es un modelo de reconocimiento de líneas, no un modelo generativo: no razona, no responde preguntas ni soporta tool calling.
- Riesgo de alucinación bajo en el sentido generativo, pero puede producir sustituciones de caracteres en imágenes de baja calidad; la puntuación de confianza por línea permite filtrar resultados dudosos.
- La model card no detalla sesgos por lengua ni por tipo de documento; el rendimiento puede variar entre las distintas lenguas cirílicas según su representación en el corpus de entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificación, con obligación de conservar el aviso de licencia y atribución.
- Para producción se recomienda validar la precisión sobre el dominio documental concreto y aplicar umbrales de confianza sobre `rec_scores`.
- El ejemplo de uso de la model card incluye un parche manual del pipeline de preprocesado (`ReisizeNorm`); conviene revisar la compatibilidad con la versión de PaddleOCR instalada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic_safetensors
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
- Variante ONNX medium (RapidOCR): https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic_onnx
- Variante tiny ONNX (RapidOCR): https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic_onnx
- Variante medium PaddlePaddle (GPU): https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic
- Variante tiny PaddlePaddle: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic
- Repositorio GitHub: https://github.com/metrika-labs/PP-OCRv6_rec_cyrillic
- Dataset de benchmark en ruso: https://huggingface.co/datasets/metrika-labs/ru-ocr-benchmark-hard
- Dataset de manuscritos HWR200: https://huggingface.co/datasets/AntiplagiatCompany/HWR200
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio RapidOCR: https://github.com/RapidAI/RapidOCR
