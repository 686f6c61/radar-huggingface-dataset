# foliokestrel/haarlem-ocr-fusion

## Resumen

Haarlem OCR Fusion es un sistema de post-corrección de OCR para prensa histórica neerlandesa desarrollado por el usuario foliokestrel. No es una red neuronal generativa: es un selector de fusión basado en un clasificador de árboles impulsados (CatBoost, 350 árboles) que combina tres lecturas OCR de la misma línea de periódico —la del archivo, la de un lector neerlandés general y la del lector específico de Haarlem— y propone ediciones locales sobre la lectura de Haarlem, devolviendo los desplazamientos de caracteres originales para su revisión. Se distribuye como una rueda de Python de 513 KB que incluye los árboles entrenados, recuentos de texto histórico y dos ejemplos, y se ejecuta sin conexión en CPU con NumPy y RapidFuzz.

El problema que resuelve es la mejora de transcripciones de periódicos del siglo XVII sin acceso a la imagen durante la inferencia. Sobre 19 números reservados del *Oprechte Haerlemsche courant* de finales de 1676, el error medio de caracteres frente al texto de biblioteca baja del 9,50 % al 8,24 %, con mejora en los 19 números, aunque 268 líneas empeoran. Es relevante para proyectos de humanidades digitales que necesitan un paso de corrección reproducible, auditable y de bajo coste computacional antes de la revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de árboles impulsados (CatBoost, 350 árboles) sobre alineamiento por distancia de edición de caracteres; no es una red neuronal |
| Parametros totales | No disponible (modelo basado en árboles; los árboles entrenados se incluyen en la rueda) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible (procesa línea a línea; no hay ventana de contexto secuencial) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | Neerlandés (nl) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Rueda de Python (`folio_haarlem_fusion-0.1.0-py3-none-any.whl`, 513 KB); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El sistema alinea cada lectura OCR con el texto de Haarlem mediante distancia de edición de caracteres. Para cada discrepancia, un clasificador de 350 árboles compara sustituciones, inserciones y borrados propuestos usando contexto local, acuerdo entre lectores y frecuencias del texto de entrenamiento. El modelo puede ensamblar una nueva grafía a partir de fragmentos de las tres entradas, pero no puede inspeccionar el escaneo de forma independiente.

El entrenamiento se realizó con 55 números del *Oprechte Haerlemsche courant* comprendidos entre el 2 de enero y el 11 de agosto de 1676, y el umbral se seleccionó sobre los 18 números siguientes. La evaluación final cubre los últimos 19 números (27 de octubre a 29 de diciembre de 1676), con 6.544 líneas emparejadas de forma única y 400.516 caracteres de referencia normalizados. El dataset asociado es `foliokestrel/haarlem-1676-newspaper-ocr`.

## Capacidades

- Post-corrección de lecturas OCR línea a línea en neerlandés histórico, combinando tres lectores.
- Proposición de ediciones locales (sustituciones, inserciones y borrados) con puntuación de confianza para ordenar candidatos.
- Devolución de intervalos de desplazamientos de caracteres Unicode de la lectura de Haarlem, lo que permite aplicar las ediciones de forma auditable.
- Ensamblaje de grafías nuevas a partir de fragmentos de las tres lecturas.
- Procesamiento por lotes mediante `model.batch(records)` con lotes de unos 128 diccionarios.
- Filtro `--changed-only` para generar colas de revisión únicamente con líneas modificadas.
- Generación de hojas de revisión offline (HTML autónomo de 7,3 MB con 221 propuestas) para aceptar ediciones y exportar decisiones.
- Integración con la herramienta Folio Dutch ALTO para procesar escaneos y ficheros ALTO con metadatos de página, orden de lectura y cajas.
- Ejecución sin conexión en CPU, sin GPU, con dependencias NumPy y RapidFuzz.
- No dispone de generación de texto libre, razonamiento conversacional, visión, tool calling ni capacidades de agente.

## Casos de uso

- Digitalización de prensa histórica neerlandesa: aplicar la fusión sobre las tres lecturas existentes de cada línea para reducir el error de caracteres antes de publicar el corpus en una biblioteca digital, con la ventaja de que las ediciones son reproducibles y reversibles.
- Colas de revisión humana en proyectos de humanidades digitales: generar la hoja de revisión HTML offline con las propuestas y sus puntuaciones, de modo que un transcriptor pueda aceptar o rechazar cada edición viendo el escaneo, y exportar las decisiones.
- Búsqueda y recuperación en corpus históricos: la reducción del error medio (del 9,50 % al 8,24 %, y de 8,52 % a 7,55 % en los números de 1675) aumenta el número de coincidencias de palabras de referencia en 1.698 y reduce pérdidas en 64, lo que mejora la precisión de índices de búsqueda léxica.
- Integración en pipelines ALTO: usar `folio-alto index` con ambos lectores y después `folio-fuse` para conservar metadatos de página, orden de lectura y cajas, manteniendo la trazabilidad entre imagen y texto corregido.
- Normalización de ediciones previas sin reescanear: si un archivo ya tiene tres lecturas guardadas (archivo, lector general y lector de Haarlem), aplicar `folio-fuse readings.jsonl` sin volver a ejecutar OCR sobre las imágenes.
- Auditoría y validación metodológica: registrar la puntuación de cada propuesta y los desplazamientos de caracteres para documentar en publicaciones científicas qué cambios se aceptaron y cuáles se rechazaron, como ilustra el caso de *Thomas Net* / *Thomas Nen* con puntuación 0,82.
- Evaluación comparativa de nuevos lectores OCR: la arquitectura de selección permite medir el valor añadido de un lector concreto frente a la votación por mayoría (que obtiene 10,16 % de error frente al 8,24 % de la fusión).

## Benchmarks y rendimiento

Evaluación sobre los últimos 19 números de 1676 (6.544 líneas emparejadas de forma única, contribución igualitaria por número, 400.516 caracteres de referencia normalizados):

| Lectura | Error medio de caracteres | Ediciones de caracteres | Líneas exactas |
|---|---:|---:|---:|
| Archivo | 42,06 % | 167.828 | 142 |
| Neerlandés general | 18,90 % | 75.202 | 77 |
| Haarlem | 9,50 % | 37.662 | 1.261 |
| Voto por mayoría | 10,16 % | 40.285 | 905 |
| Fusión | **8,24 %** | **32.601** | **1.805** |

Frente a la lectura de Haarlem, la fusión mejora 2.159 líneas, empeora 268 y empata en el resto. La reducción media es de 1,26 puntos porcentuales (intervalo de confianza del 95 % por bootstrap pareado por número: 1,14–1,39). Gana 1.698 coincidencias de palabras de referencia y pierde 64, contando palabras únicas en minúsculas de al menos cuatro letras o dígitos dentro de cada línea.

Evaluación adicional sobre 14 números de 1675 (4.757 líneas): el selector congelado reduce el error medio de caracteres del 8,52 % al 7,55 %; 181 líneas empeoran y 69 no tienen rectángulo de archivo único emparejado, por lo que conservan la lectura original.

## Requisitos de hardware

- Inferencia en CPU exclusivamente: no requiere GPU. Las dependencias declaradas son NumPy y RapidFuzz.
- Entorno probado: Linux x86-64 con Python 3.10; la rueda declara compatibilidad con Python 3.10–3.14.
- VRAM estimada: 0 GB (no aplica).
- GPUs recomendadas: no disponible; el sistema no hace uso de aceleración por GPU.
- Tamaño en disco: la rueda ocupa 513 KB e incluye árboles entrenados y recuentos de texto.
- Despliegue: instalación mediante `pip` de la rueda y ejecución con la CLI `folio-fuse` o la API de Python (`Selector`, `model.select`, `model.batch`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada. El procesamiento es por lotes de unos 128 diccionarios y la fusión se ejecuta sobre ficheros JSONL línea a línea.

## Comparativa con modelos similares

Los sistemas comparables pertenecen al mismo ecosistema de lectura OCR de prensa neerlandesa, pero son lectores, no correctores:

| Sistema | Naturaleza | Función | Licencia | Disponibilidad |
|---|---|---|---|---|
| Haarlem OCR Fusion | Clasificador de árboles (CatBoost) | Fusión y post-corrección de tres lecturas | CC BY-SA 4.0 | Rueda de Python en Hugging Face |
| Voto por mayoría (línea base) | Heurística de agregación | Selección sin aprendizaje | No aplica | Incluida en la evaluación del propio repositorio |
| Folio Dutch Newspaper OCR | Lector OCR | Genera lecturas neerlandesas generales | No disponible en la información | Hugging Face (foliokestrel/folio-dutch-newspaper-ocr) |
| Haarlem 1677-1683 Line OCR | Lector OCR especializado | Genera lecturas para el período 1677-1683 | No disponible en la información | Hugging Face (foliokestrel/haarlem-1677-1683-line-ocr) |

No se han identificado en la información disponible otros correctores de fusión de lecturas OCR para neerlandés histórico comparables en arquitectura o datos.

## Limitaciones y advertencias

- No inspecciona el escaneo: solo combina tres lecturas de texto, por lo que no puede detectar errores en los que los tres lectores coinciden erróneamente.
- Riesgo de alucinación textual: en el ejemplo documentado, cambia *Thomas Net* por *Thomas Nen* con una puntuación de 0,82, cuando la imagen y el texto de biblioteca respaldan la lectura original de Haarlem. Conviene verificar citas, nombres y números contra la impresión.
- Las puntuaciones ordenan candidatos y no tienen garantía probabilística.
- Empeoramiento medido: 268 líneas empeoran sobre los 19 números reservados de 1676 y 181 sobre los 14 números de 1675 (por ejemplo, *Prenslaw* resulta dañado en la misma página en la que *Hambu-g* se corrige a *Hamburg*).
- Dependencia de la línea canónica: la fusión aplica ediciones sobre la lectura de Haarlem; si esta lectura falta o está mal emparejada (69 líneas sin rectángulo de archivo único en 1675 se conservan sin cambios), la fusión no se aplica.
- Los intervalos de desplazamiento son semiaabiertos sobre `folio_fusion.search_text(haarlem)`; las ediciones deben aplicarse de derecha a izquierda y normalizarse después. Un inicio y un fin iguales indican una inserción.
- Dominio restringido: solo neerlandés histórico y periódicos del siglo XVII; el rendimiento fuera de ese dominio no está evaluado.
- Licencia CC BY-SA 4.0: permite uso comercial, pero impone atribución y compartir bajo la misma licencia las obras derivadas, lo que afecta a la integración en productos propietarios.
- Entrenamiento solo con números del *Oprechte Haerlemsche courant* de 1676; la generalización a otras cabeceras o imprentas no está verificada.

## Enlaces

- Página en Hugging Face: https://huggingface.co/foliokestrel/haarlem-ocr-fusion
- Rueda de Python: https://huggingface.co/foliokestrel/haarlem-ocr-fusion/resolve/main/folio_haarlem_fusion-0.1.0-py3-none-any.whl
- Hoja de revisión offline (7,3 MB): https://huggingface.co/foliokestrel/haarlem-ocr-fusion/resolve/main/review/haarlem-review.html?download=true
- Dataset de entrenamiento: https://huggingface.co/datasets/foliokestrel/haarlem-1676-newspaper-ocr
- Lector Folio Dutch ALTO: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr/blob/3be8a34da3a5ebf7a0b870034b0e9c8ab21c5b64/python/alto/README.md
- Lector Haarlem 1677-1683: https://huggingface.co/foliokestrel/haarlem-1677-1683-line-ocr
- Predicciones de evaluación de 1675: https://huggingface.co/foliokestrel/haarlem-ocr-fusion/resolve/main/evaluation/1675/predictions.jsonl.gz
- Ejemplo de escaneo (3 de diciembre de 1676, página 1): https://resolver.kb.nl/resolve?urn=ddd:010927153:mpeg21:p001
- Ejemplo de escaneo (3 de noviembre de 1676, página 2): https://resolver.kb.nl/resolve?urn=ddd:010927144:mpeg21:p002
