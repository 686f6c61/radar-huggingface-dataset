# kkalyfo/geopres-jina-embeddings-v2-small-en-2

## Resumen

GeoPres projection para `jinaai/jina-embeddings-v2-small-en` es un artefacto publicado por el usuario kkalyfo que contiene un mapa lineal `W` de dimensiones 2 x 512, entrenado con la herramienta GeoPres para reducir embeddings de texto de 512 dimensiones a solo 2 dimensiones preservando distancias euclideas por pares. No es un modelo generativo ni un encoder de texto propiamente dicho: el backbone `jinaai/jina-embeddings-v2-small-en` permanece congelado y no se incluye en el repositorio, por lo que la inferencia consiste en una única multiplicación de matrices.

El proyecto forma parte del trabajo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027, arXiv:2612.29450), que estudia cómo comprimir embeddings ya calculados sin reentrenar el encoder. La relevancia práctica de esta variante concreta es acotada: el propio autor advierte que 2 dimensiones es un caso extremo pensado para visualización, donde la retención en MTEB cae al 35-38 % respecto al modelo completo. Es útil, por tanto, como ejemplo reproducible de reducción post-hoc y para trazados 2D, no como sustituto de un encoder de producción.

El repositorio ocupa 0.0 GB (solo el fichero de proyección), está etiquetado con `geopres`, `dimensionality-reduction` y `embeddings`, y acumula 127 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapa lineal (matriz de proyeccion 2 x 512); backbone jina-embeddings-v2-small-en congelado y no incluido |
| Parametros totales | No disponible (solo la matriz de proyeccion; el backbone no se distribuye en este repo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (depende del backbone jina-embeddings-v2-small-en, no especificada en el repo) |
| Tipos de cuantizacion | No disponible (artefacto de proyeccion, no pesos de red neuronal) |
| Idiomas soportados | No disponible (etiquetados como no disponibles; el backbone se denomina "-en") |
| Licencia | No disponible |
| Formato de pesos | No disponible (artefacto de la libreria `geopres`, cargado con `GeoPres.from_pretrained` o `Projection.from_pretrained`) |

## Arquitectura y entrenamiento

El artefacto no es un transformer, sino una transformación lineal post-hoc: una matriz `W` de 2 filas por 512 columnas entrenada con GeoPres para conservar las distancias euclídeas por pares de los embeddings producidos por `jinaai/jina-embeddings-v2-small-en`. El backbone se congela durante el proceso y no se descarga si se usa la clase `Projection`, que trabaja directamente sobre embeddings ya calculados (por ejemplo, procedentes de TEI, una base de datos vectorial o un proceso batch). La inferencia se reduce a una única multiplicación de matrices.

No se detalla en la información disponible el número de ejemplos, la composición del dataset, el objetivo de pérdida exacto ni el procedimiento de optimización; únicamente se remite al artículo arXiv:2612.29450 (EACL 2027) y al repositorio `github.com/konstantinoskalyfommatos/geopres` como fuentes del método. Una condición explícita del uso es que los embeddings de entrada deben provenir del mismo backbone con el mismo pooling, normalización y prefijos que se emplearon en el entrenamiento.

## Capacidades

- Proyección lineal de embeddings de 512 dimensiones a 2 dimensiones mediante una matriz 2 x 512 entrenada con GeoPres.
- Reducción de embeddings ya calculados sin descargar ni ejecutar el backbone (`Projection.from_pretrained`).
- Generación de embeddings reducidos directamente desde texto si el flujo lo permite (`GeoPres.from_pretrained` + `model.embed(["texto"])`, salida de forma (1, 2)).
- Preservación de distancias euclídeas por pares según el objetivo de entrenamiento de GeoPres.
- Caso de uso previsto: representación 2D para visualización.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento.

## Casos de uso

- Visualización 2D de colecciones documentales: proyectar embeddings de 512 dimensiones a 2 y trazar un scatter plot para detectar clústeres y solapamientos temáticos, que es el escenario para el que el autor diseñó esta variante.
- Revisión rápida de calidad de un corpus: comparar la separación visual de grupos etiquetados (por idioma, fuente o categoría) antes de construir una base vectorial, sin reentrenar el encoder.
- Control de deriva de embeddings entre versiones de un pipeline: aplicar la misma proyección a embeddings generados en lotes distintos y comprobar visualmente si la distribución se ha desplazado.
- Análisis exploratorio en cuadernos: inspeccionar similitudes cualitativas con 2 coordenadas legibles frente a 512, aceptando la pérdida de rendimiento documentada.
- Pipeline mixto con el backbone congelado: calcular embeddings con `jinaai/jina-embeddings-v2-small-en` en TEI o en una base vectorial y aplicar después `Projection.project(embeddings)` para obtener coordenadas 2D sin reejecutar el encoder.
- Material docente y reproducción de experimentos: ilustrar el efecto de la reducción post-hoc extrema (512 a 2) sobre la retención en MTEB (35-38 %), usando el código y el artículo como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única cifra de rendimiento recogida procede de la model card del autor y remite a la Sección 6 del artículo: en esta configuración de 2 dimensiones la retención en MTEB cae aproximadamente al 35-38 % respecto al modelo completo.

## Requisitos de hardware

- VRAM estimada: mínima; el artefacto es una matriz 2 x 512 (1024 valores) y el repositorio ocupa 0.0 GB. El coste real lo determina el backbone si se usa la ruta `GeoPres.embed`, no la proyección.
- GPU recomendadas: ninguna específica; la proyección puede ejecutarse en CPU. Si se opta por `GeoPres.embed`, el requisito es el de `jinaai/jina-embeddings-v2-small-en`.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; con la ruta `Projection` no hay descarga del backbone.
- Opciones de despliegue: paquete `geopres` desde PyPI (`pip install geopres`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un artefacto de proyección.
- Latencia y throughput: no disponibles en la información proporcionada; la operación es una multiplicación de matrices de forma (n, 512) x (512, 2).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (proyecciones post-hoc de embeddings de texto) ni resultados cifrados frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el autor no documenta sesgos del artefacto.
- Riesgo de alucinación: no aplica a este artefacto, que no genera texto; cualquier riesgo derivado corresponde al contenido de los embeddings del backbone.
- Limitación crítica de dimensión: con 2 dimensiones la retención en MTEB se sitúa en torno al 35-38 % del modelo completo, por lo que no es adecuado para recuperación, búsqueda semántica ni ranking.
- Requisito de entrada: los embeddings deben proceder de `jinaai/jina-embeddings-v2-small-en` con el mismo pooling, normalización y prefijos usados en el entrenamiento; otra procedencia invalida la proyección.
- El backbone no está incluido en el repositorio y debe obtenerse por separado si se usa la ruta de codificación de texto.
- Licencia no disponible: antes de cualquier uso en producción o comercial hay que confirmar la licencia en el repositorio y la del backbone.
- Idiomas no disponibles en los metadatos; el nombre del backbone sugiere orientación al inglés, pero el autor no lo confirma en esta ficha.
- Advertencia de madurez: 127 descargas, 0 likes y ausencia de pipeline declarado; es un artefacto de investigación, no un componente validado para producción.
- El artículo asociado se cita como EACL 2027 con identificador arXiv:2612.29450; conviene verificar su publicación definitiva antes de citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-jina-embeddings-v2-small-en-2
- Backbone: https://huggingface.co/jinaai/jina-embeddings-v2-small-en
- Paper: https://arxiv.org/abs/2612.29450
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
