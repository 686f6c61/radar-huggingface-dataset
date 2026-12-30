# danielmitrov/krymchak-registers-htr

## Resumen

krymchak-registers-htr es un modelo de reconocimiento de texto manuscrito (HTR) desarrollado por danielmitrov y publicado en Hugging Face bajo el ecosistema de kraken. Está especializado en la lectura de registros comunitarios históricos de los krymchak, una pequeña comunidad judía de Crimea, correspondientes a nacimientos, matrimonios y defunciones de los siglos XIX y principios del XX, escritos en ruso con ortografía anterior a 1918 y en hebreo.

El modelo parte del modelo base multilingüe PP-OCRv6 de Benjamin Kiessling y se ha ajustado mediante fine-tuning con `ketos train` sobre líneas procedentes de registros de Karasubazar (1841-1887), Simferopol (1886-1908) y Yalta (1854-1875). Su relevancia radica en que permite digitalizar y buscar miles de páginas manuscritas que nadie ha transcrito, ejecutándose en un ordenador convencional sin tarjeta gráfica y manteniendo los escaneos en local.

El repositorio ocupa aproximadamente 0,1 GB y se distribuye en formato safetensors compatible con la librería kraken.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento de texto manuscrito basado en PP-OCRv6 multilingüe (kraken/ketos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (procesa página a página, línea a línea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ru (ruso, ortografía anterior a 1918), he (hebreo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre el modelo base multilingüe PP-OCRv6 de Benjamin Kiessling y se ejecuta con la librería kraken (versión probada: kraken 7.3 y Python 3.12). El ajuste se realizó con `ketos train` en varias rondas sobre líneas extraídas de registros de Karasubazar (1841-1887), Simferopol (1886-1908) y Yalta (1854-1875). Las transcripciones de las líneas de entrenamiento fueron generadas mayoritariamente por modelos de IA más grandes y por versiones anteriores del propio modelo, y parcialmente por una persona. La ortografía se conserva tal y como la escribió el amanuense, y los dígitos árabes orientales se representan como dígitos ordinarios. Los escaneos y las líneas de entrenamiento no se incluyen en el repositorio.

## Capacidades

- Reconocimiento de texto manuscrito y de los encabezados impresos de los formularios en una misma página.
- Lectura conjunta de dos sistemas de escritura: cirílico (ruso pre-1918) y hebreo, con soporte de orden de lectura correcto para hebreo mediante la opción `--base-dir R`.
- Salida en dos formatos: texto plano (`scan.txt`) y JSON (`scan.json`) con la posición de cada línea en el escaneo.
- Puntuación de confianza por línea en una escala de 0 a 100.
- Procesamiento línea a línea de arriba abajo, apto para páginas con disposición en una sola columna.
- Funcionamiento en CPU sin necesidad de tarjeta gráfica.

## Casos de uso

- Digitalización y búsqueda de registros de nacimientos, matrimonios y defunciones: el modelo permite localizar rápidamente un nombre o un acta en grandes volúmenes de registros manuscritos sin transcribirlos previamente.
- Investigación genealógica: familias y genealogistas pueden buscar apellidos o fechas en miles de páginas escaneadas y verificar después el resultado sobre la imagen original.
- Archivística y catalogación: los archivos pueden extraer texto y coordenadas de línea para generar índices preliminares y metadatos de los fondos documentales.
- Humanidades digitales: investigadores pueden construir corpus de ruso pre-1918 y hebreo manuscrito para estudios lingüísticos o históricos a partir de los ficheros JSON con posiciones.
- Preservación local de documentos sensibles: al ejecutarse en CPU y procesar los escaneos en el propio equipo, resulta adecuado para fondos comunitarios o privados que no deben salir de la institución.
- Preprocesado para revisión humana asistida: la confianza por línea permite priorizar qué líneas requieren revisión manual, reduciendo el esfuerzo de transcripción.
- Punto de partida para nuevos registros: el modelo puede ajustarse con unas pocas páginas adicionales para adaptarse a otros registros manuscritos de características similares.

## Benchmarks y rendimiento

Evaluación sobre páginas no vistas en entrenamiento (187 líneas en ruso y 50 en hebreo procedentes de seis páginas excluidas del entrenamiento). La comparación se realizó contra lecturas de modelos de IA más grandes, no contra transcripción humana. No se cuentan espacios, puntuación ni mayúsculas.

| | Ruso: letras erróneas | Ruso: líneas completamente correctas | Hebreo: letras erróneas | Hebreo: líneas completamente correctas |
|---|---|---|---|---|
| Modelo base, antes del entrenamiento | 30,5% | 24% | 75,4% | 2% |
| Este modelo | 8,6% | 70% | 10,2% | 72% |

Verificación humana parcial: el autor leyó 52 líneas en hebreo, en su mayoría cortas y sencillas y con sugerencias de modelos de IA más grandes a la vista; el modelo coincidió exactamente en 46 de ellas. Las líneas de la prueba en ruso no han sido verificadas por una persona. Aproximadamente tres de cada cuatro líneas con confianza igual o superior a 95 resultaron completamente correctas.

## Requisitos de hardware

- Inferencia en CPU: el autor indica que funciona en un ordenador convencional sin tarjeta gráfica.
- VRAM estimada para GPU: no disponible.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU.
- Tamaño del repositorio: aproximadamente 0,1 GB, lo que facilita su descarga y ejecución en equipos modestos.
- Despliegue: kraken (versión probada 7.3, requisito `kraken>=7.1`) con Python 3.12; se incluye el script `read_page.py` para procesar una página completa y el comando `kraken -i ... segment -bl ocr` como alternativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| krymchak-registers-htr | HTR especializado (kraken) | ru (pre-1918), he | Apache 2.0 | Hugging Face |
| PP-OCRv6 multilingüe (modelo base) | OCR/HTR multilingüe | multilingüe | no disponible en la información proporcionada | Zenodo (DOI 10.5281/zenodo.21788410) |
| Otros modelos HTR de kraken | HTR | variable | variable | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de otros modelos HTR comparables en la información proporcionada, más allá del modelo base empleado.

## Limitaciones y advertencias

- El modelo está pensado para localizar información y revisar después el escaneo; antes de dar por buena una lectura conviene verificarla sobre la imagen.
- Rinde mejor en registros similares a los de entrenamiento; con otras caligrafías aumentarán los errores, y puede ayudar un breve entrenamiento adicional con unas pocas páginas del nuevo registro.
- Las partes más difíciles son los números de día en hebreo, las palabras muy cortas y los registros de matrimonio más antiguos (Karasubazar, 1849-1855).
- Lee línea a línea de arriba abajo: en páginas con columnas se mezclan líneas de columnas contiguas y un nombre partido en dos líneas permanece partido.
- La evaluación se hizo contra lecturas de modelos de IA más grandes, no contra transcripciones humanas; la prueba en ruso no ha sido verificada por una persona.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no se documenta de forma explícita, pero al tratarse de un modelo de reconocimiento de texto existe riesgo de lecturas incorrectas que deben verificarse.
- Licencia Apache 2.0, al igual que el modelo base: permite uso, modificación y redistribución; deben conservarse los ficheros `LICENSE` y `NOTICE`.
- Los escaneos y las líneas de entrenamiento no se incluyen en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danielmitrov/krymchak-registers-htr
- Kraken: https://kraken.re
- Modelo base PP-OCRv6 multilingüe (Benjamin Kiessling): https://doi.org/10.5281/zenodo.21788410
