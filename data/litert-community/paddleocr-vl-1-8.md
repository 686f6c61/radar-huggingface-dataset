# litert-community/PaddleOCR-VL-1.8

## Resumen

PaddleOCR-VL-1.8 es el modelo de reconocimiento del pipeline de análisis documental PaddleOCR-VL, desarrollado por PaddlePaddle. Esta ficha concreta corresponde a la conversión realizada por la comunidad litert-community a formato LiteRT-LM, empaquetada en un único fichero de 1,39 GB (`PaddleOCR-VL-1.8-560.litertlm`) pensado para ejecución en dispositivo (on-device) en móviles, portátiles y equipos de escritorio sin GPU dedicada. El modelo resuelve tareas de lectura estructurada de imágenes de documentos: extracción de texto, reconocimiento de tablas, detección de texto con coordenadas de caja y conversión de fórmulas a LaTeX.

La relevancia de esta conversión es que traslada un modelo de visión-lenguaje de análisis documental a un runtime ligero (LiteRT-LM) que funciona en hardware de consumo, con verificaciones documentadas de paridad de salida frente al modelo original en float32 (mismos IDs de token en CPU Linux, Mac M4 Max y Pixel 11 Pro). El modelo procesa una única imagen redimensionada a 560×560 píxeles y genera la respuesta en modo greedy.

No se dispone de información sobre el número de parámetros, longitud de contexto, arquitectura interna detallada ni idiomas soportados en la documentación proporcionada; el fichero conversión está etiquetado como base del modelo original PaddlePaddle/PaddleOCR-VL-1.8, del que hereda la licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM) con encoder de visión y modelo de lenguaje; arquitectura interna no detallada en la información disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Conversión a LiteRT-LM; el fichero empaquetado no especifica el esquema de cuantización exacto (se menciona un error de "unsupported quantization scale size" en el encoder de visión al ejecutarlo en GPU, lo que indica cuantización presente) |
| Idiomas soportados | no disponible (las pruebas documentadas usan únicamente páginas en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base original en formato no especificado |
| Tamaño del fichero | 1,39 GB (`PaddleOCR-VL-1.8-560.litertlm`) |
| Tamaño del repositorio | 2,8 GB |
| Resolución de entrada | 560×560 píxeles (el runtime redimensiona la imagen) |
| Pipeline | image-text-to-text |
| Librería | litert-lm (versión 0.19.2 recomendada) |

## Arquitectura y entrenamiento

El modelo es un VLM multimodal que combina un encoder de visión con un modelo de lenguaje para producir texto a partir de una imagen y un prompt de tarea. En la conversión LiteRT-LM, el modelo de lenguaje se ejecuta en GPU y el encoder de visión en CPU (configuración recomendada), o ambos en CPU si no hay GPU disponible. El runtime redimensiona la imagen de entrada a 560×560 píxeles antes de la inferencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas del modelo original en la documentación proporcionada. La model card de la conversión se centra en la verificación de paridad: en Linux x86-64 con CPU, el modelo produce el mismo texto e IDs de token que el modelo original en Transformers (float32) con los mismos 560×560 píxeles, incluyendo el token de fin; en Mac M4 Max y Pixel 11 Pro (CPU y GPU para el LM) el texto coincide. En `Spotting:`, algunas coordenadas de caja difieren en 1 o 2 unidades respecto al original. El pipeline completo original incluye un modelo de layout (PP-DocLayoutV4) que no está incluido en este fichero.

## Capacidades

- Reconocimiento de texto (`OCR:`) sobre imágenes de páginas de documentos.
- Reconocimiento de tablas (`Table Recognition:`), devolviendo todas las celdas de la tabla; en la página de prueba, `OCR:` omitía cuatro recuentos de unidades, por lo que se recomienda usar el prompt específico de tablas.
- Detección de texto con coordenadas de caja (`Spotting:`), con pequeñas diferencias de 1-2 unidades en algunas cajas respecto al modelo original.
- Reconocimiento de fórmulas y conversión a LaTeX (`Formula Recognition:`).
- La model card del modelo original menciona también `Chart Recognition:` y `Seal Recognition:`, no probados con este fichero.
- Procesamiento de una única imagen por conversación, en el primer mensaje de usuario, sin system prompt.
- Decodificación greedy con `--top-k 1` y límite de 512 tokens en las pruebas documentadas.
- Ejecución on-device en Android (Pixel 11 Pro, Galaxy S26), macOS (Apple M4 Max) y Linux x86-64.
- No se documentan capacidades de tool calling, agentes, multi-step reasoning ni audio.

## Casos de uso

- Digitalización de documentos en móvil: el modelo cabe en un fichero de 1,39 GB y se ejecuta en un Pixel 11 Pro o Galaxy S26, lo que permite extraer texto de páginas fotografiadas sin conexión a un servidor.
- Extracción de tablas de informes y facturas: con el prompt `Table Recognition:` devuelve todas las celdas de una tabla, adecuado para pipelines de contabilidad o extracción de datos estructurados en dispositivo.
- Conversión de fórmulas a LaTeX en aplicaciones educativas: la app de ejemplo Formula Reader encuadra una fórmula en una foto y devuelve el LaTeX tipografiado en el propio teléfono; útil para estudiantes e investigadores que digitalizan apuntes o papers.
- Procesamiento de documentos sensibles sin salida a la nube: al ejecutarse localmente en portátil (Mac M4 Max) o móvil, permite tratar avisos de biblioteca, etiquetas de paquetería o notas de reunión sin enviar imágenes a un servicio externo.
- Detección de texto con coordenadas (`Spotting:`) para sistemas de indexación o anotación: las cajas devueltas permiten localizar cadenas en la página, con la advertencia de desviaciones de 1-2 unidades frente al modelo original.
- Automatización de lectura de etiquetas y avisos: la página de etiqueta de paquetería y el aviso de biblioteca de las pruebas muestran que el modelo recupera cadenas verificadas (encabezado, cifras, fecha, correo y teléfono) en una sola pasada.
- Integración en apps Android mediante el runtime LiteRT-LM (C API) con el modelo de lenguaje en GPU y el encoder de visión en CPU, para asistentes de lectura de documentos embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card documenta únicamente verificaciones de paridad cualitativa:

| Configuración | Runtime | `OCR:` (5 páginas) | `Table Recognition:` (página de tabla) |
|---|---|---|---|
| Linux x86-64, CPU | litert-lm 0.19.2, Python | Mismo texto e IDs de token que el original, incluido token de fin | Mismo texto e IDs de token |
| Mac Apple M4 Max, LM en GPU y visión en CPU | LiteRT-LM 0.19.1, C API | Mismo texto | Mismo texto |
| Pixel 11 Pro, CPU | LiteRT-LM 0.19.1, C API | Mismo texto | Mismo texto |
| Pixel 11 Pro, LM en GPU y visión en CPU | LiteRT-LM 0.19.1, C API | Mismo texto | Mismo texto |

En la página de informe, la respuesta contiene las 10 cadenas verificadas (encabezado, seis cifras, fecha, correo y teléfono). Frente al modelo original a su propia resolución, el texto de `OCR:` coincide en cuatro de las cinco páginas; en la quinta, este fichero escribe un espacio donde el original escribe un salto de línea.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero pesa 1,39 GB; el repositorio completo ocupa 2,8 GB. No se especifica el consumo de memoria en inferencia.
- GPU recomendadas: no se detallan modelos concretos; se documenta ejecución en Apple M4 Max (LM en GPU) y Pixel 11 Pro (LM en GPU). El encoder de visión debe ejecutarse en CPU.
- Cabe en hardware de consumo: sí, se ha ejecutado en Pixel 11 Pro, Galaxy S26, Mac con M4 Max y Linux x86-64.
- Opciones de despliegue: LiteRT-LM 0.19.2 (CLI `litert-lm run` con `--from-huggingface-repo`), C API de LiteRT-LM, y app Android de ejemplo (Formula Reader). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Configuración recomendada: `--backend gpu --vision-backend cpu --top-k 1`; sin GPU, `--backend cpu`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones (parámetros, contexto) de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PaddleOCR-VL-1.8 (LiteRT-LM, esta ficha) | no disponible | no disponible | Apache 2.0 | Hugging Face, LiteRT-LM |
| PaddlePaddle/PaddleOCR-VL-1.8 (original) | no disponible | no disponible | Apache 2.0 | Hugging Face, Transformers |
| Alternativas de OCR/VLM | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El encoder de visión falla en GPU (`CONV_2D: Unsupported quantization scale size`) en Mac y en la primera versión del fichero en Pixel 11 Pro; debe mantenerse `--vision-backend cpu`.
- Solo admite una imagen al inicio de una conversación nueva, sin system prompt; con un prompt de solo texto y una pregunta de seguimiento el fichero no dio error pero respondió incorrectamente. No se probaron system prompt ni una segunda imagen.
- Una descarga incompleta puede quedar en la caché (`~/.litert-lm/cache/huggingface/...`) sin verificación de tamaño y reutilizarse; hay que borrarla y repetir la ejecución. Los errores típicos son un bus error (código de salida 138 en Mac) o un log con "too large for file size".
- Si se descargó una copia anterior con el mismo nombre de fichero, debe borrarse de la caché; la versión actual se identifica por el SHA-256 indicado al final de la model card.
- En `Formula Recognition:`, encuadrar la fórmula sola: en una foto de placa, una caja ajustada a los símbolos o la foto completa dieron un símbolo erróneo; dos recortes del paper de Maxwell de 1865 dieron un símbolo erróneo cada uno (una mota leída como punto sobre β, y dV leído como dY). Una línea manuscrita se leyó mal en los tres intentos; dos ecuaciones cortas en pizarra se leyeron bien en minúsculas.
- En tablas, usar `Table Recognition:`: `OCR:` omite celdas (cuatro recuentos de unidades en la página de prueba).
- En `Spotting:`, algunas coordenadas de caja difieren en 1-2 unidades respecto al modelo original.
- El modelo de layout del pipeline completo (PP-DocLayoutV4) no está incluido en este fichero.
- Las pruebas documentadas son únicamente en inglés; no hay datos sobre otros idiomas.
- No se documentan sesgos, tasas de alucinación ni restricciones adicionales de la licencia Apache 2.0 más allá de las habituales de atribución.
- `Chart Recognition:` y `Seal Recognition:`, mencionados en la model card del original, no se probaron con este fichero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/PaddleOCR-VL-1.8
- Modelo base original: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- App Android de ejemplo Formula Reader: https://github.com/john-rocky/LiteRT-Models/tree/main/paddleocr-formula
