# HeOCR/heocr-p-hist-full

## Resumen

heocr-tess-oldprint-full (anteriormente `heocr-p-hist-full`) es un modelo OCR basado en Tesseract, desarrollado por HeOCR, especializado en el reconocimiento de hebreo impreso historico sin puntos vocales (unpointed). Se trata de un fine-tuning del modelo base Rivok/tesseract-heb-rivok orientado a digitalizacion de textos hebreos antiguos, un nicho con escasez de herramientas precisas.

El modelo se distribuye como un modelo Tesseract en cuantizacion int8 y esta etiquetado como variante "FULL" no medida: el autor indica que el resultado held-out de la variante medida (heocr-tess-oldprint v1.1) es una estimacion conservadora de su rendimiento. Su relevancia radica en cubrir la transcripcion automatica de corpus historicos hebreos (impresos antiguos) con una licencia permisiva Apache 2.0.

El repositorio tiene un tamano de 0.0 GB y no registra descargas ni likes en el momento de la consulta. No es un modelo de lenguaje generativo, sino un motor OCR especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tesseract (motor OCR basado en LSTM), fine-tuning de Rivok/tesseract-heb-rivok |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo OCR) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | modelo Tesseract (no disponible el formato exacto de fichero) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura de reconocimiento de texto de Tesseract, basada en redes LSTM para la transcripcion de lineas de texto, ajustada mediante fine-tuning sobre el modelo base Rivok/tesseract-heb-rivok. No es un transformer generativo ni un modelo multimodal; su tarea es exclusivamente OCR sobre texto hebreo impreso historico sin puntuacion vocalica.

Los datos de entrenamiento incluyen: las porciones TRAIN publicas y firmadas internamente de HeOCR Hebrew Print Line Pairs v1.1 y v2 part 1; Rivok v2 historical print line pairs como replay corregido; lineas sinteticas historicas S16-clean y de refit de HeOCR; y los escaneos Hoffmann Mekhilta junto con texto de dominio publico de Sefaria (panel DEV). El autor senala que el modelo no es elegible para puntuacion C2 DEV ni held-out, ni para evaluacion sobre sus propios datos de entrenamiento, incluido el panel Mekhilta. No se menciona uso de RLHF ni DPO, lo cual es coherente con un modelo OCR.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre hebreo impreso historico sin puntos vocales.
- Transcripcion de lineas de texto escaneadas de impresos antiguos.
- Modelo especializado en un unico idioma (hebreo) y un unico dominio (impresos historicos).
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo hebreo.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Digitalizacion de corpus hebreos historicos: procesar escaneos de libros impresos antiguos para obtener texto transcrito utilizable en busquedas y analisis, aprovechando su especializacion en hebreo sin puntuacion.
- Proyectos de humanidades digitales: integrar el modelo en pipelines de transcripcion masiva de colecciones como las del Internet Archive o Sefaria, donde el hebreo historico es frecuente.
- Indexacion y busqueda de archivos: convertir imagenes de paginas en texto para alimentar motores de busqueda o bases de datos documentales.
- Preservacion y accesibilidad: generar versiones en texto de documentos antiguos para lectores de pantalla o para consulta remota.
- Investigacion filologica: obtener transcripciones preliminares que investigadores puedan corregir, reduciendo el coste de la transcripcion manual.
- Integracion en flujos de digitalizacion bibliotecaria: usar el modelo en herramientas Tesseract existentes (via CLI o API) para procesar lotes de imagenes en servidores sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el resultado held-out de la variante medida (heocr-tess-oldprint v1.1) es una estimacion conservadora del rendimiento de esta variante FULL, pero no se proporcionan cifras concretas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo Tesseract int8, la inferencia es tipicamente en CPU y no requiere GPU.
- GPU recomendadas: no aplica; Tesseract se ejecuta en CPU.
- Cabe en consumer GPU: no aplica (no requiere GPU).
- Opciones de despliegue: Tesseract (CLI o bindings), y en general cualquier entorno capaz de ejecutar Tesseract con el modelo int8.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| heocr-tess-oldprint-full | OCR Tesseract (int8) | Hebreo historico | no aplica | no medido (estimado via variante medida) | Apache 2.0 | Hugging Face |
| heocr-tess-oldprint v1.1 | OCR Tesseract | Hebreo historico | no aplica | medido (held-out) | no disponible en la informacion | Hugging Face |
| Rivok/tesseract-heb-rivok (base) | OCR Tesseract | Hebreo | no aplica | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Variante FULL no medida: el rendimiento real no esta verificado y solo se estima a partir de la variante medida.
- No es elegible para evaluacion C2 DEV ni held-out, ni para evaluacion sobre sus propios datos de entrenamiento (incluido el panel Mekhilta).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: relevante en OCR como errores de transcripcion; no se cuantifica.
- Limitaciones de idioma: solo hebreo, y especificamente hebreo impreso historico sin puntuacion; no cubre hebreo moderno ni manuscritos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las atribuciones y licencias de datos indicadas en NOTICE.
- Caveat para produccion: al ser un modelo Tesseract, requiere integrarse en un pipeline OCR y no ofrece capacidades generativas; conviene validar la calidad sobre el dominio concreto antes de usarlo a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-p-hist-full
- Modelo base: https://huggingface.co/Rivok/tesseract-heb-rivok
- Variante medida (referencia de rendimiento): https://huggingface.co/HeOCR/heocr-tess-oldprint/blob/v1.1/README.md#held-out-evaluation-old-printed-hebrew-unpointed-v11
- Dataset HeOCR Hebrew Print Line Pairs v1.1: https://doi.org/10.5281/zenodo.24572438
- Dataset HeOCR Hebrew Print Line Pairs v2 part 1: https://huggingface.co/datasets/HeOCR/hebrew-print-line-pairs/tree/v2-p1/v2/p1-ops707
- Dataset Rivok v2 historical print line pairs: https://huggingface.co/datasets/Rivok/tesseract-heb-rivok-v2-lines
- Escaneos Hoffmann Mekhilta: https://archive.org/details/mekhiltaderabish00hoffuoft
