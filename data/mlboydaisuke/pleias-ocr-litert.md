# mlboydaisuke/Pleias-OCR-LiteRT

## Resumen

Pleias-OCR-LiteRT es una conversión a LiteRT/TFLite del sistema de OCR modular Pleias-OCR de PleIAs, un pipeline de 28 millones de parámetros bajo licencia MIT que lee imágenes de páginas y produce Markdown con tablas en HTML y fórmulas en LaTeX. El autor de la conversión, mlboydaisuke, ha empaquetado las 14 redes del sistema original como grafos LiteRT en float32 junto con el paquete Python original sin modificar que orquesta el pipeline.

El objetivo de esta conversión es facilitar el despliegue en dispositivos móviles y entornos sin PyTorch: los grafos LiteRT se ejecutan mediante `ai-edge-litert` y se ha verificado su equivalencia numérica frente al modelo original. En Linux x86-64 con CPU se procesa la página completa; en un Pixel 8a se han ejecutado las redes individualmente con una diferencia máxima de 0,001 respecto a la salida de referencia.

Es relevante porque demuestra que un pipeline OCR modular con detección de líneas, reconocimiento multi-escritura y post-procesado de layout puede ejecutarse en hardware de consumo, aunque el post-procesado (OpenCV, routing, decodificación, Markdown) sigue siendo Python y no se ha portado a Android.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline modular de OCR con 14 redes (detector, reconocedores, line finder, etc.) convertidas a grafos LiteRT/TFLite |
| Parametros totales | 28 millones (sistema original Pleias-OCR) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a texto, sin ventana de contexto textual) |
| Tipos de cuantizacion | Solo float32; no hay versión int8 |
| Idiomas soportados | No disponibles en la model card; las pruebas de verificación cubren páginas en neerlandés, coreano, inglés, japonés, francés, chino y árabe |
| Licencia | MIT (el subdirectorio `pleias_ocr/omr_runtime/` mantiene Apache-2.0) |
| Formato de pesos | 14 grafos `.tflite` (112.117.208 bytes en total), tablas de vocabulario y configuración, tabla de embeddings de layout `rel2_gemb.npy` |

## Arquitectura y entrenamiento

El sistema original Pleias-OCR es un pipeline modular de OCR compuesto por 14 redes neuronales que cubren detección de página, detección de líneas, reconocimiento de texto en múltiples escrituras, reconocimiento de escritura manuscrita y localización de líneas manuscritas. La conversión a LiteRT mantiene los límites entre grafos definidos por el autor de la herramienta `hf-to-litertlm`, aplicada sobre la revisión `1b64b7684b08` de PleIAs/Pleias-OCR.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La conversión no modifica los pesos: solo cambia el formato de ejecución a LiteRT. Los grafos tienen tamaños de entrada fijos determinados a partir de ocho páginas de muestra usadas para validar la conversión; una página cuyo canvas del detector, tiras de línea o número de líneas quede fuera de esos tamaños provoca un error que indica la red afectada.

## Capacidades

- Lectura de imágenes de página completa y salida en Markdown.
- Representación de tablas como HTML y de fórmulas como LaTeX.
- Salida estructurada con campos `markdown` y `json` mediante `engine.load(".", threads=4).predict_file("page.jpg")`.
- Reconocimiento de múltiples escrituras: las pruebas de verificación incluyen neerlandés, coreano, inglés, japonés, francés, chino y árabe.
- Reconocimiento de escritura manuscrita (red específica incluida en los 14 grafos).
- Localización de líneas manuscritas (red específica incluida).
- Ejecución de las 14 redes mediante LiteRT (`ai-edge-litert`), con soporte de hilos configurable.
- No se menciona soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelo de lenguaje.

## Casos de uso

- Digitalización de documentos en escritorio Linux: el pipeline completo se ejecuta con Python y LiteRT sobre CPU x86-64, generando Markdown listo para indexar o archivar. Es adecuado porque las pruebas confirman error de carácter 0 frente al modelo PyTorch original en las ocho páginas de muestra.
- Extracción de tablas y fórmulas de artículos científicos: la salida convierte tablas a HTML y fórmulas a LaTeX, lo que permite integrar el resultado en pipelines de publicación o bases de conocimiento sin post-procesado adicional.
- Procesamiento de documentos multilingües: al cubrir escrituras como árabe, chino, japonés y coreano en las pruebas, sirve para digitalizar fondos documentales heterogéneos con un único pipeline.
- Prototipado en dispositivos móviles Android: los 14 grafos se han ejecutado en un Pixel 8a con `LiteRT CompiledModel` a 4 hilos, lo que permite validar la inferencia en dispositivo antes de portar el pipeline de post-procesado.
- Digitalización de manuscritos: las redes de reconocimiento de escritura manuscrita y de localización de líneas manuscritas permiten procesar documentos escritos a mano, aunque no se han validado en las páginas de muestra principales.
- Integración en flujos de extracción documental con salida JSON: la API `predict_file` devuelve `markdown` y `json`, lo que facilita alimentar sistemas de gestión documental o extracción de campos estructurados.
- Evaluación comparativa de formatos de despliegue: al mantener el paquete Python original sin cambios, sirve para comparar el rendimiento de LiteRT frente a PyTorch/ONNX en el mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reporta únicamente verificaciones de equivalencia:

| Verificación | Entorno | Resultado |
|---|---|---|
| Página completa frente a PyTorch original | Linux CPU, 8 páginas de muestra | Error de carácter 0 y mismo número de líneas en todas las páginas |
| 14 grafos individuales frente a salida Linux | Pixel 8a CPU, LiteRT CompiledModel, 4 hilos, 79 llamadas | Salidas float dentro de 0,001; salidas enteras idénticas |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 0,1 GB y los grafos suman 112.117.208 bytes en float32, por lo que la huella es reducida.
- GPU recomendadas: no se especifican; la ejecución verificada es en CPU (Linux x86-64 y Pixel 8a).
- Cabe en hardware de consumo: sí, se ha ejecutado en un Pixel 8a (CPU, 4 hilos) a nivel de red individual.
- Opciones de despliegue: `ai-edge-litert` 2.4.1 con Python 3.12, `numpy` 2.5.4, `pillow` 13.0.0, `opencv-python-headless` 5.1.0.95 y `onnxruntime` 1.24.4 (el paquete original importa `onnxruntime` al arrancar). En Android solo se han ejecutado las redes, no el pipeline completo.
- Latencia y throughput: no disponibles; la model card indica que la velocidad "sigue ajustándose".

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pleias-OCR-LiteRT | 28 M (sistema original) | No aplica | LiteRT/TFLite float32 | MIT (Apache-2.0 en `omr_runtime/`) | Hugging Face, 290 descargas |
| PleIAs/Pleias-OCR | 28 M | No aplica | PyTorch (modelo base) | MIT | Hugging Face |
| Otros OCR comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Los grafos tienen tamaños de entrada fijos derivados de ocho páginas de muestra; páginas fuera de esos límites lanzan un error que nombra la red afectada.
- El pipeline completo (post-procesado de detección, routing, decodificación, layout y Markdown) es Python con OpenCV; en Android solo se han ejecutado las redes individualmente, no la página completa.
- Solo existe versión float32; no hay cuantización int8.
- El paquete original importa `onnxruntime` al arrancar, por lo que es dependencia obligatoria aunque la inferencia se haga con LiteRT.
- La velocidad de ejecución no está optimizada ("still being tuned").
- No se especifican sesgos conocidos ni riesgo de alucinación en la información disponible; al ser un modelo OCR, los errores se manifiestan como errores de reconocimiento de caracteres.
- Restricciones de licencia: MIT permite uso comercial; el subdirectorio `pleias_ocr/omr_runtime/` mantiene Apache-2.0 y NOTICE de terceros (incluye `copisteria` de KobiMusic).
- El repositorio original de PleIAs no tiene archivo LICENSE en la raíz; el texto MIT se adjunta en esta conversión.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Pleias-OCR-LiteRT
- Modelo base: https://huggingface.co/PleIAs/Pleias-OCR
- Herramienta de conversión: https://github.com/john-rocky/hf-to-litertlm
- Documentación de la conversión: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/pleias-ocr.md
- Dependencia de terceros (copisteria): https://github.com/kobimusic/copisteria
