# Mahasamut-Lab/phukradueng-ocr-th

## Resumen
Phu Kradueng OCR es un sistema de reconocimiento óptico de caracteres (OCR) para texto impreso en tailandés e inglés, desarrollado por Mahasamut Lab. Se distribuye como paquetes ONNX que se ejecutan en CPU sin necesidad de GPU, sin librería `transformers` y sin prompts, lo que lo hace apto para entornos offline y despliegues ligeros.

El modelo combina un lector de texto afinado a partir de PP-OCRv6 con modelos de análisis de diseño de página (basados en AksonOCR-Lite y parcialmente en OpenThai OCR). Ofrece tres variantes de lector de texto (`fast`, `balanced` y `accurate`) de 2,6 MB, 12,6 MB y 63 MB respectivamente, que comparten 329 MB de modelos de layout; el tamaño total del repositorio es de 0,7 GB.

Su relevancia radica en que, según la model card, iguala en tasa de error a un modelo visión-lenguaje de 31B (Gemma 4) sobre 415 páginas tailandesas y supera a Google Cloud Vision, Apple Vision y Tesseract, manteniendo ejecución local en CPU con tiempos de 2,3 a 7,5 segundos por página en un Apple M4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR ONNX (lector de texto derivado de PP-OCRv6 + modelos de layout de página) |
| Parametros totales | No disponible (repo de 0,7 GB; lectores de 2,6 MB, 12,6 MB y 63 MB; layout de 329 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento por página) |
| Tipos de cuantizacion | No disponible explícitamente; se distribuye en formato ONNX optimizado para CPU |
| Idiomas soportados | Tailandés (th), inglés (en) |
| Licencia | CC BY-SA 4.0 para los lectores de texto; código Apache 2.0 |
| Formato de pesos | ONNX (paquete `phukradueng_ocr-1.2.0-py3-none-any.whl`) |

## Arquitectura y entrenamiento
El sistema se compone de dos etapas: un modelo de análisis de layout de página y un lector de reconocimiento de texto. Los lectores de texto están afinados a partir de PP-OCRv6 sobre líneas generadas sintéticamente y sobre datos reales que incluyen carteles, documentos gubernamentales y libros antiguos. El modelo de layout proviene de AksonOCR-Lite, y parte del lector de página se deriva de OpenThai OCR.

Se ofrecen tres variantes de lector de texto con distinto compromiso entre tamaño y precisión: `fast` (2,6 MB, 2,3 s/página), `balanced` (12,6 MB, 3,3 s/página, opción por defecto) y `accurate` (63 MB, 7,5 s/página), todas compartiendo 329 MB de modelos de layout. Los tiempos indicados corresponden a CPU Apple M4. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades
- Reconocimiento de texto impreso en tailandés e inglés a partir de imágenes y PDF.
- Ejecución en CPU con ONNX Runtime, sin GPU y sin `transformers`.
- Funcionamiento offline tras la primera descarga (340 a 410 MB).
- Reconstrucción de párrafos a partir de líneas envueltas (`--keep-breaks` para mantener saltos de línea).
- Modo `--lines` para recibos y campos individuales (variante `fast --lines` a 0,3 s/página).
- Detección de encabezados y tablas en formato Markdown (`--markdown`).
- Detección de casillas marcadas en formularios impresos (`--lines --ticks`), probado en un formulario y no validado con bolígrafo real.
- Corrección de perspectiva y curvatura de páginas con `--flatten`.
- Procesamiento página a página de documentos PDF mediante la API de Python.
- No soporta escritura manuscrita (se recomienda Inthanon OCR del mismo laboratorio).

## Casos de uso
- Digitalización de boletines oficiales: procesar páginas del Royal Gazette y documentos gubernamentales tailandeses en lote sobre CPU, generando texto plano o Markdown estructurado con encabezados y tablas.
- Archivo de libros antiguos: extraer texto de escaneos de libros históricos en tailandés con la variante `accurate` para impresión pequeña, manteniendo el proceso en local sin enviar datos a la nube.
- Procesamiento de recibos y tickets: usar `--lines` con la variante `fast` (0,3 s/página) para extraer campos individuales en aplicaciones de contabilidad o conciliación de gastos.
- Digitalización de formularios impresos: extraer texto y detectar casillas marcadas con `--lines --ticks` en flujos de captura de formularios administrativos (con validación manual de los campos críticos).
- Extracción de texto de PDFs escaneados en pipelines offline: integrar la API de Python en procesos batch que iteran páginas de PDF y almacenan el texto resultante en bases documentales o índices de búsqueda.
- Corrección de fotos de páginas inclinadas: aplicar `--flatten` a fotografías de documentos tomadas con móvil para reducir errores de perspectiva, con la advertencia de que las páginas muy curvadas siguen produciendo más de un cuarto de caracteres erróneos.
- OCR ligero en dispositivos de recursos limitados: desplegar la variante `fast` en máquinas sin GPU para digitalizar documentos internos con requisitos de privacidad estrictos.

## Benchmarks y rendimiento
La model card presenta una comparativa de tasa de error de 9 motores OCR sobre 415 páginas tailandesas (gráfica en `assets/results.png`), sin cifras numéricas detalladas en el texto disponible:

| Modelo | Resultado relativo (según model card) |
|---|---|
| Phu Kradueng OCR | Nivel comparable a Gemma 4 (31B VLM); mejor que Google Cloud Vision, Apple Vision y Tesseract |
| Gemma 4 (31B) | Nivel similar a Phu Kradueng OCR |
| Google Cloud Vision | Peor que Phu Kradueng OCR |
| Apple Vision | Peor que Phu Kradueng OCR |
| Tesseract | Peor que Phu Kradueng OCR |
| 5 APIs de pago | Mejores que Phu Kradueng OCR |

No se han publicado cifras numéricas de errores por motor, ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM: no requiere GPU; ejecución en CPU con ONNX Runtime.
- Memoria en disco: 340 a 410 MB en la primera descarga; repositorio de 0,7 GB.
- GPU recomendadas: no aplica (diseñado para CPU).
- Compatibilidad con GPU de consumo: no aplica.
- Rendimiento medido en CPU Apple M4: `fast` 2,3 s/página, `balanced` 3,3 s/página, `accurate` 7,5 s/página; `fast --lines` 0,3 s/página.
- Opciones de despliegue: paquete Python `phukradueng` distribuido como wheel, con CLI (`phukradueng page.jpg`) y API Python; ONNX Runtime; no usa `transformers`.
- Latencia y throughput en otras CPU (x86, ARM servidor): no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Pesos | Licencia | Notas |
|---|---|---|---|---|---|
| Phu Kradueng OCR | Pipeline OCR ONNX (CPU) | th, en | 2,6 MB / 12,6 MB / 63 MB + 329 MB layout | CC BY-SA 4.0 (lectores) / Apache 2.0 (código) | Iguala a Gemma 4 en 415 páginas tailandesas según el autor |
| Inthanon OCR | VLM (Mahasamut Lab) | no disponible | no disponible | no disponible | Recomendado por el autor para escritura manuscrita |
| OpenThai OCR | Lector de página tailandés | th | no disponible | no disponible | Fuente parcial del lector de página |
| AksonOCR-Lite | Layout OCR | no disponible | no disponible | no disponible | Fuente del modelo de layout de página |
| Tesseract | OCR clásico | multilingüe | no disponible | Apache 2.0 (no confirmado en la info) | Peor tasa de error que Phu Kradueng según la comparativa del autor |
| Gemma 4 (31B VLM) | VLM general | multilingüe | 31B | no disponible | Nivel de error similar en la comparativa del autor |

## Limitaciones y advertencias
- Escritura manuscrita: no la soporta; el autor recomienda Inthanon OCR para ese caso.
- Fotos de páginas curvadas: más de un cuarto de los caracteres salen erróneos incluso con `--flatten`.
- Uso en contextos críticos: el autor advierte de que importes, números de cuenta y nombres deben verificarse manualmente.
- Detección de casillas (`--ticks`): probada en un único formulario y no validada con bolígrafo real.
- Idiomas: solo tailandés e inglés; no hay soporte declarado para otros idiomas.
- Licencia: los lectores de texto son CC BY-SA 4.0, lo que exige atribución y compartir versiones modificadas bajo la misma licencia; el código es Apache 2.0.
- Riesgo de alucinación y sesgos: no hay información en la model card sobre sesgos en documentos, y el modelo no genera texto libre (es un pipeline OCR), por lo que el riesgo de alucinación se limita a errores de reconocimiento.
- Repositorio recién publicado (creado el 28 de diciembre de 2026, 0 descargas en la información disponible): validación comunitaria limitada.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Mahasamut-Lab/phukradueng-ocr-th
- Resultados (RESULTS.md): https://huggingface.co/Mahasamut-Lab/phukradueng-ocr-th/blob/main/RESULTS.md
- README en tailandés (README_th.md): https://huggingface.co/Mahasamut-Lab/phukradueng-ocr-th/blob/main/README_th.md
- Widget de prueba: https://huggingface.co/Mahasamut-Lab/phukradueng-ocr-th (sección "Try it")
- Inthanon OCR (para manuscrita): https://huggingface.co/Mahasamut-Lab/inthanon-ocr-th
- AksonOCR-Lite (layout): https://huggingface.co/Remtir/AksonOCR-Lite
- OpenThai OCR (lector de página): https://huggingface.co/iapp/OpenThai2.2-OCR-Text-20261127
- Laboratorio: https://huggingface.co/Mahasamut-Lab
