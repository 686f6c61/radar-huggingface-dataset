# hquqjbskB/umkm-success-prediction

## Resumen

`umkm-success-prediction` es un clasificador binario tabular publicado por el usuario `hquqjbskB` en Hugging Face. Su objetivo es predecir la probabilidad de éxito o fracaso de una micro, pequeña o mediana empresa (UMKM, en indonesio) a partir de características del propietario y de las condiciones del negocio. No se trata de un modelo de lenguaje ni de una red neuronal profunda documentada: el repositorio contiene un artefacto serializado con `joblib`, el formato habitual de scikit-learn para persistir pipelines de preprocesado y estimadores clásicos.

La relevancia del modelo es limitada en el ecosistema actual. El repositorio tiene 0 descargas, 0 likes y un tamaño declarado de 0.0 GB, y la model card no especifica el algoritmo subyacente, el tamaño del conjunto de entrenamiento, las métricas globales de evaluación ni la licencia. Se trata, por tanto, de un experimento académico o de prototipado, no de un modelo listo para producción.

A pesar de su simplicidad, el caso de uso es identificable: scoring de riesgo para programas de apoyo a pymes, microcréditos o asesoramiento empresarial, alimentado por doce variables categóricas y numéricas sobre el propietario y su negocio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto `joblib`; presumiblemente pipeline de scikit-learn, sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (no aplica a modelos tabulares clásicos) |
| Idiomas soportados | no disponible (las etiquetas de la model card están en indonesio) |
| Licencia | no disponible |
| Formato de pesos | `joblib` |

## Arquitectura y entrenamiento

La información disponible no especifica la familia de algoritmo. El único dato técnico es el formato de serialización (`joblib`), lo que indica que el modelo se entrenó y guardó en un entorno Python, probablemente con scikit-learn. Los modelos tabulares de este tipo suelen ser regresiones logísticas, random forests, gradient boosting (XGBoost, LightGBM, CatBoost) o SVM, pero no se confirma cuál se empleó.

El conjunto de entrada son doce variables: `Age`, `Education`, `Marketing_Effort`, `Industry_Experience`, `Professional_Advice`, `Initial_Capital`, `Financial_Record_Keeping`, `Internet_Usage`, `Business_Plan`, `Partnership`, `Parent_Business_Experience` y `Owner_Gender`. La model card indica que el dataset fue procesado en un notebook de Google Colab, pero no aporta el número de muestras, la proporción de clases, el split train/test ni si se aplicó validación cruzada o ajuste de hiperparámetros.

## Capacidades

- Clasificación binaria tabular: devuelve probabilidad de éxito (clase 1) y de fracaso (clase 0).
- Entrada de doce características del propietario y del negocio (demográficas, financieras y de gestión).
- Interfaz de demostración mediante una aplicación Gradio construida en Google Colab, según la model card.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: procesa valores de features, no lenguaje natural.

## Casos de uso

- Scoring de microcréditos: dado el perfil del solicitante (edad, educación, capital inicial, historial financiero), el modelo devuelve una probabilidad de éxito empresarial que puede complementar la evaluación de riesgo de una entidad de microfinanzas.
- Priorización en programas públicos de apoyo a pymes: las agencias pueden ordenar candidatos por probabilidad estimada de éxito para asignar mentorías o subvenciones limitadas.
- Triaje en asesoramiento empresarial: un consultor introduce las variables del negocio y usa la salida como señal inicial para decidir si el cliente requiere un plan de negocio formal o formación financiera.
- Análisis de sensibilidad de políticas: variando features como `Business_Plan` o `Financial_Record_Keeping` se puede estimar cómo cambia la probabilidad predicha, útil para diseñar programas de formación.
- Segmentación de carteras de pymes: agrupar empresas por probabilidad de éxito para diseñar campañas de acompañamiento diferenciadas.
- Prototipado educativo: sirve como ejemplo didáctico de pipeline tabular completo (preprocesado, entrenamiento, serialización con `joblib` y demo con Gradio) en cursos de ciencia de datos aplicada a negocios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una predicción individual de ejemplo (53.15 % de probabilidad de éxito y 46.85 % de fracaso) y advierte explícitamente de que no es una métrica de accuracy global. No hay datos de AUC-ROC, F1, precisión, recall ni matriz de confusión.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un artefacto `joblib` de un clasificador tabular y se ejecuta en CPU.
- GPU: no necesaria. Cualquier CPU moderna es suficiente para inferencia en milisegundos.
- Memoria RAM: previsiblemente inferior a 1 GB, dado que el repositorio ocupa 0.0 GB.
- Despliegue: carga directa con `joblib.load` en Python; la model card menciona una interfaz Gradio. No aplican vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles; para un clasificador tabular de este tamaño se espera latencia de milisegundos por petición en CPU, pero no hay medición publicada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificación tabular de éxito empresarial), y la ausencia de métricas impide cualquier comparación cuantitativa rigurosa. Como referencia cualitativa, alternativas genéricas de la misma familia serían clasificadores de gradient boosting (XGBoost, LightGBM) o regresiones logísticas entrenadas sobre el mismo dataset, pero no se dispone de datos para comparar rendimiento, licencia ni disponibilidad.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede asumir permiso de uso comercial; hay que contactar con el autor antes de cualquier despliegue en producción.
- Sin métricas de evaluación globales: solo se publica una predicción individual, insuficiente para valorar la calidad del modelo.
- Sin información sobre el dataset: se desconoce el tamaño, la procedencia, la distribución de clases y el posible sesgo geográfico o socioeconómico (probablemente Indonesia).
- Riesgo de sesgo en variables sensibles: `Owner_Gender`, `Age` y `Education` pueden inducir discriminación si el modelo se usa para decisiones de crédito o subvenciones.
- Riesgo de sobreajuste y de deriva: al no documentarse el proceso de validación, no se puede descartar sobreajuste al conjunto de entrenamiento.
- Generalización limitada: el modelo se entrenó sobre un dataset concreto de UMKM; su aplicación a otros países, sectores o definiciones de éxito no está validada.
- La model card advierte de que el resultado no garantiza el éxito o fracaso real del negocio y debe usarse solo como herramienta de apoyo, no como base única de decisión.
- Repositorio sin mantenimiento aparente: 0 descargas y 0 likes, creado y actualizado el mismo día, sin issues ni discusión pública.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hquqjbskB/umkm-success-prediction
- No se han encontrado en la información proporcionada papers, blogs, repositorios de código ni demos adicionales.
