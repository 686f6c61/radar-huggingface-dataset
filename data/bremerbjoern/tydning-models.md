# bremerbjoern/tydning-models

## Resumen

Tydning browser models es una colección de exportaciones a ONNX de modelos de Kraken, un framework de reconocimiento de texto en imágenes (HTR/OCR) basado en redes neuronales. El repositorio, publicado por bremerbjoern, no contiene un modelo único entrenado desde cero, sino un conjunto de conversiones de modelos de reconocimiento y segmentación de líneas de texto pensadas para ejecutarse en el navegador mediante ONNX Runtime Web. Su función es alimentar el lector in-browser de la aplicación Tydning.

Cada carpeta del repositorio agrupa un `model.onnx` y un `meta.json` con los parámetros de entrada (altura, canales, padding) y la lista de caracteres necesaria para la decodificación CTC. El repositorio incluye un localizador de líneas (segmentación) y seis modelos de reconocimiento especializados por script, época y tipo de escritura: desde latín de los siglos XVI a XXI hasta Kurrent alemán, Fraktur alemana y Fraktur sueca de 1626-1816.

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje generativo, sino de un paquete de modelos de visión para OCR/HTR histórico. Su interés principal reside en la posibilidad de ejecutar reconocimiento de escritura histórica directamente en el navegador, sin backend, y en la verificación de que las conversiones ONNX reproducen la salida de Kraken con una tolerancia de aproximadamente 1e-5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de Kraken exportadas a ONNX (segmentación de líneas y reconocimiento CTC) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX sin cuantizar declarada) |
| Idiomas soportados | Alemán (Kurrent, escritura mixta y Fraktur), sueco (Fraktur histórica), latín y multilingüe (ppocr_s); lista completa no disponible |
| Licencia | per-model (cada modelo conserva su licencia original: Apache-2.0, CC-BY-4.0, CC-BY-SA-4.0, CC0-1.0) |
| Formato de pesos | ONNX (`model.onnx`) con metadatos en `meta.json` e índice en `index.json` |

## Arquitectura y entrenamiento

Los modelos originales son modelos de Kraken, un framework de OCR/HTR que emplea redes neuronales con decodificación CTC para el reconocimiento de líneas de texto, más un modelo de segmentación para localizar líneas en la página. El repositorio no entrena modelos nuevos: exporta los pesos existentes a formato ONNX mediante el script `backend/tools/export_browser_models.py`, de modo que puedan ejecutarse con ONNX Runtime Web en el navegador.

No se dispone de información sobre el número de tokens, la composición de los datasets de entrenamiento ni sobre si se aplicaron técnicas de RLHF/DPO, ya que son datos propios de los modelos originales de Kraken y no se detallan en la model card. La única innovación técnica documentada es la propia conversión: la salida de los modelos ONNX coincide con la de Kraken con una diferencia de aproximadamente 1e-5, y el localizador de líneas presenta una diferencia media de 6e-5.

## Capacidades

- Segmentación de líneas de texto en imágenes de documentos mediante el modelo `blla` (localizador de líneas por defecto de Kraken).
- Reconocimiento de escritura manuscrita y texto impreso multilingüe con `ppocr_s`.
- Reconocimiento de escritura latina de los siglos XVI a XXI con `mccatmus`.
- Reconocimiento de escritura manuscrita Kurrent alemana con `kurrent`.
- Reconocimiento de escritura manuscrita alemana mixta con `de_hand`.
- Reconocimiento de texto impreso en Fraktur alemana con `de_print`.
- Reconocimiento de Fraktur sueca impresa de 1626-1816 con `sv_fraktur`.
- Ejecución en navegador mediante ONNX Runtime Web, sin necesidad de servidor.
- Decodificación CTC a partir de la lista de caracteres incluida en `meta.json`.
- No dispone de tool calling, agentes, razonamiento multi-step ni capacidades de lenguaje generativo.

## Casos de uso

- Digitalización de archivos históricos alemanes: el modelo `kurrent` permite transcribir manuscritos en escritura Kurrent, habitual en documentos alemanes de los siglos XVIII y XIX, directamente en una aplicación web sin infraestructura de servidor.
- Lectura de prensa histórica en Fraktur: `de_print` y `sv_fraktur` permiten extraer texto de publicaciones impresas en Fraktur alemana y sueca de los siglos XVII a XIX, útiles para proyectos de humanidades digitales.
- Corpus latino de los siglos XVI a XXI: `mccatmus` cubre un rango temporal amplio de escritura latina, adecuado para transcribir documentos académicos y eclesiásticos de distintas épocas.
- Aplicación de lectura en navegador: al ejecutarse con ONNX Runtime Web, los modelos permiten ofrecer un lector de documentos históricos que funciona en el cliente, reduciendo costes de backend y mejorando la privacidad de los documentos del usuario.
- Segmentación previa de páginas: `blla` localiza las líneas de texto en una imagen de página completa, paso necesario antes de pasar cada línea a los modelos de reconocimiento.
- Procesamiento por lotes de colecciones digitalizadas: los modelos ONNX pueden integrarse en pipelines de digitalización que ya usen ONNX Runtime, combinando segmentación y reconocimiento por script.
- Prototipado de herramientas de transcripción colaborativa: al ser modelos ligeros y ejecutables en navegador, facilitan demos y prototipos de transcripción asistida para investigadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la salida de los modelos ONNX coincide con la de Kraken con una diferencia de aproximadamente 1e-5, y que el localizador de líneas presenta una diferencia media de 6e-5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,1 GB en total, lo que sugiere modelos pequeños, pero no se detalla el tamaño por modelo).
- GPU recomendadas: no disponible; al ejecutarse con ONNX Runtime Web, el objetivo principal es la CPU del navegador, con posible aceleración por WebGPU o WebAssembly.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño reducido del repositorio, aunque no se confirma en la información disponible.
- Opciones de despliegue: ONNX Runtime Web (navegador), ONNX Runtime en servidor, y Kraken como implementación de referencia para los modelos originales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tydning browser models | Colección ONNX de HTR/OCR | Navegador (ONNX Runtime Web) | per-model | Hugging Face |
| Kraken (modelos originales) | Framework HTR/OCR | Servidor/CLI | Apache-2.0 y otras | kraken.re, Zenodo |
| Tesseract | OCR clásico | Servidor/CLI | Apache-2.0 | Repositorio abierto |
| Transkribus | HTR comercial | Plataforma | Propietaria | Servicio comercial |

La comparación se limita a categorías generales, ya que no se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no razona y no soporta tool calling ni agentes.
- La licencia es per-model: cada modelo conserva su licencia original (Apache-2.0, CC-BY-4.0, CC-BY-SA-4.0, CC0-1.0), por lo que el uso comercial debe verificarse modelo a modelo.
- `de_hand` es CC BY-SA 4.0, lo que impone obligaciones de atribución y compartir igual sobre la conversión.
- Es necesario atribuir a los autores originales de cada modelo, según indica la model card.
- Los modelos están especializados por script y época; su uso fuera de ese dominio (otras escrituras, idiomas o periodos) puede degradar la precisión.
- No se documentan sesgos conocidos ni tasas de alucinación, pero al ser modelos de reconocimiento, los errores se manifiestan como transcripciones incorrectas.
- No se dispone de información sobre cuantizaciones, latencia ni requisitos de hardware por modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/bremerbjoern/tydning-models
- Kraken: https://kraken.re
- Modelo `ppocr_s`: https://doi.org/10.5281/zenodo.21788405
- Modelo `mccatmus`: https://doi.org/10.5281/zenodo.13788177
- Modelo `kurrent`: https://doi.org/10.5281/zenodo.21747522
- Modelo `de_hand`: https://doi.org/10.5281/zenodo.7933463
- Modelo `de_print`: https://doi.org/10.5281/zenodo.10519596
- Modelo `sv_fraktur`: https://doi.org/10.5281/zenodo.20702142
- Descarga directa de ejemplo: https://huggingface.co/bremerbjoern/tydning-models/resolve/main/<id>/model.onnx
