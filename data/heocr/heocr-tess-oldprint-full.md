# HeOCR/heocr-tess-oldprint-full

## Resumen

heocr-tess-oldprint-full es un modelo de reconocimiento óptico de caracteres (OCR) basado en Tesseract, entrenado específicamente para hebreo impreso histórico sin puntuación vocálica (unpointed). Lo desarrolla HeOCR, un proyecto centrado en la digitalización de textos hebreos antiguos, y deriva mediante fine-tuning del modelo base Rivok/tesseract-heb-rivok. La versión actual es la v1.1 (anteriormente denominada `heocr-p-hist-full`), publicada en noviembre de 2026 y actualizada en diciembre del mismo año.

El modelo aborda un problema concreto: los OCR genéricos fallan con frecuencia en tipografías de imprenta histórica hebrea, donde la ausencia de nikud (puntuación vocálica), la variedad de familias tipográficas de los siglos XVIII-XX y la calidad variable de los escaneos degradan la precisión. Este modelo se entrena con pares de líneas de texto impreso histórico y reconstrucciones sintéticas para mejorar la transcripción en ese dominio específico.

Se distribuye como modelo Tesseract en formato int8, con licencia Apache 2.0, y está pensado para integrarse en pipelines de digitalización masiva de corpus hebreos. Es relevante para proyectos de humanidades digitales, bibliotecas patrimoniales y corpus de investigación que necesitan transcripción automática de fuentes hebreas históricas. La variante FULL no cuenta con evaluación publicada propia; las métricas de referencia provienen de la variante MEASURED (heocr-tess-oldprint v1.1).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tesseract (motor OCR LSTM, no transformer) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa líneas de imagen, no texto) |
| Tipos de cuantización | int8 (formato nativo del modelo publicado) |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | modelo Tesseract (traineddata, int8) |

## Arquitectura y entrenamiento

El modelo es un reconocedor Tesseract, es decir, una red LSTM sobre características de imagen, no un transformer de lenguaje. Trabaja a nivel de línea de texto: recibe una imagen de línea y produce la cadena de caracteres correspondiente. La variante FULL se entrena sobre un conjunto más amplio de datos que la variante MEASURED, pero no dispone de evaluación propia publicada.

Los datos de entrenamiento incluyen: las porciones públicas y firmadas internas de HeOCR Hebrew Print Line Pairs v1.1 (DOI 10.5281/zenodo.24572438) y v2 parte 1; los pares de líneas de imprenta histórica de Rivok v2 como replay corregido; líneas sintéticas de imprenta histórica S16-clean y líneas sintéticas de refit del propio HeOCR; y los escaneos Hoffmann de la Mekhilta junto con el texto de dominio público correspondiente de Sefaria, que constituyen la única adición al panel DEV. El modelo base es Rivok Full (Rivok/tesseract-heb-rivok).

Una advertencia metodológica relevante: este modelo no es elegible para puntuación en C2 DEV ni en held-out, ni para evaluación sobre sus propios datos de entrenamiento, incluido el panel Mekhilta. Los detalles de atribución y licencias de datos están en el fichero NOTICE del repositorio.

## Capacidades

- Reconocimiento OCR de hebreo impreso histórico sin puntuación vocálica (unpointed).
- Transcripción a nivel de línea de texto desde imágenes de escaneo.
- Manejo de tipografías de imprenta histórica de los siglos XVIII-XX.
- Integración con el motor Tesseract estándar mediante el fichero traineddata.
- Entrenamiento sobre datos sintéticos y reales combinados para robustez ante escaneos degradados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del OCR.
- No es un modelo generativo de texto: no produce respuestas conversacionales ni código.

## Casos de uso

- Digitalización de corpus hebreos históricos: el modelo transcribe líneas de escaneos de libros impresos antiguos sin nikud, adecuado para bibliotecas patrimoniales que necesitan texto plano indexable a partir de PDFs escaneados.
- Investigación en humanidades digitales: permite construir corpus searchables de literatura rabínica y hebrea moderna temprana, facilitando análisis lingüísticos y búsquedas de concordancia sobre textos que antes solo existían como imagen.
- Enriquecimiento de catálogos bibliotecarios: se puede ejecutar sobre imágenes de páginas para generar metadatos textuales y mejorar la descubribilidad en catálogos OPAC.
- Reconstrucción de ediciones críticas: al transcribir ediciones históricas, los filólogos pueden comparar variantes entre impresiones y cotejar con transcripciones manuales.
- Preservación digital de archivos comunitarios: proyectos con presupuesto limitado pueden usar Tesseract en CPU para procesar lotes de escaneos sin depender de servicios OCR comerciales.
- Pipelines de OCR en producción con Tesseract: al ser un traineddata estándar, se integra en flujos existentes basados en `tesseract` CLI o pytesseract, con requisitos de hardware mínimos.
- Entrenamiento y ajuste posteriores: sirve como punto de partida para fine-tuning en dominios tipográficos específicos mediante el flujo de entrenamiento de Tesseract.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios para la variante FULL en la información disponible. El autor indica que la variante MEASURED (heocr-tess-oldprint v1.1) dispone de resultados held-out sobre hebreo impreso histórico sin puntuación, y que esos resultados son una estimación probablemente conservadora del rendimiento de FULL. No se dispone de las cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM: no aplica; Tesseract ejecuta en CPU y no requiere GPU.
- GPU recomendadas: ninguna necesaria; opcionalmente cualquier GPU para acelerar preprocesado de imágenes.
- Cabe en cualquier equipo consumer: funciona en CPU de portátil y en servidores modestos.
- Despliegue: Tesseract CLI, pytesseract, OCRmyPDF, contenedores Docker con Tesseract instalado.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del tamaño de imagen y del hardware, típicamente del orden de décimas de segundo por línea en CPU moderna.
- Memoria RAM: mínima, coherente con un motor Tesseract estándar.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Contexto | Notas |
|---|---|---|---|---|---|
| heocr-tess-oldprint-full (este) | Tesseract int8 | hebreo histórico | Apache 2.0 | no aplica | Variante FULL sin evaluar; base Rivok |
| heocr-tess-oldprint (MEASURED) | Tesseract int8 | hebreo histórico | Apache 2.0 | no aplica | Variante con evaluación held-out publicada |
| Rivok/tesseract-heb-rivok | Tesseract | hebreo | no disponible | no aplica | Modelo base del que deriva este |
| Tesseract heb estándar (tessdata) | Tesseract | hebreo moderno | Apache 2.0 | no aplica | Referencia genérica, sin ajuste a imprenta histórica |

## Limitaciones y advertencias

- La variante FULL no tiene evaluación publicada; el rendimiento debe inferirse de la variante MEASURED y puede diferir.
- El modelo no es elegible para evaluación sobre sus propios datos de entrenamiento, incluido el panel Mekhilta; cualquier comparación con esos datos sería inválida.
- Solo cubre hebreo sin puntuación vocálica; no está entrenado para hebreo con nikud ni para otros idiomas.
- Es un OCR de líneas, no un modelo de lenguaje: no corrige errores semánticos ni contextualiza; la calidad depende del preprocesado de imagen.
- Riesgo de errores en tipografías no representadas en el entrenamiento o en escaneos de baja calidad.
- Licencia Apache 2.0 permite uso comercial, pero las licencias de los datos de entrenamiento deben consultarse en el fichero NOTICE antes de redistribuir derivados.
- Sin garantías de exactitud en dominios tipográficos fuera de la imprenta histórica europea-hebrea cubierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-tess-oldprint-full
- Variante MEASURED con evaluación: https://huggingface.co/HeOCR/heocr-tess-oldprint/blob/v1.1/README.md
- Modelo base: https://huggingface.co/Rivok/tesseract-heb-rivok
- Dataset HeOCR Hebrew Print Line Pairs v1.1: https://doi.org/10.5281/zenodo.24572438
- Dataset v2 parte 1: https://huggingface.co/datasets/HeOCR/hebrew-print-line-pairs/tree/v2-p1/v2/p1-ops707
- Dataset Rivok v2 historical print line pairs: https://huggingface.co/datasets/Rivok/tesseract-heb-rivok-v2-lines
- Escaneos Hoffmann de la Mekhilta: https://archive.org/details/mekhiltaderabish00hoffuoft
- Versión anterior v1.0: https://huggingface.co/HeOCR/heocr-tess-oldprint-full/tree/v1.0
