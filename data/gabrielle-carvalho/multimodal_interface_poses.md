# gabrielle-carvalho/multimodal_interface_poses

## Resumen

`gabrielle-carvalho/multimodal_interface_poses` es un clasificador tabular entrenado con scikit-learn y serializado en joblib, orientado a robótica de servicio e interacción humano-robot (HRI). No es un modelo de lenguaje ni una red neuronal profunda: recibe características extraídas de la percepción (poses detectadas con YOLOv8-pose y señales multimodales) y predice una clase de pose o intención de interfaz para guiar la navegación en ROS 2 / Nav2.

El repositorio lo publica el usuario gabrielle-carvalho con licencia MIT y pipeline `tabular-classification`. Su relevancia es acotada pero concreta: cubre el hueco entre la detección de pose (visión) y la capa de decisión de navegación en robots de servicio, un patrón habitual en competiciones RoboCup@Home. El acceso está restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de descargar los artefactos.

El tamaño del repositorio es de 0.0 GB según la ficha de Hugging Face, lo que sugiere un artefacto joblib muy pequeño (coherente con un Random Forest tabular). No se dispone de información sobre el número de árboles, profundidad, número de características ni clases objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (scikit-learn), clasificación tabular |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular sin ventana de contexto) |
| Tipos de cuantizacion | no aplica; serialización en joblib |
| Idiomas soportados | no disponible (etiqueta `en` en los tags) |
| Licencia | MIT |
| Formato de pesos | joblib (scikit-learn) |

## Arquitectura y entrenamiento

El modelo es un clasificador tabular de scikit-learn, según los tags `random-forest` y `tabular-classification`, serializado con joblib. La entrada esperada son características numéricas derivadas de la percepción: coordenadas y ángulos de puntos clave obtenidos con YOLOv8-pose, junto con posibles señales adicionales del sistema multimodal de navegación (de ahí el tag `multimodal-navigation`). La salida es una etiqueta de pose o clase de interfaz que el robot interpreta para decidir comportamiento.

No se ha publicado información sobre el conjunto de entrenamiento: número de muestras, composición, proceso de etiquetado, validación cruzada ni métricas de ajuste. Tampoco hay datos sobre ingeniería de características, balanceo de clases o hiperparámetros del bosque. El contexto de aplicación declarado en los tags es ROS 2, Nav2, HRI, robots de servicio y RoboCup@Home, lo que indica que el modelo se diseñó para integrarse en un stack de robótica real, no como modelo de propósito general.

## Capacidades

- Clasificación tabular de poses o intenciones a partir de características extraídas de la percepción.
- Integración prevista con YOLOv8-pose como extractor de puntos clave.
- Integración prevista con ROS 2 y Nav2 para traducir la clase predicha en comportamiento de navegación.
- Soporte de escenarios de interacción humano-robot en robots de servicio.
- Inferencia ligera en CPU gracias al formato joblib y a la naturaleza del Random Forest.
- No soporta generación de texto, razonamiento, código, matemáticas, visión directa, tool calling ni agentes multi-paso.

## Casos de uso

- Navegación asistida por gestos en robots de servicio: el robot detecta la pose del usuario con YOLOv8-pose, extrae características y el clasificador decide si el usuario solicita acercarse, detenerse o ignorar, enviando la orden a Nav2.
- Recepción en entornos RoboCup@Home: el modelo clasifica la pose del visitante para activar protocolos de saludo, seguimiento o espera, integrándose en el árbol de comportamiento del robot.
- Control de interfaz multimodal en interiores: combinando pose y señales adicionales, el clasificador resuelve ambigüedades entre gestos parecidos antes de emitir un comando de navegación.
- Filtrado de falsos positivos de percepción: antes de que Nav2 reciba una orden, el clasificador descarta detecciones de pose con baja probabilidad de ser una intención real.
- Prototipado rápido en laboratorio: al ser un artefacto joblib pequeño, se puede cargar en un nodo ROS 2 en CPU sin GPU dedicada, lo que facilita iterar sobre el pipeline de HRI.
- Evaluación comparativa de características: el modelo sirve como línea base tabular para medir si características adicionales (distancia, orientación, velocidad) mejoran la clasificación de intenciones frente a un enfoque solo visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo es tabular y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU. Si se usa YOLOv8-pose como extractor previo, se recomienda una GPU consumer (RTX 3060 o superior) para el detector, no para el clasificador.
- Cabe en cualquier consumer GPU y en CPU de gama baja; el repositorio ocupa 0.0 GB según Hugging Face.
- Opciones de despliegue: carga directa con `joblib.load` en Python, integración en un nodo ROS 2, o servicio REST ligero. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; por la naturaleza de un Random Forest tabular, la inferencia por muestra suele ser de microsegundos a milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gabrielle-carvalho/multimodal_interface_poses | Random Forest tabular (scikit-learn) | no disponible | no aplica | MIT | Gated en Hugging Face |
| Clasificadores tabulares de scikit-learn (p. ej. Gradient Boosting) | Tabular | no disponible | no aplica | BSD-3 | Público en scikit-learn |
| Detectores de pose tipo YOLOv8-pose | Visión (CNN) | millones (no especificado aquí) | no aplica | AGPL-3.0 (Ultralytics) | Público |
| Modelos de HRI basados en reglas en ROS 2 | Sistema experto | no aplica | no aplica | variable | Repositorios ROS |

La comparativa es cualitativa porque no hay métricas publicadas del modelo. Frente a un detector de pose puro, este modelo añade la capa de decisión; frente a un sistema de reglas, aporta aprendizaje supervisado, aunque con menor interpretabilidad directa.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el artefacto, lo que puede bloquear pipelines automáticos.
- No se han publicado métricas de rendimiento, matriz de confusión ni validación, por lo que no es posible evaluar su fiabilidad antes de desplegarlo.
- Depende de la calidad del extractor de pose (YOLOv8-pose); errores en los puntos clave se propagan directamente a la clasificación.
- Sesgos desconocidos: no hay información sobre la demografía, condiciones de iluminación o entornos del conjunto de entrenamiento.
- Riesgo de sobreajuste al escenario de entrenamiento (probablemente RoboCup@Home); la generalización a otros entornos no está documentada.
- La licencia MIT permite uso comercial, pero el acceso gated y la ausencia de documentación técnica limitan su adopción en producción sin validación propia.
- No es un modelo de lenguaje: no debe usarse para tareas de generación, razonamiento textual ni diálogo.

## Enlaces

- Hugging Face: https://huggingface.co/gabrielle-carvalho/multimodal_interface_poses
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
