# kehindeadewusi/telco-churn

## Resumen

`kehindeadewusi/telco-churn` es un modelo de clasificación tabular publicado en Hugging Face que predice la baja de clientes (churn) en el sector de telecomunicaciones. Lo desarrolla el usuario kehindeadewusi como proyecto de bootcamp, y se distribuye como pipeline de scikit-learn serializado con la librería `skops`, no como un modelo de lenguaje ni una red neuronal profunda. La tarea concreta es binaria: a partir de atributos de cuenta, servicios contratados, facturación y demografía, estima si un cliente etiquetado como `Churn Label` será `Yes` o `No`.

El modelo se entrenó sobre un conjunto estático de unos 7.000 clientes de una única operadora, con una partición estratificada 80/20 y `random_state=42`. El algoritmo seleccionado es `gradient_boosting`, elegido tras validación cruzada estratificada de 5 pliegues y búsqueda aleatoria optimizando PR-AUC, con un umbral de decisión ajustado a 0,373 para maximizar F1 en la clase positiva. El repositorio ocupa 0,3 GB y se publica bajo licencia MIT.

Su relevancia es limitada pero clara: sirve como referencia reproducible de un flujo completo de machine learning tabular (ingeniería de características, `ColumnTransformer`, selección de modelo y ajuste de umbral) y como ejemplo de empaquetado de pipelines sklearn con `skops`. No es un modelo de propósito general ni compite con modelos fundacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting sobre características tabulares (pipeline de scikit-learn) |
| Parametros totales | No disponible (modelo de árboles; no se reporta número de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular, no secuencial) |
| Tipos de cuantizacion | No aplica (serialización `skops`, no cuantización de pesos) |
| Idiomas soportados | No disponible (no procesa texto libre; etiquetas en inglés) |
| Licencia | MIT |
| Formato de pesos | Pipeline `skops` (serialización de scikit-learn) |

## Arquitectura y entrenamiento

El modelo es un clasificador de gradient boosting integrado en un pipeline de scikit-learn. El preprocesado se implementa con un `ColumnTransformer` que aplica imputación y escalado a las columnas numéricas, codificación one-hot a las nominales, codificación ordinal a las ordinales y a las variables sí/no, y descarta el resto de columnas. Todo el pipeline se ajusta de forma conjunta, de modo que la transformación aprendida viaja con el modelo serializado.

El entrenamiento parte de un conjunto fusionado de clientes de telecomunicaciones con la variable objetivo `Churn Label`. La partición es estratificada 80/20 sobre el objetivo con `random_state=42`. Los candidatos se preseleccionaron con validación cruzada estratificada de 5 pliegues y los mejores se ajustaron mediante búsqueda aleatoria optimizando PR-AUC, comparándose además con un ensamblado de votación suave. El ganador fue `gradient_boosting`, con PR-AUC de validación cruzada de 0,8824. El umbral de decisión se fijó en 0,373, optimizado para F1 mediante validación cruzada sobre el conjunto de entrenamiento. No se documenta uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo esperable en un modelo tabular.

## Capacidades

- Clasificación binaria tabular: predice `Churn Label` (`Yes`/`No`) a partir de atributos de cuenta, servicios, facturación y demografía.
- Salida de probabilidad asociada a la clase positiva, aunque el autor advierte que no está calibrada de forma independiente.
- Preprocesado integrado: imputación, escalado, one-hot, ordinal y codificación de variables sí/no dentro del propio pipeline.
- Umbral de decisión preajustado (0,373) orientado a F1 en la clase minoritaria.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de capacidades de visión o audio.

## Casos de uso

- Priorización de retención en una operadora: el modelo puntúa cada cliente con una probabilidad de baja y permite ordenar la cartera para que el equipo de retención contacte primero a los casos de mayor riesgo, usando el umbral de 0,373 como corte operativo.
- Análisis exploratorio en formación: sirve como ejemplo completo y reproducible de pipeline tabular con `ColumnTransformer`, búsqueda de hiperparámetros y ajuste de umbral, adecuado para bootcamps y cursos de machine learning aplicado.
- Segmentación de campañas de fidelización: combinando la probabilidad con variables de facturación y servicios contratados se pueden definir segmentos de riesgo alto, medio y bajo para diseñar ofertas diferenciadas.
- Monitorización de cohortes: al ser un modelo estático entrenado sobre un único conjunto, puede emplearse como línea base para comparar el rendimiento de modelos posteriores entrenados con datos más recientes de la misma operadora.
- Pruebas de integración de `skops`: el repositorio sirve para validar flujos de carga y ejecución de pipelines serializados con `skops` en entornos de producción o notebooks.
- Evaluación de sesgo y fairness: al incluir atributos demográficos (edad, género, ubicación), el modelo es un caso práctico para auditar disparidades por subgrupo antes de cualquier despliegue real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas del proceso de selección: PR-AUC de validación cruzada de 0,8824 para el `gradient_boosting` seleccionado y un umbral de decisión de 0,373 optimizado para F1. No se detallan valores finales de precisión, recall, F1 ni AUC sobre el conjunto de test, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo es un pipeline de árboles y funciona en CPU. El repositorio ocupa 0,3 GB en disco, principalmente por el pipeline serializado y artefactos asociados.
- GPU recomendadas: no se requiere GPU. Cualquier CPU moderna es suficiente para inferencia sobre lotes de miles de clientes.
- Cabe en GPU consumer: sí, aunque no es necesario; el modelo se ejecuta en CPU sin penalización relevante.
- Opciones de despliegue: carga directa con `skops` y `scikit-learn` en Python; exposición mediante FastAPI, Flask o un job batch; integración en pipelines de datos con pandas. No aplica vLLM, llama.cpp, Ollama ni TGI, que son servidores para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por la naturaleza del modelo (gradient boosting sobre características tabulares), la inferencia por fila es del orden de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificación tabular de churn en telecomunicaciones) ni resultados de benchmarks que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Entrenado sobre un único conjunto estático de unos 7.000 clientes de una sola operadora; puede no generalizar a otras operadoras, regiones o periodos temporales.
- Las métricas provienen de una única partición de test retenida, por lo que arrastran incertidumbre de muestreo.
- Las probabilidades no están calibradas de forma independiente; no deben interpretarse como probabilidades exactas de baja.
- Desbalance de clases (aproximadamente 73 % `No` y 27 % `Yes`): la exactitud por sí sola resulta engañosa y deben revisarse precisión, recall y F1 de la clase positiva.
- Uso de atributos demográficos (edad, género, ubicación) que pueden codificar sesgos; se recomienda auditar fairness antes de cualquier uso real.
- Algunas características (cargos totales o ingresos) se acumulan a lo largo de la vida del cliente y pueden derivarse parcialmente de la antigüedad, lo que introduce colinealidad.
- El autor declara que no está destinado a decisiones automatizadas que afecten materialmente a clientes (denegar servicio o cambiar precios) sin revisión humana.
- Licencia MIT: permite uso comercial y modificación con atribución, sin restricciones adicionales más allá del aviso de copyright.
- Orientado a uso educativo y a proyectos de bootcamp; no hay evidencia de validación en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kehindeadewusi/telco-churn
- Librería `skops`: https://skops.readthedocs.io/
- Documentación de scikit-learn: https://scikit-learn.org/stable/
