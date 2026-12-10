# MarcoDuran/online-retail-repeat-purchase-model

## Resumen

El modelo `MarcoDuran/online-retail-repeat-purchase-model` es un clasificador binario tabular entrenado con scikit-learn que predice si un cliente de comercio electronico volvera a comprar en un periodo posterior. Lo desarrolla el usuario de Hugging Face MarcoDuran y resuelve un problema clasico de retencion de clientes: identificar que clientes tienen probabilidad alta de repetir compra para priorizar acciones de comunicacion y promocion. El modelo se apoya en el dataset publico Online Retail de UCI Machine Learning Repository, con 541.909 transacciones registradas entre 2010 y 2011.

Tecnicamente no es un modelo de lenguaje ni una red neuronal: es un `RandomForestClassifier` de scikit-learn 1.6.1 serializado con joblib, con 200 arboles y sin limite de profundidad (`max_depth=None`). La entrada es un vector de 10 caracteristicas agregadas por cliente (numero de facturas, gasto total, valor medio de pedido, cantidad total, productos unicos, dias desde la ultima compra, meses activos y pais, entre otras) y la salida es una probabilidad de recompra.

Su relevancia es practica y acotada: sirve como referencia reproducible de un pipeline de retencion sobre datos de retail, no como componente de produccion listo para usar. El repositorio no incluye pesos en formato safetensors ni GGUF, no declara licencia explicita y no publica idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RandomForestClassifier (scikit-learn 1.6.1) |
| Parametros totales | no disponible (200 arboles de decision; numero de nodos no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; 10 caracteristicas de entrada por cliente) |
| Tipos de cuantizacion | no disponible (serializacion joblib; sin cuantizacion documentada) |
| Idiomas soportados | no disponible (la model card esta en indonesio; el modelo no procesa texto libre) |
| Licencia | no disponible (el dataset de origen es CC BY 4.0, pero la licencia del modelo no se declara) |
| Formato de pesos | joblib (serializacion de scikit-learn); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un bosque aleatorio de clasificacion con 200 estimadores, `max_depth=None`, `min_samples_leaf=1` y `min_samples_split=2`, hiperparametros seleccionados como mejores en validacion cruzada. Cada arbol se entrena sobre submuestras bootstrap de las 10 caracteristicas agregadas por cliente y la prediccion final es la media de probabilidades de los arboles. No hay embeddings, atencion ni capas neuronales; el preprocesado incluye estandarizacion de variables numericas y codificacion de la variable categorica `Country`, con artefactos guardados junto al modelo para garantizar consistencia entre entrenamiento e inferencia.

Los datos de entrenamiento proceden del dataset Online Retail de UCI (DOI 10.24432/C5BW33), con transacciones de 2010 y 2011. La etiqueta no existe como columna original: se construye a partir del historial de compras tras un corte de seis meses de observacion inicial. Un cliente recibe etiqueta 1 si realiza al menos una transaccion en el periodo objetivo y 0 en caso contrario. Solo se incluyen clientes con `CustomerID` disponible y transacciones positivas. No se documenta el numero exacto de clientes resultantes, la particion train/test ni si hubo balanceo de clases.

## Capacidades

- Clasificacion binaria tabular: estima la probabilidad de que un cliente repita compra en un periodo futuro.
- Salida probabilistica mediante `predict_proba`, util para ordenar clientes por riesgo de abandono.
- Procesamiento de 10 caracteristicas agregadas: `InvoiceCount`, `TotalSpend`, `AvgOrderValue`, `TotalQuantity`, `AvgQuantityPerInvoice`, `UniqueProducts`, `AvgUnitPrice`, `DaysSinceLastPurchase`, `ActiveMonths` y `Country`.
- Interfaz Gradio incluida en el repositorio (`app.py`) para introducir resumenes de actividad de un cliente y obtener la probabilidad.
- Uso programatico desde Python mediante la funcion `siapkan_baris` y el objeto `model`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- No tiene capacidades multilingues: no procesa lenguaje natural.

## Casos de uso

- Priorizacion de campanas de retencion: ordenar la base de clientes por probabilidad de recompra y dirigir incentivos a los de mayor riesgo de abandono, usando `DaysSinceLastPurchase` y `ActiveMonths` como senales principales.
- Segmentacion de cartera de clientes: agrupar la base en bandas de probabilidad (alta, media, baja) para disenar acciones diferenciadas por segmento sin necesidad de infraestructura de deep learning.
- Prototipado rapido de modelos de churn en retail: servir como linea base reproducible con scikit-learn antes de invertir en modelos mas complejos, gracias a su pipeline completo de features y artefactos de preprocesado.
- Analisis exploratorio de cohortes: estimar la tasa esperada de recompra por pais o por perfil de gasto para validar hipotesis de negocio antes de lanzar campanas.
- Integracion en cuadros de mando internos: exponer la probabilidad como columna adicional en un CRM o herramienta de BI mediante inferencia batch con joblib.
- Docencia y formacion: ejemplo didactico de clasificacion tabular con RandomForest, construccion de etiquetas temporales y evaluacion con accuracy, precision, recall, F1 y ROC-AUC.
- Pruebas de concepto de personalizacion de ofertas: combinar la probabilidad de recompra con el valor medio de pedido (`AvgOrderValue`) para estimar el valor esperado del cliente a corto plazo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de prueba:

| Metrica | Valor |
|---|---:|
| Accuracy | 0,7077 |
| Precision | 0,7506 |
| Recall | 0,8808 |
| F1-score | 0,8105 |
| ROC-AUC | 0,7160 |

F1-score en validacion cruzada (mejor configuracion): 0,7970. No se publican comparaciones con otros modelos ni el tamano del conjunto de prueba.

## Requisitos de hardware

- Inferencia en CPU: suficiente para uso individual o batch moderado; un RandomForest de 200 arboles con 10 caracteristicas tiene huella de memoria del orden de decenas de MB.
- VRAM: no requiere GPU. La inferencia puede ejecutarse en CPU sin aceleracion dedicada.
- GPU recomendadas: no aplica; no se documenta soporte CUDA ni aceleracion por GPU.
- Cabe en cualquier equipo consumer: portatil basico, contenedor de 1 GB de RAM o funcion serverless.
- Opciones de despliegue: script Python con joblib y scikit-learn 1.6.1, interfaz Gradio incluida (`python app.py`), o empaquetado en un contenedor con `requirements.txt`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no publicados. Para inferencia batch sobre miles de clientes se espera un coste bajo en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia generica de categoria, se podria comparar con otros clasificadores tabulares de retencion (Regresion Logistica, Gradient Boosting, XGBoost) entrenados sobre el mismo dataset Online Retail, pero no se han publicado resultados de dichos modelos junto a este.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| online-retail-repeat-purchase-model | 200 arboles | no aplica | F1 0,8105; ROC-AUC 0,7160 | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Datos obsoletos: entrenado con transacciones de 2010-2011; los patrones de compra pueden no reflejar el comportamiento actual del comercio electronico.
- Cobertura restringida: solo incluye clientes con `CustomerID` disponible y transacciones positivas; excluye compras sin identificacion y devoluciones.
- Etiqueta construida ad hoc: el target depende de la definicion de periodo de observacion y periodo objetivo del notebook original, lo que dificulta la comparacion con otros estudios.
- Rendimiento moderado: ROC-AUC de 0,7160 indica capacidad discriminativa limitada; no es adecuado como unico criterio para decisiones operativas de alto impacto.
- Riesgo de sesgo: la variable `Country` puede introducir sesgos geograficos si la distribucion de clientes cambia; no se documenta analisis de equidad.
- Sin licencia declarada: la licencia del modelo no aparece en la model card ni en los metadatos, lo que impide confirmar si el uso comercial esta permitido. El dataset de origen es CC BY 4.0.
- Sin garantias de calibracion: no se documenta calibracion de probabilidades, por lo que `predict_proba` debe interpretarse con cautela.
- Dependencia de version: requiere scikit-learn 1.6.1 y los artefactos de preprocesado del repositorio; cambios de version pueden romper la compatibilidad de joblib.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta agentes ni herramientas.
- Mantenimiento incierto: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia, sin historial de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarcoDuran/online-retail-repeat-purchase-model
- Dataset Online Retail (UCI): https://doi.org/10.24432/C5BW33
- Repositorio UCI Machine Learning: https://archive.ics.uci.edu/dataset/352/online+retail
- Documentacion de scikit-learn: https://scikit-learn.org/stable/
- Documentacion de joblib: https://joblib.readthedocs.io/
