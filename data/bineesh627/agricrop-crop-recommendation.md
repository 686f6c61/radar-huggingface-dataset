# bineesh627/agricrop-crop-recommendation

## Resumen

AgriCrop Crop Recommendation es un modelo de clasificacion tabular basado en Random Forest, desarrollado por Bineesh S dentro del proyecto agricrop_ai. Su tarea es predecir uno de 22 cultivos a partir de siete variables edafoclimaticas: nitrogeno (N), fosforo (P), potasio (K), temperatura, humedad, pH y precipitacion. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un `RandomForestClassifier` de scikit-learn con 100 arboles y un `StandardScaler` asociado, empaquetados como ficheros pickle.

El modelo se entrenó sobre datos sinteticos generados por el propio proyecto (100 muestras por cultivo, 2.200 filas en total) a partir de rangos ideales definidos manualmente para cada cultivo, no sobre mediciones reales de campo. El autor lo declara explicitamente como una demostracion de aprendizaje y portfolio, no como una herramienta de recomendacion agronomica. Su relevancia es limitada fuera de ese contexto: sirve como ejemplo de pipeline de clasificacion tabular con despliegue en Hugging Face Spaces, pero no aporta rendimiento verificado en explotaciones reales.

La ficha se redacta a partir de la informacion publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (`RandomForestClassifier`, 100 arboles, `random_state=42`) con `StandardScaler` |
| Parametros totales | no disponible (no aplica en el sentido habitual; modelo de arboles) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 7 caracteristicas) |
| Tipos de cuantizacion | no aplica (pesos en pickle) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | pickle (`.pkl`: `crop_model.pkl`, `scaler.pkl`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de bosque aleatorio de scikit-learn con 100 estimadores y semilla fija `random_state=42`, precedido de un `StandardScaler` para normalizar las siete variables de entrada en el orden N, P, K, temperature, humidity, ph y rainfall. La salida es una clase entre 22 cultivos: rice, maize, chickpea, kidneybeans, pigeonpeas, mothbeans, mungbean, blackgram, lentil, pomegranate, banana, mango, grapes, watermelon, muskmelon, apple, orange, papaya, coconut, cotton, jute y coffee.

El entrenamiento se realizo con el script `train_model.py` del repositorio GitHub del proyecto, generando 100 muestras sinteticas por cultivo (2.200 filas) a partir de rangos ideales especificados manualmente. No se documento el numero de tokens (no aplica), la composicion del dataset ni tecnicas de ajuste fino como RLHF o DPO, que no tienen sentido en este tipo de modelo. Tampoco se publica una particion train/test, metricas de validacion ni calibracion de probabilidades.

## Capacidades

- Clasificacion tabular supervisada: predice un cultivo entre 22 clases a partir de 7 caracteristicas numericas.
- Entrada: vector de 7 valores (N, P, K, temperatura, humedad, pH, precipitacion), normalizados con el `StandardScaler` incluido.
- Salida: etiqueta de cultivo; no se documenta si se expone `predict_proba`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision, audio ni otras modalidades.
- No incluye variables de tipo de suelo, ubicacion, estacion del ano ni precios de mercado.

## Casos de uso

- Demostracion docente de clasificacion tabular: el modelo sirve para ilustrar un pipeline completo de scikit-learn (generacion de datos, escalado, entrenamiento, serializacion en pickle y despliegue en un Space), adecuado en cursos y portfolios.
- Prototipo de API de recomendacion de cultivos: se puede envolver en un endpoint que reciba los siete parametros y devuelva la clase predicha, util para validar la arquitectura de un futuro sistema con datos reales.
- Generacion de datos sinteticos de prueba: el script `train_model.py` y el dataset asociado permiten probar pipelines de ingesta y validacion de modelos tabulares antes de disponer de datos de campo.
- Integracion en aplicaciones educativas de agricultura: el Space de demostracion permite que estudiantes interactuen con la prediccion y comprendan la relacion entre variables edafoclimaticas y cultivos.
- Evaluacion de riesgos de datos sinteticos: comparar el comportamiento del modelo frente a un clasificador entrenado con datos reales para estudiar sesgos de entrenamiento con rangos ideales.
- Pruebas de serializacion y seguridad de pickles: sirve como caso practico para discutir por que no se deben cargar ficheros pickle de fuentes no confiables, tal como advierte la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclama ninguna metrica de rendimiento verificada en campo.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un Random Forest de 100 arboles sobre 7 caracteristicas, por lo que la inferencia es practicamente instantanea en cualquier CPU moderna (del orden de microsegundos a pocos milisegundos por muestra).
- VRAM: no requiere GPU; consumo de memoria del orden de unos pocos MB para los arboles serializados.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo, incluidos portatiles de gama baja y entornos sin GPU.
- Opciones de despliegue: carga directa con `pickle` en Python, o exposicion mediante un Space de Hugging Face (existe una demo publicada). No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles de forma oficial; por la naturaleza del modelo, se espera baja latencia y alto throughput en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AgriCrop Crop Recommendation | Random Forest (scikit-learn) | no aplica (100 arboles) | no aplica (7 features) | no publicado | MIT | Pesos en GitHub, demo en HF Spaces |
| Clasificadores tabulares de scikit-learn (p. ej. GradientBoosting, LogisticRegression) | Modelos tabulares | no aplica | no aplica | no disponible | BSD-3-Clause | Biblioteca scikit-learn |
| XGBoost / LightGBM para recomendacion de cultivos | Gradient boosting | no aplica | no aplica | no disponible | Apache 2.0 / MIT | Bibliotecas estandar |

No se dispone de modelos comparables especificos de recomendacion de cultivos con metricas publicadas en la informacion proporcionada. La comparativa anterior es generica y se limita a familias de algoritmos tabulares equivalentes.

## Limitaciones y advertencias

- Los datos de entrenamiento son sinteticos (2.200 filas generadas a partir de rangos ideales definidos a mano), no mediciones de campo; las predicciones no deben usarse como consejo agronomico.
- No se ha publicado ninguna metrica de validacion (accuracy, F1, matriz de confusion) ni una particion train/test, por lo que no hay evidencia de generalizacion.
- No incluye variables relevantes en la practica agricola: tipo de suelo, ubicacion geografica, estacion, historial de cultivos, costes o precios de mercado.
- Ausencia de calibracion de probabilidades y de analisis de sesgos; los rangos ideales sinteticos pueden sobrerrepresentar condiciones optimas.
- Los pesos se distribuyen como ficheros pickle, lo que implica riesgo de ejecucion arbitraria si se cargan de fuentes no confiables; la propia model card advierte de ello.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantia de idoneidad ni soporte.
- No es un modelo de lenguaje: no procesa texto, no tiene contexto conversacional ni capacidades multilingues.
- Se recomienda consultar a servicios de extension agraria locales antes de tomar decisiones de siembra.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bineesh627/agricrop-crop-recommendation
- Dataset: https://huggingface.co/datasets/bineesh627/agricrop-crop-recommendation-data
- Demo (Space): https://huggingface.co/spaces/bineesh627/agricrop-demo
- Codigo y pesos (GitHub): https://github.com/Bineesh627/agricrop_ai/tree/master/ml_assets
- Perfil del autor en Hugging Face: https://huggingface.co/bineesh627
- Perfil del autor en GitHub: https://github.com/Bineesh627
- Portfolio del autor: https://bineeshs.vercel.app
