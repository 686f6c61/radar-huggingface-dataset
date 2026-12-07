# LittleSA1GON/mirage-recycling-head

## Resumen

Mirage recycling head es una cabeza de clasificación (classifier head) que transforma las 29 probabilidades de etiqueta del modelo de visión Mirage en tres clases discretas: plástico, metal y otro. Lo desarrolla el usuario LittleSA1GON en el contexto del proyecto académico SJSU CMPE 195 "AI Recycling Arm" (Group 28), y su función es servir como etapa final de decisión en un brazo robótico de reciclaje. No es un modelo de lenguaje ni un transformer generativo: es una regresión logística empaquetada en ONNX que consume un vector de 29 características y emite un vector de 3 probabilidades.

Su relevancia es acotada y muy específica: demuestra un patrón de composición de modelos (un extractor de visión congelado más una cabeza ligera entrenada sobre sus salidas) que se puede desplegar en CPU sin dependencias de GPU. El modelo base Mirage (paquete `cactus-compute==4.1.0`) se mantiene congelado y la cabeza se entrena sobre sus probabilidades de forma, lo que reduce el coste de entrenamiento a una regresión logística con regularización L2 y ponderación de clases. El repositorio es de tamaño prácticamente nulo (0.0 GB), sin descargas ni likes en el momento de la consulta.

El alcance es deliberadamente limitado: clasificación de imágenes de objetos sobre una superficie clara, con detección previa de ítems mediante OpenCV. No hay información publicada sobre arquitectura base de Mirage, número de parámetros, contexto ni idiomas, por lo que esta ficha documenta lo que el autor declara y marca explícitamente el resto como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión logística (class-weighted, L2) sobre características de un modelo de visión congelado; exportada a ONNX |
| Parámetros totales | no disponible (cabeza ligera; el modelo base Mirage no publica recuento) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes, no de texto) |
| Tipos de cuantización | no disponible (el artefacto es ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto; etiquetas de salida en inglés: plastic, metal, other) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`mirage_recycling_head.onnx`) |

Entrada y salida del grafo ONNX: entrada `features` de forma [N, 29] en float, salida `probs` de forma [N, 3]. Los metadatos del ONNX contienen las etiquetas, el umbral del modo seguro y el orden de las 29 características.

## Arquitectura y entrenamiento

La cabeza es una regresión logística multiclase con ponderación de clases y regularización L2, entrenada sobre las probabilidades de forma que emite el modelo de visión Mirage. El pipeline completo es: (1) OpenCV localiza los ítems separados sobre una superficie de trabajo clara, (2) Mirage describe cada recorte como 29 probabilidades de etiqueta, y (3) la cabeza convierte ese vector en una distribución sobre plástico, metal y otro. El modelo Mirage permanece congelado durante todo el proceso; solo se entrena la capa final.

Los datos de entrenamiento proceden de fotos de TrashNet: 380 ítems de entrenamiento y 130 de validación. La regularización y el umbral del modo seguro se seleccionaron exclusivamente sobre validación. El entrenamiento se realizó en Kaggle en diciembre de 2026. No se documentan datos de RLHF, DPO ni ajuste por preferencias, ni innovaciones como decodificación especulativa o atención lineal, que no aplican a este tipo de modelo.

## Capacidades

- Clasificación de imágenes de residuos en tres clases: plástico, metal y otro.
- Detección previa de múltiples ítems en una misma foto mediante OpenCV, lo que permite procesar escenas con varios objetos.
- Modo seguro (`--safe`) que redirige a "otro" los ítems con baja confianza, reduciendo falsos positivos hacia los contenedores de reciclaje.
- Ejecución en CPU: el motor Mirage corre sin GPU, con latencia de unos pocos segundos por ítem.
- Inferencia directa con OpenCV mediante `cv2.dnn.readNetFromONNX`, sin necesidad de runtime de PyTorch.
- Modo cámara web (`--camera 0`) para clasificación interactiva con captura por tecla.
- No soporta tool calling, agentes, razonamiento multi-paso, matemáticas, código ni capacidades multilingües: es un clasificador de imágenes, no un modelo generativo.

## Casos de uso

- Brazo robótico de reciclaje: la cabeza actúa como etapa de decisión final que traduce la percepción de Mirage en una de tres acciones de recogida y depósito; es el caso de uso para el que fue diseñada en el proyecto CMPE 195.
- Clasificación por lotes de fotos de residuos: el script `test_recycling_model.py` procesa una imagen, detecta cada ítem con OpenCV y guarda una copia anotada como `<photo>_result.jpg`, útil para auditorías manuales de un conjunto de imágenes.
- Prototipado rápido en robótica educativa: al ejecutarse en CPU y exportarse a ONNX, se integra en entornos sin GPU como Raspberry Pi o portátiles de laboratorio.
- Validación de un pipeline de visión antes de invertir en un modelo mayor: sirve como línea base medible (68% en ítems únicos) frente a la que comparar mejoras.
- Demostración de composición de modelos: ejemplo didáctico de cómo congelar un extractor y entrenar una cabeza ligera sobre sus salidas para una tarea downstream concreta.
- Clasificación interactiva con cámara: el modo webcam permite etiquetar objetos en tiempo real durante pruebas de campo o ferias, con captura por SPACE y salida por Q.
- Filtro de seguridad en estaciones de reciclaje: el modo seguro puede usarse para derivar a revisión manual los ítems dudosos en lugar de arriesgar una clasificación errónea.

## Benchmarks y rendimiento

| Prueba | Modo por defecto (etiqueta top) | Modo seguro |
|---|---|---|
| Ítems únicos, 95 (TrashNet + 5 renders de Webots) | 65/95 = 68% | 32/95 = 34% |
| Escenas multi-ítem, 127 ítems en 40 escenas | 76/127 = 60% | 35/127 = 28% |
| Mirage solo, antes del entrenamiento (ítems únicos) | 40/95 = 42% | no disponible |

En modo por defecto, 6 de 20 no reciclables únicos se envían erróneamente a un contenedor (principalmente vidrio transparente). El modo seguro casi nunca comete ese error, pero deriva la mayoría del plástico y metal reales a "otro". Las escenas multi-ítem son fotos recortadas y pegadas sobre un fondo común, no capturas reales de cámara, lo que limita la validez ecológica de esa cifra.

## Requisitos de hardware

- VRAM: no aplica; el pipeline corre en CPU. No se documenta uso de GPU.
- GPU recomendadas: no disponibles; el autor indica explícitamente ejecución en CPU.
- ¿Cabe en GPU de consumo? Sí, pero es innecesario: el cuello de botella es el modelo de visión Mirage, no la cabeza.
- Opciones de despliegue: ONNX Runtime vía `cv2.dnn.readNetFromONNX`, o el script Python del repositorio con las dependencias de `requirements.txt`.
- Latencia y throughput: unos pocos segundos por ítem en CPU según el autor; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mirage recycling head | Cabeza logística sobre visión congelada | 3 | no disponible | no aplica | no disponible | Hugging Face (0 descargas) |
| Mirage (base) | Modelo de visión | 29 etiquetas de forma | no disponible | no aplica | no disponible | PyPI (`cactus-compute`) |
| Clasificadores sobre TrashNet (ResNet, MobileNet, etc.) | CNN de extremo a extremo | 6 típicamente | millones | no aplica | variable | Ampliamente disponibles |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa de rendimiento queda como no disponible. La diferencia estructural clave es que esta cabeza no aprende representaciones visuales: depende por completo de la calidad de las 29 características de Mirage.

## Limitaciones y advertencias

- Rendimiento modesto: 68% en ítems únicos y 60% en escenas multi-ítem, insuficiente para producción sin supervisión humana.
- Confusión sistemática con vidrio transparente, que se envía erróneamente a contenedores de reciclaje en modo por defecto.
- El modo seguro degrada drásticamente la cobertura (34% y 28%), derivando la mayoría de plástico y metal reales a "otro".
- Las escenas multi-ítem se evaluaron con fotos compuestas (recortes pegados sobre un fondo), no con capturas reales de cámara, por lo que el 60% puede no reflejar el rendimiento en campo.
- Dependencia total del modelo base Mirage: cualquier sesgo o error de sus 29 probabilidades se propaga a la cabeza.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Sin información sobre sesgos demográficos, pero el dominio de entrenamiento (TrashNet) está limitado a objetos sobre fondo claro y a las categorías de ese dataset.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas con alta confianza en clases poco representadas.
- Repositorio sin descargas ni validación de la comunidad; el código de prueba debe revisarse antes de integrarlo en un sistema físico.
- No hay soporte multilingüe ni de texto: las etiquetas de salida están en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LittleSA1GON/mirage-recycling-head
- Paquete Mirage en PyPI: https://pypi.org/project/cactus-compute/
- Dataset TrashNet: https://github.com/garythung/trashnet
