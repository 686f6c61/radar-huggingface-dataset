# nattly/bean-leaf-mobilenetv2

## Resumen

El modelo `nattly/bean-leaf-mobilenetv2` es un clasificador de imágenes especializado en la detección de enfermedades foliares en hojas de judía (bean). Lo desarrollaron Namugwanya Rahmah y Nattabi Joanitah como proyecto de fin de curso (Applied Data Science Capstone, diciembre de 2026), y está pensado para ayudar a pequeños agricultores y técnicos agrícolas de Uganda a identificar de forma temprana enfermedades en sus cultivos desde un teléfono móvil.

Técnicamente es un MobileNetV2 preentrenado en ImageNet y sometido a un ajuste fino en dos fases sobre el dataset `AI-Lab-Makerere/beans`. Resuelve un problema de clasificación de imágenes en tres clases cerradas: `angular_leaf_spot`, `bean_rust` y `healthy`. La entrada es una imagen RGB de 224x224 píxeles y la salida es una distribución de probabilidad sobre esas tres clases.

Su relevancia radica en la combinación de un tamaño reducido (MobileNetV2 es una arquitectura ligera, apta para dispositivos con recursos limitados) y unos resultados notables en el conjunto de test: 0,945 de accuracy y 0,945 de F1 macro, frente al 0,734 de un CNN entrenado desde cero. No obstante, el alcance es muy acotado: no es un modelo de lenguaje ni un modelo multimodal general, sino un clasificador de visión de dominio muy específico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (CNN, TensorFlow/Keras) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `.keras` (TensorFlow/Keras, guardado con TF 2.21.0) |

## Arquitectura y entrenamiento

La arquitectura es MobileNetV2, una red convolucional con bloques residuales invertidos y conexiones lineales de cuello de botella, diseñada originalmente para eficiencia en dispositivos móviles. El modelo parte de pesos preentrenados en ImageNet y se ajusta en dos fases: primero se entrena una nueva capa de clasificación de tres salidas y después se afinan las 30 capas superiores con una tasa de aprendizaje pequeña. Durante el entrenamiento se aplicó aumento de datos con volteos aleatorios, rotación y zoom.

El conjunto de datos es el `AI-Lab-Makerere/beans`, con 1.034 imágenes de entrenamiento, 133 de validación y 128 de test, todas de hojas de judía fotografiadas en Uganda, originalmente a 500x500 píxeles y redimensionadas a 224x224. Las clases están casi perfectamente balanceadas. La entrada esperada es RGB de 224x224 con valores de píxel en el rango 0-255; el propio modelo aplica el reescalado interno. No se documenta el uso de RLHF, DPO ni técnicas de decodificación, al no tratarse de un modelo generativo.

## Capacidades

- Clasificación de imágenes de hojas de judía en tres clases: `angular_leaf_spot`, `bean_rust` y `healthy`.
- Predicción de probabilidades por clase (no solo la etiqueta), lo que permite umbrales de confianza.
- Inferencia sobre imágenes RGB de 224x224 con reescalado interno de píxeles.
- Ejecución ligera apta para despliegue en entornos con recursos limitados (arquitectura MobileNetV2).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No incorpora modo de razonamiento, visión general, audio ni otras modalidades.

## Casos de uso

- Detección temprana en campo desde el móvil: un agricultor fotografía una hoja de judía con su teléfono y la aplicación ejecuta el modelo localmente o en un servidor para obtener la clase predicha y la probabilidad, permitiendo actuar antes de que la enfermedad se propague.
- Aplicación móvil offline para zonas rurales: al ser un modelo ligero basado en MobileNetV2, puede empaquetarse en una app Android/iOS o en un servicio edge con pocos requisitos de cómputo, útil donde la conectividad es intermitente.
- Herramienta de apoyo para técnicos agrícolas: los extensionistas pueden usar el clasificador como segunda opinión durante las visitas a parcelas, contrastando la predicción con su criterio profesional.
- Triaje en programas de extensión agraria: priorizar qué parcelas requieren inspección presencial según las predicciones de enfermedad recogidas por los agricultores.
- Investigación y docencia en visión aplicada: servir como línea base reproducible (MobileNetV2 ajustado) para comparar con otros clasificadores en el dataset de Makerere.
- Filtrado previo en sistemas de monitorización de cultivos: procesar lotes de imágenes capturadas por drones o cámaras fijas para marcar hojas sospechosas y reducir el volumen que revisa un experto.
- Prototipado rápido de asistentes agrícolas: integrar la predicción como componente de un pipeline mayor que combine la clasificación con recomendaciones de tratamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (128 imágenes):

| Modelo | Accuracy | F1 macro |
|---|---|---|
| CNN desde cero (baseline) | 0,734 | 0,727 |
| MobileNetV2 (este modelo) | 0,945 | 0,945 |

Desglose de F1 por clase:

| Clase | F1 |
|---|---|
| `angular_leaf_spot` | 0,93 |
| `bean_rust` | 0,91 |
| `healthy` | 0,99 |

El modelo cometió 7 errores sobre 128 imágenes de test; la mayoría (5) fueron casos de `bean_rust` predichos como `angular_leaf_spot`, y uno de `bean_rust` predicho como `healthy`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por la arquitectura MobileNetV2 y la entrada de 224x224, el consumo es bajo y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU moderna con al menos unos pocos GB de memoria; también es viable en CPU para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer actual (por ejemplo, series GTX/RTX), aunque no se especifican cifras exactas.
- Opciones de despliegue: TensorFlow/Keras (carga directa del `.keras`), TensorFlow Serving, TensorFlow Lite para móvil/edge y conversión a ONNX si se requiere.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Accuracy (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nattly/bean-leaf-mobilenetv2` | MobileNetV2 | 3 | 0,945 | MIT | Hugging Face |
| Baseline CNN (del mismo proyecto) | CNN desde cero | 3 | 0,734 | no disponible | no disponible |
| Otros clasificadores de enfermedades de judía | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables publicados con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Entrenado solo con fotos de un único dataset (Makerere), por lo que puede rendir peor con otras variedades de judía, cámaras, iluminación o regiones geográficas.
- Solo conoce tres clases y no puede indicar "esto no es una hoja de judía": ante fotos de otras plantas u objetos devolverá igualmente una de las tres etiquetas, posiblemente con alta confianza y de forma errónea.
- El conjunto de test es pequeño (128 imágenes), por lo que la accuracy real puede diferir varios puntos.
- Confusión documentada entre `bean_rust` y `angular_leaf_spot` por la similitud de las manchas foliares.
- Riesgo de consecuencias agronómicas: una predicción errónea puede llevar al agricultor a omitir o elegir un tratamiento inadecuado; el modelo es solo orientativo y no sustituye a un técnico agrícola.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright y asumir la ausencia de garantías.
- No se documentan sesgos demográficos ni de otro tipo más allá de la limitación de dominio descrita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nattly/bean-leaf-mobilenetv2
- Dataset de entrenamiento: https://huggingface.co/datasets/AI-Lab-Makerere/beans
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
