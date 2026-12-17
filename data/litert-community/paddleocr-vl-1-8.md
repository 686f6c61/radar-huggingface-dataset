# litert-community/PaddleOCR-VL-1.8

## Resumen

PaddleOCR-VL-1.8 es un modelo de vision-lenguaje (VLM) especializado en reconocimiento optico de caracteres y analisis de documentos, desarrollado originalmente por PaddlePaddle y empaquetado por la comunidad litert-community para su ejecucion en dispositivos. Este archivo concreto es la version cuantizada y convertida al formato LiteRT-LM (`PaddleOCR-VL-1.8-560.litertlm`, 1,39 GB), disenada para inferencia en el borde (on-device) en moviles, portatiles con GPU integrada y equipos de escritorio.

El modelo resuelve tareas de extraccion estructurada de informacion a partir de una imagen: transcripcion de texto (`OCR:`), reconocimiento de tablas (`Table Recognition:`), localizacion de texto con coordenadas (`Spotting:`) y conversion de formulas matematicas a LaTeX (`Formula Recognition:`). La model card menciona tambien `Chart Recognition:` y `Seal Recognition:` en el modelo original, aunque no se han probado con este archivo.

Su relevancia actual radica en que permite procesar documentos en local sin conexion a la nube, con un tamano de 1,39 GB y verificado en telefonos como Pixel 11 Pro y Galaxy S26, ademas de Mac con Apple M4 Max y Linux x86-64. El runtime redimensiona la imagen a 560x560 antes de la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language Model (VLM) multimodal; no se detalla la arquitectura interna |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Version cuantizada empaquetada como `.litertlm`; no se detallan los esquemas exactos |
| Idiomas soportados | no disponible (las pruebas documentadas son en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), un unico archivo de 1,39 GB |

## Arquitectura y entrenamiento

El modelo base es PaddlePaddle/PaddleOCR-VL-1.8, un VLM para analisis de documentos. Este archivo es una conversion cuantizada a LiteRT-LM, la libreria de Google AI Edge para ejecucion de modelos en el dispositivo. El propio modelo base forma parte de un pipeline mas amplio que incluye un modelo de layout (PP-DocLayoutV4), que **no** esta incluido en este archivo: el usuario debe proporcionar imagenes ya recortadas (una pagina, una formula, un bloque de ecuaciones).

El runtime LiteRT-LM ejecuta el modelo de lenguaje en la GPU y el codificador de vision en la CPU (con `--backend cpu` como alternativa sin GPU). La imagen se redimensiona internamente a 560x560. La model card no proporciona datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO.

## Capacidades

- Reconocimiento de texto en imagenes (`OCR:`), con fidelidad verificada frente al modelo original en float32 en cuatro de cinco paginas de prueba.
- Reconocimiento de tablas (`Table Recognition:`), devolviendo todas las celdas de una tabla de prueba; se recomienda este prompt en lugar de `OCR:` para tablas.
- Localizacion de texto con coordenadas de caja (`Spotting:`); las coordenadas pueden diferir en 1 o 2 unidades respecto al modelo original.
- Conversion de formulas matematicas a LaTeX (`Formula Recognition:`), con limitaciones documentadas en formulas impresas y manuscritas.
- Capacidades mencionadas en la model card del modelo original pero no probadas en este archivo: `Chart Recognition:` y `Seal Recognition:`.
- Procesamiento multimodal imagen-texto a texto (pipeline `image-text-to-text`).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de documentos en movil sin conexion: el modelo cabe en 1,39 GB y se ha verificado en Pixel 11 Pro y Galaxy S26, lo que permite transcribir facturas, notas o avisos directamente en el telefono sin enviar imagenes a la nube.
- Extraccion de tablas de informes y extractos: con el prompt `Table Recognition:` se recuperan todas las celdas de una tabla, adecuado para convertir tablas impresas en datos estructurados en pipelines locales.
- Conversion de formulas a LaTeX en aplicaciones educativas: la app de ejemplo Formula Reader (Android) enmarca una formula con la camara y devuelve su LaTeX tipografiado, util para estudiantes e investigadores que digitalizan apuntes.
- Procesamiento por lotes de paginas en servidores Linux: la model card verifica coincidencia exacta de texto y token IDs con el modelo original en Linux x86-64 con CPU, lo que permite integrarlo en pipelines de digitalizacion de archivos.
- Localizacion de texto con coordenadas (`Spotting:`) para tareas de layout o anotacion: util para construir conjuntos de datos etiquetados o para resaltar regiones de texto en una interfaz.
- Reconocimiento de etiquetas y avisos impresos: la model card prueba una etiqueta de paquete y un aviso de biblioteca, escenarios tipicos de logistica y gestion documental en el borde.
- Escaneo de formulas manuscritas sencillas: con matices (una linea manuscrita fallo en todos los intentos, pero dos ecuaciones cortas en pizarra se leyeron correctamente).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si documenta una verificacion cualitativa frente al modelo original en float32 con cinco paginas de prueba en ingles:

| Configuracion | Runtime | `OCR:`, cinco paginas | `Table Recognition:`, pagina de tabla |
|---|---|---|---|
| Linux x86-64, CPU | litert-lm 0.19.2, Python | Mismo texto y token IDs que el original | Mismo texto y token IDs |
| Mac Apple M4 Max (LM en GPU, vision en CPU) | LiteRT-LM 0.19.1, C API | Mismo texto | Mismo texto |
| Pixel 11 Pro, CPU | LiteRT-LM 0.19.1, C API | Mismo texto | Mismo texto |
| Pixel 11 Pro (LM en GPU, vision en CPU) | LiteRT-LM 0.19.1, C API | Mismo texto | Mismo texto |

Ademas, frente a las paginas originales: la respuesta de la pagina de informe contiene las 10 cadenas verificadas (titulo, seis cifras, fecha, correo y telefono) y `Table Recognition:` devuelve todas las celdas. Con `Spotting:` algunas coordenadas difieren en 1 o 2 unidades. Frente al modelo original a su resolucion nativa, el texto de `OCR:` coincide en cuatro de cinco paginas; en la quinta, este archivo escribe un espacio donde el original escribe un salto de linea.

## Requisitos de hardware

- VRAM/RAM: el archivo pesa 1,39 GB; la model card no detalla requisitos de memoria en ejecucion.
- GPU recomendadas: no se especifican modelos de GPU de escritorio; se ha verificado en Pixel 11 Pro, Galaxy S26, Mac con Apple M4 Max y Linux x86-64.
- Cabe en dispositivos moviles de gama alta (Pixel 11 Pro, Galaxy S26) y en Mac con chip Apple M4 Max.
- Opciones de despliegue: `litert-lm` 0.19.2 (Python 3.10 o superior), API C de LiteRT-LM 0.19.1, y app Android de ejemplo Formula Reader.
- Modos de ejecucion: `--backend gpu --vision-backend cpu` (recomendado) o `--backend cpu` sin GPU. El codificador de vision en GPU falla con `CONV_2D: Unsupported quantization scale size`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, el modelo base PaddlePaddle/PaddleOCR-VL-1.8 (en Transformers, float32) es la alternativa directa, con mayor fidelidad en algunos casos pero sin el empaquetado on-device de LiteRT-LM.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/PaddleOCR-VL-1.8 | no disponible | no disponible | LiteRT-LM (1,39 GB) | Apache 2.0 | Hugging Face, litert-lm |
| PaddlePaddle/PaddleOCR-VL-1.8 | no disponible | no disponible | Transformers (float32) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El codificador de vision en GPU falla en Mac y en Pixel 11 Pro; es obligatorio usar `--vision-backend cpu`.
- Solo admite una imagen al inicio de una conversacion nueva, sin system prompt; con un prompt solo de texto y una pregunta de seguimiento devolvio una respuesta incorrecta sin error.
- No incluye el modelo de layout PP-DocLayoutV4 del pipeline completo; las imagenes deben recortarse manualmente.
- Descargas incompletas: litert-lm 0.19.2 puede reutilizar un archivo incompleto en `~/.litert-lm/cache/huggingface/litert-community/PaddleOCR-VL-1.8/` sin comprobar su tamano; hay que borrarlo y volver a ejecutar.
- Copias antiguas del archivo en cache se reutilizan sin verificar contra el repositorio; la model card indica comprobar el SHA-256.
- `Formula Recognition:` falla en algunas formulas impresas (ruido en el escaneo, bordes que cortan simbolos) y en una linea manuscrita probada; conviene encuadrar la formula aislada y con margen blanco.
- Para tablas, `OCR:` omite algunas celdas (cuatro conteos de unidades en la pagina de prueba); usar `Table Recognition:`.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos; las pruebas se limitaron a cinco paginas en ingles, por lo que el rendimiento en otros idiomas no esta verificado.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base PaddlePaddle/PaddleOCR-VL-1.8.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/PaddleOCR-VL-1.8
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- App de ejemplo Formula Reader: https://github.com/john-rocky/LiteRT-Models/tree/main/paddleocr-formula
