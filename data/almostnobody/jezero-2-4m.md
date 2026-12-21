# AlmostNobody/jezero-2.4m

## Resumen

Jezero es un modelo de segmentación semántica de terreno marciano desarrollado por AlmostNobody, un autor independiente. Se trata de una red convolucional de tipo U-Net, denominada MarsUNet, entrenada desde cero en PyTorch con 2.416.356 parámetros (aproximadamente 2,42 millones) y sin backbone preentrenado ni ajuste fino. Su tarea es la predicción densa por píxel sobre imágenes de la superficie de Marte, clasificando cada píxel en cuatro clases de terreno: Soil, Bedrock, Sand y Big Rock.

El modelo se entrenó con el conjunto de datos AI4Mars de NASA JPL, compuesto por imágenes reales del rover Curiosity en la superficie marciana, etiquetadas por voluntarios y validadas por expertos del JPL. La entrada es una imagen RGB de 256x256 píxeles y la salida son logits por píxel para las cuatro clases. Su relevancia radica en que ofrece una capa de percepción de transitabilidad (traversability) para robótica planetaria con un tamaño muy reducido, apto para hardware limitado, y con licencia MIT.

El modelo declara un mIoU de 0,751 y una precisión por píxel de 0,928 sobre el subconjunto de test test_min3 validado por expertos. Es un modelo exclusivamente de visión: no incluye componente de lenguaje, detección de objetos, estimación de profundidad ni toma de decisiones de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarsUNet, U-Net residual compacta (codificador-decodificador convolucional con conexiones de salto) |
| Parametros totales | 2.416.356 (2,42 M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen de 256x256 RGB) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch / safetensors (tamaño aproximado de 9,7 MB en fp32) |

## Arquitectura y entrenamiento

MarsUNet es una U-Net residual compacta escrita desde cero en PyTorch, sin pesos preentrenados ni modelos de torchvision. El codificador reduce la resolución mediante convoluciones con stride 2 (256 -> 128 -> 64 -> 32) para ganar campo receptivo. El decodificador emplea conexiones de salto en todas las escalas para recuperar bordes precisos a nivel de píxel. La normalización se realiza con GroupNorm de 8 grupos en lugar de BatchNorm, lo que evita la dependencia del tamaño de lote y las discrepancias de estadísticas entre entrenamiento e inferencia. Las activaciones son SiLU. El sobremuestreo se hace con vecino más cercano a 2x seguido de convolución, evitando artefactos de tablero de ajedrez propios de las convoluciones transpuestas.

En el cuello de botella se incluye un ContextBlock con tres convoluciones depthwise 3x3 en paralelo con dilataciones 1, 2 y 4, sumadas y fusionadas, que añaden aproximadamente 42.000 parámetros y amplían el campo receptivo. El entrenamiento se realizó sobre el conjunto AI4Mars (imágenes de superficie del rover Curiosity, MSL), con 3.000 imágenes durante 20 épocas, en una única GPU T4 gratuita de Kaggle en unos 24 minutos. La clase 255 (Unlabeled) se ignora durante la supervisión y cubre hardware del rover, cielo y terreno más allá de 30 metros. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Segmentación semántica densa por píxel con cuatro clases: Soil (0), Bedrock (1), Sand (2) y Big Rock (3).
- Clasificación de transitabilidad implícita: Sand como riesgo de deslizamiento y hundimiento, Big Rock como obstáculo, Bedrock como superficie firme.
- Manejo de píxeles no etiquetados (clase 255) para hardware del rover, cielo y terreno lejano.
- Entrada de imagen RGB de 256x256 (los fotogramas navcam en escala de grises se replican a tres canales).
- Salida de logits por píxel para las cuatro clases.
- No dispone de detección de objetos, conteo de instancias, estimación de profundidad ni componente de lenguaje.
- No incluye tool calling, function calling, soporte de agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Planificación de rutas para rovers: el mapa de clases por píxel se puede usar como capa de transitabilidad que un planificador de trayectorias consume para evitar zonas de arena y rocas grandes, gracias a la separación explícita entre Sand, Big Rock y Bedrock.
- Robótica DIY y plataformas de bajo consumo: con 2,42 millones de parámetros y unos 9,7 MB en fp32, el modelo cabe en hardware embebido o GPU de gama baja, adecuado para prototipos de cuadrúpedos o vehículos autónomos de bajo presupuesto.
- Análisis offline de archivos de imágenes de Curiosity: procesamiento por lotes de fotogramas navcam para generar mapas de terreno y estudiar la composición del suelo en zonas concretas del cráter Gale.
- Investigación en segmentación semántica planetaria: base reproducible y ligera (entrenamiento en una T4 en 24 minutos) para comparar arquitecturas U-Net residuales frente a backbones preentrenados en el conjunto AI4Mars.
- Etiquetado asistido y control de calidad: generar máscaras preliminares de terreno que después revisan anotadores humanos, aprovechando la precisión por píxel declarada de 0,928.
- Evaluación de riesgo de deslizamiento en simulaciones: integrar la salida de Sand como señal de peligro en simuladores de movilidad de rovers para estudiar hundimiento y patinaje.
- Docencia y aprendizaje de visión por computador: ejemplo completo de entrenamiento desde cero de una U-Net con GroupNorm, conexiones de salto y ContextBlock dilatado, sin dependencias de modelos preentrenados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| Jezero | AI4Mars test_min3 (validado por expertos) | mIoU | 0,751 |
| Jezero | AI4Mars test_min3 (validado por expertos) | Pixel accuracy | 0,928 |

No se han publicado en la información disponible resultados comparativos con otros modelos en el mismo conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,42 millones de parámetros y unos 9,7 MB en fp32, el peso del modelo es mínimo y la memoria dominante será la de las activaciones de imagen de 256x256.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una T4 de Kaggle, por lo que una T4 o superior es suficiente.
- Cabe en GPU de consumo: sí, por tamaño (9,7 MB en fp32) es apto para cualquier GPU de consumo e incluso CPU.
- Opciones de despliegue: PyTorch (librería declarada); no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de segmentación semántica de terreno marciano con los que contrastar parámetros, contexto, rendimiento o licencia. No disponible.

## Limitaciones y advertencias

- El modelo se entrenó con imágenes de Curiosity en el cráter Gale, no de Perseverance en Jezero; el nombre no refleja el dominio real de entrenamiento y puede inducir a error sobre su generalización.
- No es un detector de objetos: no produce cajas, conteos ni instancias.
- No tiene sentido de profundidad ni de distancia, y no toma decisiones de seguridad; es solo la capa de percepción.
- Modelo puramente de visión, sin componente de lenguaje ni capacidades multilingües.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.
- No se documentan sesgos, riesgos de alucinación en el sentido de modelos generativos, ni restricciones adicionales de licencia más allá de MIT.
- La entrada está fijada a 256x256 RGB; no se documenta soporte para otras resoluciones o modalidades.
- La clase 255 (Unlabeled) no se supervisa, por lo que el modelo no aprende a segmentar hardware del rover, cielo ni terreno más allá de 30 metros.

## Enlaces

- Hugging Face: https://huggingface.co/AlmostNobody/jezero-2.4m
- Dataset AI4Mars en Hugging Face: https://huggingface.co/datasets/hassanjbara/AI4MARS
