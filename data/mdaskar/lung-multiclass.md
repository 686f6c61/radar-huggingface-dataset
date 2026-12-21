# MDAskar/Lung-multiclass

## Resumen

Lung-multiclass es un clasificador de imágenes de histopatología pulmonar desarrollado por MDAskar como proyecto académico de aprendizaje profundo. El modelo es una red neuronal convolucional (CNN) secuencial entrenada con Keras/TensorFlow que clasifica recortes de tejido pulmonar en tres categorías: adenocarcinoma, benigno y carcinoma escamoso de células escamosas.

El proyecto se publica como material educativo y de investigación, con una advertencia explícita de que no es un dispositivo médico. El repositorio contiene el modelo guardado en formato HDF5 (`LCmodel.h5`), el cuaderno de Jupyter/Colab con el flujo completo de entrenamiento e inferencia, y los requisitos de dependencias.

Su relevancia es limitada pero ilustrativa: sirve como ejemplo reproducible de un pipeline de clasificación de imágenes médicas con CNN, útil para entender el flujo de trabajo (carga de datos vía KaggleHub, preprocesado a 224×224, normalización 0–1, entrenamiento con Adam y entropía cruzada categórica) y como punto de partida para proyectos docentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN secuencial (3 capas convolucionales + 3 max pooling + flatten + dense + softmax) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | HDF5 (Keras, `LCmodel.h5`) |

Detalle de las capas segun la model card:

| Capa | Configuracion |
|---|---|
| Conv 1 | 32 filtros, kernel 3×3, ReLU |
| MaxPool 1 | 2×2 |
| Conv 2 | 64 filtros, kernel 3×3, ReLU |
| MaxPool 2 | 2×2 |
| Conv 3 | 128 filtros, kernel 3×3, ReLU |
| MaxPool 3 | 2×2 |
| Flatten | — |
| Dense | 128 unidades, ReLU |
| Salida | 3 unidades, Softmax |

## Arquitectura y entrenamiento

La arquitectura es una CNN secuencial definida en Keras con tres bloques convolucionales (32, 64 y 128 filtros, kernel 3×3, activación ReLU) seguidos cada uno de max pooling 2×2, una capa de aplanado, una capa densa de 128 unidades con ReLU y una capa de salida de 3 unidades con softmax. La entrada son imágenes redimensionadas a 224×224 píxeles y normalizadas al rango 0–1.

El entrenamiento se realizó con el optimizador Adam, pérdida de entropía cruzada categórica y métrica de precisión (accuracy), durante 5 épocas, con tamaño de lote 32 y una división de validación del 20 %. El conjunto de datos se descarga mediante KaggleHub desde `rm1000/lung-cancer-histopathological-images`. No se documenta el número total de parámetros del modelo, ni el número de imágenes de entrenamiento, ni técnicas de regularización, aumento de datos o ajuste fino. La model card no menciona RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Clasificación de imágenes de histopatología pulmonar en tres clases: adenocarcinoma (índice 0), benigno (índice 1) y carcinoma escamoso de células escamosas (índice 2).
- Salida de probabilidades por clase mediante softmax, lo que permite interpretar la confianza relativa de cada predicción.
- Inferencia sobre una imagen individual (lote de tamaño 1) mediante `model.predict()` tras redimensionar a 224×224 y normalizar dividiendo por 255.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de capacidades de visión generalistas: la entrada está restringida al dominio de las imágenes histopatológicas del conjunto de datos.

## Casos de uso

- Docencia en aprendizaje profundo: el cuaderno reproduce el ciclo completo de carga de datos, preprocesado, entrenamiento, guardado y carga del modelo, lo que permite enseñar el flujo de trabajo con Keras/TensorFlow en un caso real de clasificación de imágenes.
- Prototipado de pipelines de clasificación de imágenes médicas: sirve como base para experimentar con aumento de datos, regularización o arquitecturas más profundas antes de abordar un proyecto con datos propios.
- Evaluación de técnicas de preprocesado: al estar documentado el redimensionado a 224×224 y la normalización 0–1, se puede comparar el efecto de distintas transformaciones de entrada sobre la precisión de un clasificador sencillo.
- Análisis de sesgo por dominio: el modelo permite estudiar cómo varía el rendimiento ante cambios en calidad de imagen, tinción o escáner, tal y como advierte la propia model card.
- Benchmark de referencia para comparar con transfer learning: al ser una CNN entrenada desde cero durante 5 épocas, es un punto de comparación útil frente a modelos preentrenados (ResNet, EfficientNet) en el mismo conjunto de datos.
- Ejercicio de integración en aplicaciones de demostración: el archivo `LCmodel.h5` puede cargarse en un cuaderno o script para mostrar predicciones sobre imágenes de ejemplo del conjunto de datos con fines ilustrativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que el cuaderno registra la precisión de entrenamiento como métrica configurada, pero no se reportan valores numéricos, ni matrices de confusión, ni precisión, recall o F1 sobre un conjunto de test independiente.

## Requisitos de hardware

- Tamaño del repositorio: 0,1 GB, lo que sugiere un modelo pequeño y ligero.
- VRAM estimada para inferencia: no disponible de forma explícita; por la arquitectura (CNN con tres capas convolucionales y una densa de 128 unidades) cabe en GPU de consumo, aunque no se documenta la cifra exacta.
- GPU recomendadas: no disponible. La model card indica que un entorno de ejecución con GPU puede ayudar durante el entrenamiento, sin especificar modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio y la arquitectura, aunque no se confirma con datos.
- Opciones de despliegue: carga directa con TensorFlow/Keras (`load_model("LCmodel.h5")`), ejecución en Google Colab o Jupyter. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión en HDF5.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de la model card para establecer una comparativa cuantitativa. A modo orientativo, se comparan características estructurales con alternativas habituales para clasificación de imágenes médicas:

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lung-multiclass (MDAskar) | CNN secuencial desde cero | no disponible | Imagen 224×224 | MIT | Hugging Face |
| ResNet-50 preentrenado | CNN residual | ~25,6 M | Imagen 224×224 | Apache 2.0 (variantes) | Amplia |
| EfficientNet-B0 preentrenado | CNN con scaling compuesto | ~5,3 M | Imagen 224×224 | Apache 2.0 (variantes) | Amplia |

La comparativa de rendimiento entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es un dispositivo médico y no debe usarse para diagnosticar, hacer cribado ni tomar decisiones de tratamiento. Las predicciones requieren revisión por profesionales sanitarios cualificados.
- Solo se reporta precisión de entrenamiento; no hay evaluación sobre un conjunto de test independiente ni matriz de confusión, precisión, recall o F1.
- El entrenamiento usa una única división 80/20 y solo 5 épocas, lo que limita la fiabilidad de la generalización.
- El rendimiento puede variar con la calidad de la imagen, la tinción, el escáner y la distribución de los datos, especialmente ante imágenes de fuentes no representadas en el conjunto de entrenamiento.
- No se documentan sesgos conocidos ni el número de imágenes por clase del conjunto de datos.
- La licencia MIT del repositorio no exime de cumplir la licencia y los términos del proveedor del conjunto de datos (`rm1000/lung-cancer-histopathological-images` en Kaggle).
- El cuaderno contiene rutas de guardado y carga en Google Drive que deben ajustarse o montarse en cada sesión de Colab.
- La información disponible no detalla el número de parámetros ni los tipos de cuantización, por lo que no se puede confirmar su comportamiento en despliegues de producción.

## Enlaces

- Hugging Face: https://huggingface.co/MDAskar/Lung-multiclass
- Conjunto de datos (Kaggle): https://www.kaggle.com/datasets/rm1000/lung-cancer-histopathological-images
- Repositorio en Hugging Face (archivos): https://huggingface.co/MDAskar/Lung-multiclass/tree/main
