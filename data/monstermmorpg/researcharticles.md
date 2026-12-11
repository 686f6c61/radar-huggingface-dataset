# MonsterMMORPG/ResearchArticles

## Resumen

`MonsterMMORPG/ResearchArticles` no es un modelo de inteligencia artificial, sino un repositorio de Hugging Face que actúa como archivo curado de publicaciones académicas del investigador Furkan Gözükara y colaboradores, abarcando el periodo 2012-2026. El repositorio contiene 16 entradas de publicación: 11 artículos de revista, 1 capítulo de libro, 2 contribuciones a congresos, una tesis de máster y una tesis doctoral, junto con el libro editado completo de 2026 y el capítulo de 34 páginas descargable por separado. El tamaño del repositorio es de 0,4 GB, compuesto fundamentalmente por ficheros PDF.

Los temas de investigación cubiertos incluyen búsqueda de productos y comercio electrónico, record linkage y normalización de datos ruidosos, crawling web enfocado, análisis de sentimiento para turco e inglés, visión por computador (detección de objetos con YOLOv8, agricultura de precisión), forense digital, reconocimiento de escritura en el aire e interacción persona-ordenador, y personalización de modelos visuales generativos con énfasis en reproducibilidad y evaluación. El repositorio indexa 13 registros DOI distintos: 10 de artículos de revista, 1 de libro de actas y 2 de tesis en ResearchGate.

Es relevante para desarrolladores e investigadores porque funciona como punto de acceso centralizado a la producción científica del autor, con enlaces directos a PDFs, DOIs y carpetas de eventos con material complementario (certificados, programas, pósteres). No debe confundirse con un modelo entrenado: no contiene pesos, tokenizador ni configuración de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un repositorio documental) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (contenido en turco e inglés según los títulos) |
| Licencia | no disponible |
| Formato de pesos | no aplica; el contenido son ficheros PDF |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene un modelo entrenado, sino una colección de documentos académicos en formato PDF organizados por año, tipo de publicación y evento. La estructura incluye un índice rápido con tabla de año, título, ficheros, tipo, venue y DOI, además de carpetas específicas para congresos y eventos (por ejemplo, `conferences/2026-Istanbul-Congress/`) que agrupan papers, actas, certificados, programas, registros de participantes, pósteres y fotografías de pósteres.

No hay información sobre datos de entrenamiento, procesos de RLHF/DPO ni innovaciones técnicas de modelado, porque el artefacto no es un modelo. La única "innovación" documental es la organización de material científico con enlaces persistentes (DOI) y ficheros descargables directamente desde el hub.

## Capacidades

- Almacenamiento y distribución de artículos científicos en PDF con enlaces directos de descarga.
- Indexación de publicaciones por año, tipo (artículo, capítulo, congreso, tesis) y temática.
- Provisión de DOIs verificables para citación académica.
- Agrupación de material de eventos científicos (programas, certificados, pósteres).
- Acceso al libro completo de 2026 y a su capítulo separado de 34 páginas.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multimodales, al no ser un modelo.

## Casos de uso

- Revisión bibliográfica: un investigador en visión por computador puede descargar directamente los artículos sobre YOLOv8 y detección de setas ostra para citarlos con su DOI correspondiente.
- Estudio de técnicas de record linkage: los artículos sobre normalización de datos ruidosos y clustering de identidad de producto sirven como referencia para proyectos de deduplicación de catálogos.
- Reproducibilidad en modelos generativos visuales: el capítulo de 2026 sobre personalización y evaluación de modelos visuales generativos proporciona un marco para auditar pipelines de difusión.
- Consulta de tesis completas: las tesis de máster y doctorado permiten seguir la metodología completa que conecta crawling, normalización, matching, ranking y evaluación.
- Docencia y formación: el material de congresos (programas, pósteres, certificados) puede usarse como ejemplo de comunicación científica y organización de eventos.
- Investigación en agricultura de precisión: los artículos sobre pérdida de alineación direccional y reconstrucción de canales RGB para YOLOv8 ofrecen técnicas concretas de localización de objetos aplicables a cultivos.
- Análisis de sentimiento multilingüe: los trabajos sobre turco e inglés sirven de base para comparar enfoques en lenguas de recursos medios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU ni VRAM: el repositorio solo contiene ficheros PDF de 0,4 GB.
- Cualquier equipo con espacio en disco suficiente y un lector de PDF puede consumir el contenido.
- No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI, al no existir pesos de modelo.
- No aplica latencia ni throughput de inferencia.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque el artefacto no es un modelo de IA, sino un archivo de publicaciones académicas. Podría compararse con otros repositorios de Hugging Face que alojan datasets o documentación, pero no se dispone de información sobre alternativas equivalentes en la búsqueda realizada.

## Limitaciones y advertencias

- No es un modelo: no puede usarse para inferencia, generación ni ninguna tarea de IA.
- La licencia no está declarada, por lo que el uso comercial o la redistribución del contenido requieren contactar con el autor.
- El contenido está mayoritariamente en turco e inglés; no hay traducciones ni versiones en castellano.
- Algunos DOIs aparecen como "not confirmed" (por ejemplo, el capítulo de 2026), lo que puede afectar a la citación formal.
- El repositorio depende de enlaces externos (Google Drive, ResearchGate, DOI) que pueden dejar de estar disponibles.
- No hay garantía de actualización ni de integridad de los ficheros PDF más allá de la fecha de última modificación indicada (2026-12-11).
- El tamaño de 0,4 GB limita la descarga en entornos con poco ancho de banda, aunque es manejable para uso individual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MonsterMMORPG/ResearchArticles
- Perfil del autor en X: https://x.com/FurkanGozukara
- Google Scholar: https://scholar.google.com/citations?view_op=list_works&hl=en&hl=en&user=_2_KAUsAAAAJ
- ORCID: https://orcid.org/0000-0001-9379-2163
- LinkedIn: https://www.linkedin.com/in/furkangozukara/
- YouTube: https://www.youtube.com/SECourses
- Medium: https://medium.com/@furkangozukara
- DOI artículo Agriculture (setas ostra): https://doi.org/10.3390/agriculture16181985
- DOI artículo Applied Sciences (YOLOv8): https://doi.org/10.3390/app16168286
- DOI actas congreso Estambul 2026: https://doi.org/10.30546/19023.978-9952-610-87-1.2026.100.1144
