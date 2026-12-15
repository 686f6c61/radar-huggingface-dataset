# acso/multimodal_interface_poses

## Resumen

`acso/multimodal_interface_poses` es un artefacto de clasificación tabular publicado en Hugging Face por el usuario `acso`, orientado a robótica de servicio e interacción humano-robot (HRI). No es un modelo de lenguaje ni una red neuronal profunda: se distribuye como un estimador de `scikit-learn` serializado con `joblib`, y su pipeline declarado es `tabular-classification`. Por los tags del repositorio, el sistema combina entradas multimodales derivadas de detección de poses (YOLOv8-pose) con un clasificador de tipo Random Forest para inferir clases de pose o intención en un contexto de navegación con ROS 2 y Nav2.

El repositorio tiene un tamaño declarado de 0.0 GB, 0 descargas y 2 likes, y su acceso está restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los ficheros. Se publicó el 18 de noviembre de 2026 y se actualizó el 23 de noviembre de 2026. Su relevancia es acotada y experimental: sirve como pieza de integración en un stack de robótica (ROS 2, Nav2, RoboCup@Home) más que como modelo generalista.

Dado que la información disponible se limita a metadatos de Hugging Face y los resultados de búsqueda web no contienen documentación técnica del modelo (los enlaces devueltos corresponden a entidades homónimas sin relación: empresas de calefacción, una aglomeración francesa, un club de automóviles y consultoras), numerosos campos de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador tabular de `scikit-learn` (tags: Random Forest); entradas multimodales derivadas de YOLOv8-pose |
| Parametros totales | No disponible (modelo tabular; no aplica el concepto de parámetros de red neuronal) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica; modelo tabular sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (no aplica; serialización `joblib`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `joblib` (serialización de `scikit-learn`) |
| Libreria | scikit-learn |
| Pipeline | tabular-classification |
| Tamano del repo | 0.0 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Descargas / likes | 0 / 2 |
| Fecha de creacion | 2026-11-18 |
| Fecha de actualizacion | 2026-11-23 |

## Arquitectura y entrenamiento

La arquitectura declarada es un clasificador tabular de `scikit-learn`, con el tag `random-forest`, lo que apunta a un ensamblado de árboles de decisión sobre características tabulares. Los tags adicionales (`yolov8-pose`, `pose-classification`, `multimodal-navigation`, `human-robot-interaction`, `hri`, `ros2`, `nav2`, `service-robots`, `robocup-at-home`) indican que las características de entrada provienen de la detección de poses humanas mediante YOLOv8-pose y se combinan con señales de navegación para clasificar poses o intenciones en un robot de servicio.

No se dispone de información sobre el conjunto de datos de entrenamiento: número de muestras, composición, proceso de etiquetado, hiperparámetros del Random Forest (número de árboles, profundidad máxima, criterio de división) ni métricas de validación. Tampoco consta que se haya aplicado RLHF, DPO ni ninguna técnica de ajuste por preferencias, algo esperable en un modelo tabular de este tipo. No se han documentado innovaciones técnicas como decodificación especulativa o atención lineal, que no aplican a esta familia de modelos.

## Capacidades

- Clasificación tabular de poses o intenciones humanas a partir de características derivadas de YOLOv8-pose.
- Integración con stacks de robótica de servicio: los tags mencionan ROS 2, Nav2, RoboCup@Home y navegación multimodal.
- Soporte de interacción humano-robot (HRI) en escenarios de robot de servicio.
- Procesamiento en inglés como idioma declarado.
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión directa (la visión se delega en YOLOv8-pose como extractor de características), audio ni modo de pensamiento.

## Casos de uso

- Clasificación de poses humanas en robots de servicio: el modelo recibe características tabulares extraídas por YOLOv8-pose y predice la clase de pose, lo que permite al robot interpretar la postura de una persona antes de decidir una acción de navegación o interacción.
- Navegación asistida en ROS 2 / Nav2: las predicciones de pose o intención pueden alimentar el planificador de Nav2 para modular trayectorias, velocidades o paradas ante personas en el entorno.
- Competiciones RoboCup@Home: el tag `robocup-at-home` sugiere su uso en pruebas de interacción con personas, donde el robot debe reconocer gestos y posturas en un entorno doméstico controlado.
- Filtrado de falsos positivos en percepción: al combinar la salida de YOLOv8-pose con un clasificador tabular, se puede refinar la detección de poses relevantes frente a ruido del detector.
- Prototipado rápido en HRI: al ser un `joblib` de `scikit-learn`, se puede cargar en un nodo de ROS 2 en Python con dependencias mínimas, lo que facilita iterar sobre el pipeline de interacción.
- Investigación reproducible en interacción humano-robot: la licencia MIT y la publicación en Hugging Face permiten reutilizar el artefacto en experimentos académicos, siempre que se acepte la condición de acceso restringido.
- Evaluación comparativa de clasificadores tabulares para robótica: sirve como línea base de Random Forest frente a alternativas como SVM, gradient boosting o redes neuronales sobre las mismas características.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo tabular de `scikit-learn` serializado con `joblib`, la inferencia se ejecuta en CPU y no requiere GPU.
- GPU recomendadas: no aplica para la inferencia del clasificador; la extracción de características con YOLOv8-pose sí puede beneficiarse de GPU (por ejemplo, RTX 3060, RTX 4090, A100 o H100), aunque no se especifican requisitos concretos.
- Cabe en GPU de consumo: sí, en el sentido de que el clasificador tabular no necesita GPU; el componente YOLOv8-pose depende del tamaño del modelo elegido, dato no disponible.
- Opciones de despliegue: carga directa con `joblib` en Python y `scikit-learn`; integración en nodos de ROS 2; no consta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos tabulares.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (clasificadores tabulares para HRI con entrada de YOLOv8-pose) ni se dispone de datos de rendimiento para establecer una comparación.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar el artefacto, lo que añade fricción a la reproducción y al uso en producción.
- Documentación ausente: no hay model card con detalles de entrenamiento, características de entrada, esquema de etiquetas ni métricas, lo que impide evaluar su fiabilidad sin inspeccionar el propio fichero `joblib`.
- Dependencia de YOLOv8-pose: la calidad de las predicciones depende de la calidad de las características extraídas por el detector de poses; errores en la extracción se propagan al clasificador.
- Riesgo de sobreajuste y sesgo: al ser un Random Forest entrenado sobre un dataset no documentado, no se puede descartar sobreajuste ni sesgos derivados de la composición de las muestras (por ejemplo, condiciones de iluminación, tipo de personas o escenarios de RoboCup@Home).
- Dominio acotado: el modelo está pensado para robótica de servicio y navegación; no es un modelo de propósito general ni un modelo de lenguaje.
- Idioma: solo se declara inglés (`en`); no consta soporte multilingüe.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar las condiciones adicionales impuestas por el acceso restringido en Hugging Face.
- Sin benchmarks públicos: no hay evidencia cuantitativa de precisión, recall ni F1 en la información disponible.
- Fecha de creación posterior a la fecha actual del conocimiento de referencia: los metadatos indican noviembre de 2026, lo que debe tenerse en cuenta al verificar la vigencia del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/acso/multimodal_interface_poses
- Resultados de búsqueda web sin relación con el modelo (entidades homónimas "ACSO"): https://acso.fr/, https://www.creilsudoise.fr/, https://www.automobileclub-sudouest.com/, https://www.acso33.fr/, https://www.acso-conseils.com/fr/
- No se han encontrado papers, blogs, repositorios de código ni demos asociados al modelo en la información proporcionada.
