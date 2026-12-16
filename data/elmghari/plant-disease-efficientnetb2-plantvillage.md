# elmghari/plant-disease-efficientnetb2-plantvillage

## Resumen

El modelo `elmghari/plant-disease-efficientnetb2-plantvillage` es un clasificador de imagenes de hojas de plantas, desarrollado por el usuario de Hugging Face elmghari, que identifica enfermedades en hojas de tomate, patata y pimiento. Se trata de un modelo de vision por computador basado en EfficientNetB2 con pesos preentrenados en ImageNet y ajustado mediante transfer learning en dos fases sobre el conjunto de datos PlantVillage, cubriendo 15 clases distintas (enfermedades y estados sanos).

El modelo se entrena en Google Colab con GPU y se sirve localmente mediante una API REST construida con FastAPI y una interfaz web en React (Vite). La inferencia se realiza en CPU local, sin dependencia de Colab. El repositorio ocupa aproximadamente 0.3 GB e incluye los artefactos exportados en formato Keras (`.keras`) junto con un fichero JSON con los nombres de las clases.

Su relevancia radica en su elevada precision reportada en el conjunto de test interno (98.17% de accuracy) sobre 3107 imagenes, lo que lo hace util como componente base para aplicaciones de diagnostico agricola automatizado, aunque su alcance queda restringido a las 15 clases de PlantVillage.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetB2 (backbone con pesos ImageNet) + Global Average Pooling + Dropout + Dense(15, softmax) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 260 x 260 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | no disponible |
| Formato de pesos | Keras (`.keras`), con fichero auxiliar `class_names.json` |

## Arquitectura y entrenamiento

El modelo emplea un backbone EfficientNetB2 preentrenado en ImageNet al que se anaden capas de Global Average Pooling, Dropout y una capa densa final de 15 neuronas con activacion softmax. La entrada es una imagen RGB de 260 x 260 pixeles. El entrenamiento sigue una estrategia de transfer learning en dos fases: primero extraccion de caracteristicas con el backbone congelado y despues fine-tuning de las capas superiores.

El entrenamiento se realizo en Google Colab con GPU sobre el conjunto de datos PlantVillage, que contiene imagenes etiquetadas de hojas de tomate, patata y pimiento en 15 clases (enfermedades bacterianas, mildiu, manchas foliares, virus, acaros y estados sanos). No se dispone de informacion sobre el numero exacto de tokens o imagenes de entrenamiento, la composicion detallada del dataset, ni sobre el uso de tecnicas de aumento de datos o regularizacion adicional. El modelo exportado se utiliza para inferencia local en CPU.

## Capacidades

- Clasificacion de imagenes de hojas de plantas en 15 clases de tomate, patata y pimiento.
- Prediccion con puntuacion de confianza y devolucion de las top-3 clases mas probables.
- Marcado de predicciones como inciertas cuando la confianza es baja (umbral configurable, por defecto 0.60).
- Servicio mediante API REST (FastAPI) con endpoints `/health` y `/api/predict`.
- Interfaz web en React (Vite) para subir imagenes y visualizar resultados.
- Inferencia local en CPU sin dependencia de servicios en la nube.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, multilingue, vision general ni audio.

## Casos de uso

- Diagnostico agricola asistido en campo: un agricultor o tecnico sube una fotografia de una hoja a la interfaz web y obtiene la clase de enfermedad predicha junto con las top-3 probabilidades, lo que permite una primera orientacion sobre el tratamiento a aplicar.
- Integracion en aplicaciones moviles o web de gestion de cultivos: la API REST permite que una aplicacion externa envie imagenes y reciba la prediccion en JSON, facilitando el registro historico de enfermedades por parcela.
- Sistemas de alerta temprana en invernaderos: el modelo puede clasificar imagenes capturadas periodicamente por camaras y marcar como inciertas aquellas con baja confianza para revision humana, ayudando a detectar brotes de mildiu o manchas foliares.
- Clasificacion por lotes en investigacion agronomica: el modelo puede procesar conjuntos de imagenes de hojas para etiquetar automaticamente muestras en estudios de incidencia de enfermedades en tomate, patata y pimiento.
- Prototipado rapido de pipelines de vision: al servirse en local con FastAPI y React, el modelo sirve como base para demostraciones o pruebas de concepto de clasificacion de imagenes sin depender de infraestructura en la nube.
- Filtrado previo en sistemas de recomendacion de tratamientos: combinado con una base de conocimiento de enfermedades, el modelo puede alimentar un motor de recomendaciones que sugiera productos o practicas segun la clase detectada.
- Educacion y formacion: la interfaz web permite a estudiantes de agronomia practicar la identificacion de enfermedades subiendo imagenes y comparando la prediccion con el diagnostico real.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de test interno de PlantVillage (3107 imagenes):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9817 (98.17%) |
| Loss | 0.0526 |
| Macro precision | 0.9758 |
| Macro recall | 0.9833 |
| Macro F1 | 0.9791 |
| Weighted precision | 0.9822 |
| Weighted recall | 0.9817 |
| Weighted F1 | 0.9817 |

Rendimiento por clase (precision / recall / F1 / soporte):

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| Tomato___Bacterial_spot | 0.9784 | 0.9906 | 0.9845 | 320 |
| Tomato___Early_blight | 0.9787 | 0.9200 | 0.9485 | 150 |
| Tomato___Late_blight | 1.0000 | 0.9755 | 0.9876 | 286 |
| Tomato___Leaf_Mold | 0.9536 | 1.0000 | 0.9763 | 144 |
| Tomato___Septoria_leaf_spot | 0.9851 | 0.9925 | 0.9888 | 267 |
| Tomato___Spider_mites_Two_spotted_spider_mite | 0.9958 | 0.9405 | 0.9673 | 252 |
| Tomato___Target_Spot | 0.9152 | 0.9670 | 0.9404 | 212 |
| Tomato___Tomato_Yellow_Leaf_Curl_Virus | 0.9958 | 0.9834 | 0.9896 | 482 |
| Tomato___Tomato_mosaic_virus | 1.0000 | 1.0000 | 1.0000 | 57 |
| Tomato___healthy | 0.9715 | 1.0000 | 0.9856 | 239 |
| Potato___Early_blight | 1.0000 | 1.0000 | 1.0000 | 150 |
| Potato___Late_blight | 0.9866 | 0.9800 | 0.9833 | 150 |
| Potato___healthy | 0.8889 | 1.0000 | 0.9412 | 24 |
| Pepper__bell___Bacterial_spot | 0.9869 | 1.0000 | 0.9934 | 151 |
| Pepper__bell___healthy | 1.0000 | 1.0000 | 1.0000 | 223 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; EfficientNetB2 con entrada de 260 x 260 y 15 clases ocupa tipicamente unos pocos cientos de MB en memoria, pero el dato no esta confirmado en la documentacion.
- GPU recomendadas: no disponible; el autor indica que la inferencia se realiza en CPU local.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna, aunque no se especifica.
- Opciones de despliegue: API REST con FastAPI y frontend React (Vite); el modelo se carga desde ficheros `.keras` locales. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia generica de la misma categoria (clasificadores de enfermedades en hojas basados en EfficientNet o ResNet entrenados sobre PlantVillage), existirian alternativas como EfficientNetB0/B3 o ResNet50 con transfer learning, pero no se aportan cifras concretas para comparar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elmghari/plant-disease-efficientnetb2-plantvillage | no disponible | no aplica (260x260 RGB) | 98.17% accuracy en test interno | no disponible | Hugging Face |
| Alternativas EfficientNet/ResNet en PlantVillage | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta limitado a las 15 clases de PlantVillage con las que fue entrenado; no reconoce otras especies de plantas ni otras enfermedades fuera de ese conjunto.
- Las predicciones con baja confianza se marcan como inciertas (umbral por defecto 0.60), pero no se especifica un mecanismo de rechazo automatico.
- El rendimiento reportado (98.17%) corresponde a un test interno de PlantVillage; el dataset PlantVillage tiene imagenes de laboratorio con fondos controlados, por lo que el rendimiento en fotografias de campo reales puede ser inferior.
- La clase `Potato___healthy` tiene un soporte bajo (24 imagenes) y un F1 de 0.9412, lo que indica menor fiabilidad en esa clase.
- No se especifica la licencia del modelo, lo que impide confirmar si su uso comercial esta permitido.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni sobre el procedimiento de evaluacion fuera del test interno.
- El modelo no tiene capacidades de generacion de texto ni de razonamiento; su uso se restringe a clasificacion de imagenes.
- El repositorio ocupa 0.3 GB; los artefactos grandes (modelo `.keras`, dataset) estan excluidos de Git y deben colocarse manualmente en `models/` o configurarse via `.env`.
- La rama de desarrollo es `develop`; el autor indica que el push al remoto requiere autenticacion de GitHub en la maquina local.

## Enlaces

- Hugging Face: https://huggingface.co/elmghari/plant-disease-efficientnetb2-plantvillage
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
