# frohrweck/archival-page-masker

## Resumen

Archival Page Masker (v3) es un modelo de segmentación semántica de 5 clases desarrollado por frohrweck en el contexto de la plataforma Rediscover, orientada a OCR/HTR de documentos históricos. Su función es limpiar y separar previamente las digitalizaciones de manuscritos y archivos antes de aplicar la segmentación de líneas y el reconocimiento HTR: distingue la página principal que debe transcribirse de márgenes, hojas enfrentadas, elementos de archivo (reglas, tarjetas de color, franjas de signatura) y el pliegue de encuadernación.

Técnicamente se apoya en una columna MobileNetV3-Large con un FPN-UNet de 96 canales, con 3,42 millones de parámetros, y se distribuye como un ONNX de 13,66 MB que se ejecuta en CPU pura a unos 33 ms por página, sin dependencia de PyTorch en inferencia. Resuelve un problema habitual en proyectos de digitalización masiva: evitar recortes erróneos de folios, márgenes en zigzag o fragmentos múltiples antes de alimentar el pipeline de transcripción.

Es relevante porque los pesos se entrenaron íntegramente con escaneos de dominio público y licencias abiertas (PDM 1.0 y CC-BY-4.0), con evaluación zero-shot sobre archivos restringidos que se mantuvieron fuera del entrenamiento, lo que facilita su uso comercial y su auditoría en proyectos de patrimonio documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Segmentación semántica: MobileNetV3-Large + FPN-UNet de 96 canales |
| Parametros totales | 3,42 M |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen de 384 x 384 píxeles |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX opset 17 en precisión estándar) |
| Idiomas soportados | No disponible (modelo de visión sin capacidad lingüística) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (archival_page_masker_v3.onnx, 13,66 MB) y checkpoint PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo es un segmentador semántico denso con extracción de características mediante MobileNetV3-Large y cabezal FPN-UNet de 96 canales, que produce cinco mapas de logits de 384 x 384: fondo, página principal, hoja enfrentada, artefacto de archivo y pliegue de encuadernación. El preprocesado estándar es reescalado a 384 x 384, conversión a RGB y normalización con media (0,485, 0,456, 0,406) y desviación (0,229, 0,224, 0,225); la salida se obtiene por argmax sobre los logits.

El entrenamiento se realizó con 2.260 pares de entrenamiento y 300 de validación procedentes de volúmenes disjuntos, construidos exclusivamente con escaneos de PDM 1.0 y CC-BY-4.0: UB Heidelberg (Cod. Pal. germ. 261–272), Bavarikon/MDZ (libros de corte y consejo de Baviera) y Wellcome Collection (manuscritos médicos árabes). No se utilizaron archivos restringidos durante el entrenamiento. El modelo se acompaña de un resumen de entrenamiento (training_summary.json) con la configuración exacta y los IoUs de validación; no se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Segmentación semántica por píxel de cinco clases: background (fondo), primary_page (página o fragmentos a transcribir), facing_bleed (hoja enfrentada o guarda), archive_artifact (reglas, tarjetas de color, franjas de signatura) y spine_gutter (pliegue de encuadernación).
- Detección de múltiples fragmentos en una misma imagen (multi_fragment) y de fragmentos irregulares.
- Identificación de dobles páginas (double_spread) y de hojas enfrentadas con sangrado parcial o mínimo (4–6 %).
- Separación de elementos de archivo superpuestos: reglas de escala en centímetros o pulgadas, marcas de color y etiquetas de signatura.
- Salida densa de 5 x 384 x 384 utilizable directamente para generar máscaras, recortes y filtrado de líneas.
- Ejecución en CPU con onnxruntime y sin dependencias de PyTorch en inferencia.
- No dispone de función de generación de texto, tool calling, razonamiento ni capacidades multiturno; es exclusivamente un modelo de visión/segmentación.

## Casos de uso

- Preprocesado de pipelines de OCR/HTR histórico: el modelo separa la página principal de las hojas enfrentadas y del fondo antes de la segmentación de líneas, reduciendo recortes que perderían texto; su latencia de ~33 ms por página lo hace viable para volúmenes de cientos de páginas.
- Digitalización masiva de archivos: se ejecuta íntegramente en CPU y permite encolar volúmenes completos sin GPUs, como demuestra la detección de 252/252 reglas de escala en 15,1 s totales sobre el fondo TNA Prize Papers.
- Limpieza de cuadrículas de conservación: en el Cairo Genizah Stress Suite se detectaron individualmente 38 fragmentos en una cuadrícula de 36 bolsillos, con recomendación de no recortar cuando hay varios fragmentos.
- Auditoría de calidad en producción: la política de «do no harm» de cuatro compuertas del wrapper ArchivalPageMasker permite filtrar líneas y validar la presencia de texto antes de eliminar o recortar regiones, con 0/174 falsos positivos en una auditoría sobre ÖNB, Mondsee, Basilea, Bavarikon, St. Gallen y Bodleian.
- Investigación sobre descripción de archivos sin datos restringidos: como los pesos se han entrenado solo con fuentes PDM 1.0 y CC-BY-4.0, se puede reproducir y auditar el entrenamiento en proyectos con requisitos de trazabilidad de procedencia.
- Filtrado de patrones de biblioteca: la detección de artefactos (reglas, tarjetas de color, franjas de signatura) permite eliminar o ignorar automáticamente elementos que los modelos HTR suelen confundir con texto.
- Integración en aplicaciones de patrimonio cultural: puede embeberse en servicios de gestión documental que necesitan recortar páginas individuales de una imagen compuesta o de catálogos con múltiples fragmentos.

## Benchmarks y rendimiento

Se presentan resultados de evaluación zero-shot descritos en la model card, no comparativas de benchmarks convencionales de NLP.

| Evaluación | Conjunto | Resultado |
|---|---|---|
| Detección de reglas de escala de archivo (zero-shot) | TNA Prize Papers (De Eendraght, HCA 32/108/2, 252 pp) | 252/252 (100,0 %) en 15,1 s totales en CPU (~33 ms/página) |
| Falsos positivos de tiras de bleed | Cuentas de hoja única y libros de carga (TNA) | 0 falsos positivos |
| Hojas enfrentadas estrechas | UB Graz Ms 1244 (siglo XII) | Aislamiento limpio de bleed del 4–6 % en 1r, 19r y VD i |
| Fragmentos múltiples | Cairo Genizah Stress Suite (cuadrícula de 36 bolsillos) | 38 fragmentos detectados individualmente; safe_to_strip_bleed=False |
| Auditoría de falsos positivos de recorte | 174 escaneos no vistos (ÖNB, Mondsee, Basilea, Bavarikon, St. Gallen, Bodleian) | 0/174 (0,0 %); bleed=0,00 en pergamino medieval con pautado a punta seca en 2 columnas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo está pensado para ejecutarse en CPU con onnxruntime, y su checkpoint ONNX ocupa 13,66 MB.
- GPU recomendadas: no aplica para el flujo principal; en caso de querer acelerar, cualquier GPU compatible con ONNX Runtime (CPUExecutionProvider es el proveedor indicado en el quickstart).
- Cabida en GPU de consumo: el modelo es lo bastante pequeño (3,42 M parámetros) para ejecutarse incluso en CPU, por lo que cabe sin problema en cualquier GPU de consumo.
- Opciones de despliegue: ONNX Runtime (proveedor CPU), con integración en el wrapper Python ArchivalPageMasker de Rediscover; no se documentan despliegues con vLLM, llama.cpp ni TGI, que no son aplicables a un segmentador de imagen.
- Latencia y throughput estimados: aproximadamente 33 ms por página en CPU en las pruebas del autor (15,1 s para 252 páginas en el conjunto TNA).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|
| Archival Page Masker v3 | Segmentación semántica de 5 clases para documentos de archivo | 3,42 M | CC-BY-4.0 | ONNX + PyTorch en Hugging Face |
| Segmentadores genéricos tipo U-Net para documentos históricos | Segmentación página/fondo | No disponible en la información proporcionada | Variable | No disponible |
| Detectores de layout (DocLayout, Modelos de layout de documentos) | Detección de bloques y regiones | No disponible en la información proporcionada | Variable | No disponible |

No hay comparativas realizadas por el autor frente a modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Modelo de visión sin capacidades lingüísticas: no genera texto, no entiende contenido semántico y su calidad depende de la segmentación previa.
- Riesgo de alucinación no aplica en el sentido textual, pero sí puede producir segmentaciones incorrectas en visualizaciones atípicas no representadas en el entrenamiento (por ejemplo, fondos que no sean fieltro azul, cuadrículas Mylar o montajes blancos).
- La evaluación zero-shot se realizó con detección selectiva de casos concretos y no constituye una validación exhaustiva sobre todas las tipologías documentales.
- En casos de múltiples fragmentos el propio autor marca safe_to_strip_bleed=False, por lo que el recorte debe evitarse cuando los fragmentos no se hayan separado.
- La documentación de validación se referencia en training_summary.json, pero los IoUs concretos no se reproducen en la model card.
- Licencia CC-BY-4.0 obliga a atribuir la autoría en usos derivados y a indicar si se modificó el modelo.
- No se han documentado limitaciones específicas por idioma; no obstante, el modelo se entrenó con escaneos latinos, alemanes, bávaros y árabes, lo que puede reducir su generalización en otras tradiciones documentales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frohrweck/archival-page-masker
- Repositorio Rediscover en GitHub: https://github.com/Flokey82/rediscover
- Wrapper ArchivalPageMasker: https://github.com/Flokey82/rediscover/blob/main/src/rediscover/ocr/page_masker.py
- UB Heidelberg, Cod. Pal. germ. (fuente de datos, PDM 1.0): https://digi.ub.uni-heidelberg.de/
- Bavarikon / MDZ (fuente de datos, PDM 1.0): https://www.bavarikon.de/
- Wellcome Collection (fuente de datos, CC-BY-4.0): https://wellcomecollection.org/
