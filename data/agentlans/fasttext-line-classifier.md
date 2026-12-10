# agentlans/fasttext-line-classifier

## Resumen

`agentlans/fasttext-line-classifier` es un clasificador de texto ligero desarrollado por el usuario agentlans y publicado en Hugging Face. No es un modelo generativo ni un transformer: es un modelo de clasificacion supervisada construido con FastText, la libreria de Facebook AI Research especializada en representaciones de palabras y clasificacion de texto eficiente. Su tarea es evaluar lineas individuales de texto y etiquetarlas como `keep`, `delete` o `edit`, con el objetivo de mejorar la calidad de corpus de entrenamiento.

El modelo esta inspirado en el proyecto UltraX (dataset `openbmb/UltraX-Preview`) y se entrena sobre un dataset derivado, `agentlans/openbmb-UltraX-Preview-line-classification`, con divisiones de train, validacion y test. Tras el entrenamiento se aplica la cuantizacion integrada de FastText (formato `.ftz`) para reducir el peso y el uso de memoria. El repositorio ocupa 2,2 GB, aunque el modelo en si es mucho mas pequeno que un LLM; el peso del repo se debe probablemente a los artefactos de entrenamiento y binarios.

Es relevante en el contexto del filtrado y limpieza de datos para pipelines de entrenamiento de modelos: permite descartar o corregir lineas de baja calidad de forma masiva y a bajo coste computacional, sin necesidad de GPU ni de un LLM. Su licencia MIT y su soporte nativo en la libreria FastText lo hacen facil de integrar en herramientas de preprocesamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastText (clasificacion supervisada con bolsa de n-gramas y embeddings) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera linea a linea, sin contexto documental) |
| Tipos de cuantizacion | cuantizacion integrada de FastText (formato `.ftz`); binario sin cuantizar `.bin` |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `.bin` (FastText binario) y `.ftz` (FastText cuantizado) |

## Arquitectura y entrenamiento

El modelo emplea el clasificador supervisado de FastText, que representa cada linea como una bolsa de n-gramas de palabras y caracteres y aprende un clasificador lineal sobre esas representaciones. No es un transformer ni un modelo de atencion: no mantiene estado ni procesa secuencias largas, lo que explica su bajo coste de inferencia. El entrenamiento se realizo con la opcion `autotune` de FastText, que busca automaticamente hiperparametros (tasa de aprendizaje, dimension de embeddings, numero de epocas, etc.) sobre las divisiones de train y validacion del dataset `agentlans/openbmb-UltraX-Preview-line-classification`.

Posteriormente se aplico la cuantizacion integrada de FastText para generar el archivo `.ftz`, reduciendo el tamano y la huella de memoria manteniendo el rendimiento de clasificacion. No se documenta el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de su origen en UltraX. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador de este tipo.

## Capacidades

- Clasificacion de lineas de texto en tres clases: `keep`, `delete` y `edit`.
- Filtrado de calidad de corpus para limpieza de datasets de entrenamiento.
- Deteccion de contenido promocional, spam o ruido (por ejemplo, lineas tipo "You are the 100th visitor...").
- Identificacion de encabezados o metadatos que conviene eliminar (por ejemplo, "Type: Whitepaper Poster").
- Marcado de lineas que requieren edicion o reescritura.
- Inferencia muy rapida y con bajo consumo de recursos, apta para procesar grandes volumenes de lineas.
- Soporte de prediccion por lotes mediante `model.predict(texts)`.
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Limpieza de corpus web a gran escala: procesar millones de lineas de texto extraido de la web y descartar automaticamente las de baja calidad (spam, navegacion, metadatos) antes de entrenar un LLM, gracias a su velocidad y bajo coste.
- Curacion de datasets de instrucciones: filtrar lineas ruidosas en datasets de tipo UltraX para mejorar la relacion senal-ruido del corpus de entrenamiento.
- Preprocesamiento en pipelines de datos: integrar el clasificador como etapa previa a un modelo mayor, eliminando lineas que no aportan valor y reduciendo el coste de procesamiento posterior.
- Deteccion de spam y contenido promocional: identificar lineas con ganchos comerciales o llamadas a la accion y marcarlas para eliminacion.
- Normalizacion de documentos estructurados: detectar encabezados, etiquetas y metadatos que deben eliminarse o editarse antes de indexar contenido.
- Filtrado en tiempo real de entradas de usuario: clasificar lineas de formularios o comentarios para descartar contenido irrelevante antes de almacenarlo.
- Auditoria de calidad de datasets: generar estadisticas de proporciones de `keep`/`delete`/`edit` para evaluar la calidad de una fuente de datos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la division de test independiente del dataset `agentlans/openbmb-UltraX-Preview-line-classification`:

| Metrica | Valor | Tamano de muestra (N) |
|---|---|---|
| Precision (@1) | 0,88 | 526.238 |
| Recall (@1) | 0,88 | 526.238 |

No se han publicado resultados comparativos con otros modelos de filtrado de calidad en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo FastText cuantizado (`.ftz`) esta disenado para ejecutarse en CPU sin GPU, con huella de memoria reducida.
- VRAM: no requiere GPU; 0 GB de VRAM en despliegue estandar.
- GPU recomendadas: no aplica; opcionalmente cualquier GPU para acelerar el procesamiento por lotes, aunque no es necesario.
- Cabe en cualquier equipo consumer: portatil, servidor modesto o contenedor con poca RAM.
- Opciones de despliegue: libreria `fasttext` de Python (`pip install fasttext`), integracion en scripts de preprocesamiento, servicios de clasificacion por lotes.
- Latencia y throughput: no disponibles de forma explicita; por la naturaleza de FastText se espera un throughput muy alto (miles de lineas por segundo en CPU), aunque no se documentan cifras concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Uso |
|---|---|---|---|---|---|
| agentlans/fasttext-line-classifier | FastText supervisado | no disponible | linea a linea | MIT | Filtrado de calidad de lineas |
| Clasificadores basados en transformers (p. ej. fine-tune de BERT) | Transformer encoder | cientos de millones | 512 tokens aprox. | variable | Clasificacion con contexto |
| Filtros heuristicos (regex, listas negras) | Reglas | no aplica | no aplica | variable | Filtrado simple sin aprendizaje |

No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Falta de contexto: el modelo evalua una linea a la vez y no tiene en cuenta el documento circundante, lo que puede llevar a decisiones erroneas sobre la importancia real de una linea.
- Contenido repetitivo: al evaluar lineas de forma aislada, puede no detectar duplicados o lineas repetitivas dentro de un documento.
- Contenido estructurado: puede fallar o degradar el tratamiento de tablas Markdown, arte ASCII o diagramas estructurales.
- Solo ingles: el modelo esta entrenado y etiquetado para ingles; su uso en castellano u otros idiomas no esta validado.
- Riesgo de falsos positivos y negativos: con precision y recall de 0,88, aproximadamente un 12 % de las lineas puede clasificarse de forma incorrecta, lo que exige supervision o umbrales de confianza en produccion.
- Confianzas bajas en algunas clases: los ejemplos de la model card muestran confianzas de 0,44 para `edit`, lo que indica incertidumbre en esa clase.
- Licencia MIT: permite uso comercial y modificacion, pero conviene conservar el aviso de copyright.
- Dependencia de la libreria FastText: requiere compilacion o instalacion de la dependencia `fasttext`, que puede presentar problemas en algunos entornos.
- No apto para tareas generativas, de razonamiento o de comprension profunda del lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentlans/fasttext-line-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/agentlans/openbmb-UltraX-Preview-line-classification
- Proyecto UltraX (inspiracion): https://huggingface.co/datasets/openbmb/UltraX-Preview
- FastText (libreria): https://fasttext.cc/
