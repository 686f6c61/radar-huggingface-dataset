# MaxNoichl/where-in-science-maps

## Resumen

`MaxNoichl/where-in-science-maps` es un repositorio de artefactos (no un modelo de lenguaje) publicado por Max Noichl que contiene proyecciones UMAP ajustadas y las coordenadas 2D correspondientes para el proyecto Where in Science (https://www.where-in-science.eu). El repositorio incluye, para tres espacios de embeddings distintos, un objeto UMAP entrenado y el layout resultante de las mismas 100.000 obras de OpenAlex, de modo que se puedan proyectar nuevos títulos y resúmenes sobre mapas ya construidos.

El problema que resuelve es la proyección incremental: en lugar de reentrenar el mapa completo cada vez que llega un documento nuevo, se aplica el UMAP ajustado a los vectores de entrada y se obtienen coordenadas 2D comparables con las del layout de referencia. Es relevante para pipelines de cartografía científica y análisis bibliométrico que necesitan representaciones visuales estables y reproducibles de grandes corpus.

Los tres espacios vectoriales cubiertos son `embeddinggemma-2` (768 dimensiones), `nemotron-3-embed-1b` (1.024 dimensiones) y `qwen3-embedding-8b` (1.024 dimensiones). Los vectores de mayor dimensión se truncan a las primeras 1.024 dimensiones y se normalizan tanto en entrenamiento como en proyección. El tamaño del repositorio es de 1,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (artefactos UMAP, no red neuronal) |
| Parametros totales | No disponible (no es un modelo parametrizado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los datos subyacentes son titulos y resumenes de OpenAlex) |
| Licencia | No disponible |
| Formato de pesos | Pickle de Python (objetos UMAP ajustados) y coordenadas 2D; requiere el index loader de la aplicacion |

## Arquitectura y entrenamiento

No se trata de un modelo de aprendizaje profundo con pesos entrenados de extremo a extremo, sino de proyecciones UMAP (Uniform Manifold Approximation and Projection) ajustadas de forma independiente para cada uno de los tres espacios de embeddings. Cada directorio contiene un UMAP entrenado y el layout 2D correspondiente a las mismas 100.000 obras de OpenAlex, lo que permite proyectar documentos adicionales sobre el mapa de referencia.

Los vectores de entrada de 1.024 dimensiones o más se truncan a sus primeras 1.024 dimensiones y se normalizan antes del ajuste y de la proyección. Las coordenadas están alineadas para visualización, por lo que las distancias deben interpretarse dentro del mapa seleccionado y no entre mapas distintos. Los artefactos están fijados a un entorno concreto: Python 3.10, `umap-learn` 0.5.7 y `pynndescent` 0.5.12. Los ficheros del mapper usan pickle de Python y requieren el index loader de la aplicación.

## Capacidades

- Proyección de títulos y resúmenes nuevos sobre mapas científicos 2D previamente ajustados.
- Layout 2D de referencia para 100.000 obras de OpenAlex en tres espacios de embeddings distintos.
- Truncado y normalización de vectores de 1.024 dimensiones para homogeneizar la entrada.
- Compatibilidad con tres modelos de embeddings: `embeddinggemma-2`, `nemotron-3-embed-1b` y `qwen3-embedding-8b`.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente.
- No dispone de soporte multilingüe declarado; depende del modelo de embeddings empleado aguas arriba.

## Casos de uso

- Cartografía científica interactiva: proyectar títulos y resúmenes de nuevos artículos sobre el mapa 2D de 100.000 obras para situarlos visualmente respecto a áreas temáticas existentes, usando el UMAP ajustado y el layout de referencia del mismo espacio de embeddings.
- Análisis bibliométrico de nichos: localizar agrupaciones de obras cercanas en el mapa para identificar subcampos emergentes y comparar su densidad frente al layout de referencia.
- Enriquecimiento de pipelines de descubrimiento: integrar la proyección en un flujo que ingiera registros de OpenAlex y asigne coordenadas 2D reproducibles sin reentrenar el mapa completo.
- Visualización en aplicaciones web: servir las coordenadas 2D precalculadas para renderizar mapas de la ciencia en el navegador con coste de cómputo mínimo en el cliente.
- Evaluación comparativa de embeddings: proyectar el mismo corpus con `embeddinggemma-2`, `nemotron-3-embed-1b` y `qwen3-embedding-8b` y comparar la estructura de los mapas resultantes para elegir el espacio vectorial más adecuado.
- Reproducibilidad de estudios: reutilizar los artefactos fijados a Python 3.10, `umap-learn` 0.5.7 y `pynndescent` 0.5.12 para replicar exactamente las proyecciones de un análisis publicado.
- Detección de duplicados y vecindad temática: usar las distancias dentro de un mismo mapa para localizar obras muy próximas y revisar posibles solapamientos temáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; la proyección UMAP sobre vectores de 1.024 dimensiones se ejecuta en CPU.
- GPU recomendadas: no se requiere GPU; el cuello de botella es la generación de embeddings aguas arriba, no la proyección.
- Cabe en cualquier equipo consumer: el repositorio ocupa 1,5 GB en disco y la inferencia UMAP es ligera en memoria frente a un modelo de lenguaje.
- Opciones de despliegue: scripts de Python con `umap-learn` 0.5.7 y `pynndescent` 0.5.12 sobre Python 3.10, integrados en el runtime de Where in Science mediante su index loader.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Proyecto | Tipo | Corpus | Dimensiones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `MaxNoichl/where-in-science-maps` | UMAP ajustado + layout 2D | 100.000 obras de OpenAlex | 768 y 1.024 | No disponible | Hugging Face |
| Mapas UMAP de OpenAlex (reentrenamiento propio) | UMAP ajustado desde cero | Variable | Variable | Depende del pipeline | Requiere entrenamiento propio |
| Visualizaciones t-SNE de corpus científicos | t-SNE | Variable | Variable | Depende del pipeline | Requiere entrenamiento propio |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde consultas; solo proyecta vectores sobre mapas 2D.
- Los artefactos están fijados a Python 3.10, `umap-learn` 0.5.7 y `pynndescent` 0.5.12; versiones distintas pueden producir proyecciones no equivalentes.
- Los ficheros del mapper usan pickle de Python, lo que implica riesgo de ejecución de código arbitrario: deben cargarse solo desde una revisión de confianza con hashes verificados.
- Las distancias solo son interpretables dentro de un mismo mapa; las coordenadas están alineadas para visualización y no son comparables entre los tres espacios de embeddings.
- Los vectores de más de 1.024 dimensiones se truncan a las primeras 1.024 y se normalizan, lo que descarta información del resto de dimensiones.
- La licencia no está declarada, por lo que el uso comercial y la redistribución no están claramente autorizados.
- No hay información sobre sesgos, cobertura lingüística ni calidad de los datos subyacentes de OpenAlex en la documentación disponible.
- El repositorio registra 0 descargas y 0 likes, sin pipeline declarado, lo que sugiere un uso muy limitado y poca validación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MaxNoichl/where-in-science-maps
- Aplicación Where in Science: https://www.where-in-science.eu
- Página personal del autor: https://maxnoichl.eu/talks/
