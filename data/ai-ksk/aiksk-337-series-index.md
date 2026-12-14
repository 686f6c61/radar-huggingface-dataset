# AI-KSK/aiksk-337-series-index

## Resumen

AI-KSK/aiksk-337-series-index es un repositorio de tipo índice y registro de estado publicado por AI-KSK, un estudio independiente de producción de vídeo con IA que documenta su serie de 337 episodios técnicos sobre flujos de trabajo en ComfyUI. No contiene pesos de modelo ni es una release de modelo: es un mapa legible por máquina que enlaza cada número de episodio con el repositorio de Hugging Face que lo documenta, el vídeo original en Bilibili y el artículo técnico en inglés.

El repositorio resuelve un problema de trazabilidad: los nombres de los repositorios de la organización siguen el tema del episodio y no su número, por lo que no existe una ruta alfabética desde "episodio 147" hasta el repositorio correspondiente. Este índice aporta esa ruta de forma explícita, junto con el estado de cobertura de cada número de la secuencia, y registra de forma honesta los huecos: dos números (147 y 181) nunca se produjeron y se marcan como tales con la evidencia utilizada para llegar a esa conclusión.

Su relevancia actual es la de un artefacto de auditoría y descubrimiento para una serie técnica de gran volumen (335 episodios publicados de 337 planificados, 341 repositorios en la organización), con datos estructurados en CSV y JSON que permiten a scripts y motores de búsqueda navegar la producción sin depender de enlaces volátiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (índice de datos, no modelo) |
| Parametros totales | No disponible (no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh |
| Licencia | other |
| Formato de pesos | No disponible (contiene README.md, series_index.csv y series_index.json) |

## Arquitectura y entrenamiento

No aplica: este repositorio no es un modelo entrenado sino un índice y registro de estado. Su "arquitectura" es un conjunto de tres ficheros de datos: `README.md` con la tabla completa de 337 filas de episodios, `series_index.csv` con una fila por episodio (número, estado, id de repositorio de HF, URL del repositorio y BV de Bilibili) y `series_index.json` con los mismos datos en formato JSON para consumo por scripts.

Los estados registrados son `PUBLISHED` (el episodio tiene repositorio en HF y al menos un ancla pública), `VOID_SKIP` (el número nunca se produjo; no existe vídeo, artículo, portada ni flujo de trabajo) y `MISSING` (reservado para un episodio futuro planificado pero aún no publicado). No hay datos de entrenamiento, RLHF, DPO ni innovaciones técnicas de modelado asociadas.

## Capacidades

- Indexación y descubrimiento: mapea cada número de episodio (1-337) a su repositorio de Hugging Face, URL y BV de Bilibili.
- Registro de estado de cobertura: distingue episodios publicados de números vacíos y de episodios planificados.
- Consumo programático: los datos están disponibles en CSV y JSON para scripts de automatización y motores de búsqueda.
- Auditoría de cobertura: `series_index.csv` actúa como autoridad para distinguir una publicación real de un número vacío.
- Documentación de evidencia: registra la evidencia usada para concluir que los episodios 147 y 181 no existen (ausencia de título en el libro de producción, ventanas de subida en Bilibili sin hueco, base de datos del sitio con 795 entradas sin fila huérfana, y archivo público del uploader con 801 vídeos frente a 795 catalogados).
- Multilingüe en el sentido de que la serie se publica primero en chino (Bilibili) y después en inglés (artículo técnico).

## Casos de uso

- Descubrimiento de episodios por número: un lector o un script consulta `series_index.csv` para obtener el repositorio de Hugging Face correspondiente a un número de episodio concreto, resolviendo la ausencia de ruta alfabética entre número y nombre de repositorio.
- Auditoría de cobertura de la serie: un investigador usa la columna `status` para verificar que 335 de 337 episodios están publicados y que 2 son números vacíos verificados, sin tener que revisar manualmente cada repositorio.
- Reconstrucción de un episodio: a partir del número, se localiza el repositorio, se lee la sección del README sobre estructura del flujo de trabajo, se descarga el JSON y se contrasta la lista de modelos con las fuentes upstream citadas.
- Automatización de catálogo: un script recorre `series_index.json` para generar un catálogo interno, un feed o una base de datos de la serie con enlaces duraderos a los repositorios de HF.
- Citación académica o técnica: al citar un episodio se usa el repositorio de HF (copia duradera) y el vídeo de Bilibili (fuente primaria), no este índice, según las instrucciones del propio repositorio.
- Integración en pipelines de búsqueda: un motor de búsqueda o un asistente puede usar el índice para responder preguntas del tipo "¿qué episodio trata sobre mantener la consistencia de un rostro entre planos?" resolviendo primero el número y luego el repositorio.
- Verificación de enlaces: un proceso de mantenimiento comprueba la vigencia de los BV de Bilibili registrados (319 episodios con BV) frente a los repositorios de HF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos de modelo.
- GPU recomendadas: no aplica.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: no aplica como modelo; el índice se consume como ficheros CSV/JSON o vía la API de Hugging Face.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. Este repositorio es un índice de datos, no un modelo, por lo que no existen alternativas comparables en la misma categoría de modelo. Como artefactos equivalentes en su función (índices de series o catálogos de repositorios) no se dispone de información en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni pipeline de inferencia; no debe evaluarse como modelo de IA.
- Cobertura incompleta por diseño: 2 de 337 números (147 y 181) son vacíos verificados y no se rellenarán con repositorios vacíos para no convertir un 335/337 verificado en un 337/337 no verificable.
- Enlaces externos volátiles: los vídeos de Bilibili envejecen y los enlaces rotan; el repositorio de HF se presenta como la copia duradera, pero los BV registrados (319) pueden dejar de resolver.
- Dependencia de la API de Bilibili: el propio autor documenta que el endpoint de listado del espacio devuelve errores de control de riesgo (412 / -352) y requiere sesión autenticada, lo que limita la verificación automática de los 6 vídeos no enumerables (801 frente a 795 catalogados).
- Licencia "other": no se especifican en la información disponible los términos exactos de uso comercial; debe consultarse el texto completo de la licencia en el repositorio antes de reutilizar los datos.
- Idiomas limitados a en y zh: la fuente primaria (vídeo en Bilibili) está en chino y el artículo técnico en inglés; no hay traducción a otros idiomas documentada.
- Los flujos de trabajo referenciados pueden no ser redistribuibles en algunos casos: el propio índice indica que, cuando el grafo no puede redistribuirse, el repositorio del episodio contiene un documento que describe su estructura de nodos en lugar del JSON.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/aiksk-337-series-index
- Serie AI-KSK en Bilibili: no disponible (no se proporciona URL concreta en la información)
- Artículos técnicos en inglés de la serie: no disponible (no se proporciona URL concreta)
- Repositorios de episodios individuales en la organización AI-KSK: no disponible (no se listan URLs concretas)
- Espejos en ModelScope y Civitai: no disponible (mencionados en la model card sin URL)
