# aynurcakiroglu/ybs-musteri-segmentasyonu

## Resumen
`aynurcakiroglu/ybs-musteri-segmentasyonu` es un artefacto de scikit-learn que implementa un pipeline de segmentación de clientes de comercio electrónico mediante K-Means (k=4) sobre variables RFM (`recency_days`, `frequency`, `monetary`). No es un modelo de lenguaje: es un modelo tabular de clustering serializado en joblib que el autor etiqueta con el pipeline `tabular-classification`. Lo desarrollan cuatro estudiantes (Aynur Çakıroğlu, Esma Handan Tamer, Mervegül Ölçek y Ayşegül Esma Demircan) como proyecto de la asignatura YBS305 de Inteligencia de Negocio y Minería de Datos.

El modelo asigna cada cliente a uno de cuatro segmentos y devuelve una acción de marketing recomendada por segmento: clientes leales de alto gasto (16,6 % de clientes, 29,7 % de ingresos), segmento medio regular (37,5 % / 43,0 %), bajo gasto (30,4 % / 18,5 %) y clientes inactivos prolongados (15,5 % / 8,8 %). Su relevancia actual es limitada: se entrenó sobre un dataset sintético generado con Faker y el repositorio tiene cero descargas y cero likes, por lo que debe tratarse como una demostración académica reproducible más que como un componente listo para producción.

El paquete consta de dos ficheros: `segment_model.joblib`, que contiene el pipeline `StandardScaler` + `KMeans(n_clusters=4)` junto con nombres de segmento y acciones sugeridas, y `model_config.json`, con el esquema de columnas, medias y desviaciones del escalador, centroides, métricas y versiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: `StandardScaler` + `KMeans(n_clusters=4)` sobre 3 variables RFM |
| Parametros totales | No aplica en el sentido de redes neuronales; 4 centroides sobre un espacio de 3 dimensiones escaladas (4 x 3 valores de centroide) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | No disponible; el modelo se distribuye sin cuantizar en joblib |
| Idiomas soportados | Turco (`tr`), únicamente en el etiquetado de segmentos y acciones |
| Licencia | No disponible |
| Formato de pesos | `joblib` (`segment_model.joblib`) más fichero de configuración `model_config.json` |

## Arquitectura y entrenamiento
La arquitectura es un pipeline clásico de clustering no supervisado: escalado estándar de las tres entradas RFM y K-Means con cuatro clusters. El número de clusters se eligió con el método del codo y la puntuación de silhouette, y se comparó con Gaussian Mixture y Agglomerative Clustering, resultando K-Means la mejor opción en las tres métricas evaluadas. No hay fase supervisada, ni RLHF, ni fine-tuning: los nombres de segmento y las acciones de marketing son etiquetas definidas por los autores y empaquetadas junto al modelo.

Los datos provienen del dataset público de Kaggle «E-commerce Customer Data For Behavior Analysis»: 250.000 compras de 49.673 clientes entre enero de 2020 y septiembre de 2023. El propio autor advierte que es un dataset sintético generado con Python Faker y que no corresponde a personas reales. Las características se materializaron en una tabla `ml_customer_features` preparada con dbt; el modelo no consume nombre, género ni edad. La fecha de referencia para `recency_days` es el 15 de septiembre de 2023.

## Capacidades
- Asignación de clientes a uno de cuatro segmentos RFM mediante inferencia batch sobre tablas con las columnas `recency_days`, `frequency` y `monetary` en ese orden.
- Devolución de una acción de marketing predefinida por segmento (programa de fidelización, venta cruzada, aumento de cesta o recuperación de clientes inactivos).
- Persistencia de todo el estado necesario para predecir (escalador, centroides, nombres de segmento y acciones) en un único fichero joblib cargable con `hf_hub_download`.
- Sin soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- Sin capacidades multilingües más allá de las etiquetas en turco.
- Sin modo de razonamiento explícito ni generación de texto.

## Casos de uso
- Segmentación periódica de la base de clientes: ejecutar `pipeline.predict` sobre la tabla RFM completa cada noche para refrescar la asignación de segmento por cliente y alimentar el CRM.
- Planificación de campañas de fidelización: filtrar el segmento «Sadık Yüksek Harcayanlar» (16,6 % de clientes que generan el 29,7 % de los ingresos) para lanzar ventajas VIP, acceso anticipado y envío gratuito.
- Venta cruzada en el segmento medio: aplicar recomendaciones personalizadas de categorías distintas al 37,5 % de clientes que concentran el 43 % de los ingresos.
- Aumento de tamaño de cesta: dirigir campañas de productos complementarios y promociones por umbral de importe al 30,4 % de clientes de bajo gasto.
- Recuperación de clientes inactivos: seleccionar por `recency_days` alto al 15,5 % de clientes pasivos y enviar cupones personalizados o correos de reactivación.
- Análisis exploratorio y material docente: reproducir el flujo completo (dbt + scikit-learn + Streamlit) en asignaturas de minería de datos o inteligencia de negocio.
- Priorización de esfuerzo comercial: asignar presupuesto de marketing en función del peso de cada segmento sobre ingresos, usando la tabla de participación de clientes e ingresos como guía.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible en el sentido de MMLU, HumanEval o GSM8K, al no tratarse de un modelo de lenguaje. Las métricas de clustering reportadas por el autor son las siguientes.

| Metrica | Valor |
|---|---|
| Silhouette (mayor es mejor) | 0,331 |
| Davies-Bouldin (menor es mejor) | 0,952 |
| Calinski-Harabasz (mayor es mejor) | 8.280 |
| Estabilidad, ARI medio (mayor es mejor) | 0,986 |

K-Means superó a Gaussian Mixture y Agglomerative Clustering en las tres métricas principales, según la model card.

## Requisitos de hardware
- VRAM estimada: 0 GB; el modelo es un pipeline de scikit-learn con cuatro centroides y un escalador de tres variables, por lo que cabe íntegramente en memoria RAM y CPU.
- GPU recomendadas: no se requiere GPU; el entrenamiento y la inferencia son operaciones de álgebra lineal triviales.
- Cabe en cualquier GPU de consumo y también en entornos sin GPU (portátiles, contenedores con 1 GB de RAM o menos).
- Opciones de despliegue: Python con `scikit-learn==1.10.0`, `joblib`, `pandas` y `huggingface_hub`; la app de demostración se sirve con Streamlit en `ybs-musteri-segmentasyonu.streamlit.app`.
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza del pipeline (asignación al vecino más cercano en 3 dimensiones) la inferencia sobre decenas de miles de filas es del orden de milisegundos a segundos en CPU.
- Advertencia de compatibilidad: el modelo se guardó con scikit-learn 1.10.0 y cargarlo con otra versión puede emitir avisos o fallar.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Numero de clusters | Metrica reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `aynurcakiroglu/ybs-musteri-segmentasyonu` | K-Means sobre RFM | 3 (R, F, M) | 4 | Silhouette 0,331 | No disponible | Hugging Face, 0 descargas |
| Gaussian Mixture (comparado en la model card) | Modelo de mezcla | 3 (R, F, M) | 4 | Peor que K-Means en las tres metricas | No aplica | No se distribuye |
| Agglomerative Clustering (comparado en la model card) | Clustering jerarquico | 3 (R, F, M) | 4 | Peor que K-Means en las tres metricas | No aplica | No se distribuye |
| Modelos de segmentación comercial propietarios | Segmentación RFM/CRM | Variables de cliente | Variable | No disponible | Propietaria | Comercial |

No se dispone de modelos públicos comparables en la información proporcionada más allá de los dos algoritmos de clustering que el propio autor evaluó como alternativas.

## Limitaciones y advertencias
- Silhouette ≈ 0,33 indica una separación moderada: los segmentos no tienen fronteras nítidas y los clientes cercanos al límite entre clusters pueden cambiar de asignación con pequeños cambios en las entradas.
- El modelo se entrenó con datos sintéticos generados con Faker; debe reentrenarse y validarse sobre datos reales de cliente antes de cualquier uso operativo.
- La fecha de referencia de `recency_days` está fijada al 15 de septiembre de 2023; con datos más recientes la variable deja de ser comparable sin recalcularla.
- Las acciones de marketing son sugerencias cualitativas empaquetadas con el modelo, no resultados de experimentos de A/B testing.
- No debe usarse para decisiones negativas individuales como concesión de crédito o discriminación de precios, según advierte el propio autor.
- El repositorio no declara licencia, lo que impide en la práctica asumir derechos de uso comercial; hay que contactar con los autores.
- Los ficheros `.joblib` pueden ejecutar código al deserializarse: cargar solo desde fuentes de confianza y verificar el hash.
- La versión de scikit-learn queda fijada a 1.10.0 para evitar avisos y posibles incompatibilidades de deserialización.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación independiente.
- Requiere que las columnas entren exactamente con los nombres y el orden `recency_days`, `frequency`, `monetary`, tal como especifica `model_config.json`.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multimodales.

## Enlaces
- Hugging Face: https://huggingface.co/aynurcakiroglu/ybs-musteri-segmentasyonu
- Aplicación en vivo: https://ybs-musteri-segmentasyonu.streamlit.app
- Repositorio GitHub: https://github.com/olcekmervegul-lgtm/ybs-is-zekasi-proje
- Model card detallada en GitHub: https://github.com/olcekmervegul-lgtm/ybs-is-zekasi-proje/blob/main/MODEL_CARD.md
- Dataset de entrenamiento: https://www.kaggle.com/datasets/shriyashjagtap/e-commerce-customer-for-behavior-analysis
