# hquqjbskB/umkm-success-prediction

## Resumen

`umkm-success-prediction` es un clasificador binario publicado por el usuario `hquqjbskB` en Hugging Face. Segun su model card, predice la probabilidad de exito o fracaso de una micro, pequena o mediana empresa (UMKM, terminologia indonesia para pymes) a partir de doce caracteristicas del propietario y del negocio, como edad, nivel educativo, esfuerzo en marketing, experiencia en el sector, capital inicial, uso de Internet, plan de negocio o genero del propietario.

No se trata de un modelo de lenguaje ni de una red neuronal profunda documentada: el repositorio contiene un artefacto serializado con `joblib` (formato habitual de scikit-learn), con un tamano de repositorio de 0,0 GB, lo que sugiere un modelo tabular ligero. La model card no especifica el algoritmo concreto, el tamano del dataset, las metricas de evaluacion ni el procedimiento de validacion.

Su relevancia es limitada y de ambito muy acotado: es un ejemplo de modelo predictivo tabular para analisis de riesgo de pymes, sin documentacion tecnica suficiente para evaluarlo en produccion. No hay descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (artefacto `joblib`, presumiblemente modelo tabular de scikit-learn; algoritmo no especificado) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No disponible (formato `joblib`, no cuantizable como pesos de red neuronal) |
| Idiomas soportados | No disponibles (entradas numericas y categoricas; la model card esta en indonesio) |
| Licencia | No disponible |
| Formato de pesos | `joblib` |

## Arquitectura y entrenamiento

La model card describe un modelo de clasificacion binaria con dos clases: clase 1 para "negocio exitoso" y clase 0 para "negocio fallido". No se indica si se trata de una regresion logistica, un arbol de decision, un random forest, un gradient boosting o cualquier otro estimador de scikit-learn; el unico dato tecnico es el formato de serializacion `joblib`.

El entrenamiento se realizo en un notebook de Google Colab sobre un "dataset UMKM" preprocesado, segun el autor. No se documentan el numero de filas, la distribucion de clases, las tecnicas de preprocesado (codificacion de variables categoricas, escalado, tratamiento de valores faltantes), la particion train/test ni si hubo validacion cruzada o ajuste de hiperparametros. Tampoco se menciona ninguna innovacion tecnica.

Las doce caracteristicas de entrada son: `Age`, `Education`, `Marketing_Effort`, `Industry_Experience`, `Professional_Advice`, `Initial_Capital`, `Financial_Record_Keeping`, `Internet_Usage`, `Business_Plan`, `Partnership`, `Parent_Business_Experience` y `Owner_Gender`.

## Capacidades

- Clasificacion binaria de exito o fracaso de una pyme a partir de doce variables tabulares.
- Salida de probabilidad por clase: la model card muestra un ejemplo con 53,15 % de probabilidad de exito y 46,85 % de probabilidad de fracaso para una unica instancia.
- Integracion con una interfaz Gradio creada en Google Colab, segun describe el autor: se introducen los valores de las caracteristicas y se pulsa "Submit" para obtener la prediccion.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Triaje preliminar de solicitudes de microcredito: el modelo puede puntuar solicitudes de prestamos a pymes usando las doce variables disponibles y priorizar las que requieran revision manual, siempre como senal complementaria y no como decision final.
- Analisis exploratorio de cohortes de pymes: un analista puede alimentar el modelo con el historico de un programa de apoyo empresarial para identificar que combinaciones de caracteristicas se asocian con mayor probabilidad de exito.
- Herramienta educativa en talleres de emprendimiento: la interfaz Gradio permite que un emprendedor introduzca sus datos y obtenga una probabilidad orientativa, util para ilustrar la importancia de variables como el plan de negocio o el registro financiero.
- Segmentacion de cartera en programas publicos de fomento: clasificar una base de negocios registrados en grupos de riesgo alto y bajo para disenar itinerarios de acompanamiento diferenciados.
- Prototipo de cuadro de mando para ONG o cooperativas: integrar el artefacto `joblib` en un servicio interno que devuelva probabilidades por solicitud, con fines de investigacion y no de decision automatizada.
- Filtro previo en encuestas de campo: descartar o marcar casos atipicos antes de entrevistas en profundidad, usando la probabilidad como criterio de muestreo.
- Docencia en ciencia de datos: ejemplo de extremo a extremo (notebook, `joblib`, Gradio) para ensenar el ciclo de vida de un modelo tabular, incluida la necesidad de documentar metricas y limitaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye un ejemplo de prediccion individual (53,15 % de exito, 46,85 % de fracaso) y advierte explicitamente de que ese valor no es una metrica de precision global del modelo. No hay datos de exactitud, AUC-ROC, F1, matriz de confusion ni comparacion con lineas base.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el repositorio ocupa 0,0 GB y el artefacto `joblib` corresponde a un modelo tabular ligero.
- GPU recomendadas: no se requiere GPU; la inferencia puede ejecutarse en CPU.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: carga directa con `joblib.load` en Python; servido mediante Gradio como en el notebook original; integracion en una API (FastAPI, Flask) o en un pipeline de scikit-learn. No aplica vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles; para un modelo tabular de este tipo se espera del orden de milisegundos por inferencia en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de prediccion de exito de pymes, ni el autor referencia alternativas. Como referencia generica de categoria, cualquier clasificador tabular de scikit-learn (regresion logistica, random forest, gradient boosting) cubriria el mismo tipo de tarea, pero no se dispone de datos para una comparativa cuantitativa.

## Limitaciones y advertencias

- Ausencia total de metricas de evaluacion: no se reportan exactitud, AUC-ROC, F1 ni matriz de confusion, por lo que no es posible valorar su fiabilidad.
- La model card advierte de que la prediccion depende del dataset y de las caracteristicas usadas en el entrenamiento, y de que el resultado no garantiza exito ni fracaso; debe usarse como apoyo al analisis y no como unica base de decision.
- Licencia no disponible: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier despliegue.
- Dataset no documentado: se desconoce su origen, tamano, distribucion de clases y posible desbalanceo, lo que impide evaluar sesgos y riesgo de sobreajuste.
- Sesgos potenciales: variables como `Owner_Gender`, `Education` o `Parent_Business_Experience` pueden introducir discriminacion por genero, nivel educativo o contexto familiar si el dataset de entrenamiento no estaba equilibrado; no hay analisis de equidad publicado.
- Riesgo de alucinacion no aplica en sentido estricto (no es un modelo generativo), pero si existe riesgo de sobreconfianza en las probabilidades si el modelo no esta bien calibrado.
- Ambito geografico y linguistico limitado: el modelo se entrena con datos UMKM indonesios y la documentacion esta en indonesio; su validez fuera de ese contexto no esta demostrada.
- Repositorio sin mantenimiento aparente: 0 descargas y 0 likes; creado y actualizado en diciembre de 2026 segun los metadatos.
- No hay informacion sobre el algoritmo, el preprocesado ni el esquema de entrada esperado (tipos, rangos, codificacion de categoricas), lo que dificulta su reutilizacion fiable.

## Enlaces

- Hugging Face: https://huggingface.co/hquqjbskB/umkm-success-prediction
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
