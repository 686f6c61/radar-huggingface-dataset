# alejandroramirezucb/glycine-vision-models

## Resumen

Glycine Vision es un conjunto de tres modelos de visión por computador orientados al triaje fitosanitario en soya (*Glycine max*), desarrollado por alejandroramirezucb. El sistema segmenta la hoja en la imagen, determina si está sana o enferma, asigna una categoría operativa de afección foliar y estima la severidad mediante reglas de color en CIELab, todo con inferencia local en el dispositivo. Resuelve el problema de precribado de hojas en campo sin conectividad, apoyándose en arquitecturas ligeras exportables a TensorFlow Lite.

El paquete combina una U-Net con codificador ResNet50 para segmentación (M_seg), una EfficientNetB1 de doble entrada para clasificación binaria sana/enferma (M1) y una EfficientNetB0 de doble entrada para cinco categorías de afección (M2). Los modelos derivan de `google/efficientnet-b0` y `google/efficientnet-b1` y se distribuyen en formato Keras y TFLite (float32 e int8), con un tamaño total de repositorio de 0,9 GB.

Es relevante ahora porque demuestra un flujo completo de despliegue en edge para agricultura de precisión, con métricas de calibración publicadas y mediciones de latencia en un dispositivo de gama media. No obstante, su licencia figura como desconocida y la evaluación se limita a un corpus de fuentes públicas, lo que condiciona su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | M_seg: U-Net con codificador ResNet50; M1: EfficientNetB1 de doble entrada; M2: EfficientNetB0 de doble entrada |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | float32 y int8 (TFLite); Keras en precisión nativa |
| Idiomas soportados | es (etiqueta declarada; el modelo no procesa texto) |
| Licencia | unknown (desconocida) |
| Formato de pesos | Keras (`.keras`), TFLite float32, TFLite int8 |
| Tamaño de entrada | M_seg 256 × 256; M1 240 × 240; M2 224 × 224 |
| Tamaño de los artefactos | M_seg 515,87 MB (Keras) / 175,38 MB (float32) / 44,66 MB (int8); M1 63,34 / 28,77 / 9,35 MB; M2 50,70 / 18,73 / 6,15 MB |
| Modelo base | google/efficientnet-b0, google/efficientnet-b1 |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

El sistema es una cascada de tres redes convolucionales. Shades-of-Gray (norma de Minkowski con p = 6 y ganancia acotada a [0,6, 1,6]) normaliza la iluminación; M_seg genera una máscara hoja-fondo conservando el mayor componente conexo y los que alcanzan al menos el 15 % de su área; la hoja aislada se obtiene poniendo el fondo a cero. M1 y M2 reciben dos entradas —la imagen normalizada y la hoja aislada en rango [0, 255]—, comparten codificador y concatenan sus vectores antes de la cabeza de clasificación. Las capas de reescalado internas de EfficientNet hacen innecesaria cualquier normalización adicional.

La severidad foliar no la produce una red neuronal: se calcula con reglas de color en CIELab dentro de la región segmentada, lo que la hace auditable píxel a píxel. El entrenamiento se realizó sobre el dataset `soybean_image_dataset`, que combina ocho fuentes públicas, sin particiones estratificadas por procedencia. No se especifican en la información disponible el número de tokens (no aplica), el volumen exacto de imágenes ni si se emplearon técnicas de aumento de datos o ajuste fino más allá del derivado de los modelos base.

## Capacidades

- Segmentación binaria hoja-fondo con U-Net y codificador ResNet50 (recall de hoja 0,974; Dice 0,885; IoU 0,808).
- Clasificación binaria sana/enferma con M1 (exactitud 0,980; recall de la clase enferma 1,000).
- Clasificación en cinco categorías operativas de afección foliar con M2 (exactitud 0,969; F1 macro 0,968).
- Estimación de severidad foliar mediante reglas de color en CIELab sobre la región segmentada, auditable a nivel de píxel.
- Inferencia local en dispositivo mediante TFLite, incluyendo variantes int8 para movilidad.
- Calibración publicada: ECE de 0,011 y Brier de 0,016 en M1; ECE de 0,039 y Brier de 0,049 en M2.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni modo thinking: es exclusivamente un pipeline de visión por computador.

## Casos de uso

- Triaje de hojas en campo desde un móvil de gama media: el flujo completo (segmentación, clasificación binaria y categoría de afección) cabe en un dispositivo Android con variantes int8 y latencias de 126 ms, 19 ms y 12 ms por modelo, permitiendo revisar decenas de hojas por minuto sin conectividad.
- Priorización de inspecciones agronómicas: M1 con recall de 1,000 en la clase enferma sirve para descartar hojas sanas y derivar solo las sospechosas a revisión humana, reduciendo el volumen de trabajo de campo.
- Monitorización de parcelas experimentales: la categoría operativa de M2 y la severidad en CIELab permiten registrar la evolución de la afección por hoja a lo largo del ciclo, con trazabilidad del cálculo de severidad.
- Aplicaciones móviles offline para cooperativas: los artefactos int8 de M_seg (44,66 MB) y M1 (9,35 MB) se integran en apps TFLite sin depender de servicios en la nube, útil en zonas rurales con cobertura limitada.
- Investigación en fitopatología asistida por visión: el pipeline segmentación-clasificación-severidad sirve como línea base reproducible para comparar con nuevos modelos sobre el mismo dataset público.
- Docencia y prototipado en agricultura de precisión: el repositorio `glycine-vision-dss` incluye notebooks de reproducción, lo que facilita adaptar la cascada a otros cultivos o reentrenar con datos propios.
- Sistemas de alerta temprana a nivel de lote: agregando las predicciones por hoja, se pueden generar indicadores de incidencia y severidad media para decidir muestreos más detallados.

## Benchmarks y rendimiento

Resultados sobre conjuntos de prueba reservados (Tabla 1 del artículo del autor):

| Modelo | Métrica | Valor | IC 95 % |
|---|---|---|---|
| M_seg | Recall de hoja (Dice; IoU) | 0,974 (0,885; 0,808) | no disponible |
| M1 | Exactitud (recall clase enferma) | 0,980 (1,000) | 0,960–0,995 |
| M2 | Exactitud / F1 macro | 0,969 / 0,968 | 0,949–0,986 |

Efecto de la cuantización:

| Modelo | Keras | TFLite float32 | TFLite int8 |
|---|---|---|---|
| M1 (F1) | 0,980 | 0,980 | 0,975 (−0,005) |
| M2 (F1) | 0,968 | 0,968 | 0,928 (−0,040) |
| M_seg (recall de hoja) | 0,9739 | 0,9739 | 0,9736 (−0,0003) |

Calibración: M1 presenta ECE 0,011 y Brier 0,016 (confianza media 0,986 frente a exactitud 0,980); M2, ECE 0,039 y Brier 0,049 (confianza media 0,935 frente a exactitud 0,969). El error máximo de calibración alcanza 0,63 en M1 y 0,55 en M2 en intervalos con pocas observaciones.

Latencia en dispositivo (Xiaomi 2203129G, variantes int8, cuatro hilos, `benchmark_model` de TFLite): 126 ms para M_seg, 19 ms para M1 y 12 ms para M2, con picos de memoria de 120, 54 y 40 MB respectivamente. Son mediciones por modelo, no del flujo extremo a extremo.

## Requisitos de hardware

- Inferencia en servidor: cualquier GPU con al menos 1-2 GB de VRAM para las variantes float32; no se han publicado requisitos oficiales.
- GPU recomendadas: no hay recomendaciones del autor; por tamaño, una RTX 4090 o una A100 sobran para este pipeline, pero el diseño está pensado para edge, no para GPU de datacenter.
- Consumer GPU: sí, cabe holgadamente en cualquier GPU de consumo con 4 GB o más; incluso en CPU es viable por el tamaño de las redes.
- Despliegue en dispositivo: TensorFlow Lite (float32 o int8) con `benchmark_model`; el flujo desplegado usa M_seg y M1 en int8 y M2 en float32 por la pérdida de 0,040 de F1 en M2 con cuantización entera.
- Despliegue en servidor: Keras/TensorFlow nativo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de visión de este tipo).
- Latencia estimada: 126 ms (M_seg), 19 ms (M1) y 12 ms (M2) en un móvil de gama media con int8; el throughput extremo a extremo no se ha publicado.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Métricas publicadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glycine Vision (M1/M2) | EfficientNetB1/B0 de doble entrada | 240 × 240 / 224 × 224 | Exactitud 0,980 / 0,969 | unknown | Hugging Face, Keras y TFLite |
| EfficientNet-B0 original (google) | Clasificador ImageNet | 224 × 224 | no aplica a este dominio | Apache 2.0 (según el modelo base) | Amplia |
| PlantVillage / modelos de enfermedad vegetal | CNN genéricas | variable | no disponible en esta ficha | variable | Hugging Face, GitHub |

No se dispone de comparativas directas publicadas por el autor frente a otros sistemas de triaje fitosanitario en soya; la comparación con el EfficientNet-B0 original solo es válida como referencia de arquitectura, no de rendimiento en el dominio.

## Limitaciones y advertencias

- Corpus de entrenamiento con ocho fuentes públicas y particiones no estratificadas por procedencia: las métricas reflejan el desempeño interno del corpus, no la generalización a dominios nuevos.
- La evaluación usa imágenes de fuentes públicas; la aplicabilidad a condiciones de campo de Santa Cruz (Bolivia) queda fuera del alcance del estudio.
- La verdad de campo de la categoría de afección proviene de las etiquetas del dataset, no de diagnóstico de laboratorio; las cinco clases son categorías operativas, no una taxonomía patogénica (la roya se mantiene separada de otras fúngicas y plagas/insectos corresponde a daño por artrópodos).
- La confianza mostrada es una salida del modelo, no una probabilidad fitopatológica confirmada; el error máximo de calibración llega a 0,63 en M1 y 0,55 en M2 en intervalos con pocas observaciones.
- Licencia desconocida: no se puede garantizar el uso comercial ni la redistribución sin contactar con el autor.
- La cuantización int8 degrada M2 en 0,040 de F1, por lo que la configuración desplegada mantiene M2 en float32.
- Es una herramienta de apoyo al triaje, no un sustituto del criterio agronómico ni del diagnóstico de laboratorio; una predicción no basta para decidir la aplicación de un producto.
- Riesgo de alucinación en el sentido de falsos positivos/negativos en la clasificación; no se han publicado análisis de sesgo por variedad de soya, iluminación o fase fenológica.
- El idioma declarado es español, pero el modelo no procesa texto: la etiqueta es informativa del contexto de la aplicación.

## Enlaces

- Hugging Face: https://huggingface.co/alejandroramirezucb/glycine-vision-models
- Dataset: https://huggingface.co/datasets/alejandroramirezucb/soybean_image_dataset
- Repositorio de código y notebooks: https://github.com/alejandroramirezucb/glycine-vision-dss
- Modelo base EfficientNet-B0: https://huggingface.co/google/efficientnet-b0
- Modelo base EfficientNet-B1: no disponible como enlace verificado en la información proporcionada
