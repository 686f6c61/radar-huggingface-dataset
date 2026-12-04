# g3ida/absir-arabic-ocr-mini-v1.1

## Resumen

absir-arabic-ocr-mini v1.1 es un modelo de OCR a nivel de pagina para documentos arabes impresos, desarrollado por el usuario g3ida como evolucion de su version v1. Se trata de un ajuste fino supervisado sobre nvidia/Nemotron-3.5-Parse, un modelo de 0,7B parametros con encoder de vision de 0,44B y un decoder mBART de 10 capas. El modelo lee una imagen de pagina completa y devuelve cada bloque de la pagina en orden de lectura, etiquetado con su rol estructural: texto, encabezados de seccion, titulos, notas al pie, hashiya, leyendas, versos, tablas en HTML, elementos de lista, imagenes, ornamentos, sellos y elementos de paginacion.

La relevancia del modelo radica en su especializacion: frente a OCR genericos que producen texto plano, v1.1 preserva la estructura documental y la diacritizacion (tashkeel), mantiene etiquetas inline como negrita, superindices y saltos de linea, y distingue elementos propios de la tradicion editorial arabe como la hashiya o los versos con sadr y ajz separados. La version 1.1 mejora sobre v1 en todas las metricas reportadas, con un salto notable en estructura de tablas (TEDS 41,8 frente a 28,5) y en lectura de manuscritos no entrenados (CER 0,240 frente a 0,438 en Online-KHATT).

El modelo esta pensado para digitalizacion de patrimonio bibliografico arabe, pipelines de document AI y extraccion estructurada de libros impresos, y se distribuye con licencia openmdw-1.1 bajo la libreria transformers con codigo personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de vision + decoder mBART de 10 capas), basado en Nemotron-3.5-Parse |
| Parametros totales | 705.052.792 (0,7B), de los cuales 0,44B corresponden al encoder de vision |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; inferencia en bfloat16 segun el ejemplo de uso) |
| Idiomas soportados | arabe (ar) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors |
| Tamano del repo | 1,4 GB |
| Pipeline | image-text-to-text |
| Modelo base | nvidia/Nemotron-3.5-Parse |
| Fecha de creacion | 2026-12-03 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Nemotron-3.5-Parse: un encoder de vision de aproximadamente 0,44B parametros acoplado a un decoder de tipo mBART de 10 capas, con un total de 0,7B parametros. El pipeline es image-text-to-text: la imagen de pagina se procesa junto con un prompt especial que indica el formato de salida (markdown con clases estructurales, sin cajas delimitadoras). La salida es texto generado token a token donde cada bloque termina con una etiqueta de rol como `<class_Text>`, `<class_Section-header>` o `<class_Table>`.

El entrenamiento consistio en dos epocas de ajuste fino supervisado sobre 88.600 imagenes de pagina: escaneos de libros impresos limpiados, paginas revisadas de Arabic Wikisource, paginas renderizadas y capturas de documentos. Cada bloque de cada pagina esta etiquetado con su rol. En la primera epoca se entrena tambien el encoder de vision; en la segunda se congela el encoder y se aplica annealing. Los tres ultimos checkpoints se promedian, lo que redujo significativamente el bucle repetitivo. Posteriormente se aplica una ronda corta de preferencias centrada en el inicio de bucles: 275 pares, cada uno sobre el token concreto donde una lectura empieza a repetirse, lo que redujo los bucles en el conjunto de validacion un 75% sin afectar al CER mediano.

Una innovacion destacable es el preprocesado: el modelo fue entrenado con paginas ampliadas hasta llenar 1664x2048 pixeles, y el processor solo reduce, por lo que la model card recomienda ampliar la imagen antes de la inferencia. La decodificacion es greedy (`do_sample=False`, `repetition_penalty=1.0`).

## Capacidades

- OCR de pagina completa en arabe impreso, devolviendo todos los bloques en orden de lectura.
- Clasificacion estructural de bloques: texto, encabezados de seccion de tres niveles, titulos, notas al pie, hashiya, leyendas, versos (con sadr y ajz separados por `<hs>`), tablas de contenido, tablas en HTML, elementos de lista, imagenes, ornamentos y sellos.
- Deteccion de elementos de paginacion: encabezados y pies de pagina, numeros de pagina y catchwords.
- Preservacion de formato inline: negrita (`<strong>`), superindices (`<sup>`) para marcadores de nota y saltos de linea (`<br>`).
- Preservacion de diacriticos (tashkeel).
- Salida de tablas como HTML `<table>`.
- Lectura de manuscritos no entrenados especificamente, con CER de 0,240 en Online-KHATT.
- Procesamiento de imagenes de documentos y capturas de pantalla.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso.
- No se documenta soporte multilingue mas alla del arabe.

## Casos de uso

- Digitalizacion de patrimonio bibliografico arabe: el modelo procesa escaneos de libros impresos de dominio publico y devuelve texto estructurado con roles, adecuado para proyectos de bibliotecas digitales que necesitan preservar jerarquia de secciones, notas al pie y paginacion.
- Extraccion estructurada de tablas: convierte tablas impresas en HTML `<table>` directamente, lo que permite ingestarlas en bases de datos o hojas de calculo sin post-procesado manual de la estructura.
- Reconstruccion de ediciones criticas: al separar notas al pie, hashiya y versos con sadr y ajz, el modelo facilita la creacion de ediciones digitales academicas que respetan la disposicion editorial original.
- Pipelines de document AI para libros antiguos: la deteccion de encabezados, numeros de pagina y catchwords permite segmentar libros completos en capitulos y paginas de forma automatica a partir de los escaneos.
- Procesamiento de documentos con diacriticos: para corpus que requieren tashkeel (textos religiosos, poesia, material didactico), el modelo conserva las marcas diacriticas que los OCR genericos suelen descartar.
- Indexacion y busqueda full-text de corpus arabes: la salida etiquetada por rol permite indexar solo el cuerpo textual (excluyendo paginacion y notas) y construir buscadores sobre colecciones digitalizadas.
- Lectura asistida de manuscritos: aunque no fue entrenado para ellos, su CER de 0,240 en Online-KHATT lo hace util como primera pasada en proyectos de transcripcion de manuscritos que luego se revisan manualmente.

## Benchmarks y rendimiento

La model card reporta resultados comparativos entre v1 y v1.1 en las metricas mencionadas:

| Metrica | v1 | v1.1 |
|---|---|---|
| TEDS (estructura de tablas, Misraj) | 28,5 | 41,8 |
| CER (Online-KHATT, manuscrito) | 0,438 | 0,240 |
| Reduccion de bucles en validacion | no disponible | 75% |

No se han publicado resultados completos de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo de OCR y no de razonamiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: con 0,7B parametros en bfloat16, el modelo ocupa aproximadamente 1,4 GB de pesos; sumando activaciones y el encoder de vision, se estima un uso de VRAM en torno a 3-4 GB en bfloat16 (estimacion, no confirmada en la model card).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; el ejemplo de la model card usa `cuda` sin especificar modelo, por lo que una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unico metodo documentado); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que requiere codigo personalizado y un processor especifico.
- Latencia y throughput: no disponibles. La generacion es greedy con `max_new_tokens=4096`, lo que sugiere que paginas densas pueden requerir secuencias largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| absir-arabic-ocr-mini v1.1 | 0,7B | no disponible | OCR arabe estructurado | openmdw-1.1 | Hugging Face |
| nvidia/Nemotron-3.5-Parse | 0,7B | no disponible | Parseo de documentos (modelo base) | no disponible en la informacion | Hugging Face |
| absir-arabic-ocr-mini (v1) | 0,7B | no disponible | OCR arabe estructurado (version previa) | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks de modelos competidores en la informacion proporcionada para establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Sesgos de normalizacion ortografica: el modelo tiende a escribir la ya final (ى) como ya con dos puntos (ي), lo que en ediciones que no puntuan la ya final provoca cambios casi sistematicos (فى → في, ابى → ابي).
- Aunque v1.1 corrige la adicion de hamzas ausentes en la impresion (v1 escribia إلى, أن, أولاً donde la impresion tenia الى, ان, اولاً), la model card advierte de que persisten diferencias de ortografia frente a la impresion original.
- Riesgo de bucles: aunque la ronda de preferencias redujo los bucles un 75% en validacion, el fenomeno no esta eliminado por completo; la decodificacion greedy con `repetition_penalty=1.0` puede producir repeticiones en paginas dificiles.
- Entrenado solo para arabe impreso: el rendimiento en manuscritos es limitado (CER 0,240 en Online-KHATT) y no fue entrenado para ellos; en otros idiomas o escrituras no hay garantia de funcionamiento.
- Requiere preprocesado especifico: la imagen debe ampliarse a 1664x2048 antes de la inferencia, ya que el processor solo reduce; omitir este paso degrada la calidad.
- Requiere `trust_remote_code=True`: ejecuta codigo personalizado del repositorio, lo que implica un riesgo de seguridad que debe evaluarse en entornos de produccion.
- Licencia openmdw-1.1: deben revisarse los terminos concretos para uso comercial, ya que la model card no detalla restricciones adicionales.
- Sin datos publicados sobre contexto maximo, cuantizacion o latencia, lo que dificulta la planificacion de capacidad en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/g3ida/absir-arabic-ocr-mini-v1.1
- Version anterior (v1): https://huggingface.co/g3ida/absir-arabic-ocr-mini
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Arabic Wikisource: https://ar.wikisource.org
- Pagina de ejemplo en Wikimedia Commons (Qasim Amin, Tahrir al-Mar'a): https://commons.wikimedia.org/wiki/File:%D8%AA%D8%AD%D8%B1%D9%8A%D8%B1_%D8%A7%D9%84%D9%85%D8%B1%D8%A3%D8%A9_-_%D9%82%D8%A7%D8%B3%D9%85_%D8%A3%D9%85%D9%8A%D9%86.djvu
- Pagina de ejemplo en Wikimedia Commons (Ibn al-Nadim, al-Fihrist): https://commons.wikimedia.org/wiki/File:%D8%A7%D9%84%D9%81%D9%87%D8%B1%D8%B3%D8%AA.djvu
- Paper referenciado (arXiv:2502.14949): https://arxiv.org/abs/2502.14949
- Paper referenciado (arXiv:2509.18174): https://arxiv.org/abs/2509.18174
