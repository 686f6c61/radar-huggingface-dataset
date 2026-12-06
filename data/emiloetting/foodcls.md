# emiloetting/FoodCLS

## Resumen

FoodCLS es un modelo de clasificación de texto desarrollado por el usuario emiloetting cuyo propósito es mapear las etiquetas de categoría de productos (`categories_tags`) de la base de datos OpenFoodFacts a un conjunto reducido de 12 categorías alimentarias amplias y legibles para humanos. El modelo no genera texto libre: recibe una lista de etiquetas de categoría y devuelve una de las 12 clases predefinidas, lo que simplifica la agregación de datos y permite construir vistas resumidas del catálogo de productos.

Con 38.416.312 parámetros totales, se trata de un modelo compacto de clasificación, empaquetado en safetensors con un tamaño de repositorio de 0,2 GB. Está etiquetado para los idiomas alemán e inglés y se distribuye con un script propio (`food_classifier.py`) que envuelve la carga de pesos y la predicción, además de un mapeo interno entre identificadores enteros y nombres de clase.

Su relevancia es acotada pero concreta: resuelve el problema de normalización taxonómica en datos abiertos de alimentación, un paso previo habitual en pipelines de análisis de catálogo, estudios nutricionales o aplicaciones de consumo. Fue desarrollado en el contexto de un proyecto estudiantil, según declara el propio autor en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificación de texto; la model card no detalla la arquitectura) |
| Parametros totales | 38.416.312 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, GPTQ ni AWQ) |
| Idiomas soportados | de, en |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Clases de salida | 12 categorías alimentarias |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo (no se indica si es un transformer encoder tipo BERT, DistilBERT u otra familia). El dato objetivo disponible es el recuento de parámetros en safetensors: 38.416.312, un orden de magnitud compatible con encoders pequeños o medianos ajustados para clasificación, pero el autor no lo confirma.

El entrenamiento se basa en la base de datos de productos de OpenFoodFacts en su estado del 9 de noviembre de 2026, utilizando el atributo `categories_tags` como entrada y las 12 categorías amplias como etiquetas objetivo. No se documentan el número de tokens, la composición exacta del dataset, el proceso de anotación ni si hubo ajuste fino supervisado con RLHF o DPO. Tampoco se describen innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de etiquetas de categoría de producto en una de 12 clases alimentarias predefinidas.
- Salida configurable como identificador entero o como cadena de texto mediante el parámetro `string_classes`, usando el diccionario interno `self.class_mapping`.
- Procesamiento de listas de etiquetas de OpenFoodFacts (por ejemplo, `["en:milks", "en:dairies"]`).
- Soporte de los idiomas alemán e inglés en las etiquetas de entrada.
- Carga local de pesos mediante `local_file_only` para funcionar sin conexión.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Normalización de catálogo en OpenFoodFacts: mapear las etiquetas crudas de miles de productos a las 12 categorías para construir agregados por tipo de alimento y facilitar consultas analíticas.
- Paneles de análisis nutricional: agrupar productos por categoría amplia antes de calcular estadísticas de composición, precios o disponibilidad por región.
- Aplicaciones de consumo: mostrar al usuario una categoría intuitiva ("Frutas y verduras", "Bebidas") en lugar de la taxonomía extensa y multilingüe de OpenFoodFacts.
- Enriquecimiento de bases de datos propias: clasificar registros de producto importados de terceros que ya incluyan etiquetas compatibles con `categories_tags`.
- Filtrado y segmentación en estudios de mercado: separar el catálogo en grandes bloques (snacks, lácteos, conservas) para muestreo o análisis comparativo.
- Preprocesamiento en pipelines de datos abiertos: paso previo a modelos de recomendación o de búsqueda que se beneficien de una categoría canónica y de baja cardinalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado el tamaño de 38,4 millones de parámetros y el repositorio de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas con 4 GB o más, como RTX 3050, RTX 4060 o superiores. También es viable en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas actuales, e incluso en entornos sin GPU.
- Opciones de despliegue: el autor proporciona `food_classifier.py` y `requirements.txt` para uso directo con la librería de transformers; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un clasificador de nicho específico para la taxonomía de OpenFoodFacts, por lo que las alternativas habituales serían encoders genéricos ajustados para clasificación multilingüe, pero no se aportan datos de rendimiento que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FoodCLS | 38,4 M | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en producción.
- El modelo solo acepta etiquetas compatibles con el atributo `categories_tags` de OpenFoodFacts; entradas en texto libre o taxonomías distintas pueden degradar la clasificación.
- La clase 11 ("Sonstiges" / "Other") actúa como cajón de sastre, por lo que una proporción de productos puede quedar sin categoría informativa.
- Solo se declaran los idiomas alemán e inglés; el comportamiento con etiquetas en otros idiomas no está documentado.
- No se publican métricas de evaluación (exactitud, F1, matriz de confusión), de modo que no es posible estimar la fiabilidad real del clasificador.
- Es un proyecto estudiantil con 73 descargas y 1 like en el momento de la consulta; no hay evidencia de mantenimiento continuado ni de validación externa.
- No se documentan sesgos conocidos ni riesgos de alucinación, aunque al ser un clasificador de clases cerradas el riesgo de alucinación textual no aplica; el riesgo principal es la asignación errónea de categoría.
- La fecha de corte de los datos de entrenamiento (9 de noviembre de 2026) implica que la taxonomía de OpenFoodFacts puede haber evolucionado desde entonces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emiloetting/FoodCLS
- OpenFoodFacts: https://world.openfoodfacts.org/
- Dataset de productos de OpenFoodFacts: https://huggingface.co/datasets/openfoodfacts/product-database
