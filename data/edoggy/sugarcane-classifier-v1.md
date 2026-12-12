# edoggy/sugarcane-classifier-v1

## Resumen

Sugarcane-classifier-v1 es un clasificador tabular binario desarrollado por el usuario edoggy que predice, a partir del vector de embedding satelital de 64 dimensiones de Google Satellite Embedding V1, si un píxel de cultivo de 30 m corresponde a caña de azúcar. No es un modelo generativo ni un transformer: es un perceptrón multicapa (MLP) de dos capas (128→64) implementado con scikit-learn y serializado con joblib, pensado para integrarse en flujos de teledetección agrícola dentro de Google Earth Engine o en pipelines locales de Python.

El modelo se entrena con etiquetas de USDA CDL y MapBiomas Collection 10 sobre embeddings anuales de Louisiana, Florida y Texas (2018-2024) y São Paulo (2020, 2023). Su relevancia radica en que demuestra que un MLP muy ligero sobre embeddings satelitales precalculados puede alcanzar F1 de 0,949 en validación interanual dentro de EE. UU., sin necesidad de entrenar una red convolucional o un transformer sobre imágenes crudas.

La advertencia principal del autor es explícita: el modelo no transfiere entre continentes (F1 = 0,000 de EE. UU. a Brasil), por lo que debe usarse únicamente dentro de las regiones de entrenamiento o reentrenarse con etiquetas locales. La versión 1.1 incorpora negativos adicionales de la franja cañera de Luisiana para reducir la confusión con soja y arroz en rotación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP) de 2 capas, 128→64, sobre vector de embedding de 64 dimensiones |
| Parámetros totales | No disponible (MLP pequeño; el repositorio ocupa 0,0 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación tabular por píxel, sin contexto secuencial) |
| Tipos de cuantización | No aplica (pesos joblib en coma flotante; sin versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (no procesa texto; las etiquetas de clase son categóricas) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | joblib (`sugarcane_mlp_v1.joblib`) |

## Arquitectura y entrenamiento

La arquitectura es un MLP de dos capas ocultas (128 y 64 unidades) que recibe como entrada el vector de 64 dimensiones de Google Satellite Embedding V1 (resolución anual, 30 m) y produce una probabilidad de caña de azúcar frente a otros cultivos. No hay componente convolucional ni recurrente: toda la información espacial y espectral está previamente destilada en el embedding de Google, y el MLP solo aprende la frontera de decisión en ese espacio latente.

El entrenamiento usa etiquetas de USDA Cropland Data Layer (EE. UU.) y MapBiomas Collection 10 (Brasil) sobre píxeles de cultivo de Louisiana, Florida y Texas (2018-2024) y São Paulo (2020, 2023). La versión 1.1 añade aproximadamente 28.000 negativos muestreados de las 14 parroquias de la franja cañera de Luisiana, con el objetivo de corregir la confusión con soja y arroz en rotación detectada en la validación contra el censo de Iberia Parish (2022). No se documenta uso de RLHF, DPO ni aumento de datos más allá del muestreo de negativos.

## Capacidades

- Clasificación binaria por píxel: predice P(caña de azúcar) frente a otros cultivos a partir de embeddings satelitales de 64 dimensiones.
- Inferencia por lotes sobre matrices de embeddings (`predict_proba`), apta para portarse a operaciones de array en Earth Engine.
- Generalización interanual dentro de EE. UU.: F1 de 0,949 en 2024 entrenando con datos hasta 2023.
- Generalización a región no vista dentro del mismo país: F1 de 0,794 en Florida entrenando solo con Louisiana y Texas (con confusión con cítricos).
- Rendimiento aceptable en São Paulo cuando se incluye algo de datos locales: F1 de 0,916 en 2023 entrenando con EE. UU. + SP 2020.
- No soporta tool calling, agentes, razonamiento multi-paso, visión genérica ni generación de texto: es un clasificador tabular cerrado.
- No tiene capacidades multilingües ni modo de razonamiento explícito.

## Casos de uso

- Monitorización anual de superficie cañera en Luisiana, Florida y Texas: aplicar el MLP sobre los embeddings anuales de Google Satellite Embedding V1 y agregar las probabilidades por parcela para estimar hectáreas de caña con F1 cercano a 0,95 dentro de la región de entrenamiento.
- Auditoría de mapas oficiales (USDA CDL): usar el modelo como referencia independiente para detectar discrepancias en la capa de caña, como se hizo en Iberia Parish 2022 comparando 75.026 acres estimados frente a 66.099 del censo NASS.
- Seguimiento de rotaciones soja/caña y arroz/caña: la versión 1.1 está específicamente diseñada para reducir los falsos positivos en soja y arroz cultivados sobre suelos cañeros del corredor Teche, lo que permite estudiar rotaciones a escala de parroquia.
- Priorización de inspecciones de campo: generar un mapa de probabilidad y seleccionar los píxeles con P(caña) en la franja 0,4-0,6 para verificación sobre el terreno, reduciendo el coste de muestreo.
- Integración en Earth Engine para procesamiento a escala regional: el autor incluye un script (`19_ee_infer_parish.py`) que porta el MLP a operaciones de array, lo que permite ejecutar la inferencia sobre todos los píxeles de cultivo de una parroquia o municipio.
- Reentrenamiento para nuevas regiones: el modelo sirve como punto de partida (transferencia de representación sobre el embedding de Google) para etiquetar unos miles de píxeles locales y reajustar el MLP, tal como sugiere la curva de dosis en `metrics.json`.
- Investigación metodológica sobre embeddings satelitales: caso de referencia de cuánto rendimiento se puede extraer de un embedding precalculado con un clasificador lineal/MLP muy ligero, útil para comparar con enfoques de deep learning sobre imágenes crudas.

## Benchmarks y rendimiento

Resultados de F1 sobre caña frente a otros cultivos de regadío, según la model card:

| Test | F1 |
|---|---|
| EE. UU. 2024, entrenado con ≤2023 | 0,949 |
| São Paulo 2023, entrenado con EE. UU. + SP 2020 | 0,916 |
| Florida, entrenado solo con LA+TX (región no vista) | 0,794 (cítricos mal clasificados) |
| Brasil, entrenado solo con EE. UU. (hemisferio no visto) | 0,000 |

Validación contra el censo agrícola de USDA NASS 2022 en Iberia Parish (Luisiana):

| Fuente | Acres de caña |
|---|---|
| USDA NASS 2022 Census of Agriculture (encuesta) | 66.099 |
| USDA Cropland Data Layer 2022 (etiqueta de entrenamiento) | 62.158 |
| Este modelo, P(caña) > 0,5 | 75.026 |

- Recall sobre píxeles de caña del CDL: 0,997.
- La sobreestimación del 13-20 % se atribuye casi por completo a soja y arroz en rotación sobre suelo cañero: el 45 % de los píxeles de soja y el 47 % de los de arroz de la parroquia se clasifican como caña. Las clases de barbecho, heno, pasto y no cultivo aportan menos del 1 % del error.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un MLP de dos capas que cabe holgadamente en memoria RAM de cualquier equipo. El repositorio ocupa 0,0 GB.
- GPU recomendadas: ninguna necesaria. La inferencia es viable en CPU para matrices de embeddings de millones de píxeles, y en Earth Engine se ejecuta como operaciones de array en la infraestructura de Google.
- GPU de consumo: irrelevante; cualquier CPU moderna es suficiente.
- Opciones de despliegue: joblib + scikit-learn en Python local, port a operaciones de array en Google Earth Engine, o exportación a ONNX si se necesita servir en otros entornos. No hay soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del tamaño del lote de embeddings y del hardware, pero al ser un MLP de 64→128→64 el coste por píxel es del orden de microsegundos en CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, el enfoque se sitúa frente a alternativas de la misma tarea (mapeo de caña por teledetección) que suelen emplear Random Forest o XGBoost sobre índices espectrales, o redes convolucionales/U-Net sobre imágenes Sentinel-2 crudas, pero no se han publicado en la información disponible métricas de esos modelos en los mismos conjuntos de test.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sugarcane-classifier-v1 | MLP 64→128→64 | No aplica | F1 0,949 (EE. UU. 2024) | CC-BY-SA-4.0 | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No transfiere entre continentes: F1 de 0,000 de EE. UU. a Brasil. No debe aplicarse fuera de las regiones de entrenamiento sin reentrenamiento local.
- Confusión documentada con cítricos en regiones no vistas (Florida entrenando solo con LA+TX, F1 0,794) y con soja y arroz en rotación sobre suelo cañero (sobreestimación del 13-20 % en Iberia Parish).
- Solo debe aplicarse a píxeles previamente enmascarados como cultivo (CDL/MapBiomas); no fue entrenado con agua, urbano ni bosque, por lo que las predicciones fuera de esa máscara no son fiables.
- Depende del embedding de Google Satellite Embedding V1: cambios de versión o disponibilidad del embedding afectan directamente al modelo.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos sistemáticos en clases agronómicamente próximas.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y obliga a compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones para productos propietarios que integren el modelo.
- Sesgos geográficos: el entrenamiento está dominado por Luisiana y el sur de EE. UU.; la representación de Brasil se limita a São Paulo en 2020 y 2023.
- Sin datos publicados de latencia, throughput ni curvas de calibración más allá de la mencionada `metrics.json`.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edoggy/sugarcane-classifier-v1
- Dataset de embeddings: https://huggingface.co/datasets/edoggy/sugarcane-satellite-embeddings
- Documento de transferencia entre regiones (TRANSFER.md): https://huggingface.co/edoggy/sugarcane-classifier-v1/blob/main/TRANSFER.md
- Script de inferencia en Earth Engine (`19_ee_infer_parish.py`): referenciado en la model card del repositorio
- Google Satellite Embedding V1 (CC-BY-4.0): referenciado en la model card
- USDA Cropland Data Layer: referenciado en la model card
- MapBiomas Collection 10 (CC-BY-4.0): referenciado en la model card
