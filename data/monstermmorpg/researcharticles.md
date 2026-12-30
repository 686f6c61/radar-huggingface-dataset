# MonsterMMORPG/ResearchArticles

## Resumen

El repositorio `MonsterMMORPG/ResearchArticles`, publicado por Furkan Gözükara (MonsterMMORPG), no es un modelo de inteligencia artificial sino un archivo documental: una colección curada de artículos de investigación, capítulos de libro, contribuciones a congresos y tesis (MSc y PhD) del autor y sus colaboradores, con un rango temporal declarado de 2012 a 2026. El repositorio ocupa 0,5 GB y contiene 17 entradas de publicación, 17 registros DOI distintos, dos libros editados en 2026 y cuatro colecciones de eventos y congresos con carpetas específicas para ponencias, actas, certificados, programas, pósteres y fotografías de pósteres.

Los temas centrales declarados por el autor son la generación aumentada por recuperación (RAG), los modelos de lenguaje grandes, la búsqueda de productos, el enlazado de registros (record linkage), el rastreo web focalizado, el análisis de sentimiento, la visión por computador, la IA generativa, la informática forense y la interacción persona-ordenador. El contenido es fundamentalmente metodológico y de sistemas completos, con tesis que conectan rastreo, normalización, emparejamiento, ranking y evaluación.

Su relevancia práctica es la de un corpus de referencia y citación académica, no la de un artefacto desplegable: no hay pesos, arquitectura, tokenizador ni pipeline de inferencia. Cualquier evaluación como modelo debe descartarse; su utilidad se limita a consulta bibliográfica, verificación de DOIs y recuperación de PDFs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; repositorio documental de PDFs) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la model card; el contenido incluye publicaciones en turco e inglés |
| Licencia | no disponible |
| Formato de pesos | no aplica; artefactos en PDF |
| Tamano del repositorio | 0,5 GB |
| Pipeline de Hugging Face | no disponible |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-03-22 |
| Ultima actualizacion | 2026-12-29 |
| Entradas de publicacion | 17 (11 articulos de revista, 2 capitulos de libro, 2 contribuciones a congreso, 1 tesis MSc, 1 tesis PhD) |
| Registros DOI | 17 (10 de articulo, 2 de capitulo, 2 de libro editado, 1 de actas, 2 de tesis en ResearchGate) |

## Arquitectura y entrenamiento

No aplica. El repositorio no describe una arquitectura de red neuronal, un proceso de entrenamiento, un conjunto de datos de preentrenamiento ni fases de ajuste como RLHF o DPO. La información disponible corresponde a metadatos bibliográficos y a una tabla índice de publicaciones con tipo, venue, foco temático y DOI.

Los temas técnicos tratados en las publicaciones incluyen RAG empresarial con control de versiones, control de acceso y grounding de citas; personalización de modelos visuales generativos con énfasis en reproducibilidad y evaluación; detección de setas ostra mediante YOLOv8 con reconstrucción estructural de canales RGB; predicción de precios de vivienda con algoritmos de aprendizaje automático; y análisis de sentimiento en turco e inglés.

## Capacidades

- El repositorio no ofrece generación de texto, razonamiento, código, matemáticas, visión, audio ni ninguna capacidad de inferencia.
- No hay soporte de tool calling ni de function calling.
- No hay soporte de agentes ni de razonamiento multi-paso.
- Consulta bibliográfica: permite descargar PDFs de los trabajos y resolver sus DOIs.
- Recuperación de metadatos: tabla índice con año, título, archivos, tipo, venue, foco y DOI.
- Organización de material de congresos: carpetas por evento con ponencias, actas, certificados, programas, registros de participantes, pósteres y fotografías.
- Indexado separado de estudios duplicados (resumen de congreso IMSEC y artículo de número especial asociado).

## Casos de uso

- Revisión sistemática de literatura: usar la tabla índice y los PDFs para localizar publicaciones sobre un tema concreto (por ejemplo, RAG empresarial) y citarlas por DOI. El repositorio está pensado precisamente como colección curada y citable.
- Verificación de citas académicas: cada entrada incluye DOI resoluble, lo que permite comprobar la existencia del artículo en el venue declarado (Agriculture Vol. 16, No. 18, artículo 1985; capítulos en Vizetek Yayıncılık y BİDGE Yayınları).
- Construcción de un corpus de evaluación de RAG: los capítulos y tesis centrados en RAG, grounding de citas y evaluación de sistemas LLM sirven como material de referencia para diseñar métricas y protocolos de evaluación.
- Estudio de sistemas de detección de objetos en agricultura de precisión: el artículo sobre detección de setas ostra con YOLOv8 y reconstrucción estructural de canales RGB aporta ejemplos concretos de modificación de entradas para mejora de detección.
- Análisis de sentimiento multilingüe turco-inglés: los trabajos de sentimiento sirven de base metodológica para tareas de procesado de texto en estos idiomas.
- Documentación y preservación de material de congresos: las cuatro colecciones de eventos, con certificados, programas y pósteres, son útiles como archivo administrativo o como ejemplo de estructuración de repositorios documentales.
- Referencia de enlazado de registros y normalización de datos ruidosos: las publicaciones sobre product identity clustering y record linkage aplican a proyectos de deduplicación de catálogos de comercio electrónico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay pesos ni artefactos de inferencia que evaluar. Los artículos pueden contener resultados experimentales propios (por ejemplo, en detección de objetos o predicción de precios), pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM para inferencia: no aplica; no hay pesos del modelo.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Despliegue: no procede usar vLLM, llama.cpp, Ollama ni TGI. El acceso se realiza descargando PDFs desde Hugging Face o mediante `git clone` del repositorio de 0,5 GB.
- Latencia y throughput: no disponibles; dependen únicamente de la descarga de archivos.
- Almacenamiento: aproximadamente 0,5 GB en disco para el repositorio completo.
- Consulta alternativa: los contenidos también están referenciados en furkangozukara.com y en Google Scholar.

## Comparativa con modelos similares

| Repositorio | Tipo | Tamano | Licencia | Disponibilidad | Uso como modelo |
|---|---|---|---|---|---|
| MonsterMMORPG/ResearchArticles | Archivo documental (PDFs) | 0,5 GB | no disponible | Hugging Face | No |
| Modelos de lenguaje open weights (categoria generica) | Pesos de red neuronal | Variable | Variable | Hugging Face, GGUF | Si |
| Repositorios de datasets academicos (categoria generica) | Datos y metadatos | Variable | Variable | Hugging Face Datasets | No (requieren otro modelo) |

No se conocen modelos comparables en el mismo formato porque este repositorio no pertenece a la categoria de modelos; la comparativa con LLMs u otros modelos carece de sentido tecnico. No disponible como alternativa equivalente.

## Limitaciones y advertencias

- No es un modelo de IA: no contiene pesos, configuracion, tokenizador ni pipeline. Integrarlo en un flujo de inferencia es un error conceptual.
- Licencia no disponible: la model card no declara terminos de uso; el uso comercial o la redistribucion de los PDFs no esta autorizado explicitamente y debe verificarse con el autor o con cada editorial.
- Sesgos: el corpus refleja la produccion de un autor concreto y sus colaboradores, con fuerte presencia de publicaciones propias y de un rango tematico acotado; no es representativo del estado del arte general.
- Idiomas: la model card no declara idiomas soportados; el material visible esta en turco e ingles, lo que limita su uso en otros idiomas.
- Calidad y trazabilidad: las cifras de publicaciones y DOIs provienen de la propia model card; conviene verificar los DOIs antes de citar.
- Duplicidad intencionada: un mismo estudio aparece como resumen de congreso y como articulo de numero especial, por lo que puede contarse dos veces en analisis bibliometricos.
- Descargas y likes en cero: no hay evidencia de uso de la comunidad ni de mantenimiento mas alla de la fecha de actualizacion indicada.
- Alucinacion: no aplica al repositorio en si, pero cualquier sistema que lo indexe para RAG debe evaluar la recuperacion y el grounding de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MonsterMMORPG/ResearchArticles
- Kaggle Models / perfil del autor: https://huggingface.co/MonsterMMORPG
- Sitio del autor: https://furkangozukara.com/
- Pagina de contacto academico: https://furkangozukara.com/about/
- Google Scholar: https://scholar.google.com/citations?view_op=list_works&hl=en&hl=en&user=_2_KAUsAAAAJ
- ORCID: https://orcid.org/0000-0001-9379-2163
- LinkedIn: https://www.linkedin.com/in/furkangozukara/
- YouTube: https://www.youtube.com/SECourses y https://www.youtube.com/@SECourses
- Medium: https://medium.com/@furkangozukara
- X: https://x.com/FurkanGozukara
- Patreon: https://www.patreon.com/c/SECourses
- DOI capitulo 2026 (RAG empresarial): https://doi.org/10.54637/vizetek.9786253827281.15
- DOI capitulo 2026 (modelos visuales generativos): https://doi.org/10.70269/10.70269/1683491473
- DOI articulo 2026 (YOLOv8, setas ostra): https://doi.org/10.3390/agriculture16181985
