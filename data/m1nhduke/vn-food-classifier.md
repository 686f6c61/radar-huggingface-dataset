# M1nhDuke/vn-food-classifier

## Resumen

vn-food-classifier es un modelo de clasificación de imágenes basado en EfficientNet-B0, desarrollado por M1nhDuke como proyecto del curso "From Poc to Prod" (MDE5-EPF). El modelo identifica 30 platos típicos de la cocina vietnamita (Phở, Bánh mì, Bún bò Huế, Cơm tấm, entre otros) a partir de una fotografía, devolviendo una distribución de probabilidad sobre las 30 clases.

Se trata de un fine-tuning de EfficientNet-B0 preentrenado en ImageNet, con una cabeza lineal de 30 clases, entrenado sobre el conjunto de datos 30VNFoods (25.136 imágenes web en 30 clases). Con solo 4,05 millones de parámetros y una latencia de 6,5 ms por imagen en GPU (batch 1), está pensado para despliegue ligero en producción, como servicios de reconocimiento gastronómico o aplicaciones móviles.

El modelo alcanza un 86,37 % de accuracy y un 86,49 % de macro-F1 en el split de test oficial de 30VNFoods (5.040 imágenes), lo que lo convierte en una solución práctica y de bajo coste computacional para clasificación de platos vietnamitas, con limitaciones claras en clases visualmente similares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (timm), backbone preentrenado en ImageNet + cabeza lineal de 30 clases |
| Parametros totales | 4,05 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pth`; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (clasificación visual; etiquetas de clase en vietnamita) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best_model.pth`) con `config.json` asociado |

## Arquitectura y entrenamiento

La arquitectura es una CNN EfficientNet-B0 de timm, preentrenada en ImageNet y adaptada mediante una nueva cabeza lineal de 30 salidas. La entrada es RGB de 224×224 píxeles, con redimensionado a 256 y recorte central, seguido de normalización con media y desviación estándar de ImageNet.

El entrenamiento se realizó en dos etapas: primero se entrenó solo la cabeza con el backbone congelado, y después se fine-tuneó toda la red. Se usó AdamW, scheduler coseno con warmup, label smoothing de 0,1, precisión mixta bf16 y early stopping basado en macro-F1 de validación (mejor checkpoint en la época 12, con 0,8732 de macro-F1). El entrenamiento se ejecutó en una NVIDIA RTX PRO 2000 Blackwell para portátil con 8 GB de VRAM.

El conjunto de datos es 30VNFoods (licencia MIT), con 25.136 imágenes web en 30 clases y split oficial Train/Validate/Test de 17.581 / 2.515 / 5.040 imágenes, usado tal cual.

## Capacidades

- Clasificación de imágenes de platos vietnamitas en 30 clases cerradas (Phở, Bánh mì, Bún bò Huế, Cơm tấm, Bánh xèo, Gỏi cuốn, etc.).
- Salida de probabilidades por clase (softmax) y top-k, lo que permite umbralizar la confianza.
- Inferencia rápida: 6,5 ms por imagen en GPU con batch 1, adecuada para servicios en tiempo real.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto.
- No es un modelo generativo: no produce texto, solo etiquetas y puntuaciones.
- Integración con el ecosistema timm/PyTorch y con el `Predictor` del repositorio del autor (servicio FastAPI y demo Streamlit).

## Casos de uso

- Clasificación automática de platos en apps de recetas o food delivery: el modelo etiqueta una foto subida por el usuario en una de las 30 clases vietnamitas, permitiendo autocompletar categorías o sugerir recetas relacionadas con una latencia de 6,5 ms por imagen.
- Moderación y organización de catálogos en plataformas de restaurantes: procesamiento por lotes de imágenes de menús para asignar categorías de plato y detectar imágenes mal etiquetadas.
- Servicio de API REST en producción: el repositorio del autor incluye un servicio FastAPI que expone el `Predictor` para integración directa en backends, con la ventaja de que el modelo ocupa pocos megabytes y puede servirse en instancias pequeñas.
- Demo interactiva con Streamlit: el repositorio proporciona una demo lista para desplegar que permite a usuarios subir una foto y ver el top-3 de predicciones con porcentajes de confianza.
- Análisis de tendencias gastronómicas: clasificación masiva de imágenes de redes sociales o reseñas para medir la frecuencia de cada plato en una región o periodo, usando el umbral de confianza del 50 % que advierte el autor.
- Filtrado previo en pipelines de visión más complejos: usar el clasificador como etapa de enrutamiento que descarta o etiqueta imágenes antes de pasar a modelos más costosos (por ejemplo, estimación de ingredientes o reconocimiento de porciones).
- Educación y turismo gastronómico: aplicación móvil que ayuda a viajeros a identificar platos vietnamitas a partir de una foto, con la advertencia de que solo cubre las 30 clases entrenadas.
- Control de calidad en cocinas industriales o cadenas de restauración: verificación automática de que la imagen de un plato servido corresponde a la categoría esperada en un menú estandarizado.

## Benchmarks y rendimiento

Resultados en el split de test oficial de 30VNFoods (5.040 imágenes), según la model card:

| Metrica | Valor |
|---|---|
| Accuracy | 0,8637 |
| Macro-F1 | 0,8649 |
| Weighted-F1 | 0,8635 |
| Macro-F1 de validación (selección de checkpoint) | 0,8732 (época 12) |
| Parámetros | 4,05 M |
| Latencia (batch 1, CUDA) | 6,5 ms |

Métricas por clase destacadas del test (precisión / recall / F1 / soporte):

| Plato | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| Bún đậu mắm tôm | 0,947 | 0,967 | 0,957 | 184 |
| Cơm tấm | 0,948 | 0,963 | 0,955 | 189 |
| Xôi xéo | 0,952 | 0,943 | 0,947 | 105 |
| Bánh mì | 0,918 | 0,955 | 0,936 | 268 |
| Bánh pía | 0,914 | 0,955 | 0,934 | 89 |
| Cháo lòng | 0,951 | 0,907 | 0,929 | 215 |
| Gỏi cuốn | 0,920 | 0,930 | 0,925 | 172 |
| Bánh xèo | 0,932 | 0,881 | 0,906 | 235 |
| Cá kho tộ | 0,860 | 0,949 | 0,902 | 136 |
| Bánh tráng nướng | 0,899 | 0,899 | 0,899 | 159 |
| Bánh căn | 0,922 | 0,872 | 0,897 | 149 |
| Bánh khọt | 0,898 | 0,892 | 0,895 | 167 |
| Bún thịt nướng | 0,916 | 0,873 | 0,894 | 150 |
| Bánh giò | 0,853 | 0,899 | 0,875 | 129 |
| Mì Quảng | 0,838 | 0,904 | 0,870 | 177 |
| Bánh chưng | 0,812 | 0,931 | 0,868 | 102 |
| Cao lầu | 0,904 | 0,831 | 0,866 | 124 |
| Bánh bèo | 0,862 | 0,868 | 0,865 | 129 |
| Bánh cuốn | 0,885 | 0,842 | 0,863 | 228 |
| Bánh tét | 0,891 | 0,833 | 0,861 | 138 |
| Bánh bột lọc | 0,920 | 0,799 | 0,855 | 144 |
| Bún mắm | 0,811 | 0,858 | 0,834 | 155 |
| Canh chua | 0,822 | 0,842 | 0,832 | 165 |
| Bún riêu | 0,871 | 0,788 | 0,827 | 231 |
| Bún bò Huế | 0,754 | 0,879 | 0,811 | 306 |
| Nem chua | 0,804 | 0,789 | 0,796 | 109 |
| Bánh đúc | 0,805 | 0,744 | 0,773 | 133 |
| Phở | 0,774 | 0,741 | 0,757 | 162 |
| Hủ tiếu | 0,720 | 0,706 | 0,713 | 197 |
| Bánh canh | 0,713 | 0,694 | 0,703 | 193 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (4,05 M de parámetros, unos 16 MB de pesos), más overhead de activaciones y framework; holgado en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor entrenó en una NVIDIA RTX PRO 2000 Blackwell para portátil con 8 GB. Para inferencia, RTX 3050, RTX 4060, T4, L4 o superiores son más que suficientes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU con latencias mayores.
- Opciones de despliegue: PyTorch/timm nativo (script de uso en la model card), servicio FastAPI incluido en el repositorio del autor, demo Streamlit, y exportación a ONNX o TorchScript no documentada pero viable al ser un modelo timm estándar. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador de imágenes CNN).
- Latencia y throughput estimados: 6,5 ms por imagen en GPU con batch 1 (dato del autor). El throughput con batches mayores no está documentado.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con otros clasificadores de comida vietnamita o de clasificación de platos en la información proporcionada. Como referencia estructural, el modelo se apoya en EfficientNet-B0 (timm), un backbone estándar de la familia EfficientNet ampliamente usado en clasificación de imágenes; sin embargo, no hay datos de rendimiento de alternativas comparables en el mismo conjunto 30VNFoods.

| Modelo | Parametros | Contexto/entrada | Rendimiento en 30VNFoods | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M1nhDuke/vn-food-classifier | 4,05 M | Imagen 224×224 | Accuracy 0,8637 / Macro-F1 0,8649 | MIT | Hugging Face + GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo conoce 30 platos vietnamitas: cualquier otra comida o imagen que no sea comida se asigna igualmente a una de las 30 clases; el autor recomienda comprobar la puntuación de confianza y la demo advierte por debajo del 50 %.
- Clases más débiles en test: Bánh canh (F1 0,70), Hủ tiếu (0,71), Phở (0,76), Bánh đúc (0,77) y Nem chua (0,80). Los platos visualmente similares (bánh chưng/bánh tét, bún riêu/bún bò Huế) son la principal fuente de errores.
- Imágenes de entrenamiento obtenidas de la web: algunas son ruidosas (personas, texto, varios platos en la misma foto) y el estilo está sesgado hacia fotos de restaurante o blog en lugar de fotos cotidianas de móvil.
- No es adecuado para decisiones dietéticas, de alergias o médicas.
- Licencia MIT: permite uso comercial, modificación y redistribución, siempre que se conserve el aviso de copyright y la licencia; el dataset 30VNFoods también es MIT.
- El modelo no proporciona estimación de incertidumbre calibrada más allá de la probabilidad softmax; en producción conviene aplicar umbrales de confianza y, si es posible, una clase "desconocida" externa.
- No hay información sobre sesgos demográficos o geográficos más allá del sesgo de estilo fotográfico mencionado.

## Enlaces

- Hugging Face: https://huggingface.co/M1nhDuke/vn-food-classifier
- Repositorio GitHub (código, pipeline de entrenamiento, FastAPI y Streamlit): https://github.com/M1nhDuke/vn-food-classifier
- Dataset 30VNFoods en Kaggle: https://www.kaggle.com/datasets/quandang/vietnamese-foods
