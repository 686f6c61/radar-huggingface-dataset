# ml-intern-internal/ml-eval-arxiv-long-docs-3db55f-r0

## Resumen

`ml-eval-arxiv-long-docs-3db55f-r0` es un modelo de clasificación de texto desarrollado por el usuario `ml-intern-internal` mediante la herramienta ML Intern de Hugging Face. Su tarea es asignar a un artículo de arXiv una de once categorías temáticas (`math.AC`, `cs.CV`, `cs.AI`, `cs.SY`, `math.GR`, `cs.CE`, `cs.PL`, `cs.IT`, `cs.DS`, `cs.NE`, `math.ST`) a partir del texto completo del documento.

El modelo parte del checkpoint `allenai/longformer-base-4096` y trabaja con los primeros 1024 tokens de cada artículo, aplicando atención global sobre el token inicial. Se entrena sobre un subconjunto barajado de 10 000 documentos del split de entrenamiento del dataset `ccdv/arxiv-classification`, cuyos textos superan los 4000 tokens. El repositorio tiene la consideración de artefacto en curso: la model card advierte explícitamente de que los pesos y las métricas de test se añadirán cuando termine la ejecución.

Es relevante ahora como ejemplo reproducible de un pipeline de clasificación de documentos largos ejecutado de forma automatizada, con guiones de entrenamiento publicados en el propio Hub y tres modos de ejecución (comprobación en CPU, prueba de humo en GPU y ejecución completa). No obstante, no debe tratarse como un modelo listo para producción mientras el autor no confirme la finalización del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Longformer (`allenai/longformer-base-4096`), atención con ventana deslizante más atención global en el token `<s>` |
| Parametros totales | no disponible (el modelo base Longformer presenta 149 M, dato no confirmado en la información facilitada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en el modelo base; entrenamiento e inferencia con los primeros 1024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos pendientes de publicación según la model card) |

## Arquitectura y entrenamiento

El modelo emplea como base Longformer, una variante de transformer que sustituye la atención cuadrática completa por atención con ventana deslizante, reduciendo el coste computacional en secuencias largas. La atención global se aplica sobre el token `<s>`, que actúa como agregador de la representación documental para la clasificación. Aunque Longformer está diseñado para 4096 tokens, este ajuste concreto consume los primeros 1024 tokens de cada artículo.

El entrenamiento emplea un subconjunto barajado de 10 000 documentos extraídos de los 28,4 k del split de entrenamiento de `ccdv/arxiv-classification` (semilla 42), durante 1 época, con tamaño de lote 8 y acumulación de gradientes 2 (lote efectivo 16), tasa de aprendizaje 2e-5 y precisión fp16. La validación calcula precisión y macro-F1 sobre una muestra de 500 documentos cada 100 pasos, y se realiza una pasada final sobre el split de test completo. No se menciona RLHF, DPO ni ningún proceso de ajuste por preferencias.

## Capacidades

- Clasificación de documentos largos: asigna una etiqueta entre 11 categorías de arXiv a partir del texto del artículo.
- Manejo de entradas de hasta 1024 tokens, con el modelo base habilitado hasta 4096.
- Pipeline de Hugging Face de tipo `text-classification`, directamente integrable con `transformers`.
- Ejecución en tres modos controlados por variables de entorno: `TINY=1` para comprobación en CPU, `SMOKE=1` para prueba de humo en GPU y modo por defecto para entrenamiento completo con publicación automática.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión, audio ni generación de texto.
- No se documenta soporte multilingüe ni modo de razonamiento detectable; los datos de idiomas figuran como no disponibles.

## Casos de uso

- Clasificación automática de artículos en repositorios arXiv: el modelo permite etiquetar nuevos envíos en una de las once categorías soportadas, siempre que el artículo se recorte a los primeros 1024 tokens, que contienen título, resumen e introducción, suficientes para discriminar área temática.
- Enriquecimiento de catálogos bibliográficos: al procesar el texto de cada artículo se puede añadir la etiqueta temática a registros existentes para mejorar la búsqueda y el filtrado en bases de datos académicas.
- Preprocesado de corpus para experimentación: al clasificar documentos antes de otros pasos, se puede separar un corpus mixto de matemáticas y ciencias de la computación en subconjuntos temáticos y entrenar modelos posteriores con datos segmentados.
- Revisión de categorizaciones de autores: en envíos donde el autor ha elegido una categoría principal, el modelo puede servir como segunda opinión y detectar posibles desajustes entre el contenido y la categoría declarada.
- Monitorización de tendencias por área: al ejecutar el clasificador sobre nuevos artículos de forma periódica se puede medir el volumen de publicaciones por categoría y detectar desplazamientos temáticos en el tiempo.
- Detección de rutas de revisión en un sistema editorial: cuando el proceso asigna revisores por área, la etiqueta sugerida por el modelo puede alimentar la cola de asignación como señal previa antes de la revisión humana.
- Integración en pipelines de evaluación de modelos: el repositorio incluye guiones y un modo de prueba de humo que lo hacen utilizable como banco de pruebas para medir el rendimiento de arquitecturas de atención eficiente en clasificación de documentos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las métricas de test (precisión y macro-F1 sobre una muestra de 500 documentos en validación y pasada final sobre test completo) se añadirán al repositorio cuando finalice el entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el modo `SMOKE=1` informa de memoria máxima consumida con lote 8 y secuencia de 1024, pero el dato no se ha publicado.
- GPU recomendadas: no especificadas. El entrenamiento usa fp16, lo que permite ejecutarlo en GPU con soporte de precisión media como A100, H100 o RTX 4090; con un modelo base de 149 M parámetros, la memoria requerida permanece muy por debajo de la de los LLM habituales.
- Cabida en GPU de consumo: previsiblemente sí en cualquier GPU de consumo moderna; no se aporta medición confirmada.
- Modos de despliegue: `transformers` en primer lugar por su pipeline de `text-classification`; aunque el formato de pesos no está confirmado, al derivar de un checkpoint de Hugging Face es esperable disponibilidad en safetensors si se publica con el guion del repositorio. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el modo `SMOKE=1` mide segundos por paso, pero el valor no se publica en la información facilitada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea base | Licencia | Estado |
|---|---|---|---|---|---|
| `ml-eval-arxiv-long-docs-3db55f-r0` | no disponible (base Longformer 149 M) | 4096 en base, 1024 en entrenamiento | Clasificación de artículos arXiv en 11 clases | Apache 2.0 | Ejecución en curso, pesos pendientes |
| `allenai/longformer-base-4096` | 149 M | 4096 | Clasificación y respuesta a preguntas en documentos largos | Apache 2.0 | Publicado en Hub |
| Modelos de clasificación estándar tipo BERT-base | no disponible | 512 | Clasificación de texto general | Apache 2.0 | Publicados |
| Clasificadores específicos sobre `ccdv/arxiv-classification` | no disponible | no disponible | Clasificación de artículos arXiv | no disponible | Referencia del dataset |

La model card no presenta comparación con alternativas entrenadas sobre el mismo dataset; los datos de comparación disponibles son limitados y proceden de la información facilitada.

## Limitaciones y advertencias

- Repositorio incompleto: la model card señala explícitamente que pesos y métricas se añadirán cuando finalice la ejecución y que el repositorio no debe tratarse como un artefacto terminado.
- Se clasifica únicamente con los primeros 1024 tokens, lo que puede descartar contenido relevante en artículos extensos y penalizar categorías cuyo indicio temático aparece tarde en el texto.
- Cobertura reducida: solo 11 categorías del sistema de clasificación de arXiv; el resto de categorías no se cubre.
- Riesgo de alucinación en clasificación: se traduce en doble etiquetado o asignación errónea cuando un artículo mezcla áreas temáticas como matemáticas y ciencias de la computación.
- Sesgos de datos: el entrenamiento usa un subconjunto de 10 000 documentos frente a los 28 400 disponibles, con una única época, lo que limita la exposición a distribuciones raras dentro de cada clase.
- Idiomas: no se declara ningún idioma en los metadatos y los artículos arXiv están mayoritariamente en inglés; el comportamiento fuera de ese idioma no está documentado.
- Ajuste de hiperparámetros no validado: no consta búsqueda de hiperparámetros ni más de una ejecución, por lo que el rendimiento puede no estar optimizado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del dataset de origen y la del checkpoint base antes de integrarlo en un producto.
- Datos no disponibles: no hay información sobre cuantización, formato de pesos ni métricas finales, lo que impide una evaluación de producción hoy mismo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-arxiv-long-docs-3db55f-r0
- Dataset `ccdv/arxiv-classification`: https://huggingface.co/datasets/ccdv/arxiv-classification
- Modelo base `allenai/longformer-base-4096`: https://huggingface.co/allenai/longformer-base-4096
- Artículo de origen del dataset (He et al., IEEE Access 2019), según la model card: "Long Document Classification From Local Word Glimpses via Recurrent Attention Learning"
- Ejecutar el trabajo de entrenamiento (enlace incluido en la model card): https://hf.co/chat?mode=ml-intern&prompt=Run%20the%20GPU%20smoke%20job%20for%20ml-intern-internal%2Fml-eval-arxiv-long-docs-3db55f-r0
- Evaluación en el split de test (enlace incluido en la model card): https://hf.co/chat?mode=ml-intern&prompt=Evaluate%20ml-intern-internal%2Fml-eval-arxiv-long-docs-3db55f-r0%20on%20the%20held-out%20test%20split
