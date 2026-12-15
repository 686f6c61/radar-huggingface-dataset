# aymenmk7/aymenmk7

## Resumen

El repositorio `aymenmk7/aymenmk7` no contiene un modelo de inteligencia artificial entrenado, sino la tarjeta de perfil personal de su autor, Aymen Mokhtari, en Hugging Face. La model card se presenta como una biografía profesional en la que se describen areas de interes (machine learning, deep learning y vision por computador) y el conjunto de herramientas que utiliza (Python, PyTorch, Scikit-learn, Ultralytics YOLO, OpenCV, Streamlit, Django y Git). No se publica ningun artefacto de pesos, configuracion de arquitectura ni pipeline asociado a este identificador.

El unico proyecto destacado en la tarjeta es un modelo de estimacion de pose llamado Wrist Pose Rehab, basado en YOLOv8s-Pose y entrenado desde cero para detectar tres puntos clave de la muneca orientados a investigacion en rehabilitacion. Ese modelo se aloja en un repositorio distinto (`aymenmk7/wrist-pose-rehab`) y su codigo fuente esta en GitHub. Por tanto, esta ficha documenta un espacio de perfil y no un modelo evaluable; los campos tecnicos se marcan como "no disponible" alli donde la informacion proporcionada no los cubre.

La relevancia de esta entrada es, por tanto, documental: sirve para identificar al autor y localizar su proyecto de vision por computador, pero no debe tratarse como un modelo desplegable ni como referencia para evaluaciones de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es una tarjeta de perfil; el proyecto citado usa YOLOv8s-Pose) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se publican pesos en este repositorio) |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de modelo en el repositorio `aymenmk7/aymenmk7`, ya que su contenido es una tarjeta de presentacion personal. La unica referencia tecnica concreta es el proyecto Wrist Pose Rehab, que emplea la arquitectura YOLOv8s-Pose (familia Ultralytics YOLOv8 en su variante "small" para estimacion de pose) y fue entrenado desde cero ("From Scratch") con PyTorch/Ultralytics. La tarea declarada es la deteccion de tres puntos clave de la muneca para seguimiento de movimiento y rehabilitacion.

No se proporcionan datos sobre volumen de entrenamiento, numero de tokens, composicion del dataset, tecnicas de ajuste fino (RLHF, DPO) ni innovaciones tecnicas adicionales. Cualquier detalle sobre el entrenamiento de Wrist Pose Rehab deberia consultarse en el repositorio especifico del modelo y en el repositorio de GitHub enlazado, no en esta tarjeta de perfil.

## Capacidades

- El repositorio no expone ninguna capacidad de generacion de texto, razonamiento, codigo ni matematicas, al no contener un modelo de lenguaje.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte para agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues.
- La unica capacidad tecnica referenciada, en un repositorio enlazado distinto, es la estimacion de pose con deteccion de tres keypoints de la muneca (YOLOv8s-Pose).
- No se mencionan modos especiales como thinking mode, vision, audio ni decodificacion especulativa.

## Casos de uso

- Localizacion de proyectos del autor: el repositorio actua como indice de perfil; un desarrollador puede usarlo para descubrir el proyecto Wrist Pose Rehab y su codigo en GitHub.
- Seguimiento de movimiento en rehabilitacion de muneca: el modelo enlazado (YOLOv8s-Pose con tres keypoints) esta orientado a investigacion en rehabilitacion, por lo que podria integrarse en prototipos de analisis de rango articular a partir de video.
- Base para experimentos de vision por computador: el autor declara interes en deteccion de objetos, estimacion de pose y keypoint detection, lo que permite identificar lineas de trabajo reutilizables.
- Referencia para despliegue de modelos Ultralytics: el proyecto citado emplea el formato `best.pt` de Ultralytics, compatible con inferencia en PyTorch y exportacion a otros formatos del ecosistema YOLO.
- Prototipado rapido con Streamlit: el stack declarado incluye Streamlit, lo que sugiere la posibilidad de construir demos interactivas sobre el modelo de pose.
- Integracion en aplicaciones web: el stack incluye Django, lo que permite plantear un backend que consuma inferencias del modelo de pose para aplicaciones de seguimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este repositorio, al no contener pesos. Para el proyecto enlazado basado en YOLOv8s-Pose, no se proporcionan cifras en la informacion disponible.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: no se documentan para este repositorio. El proyecto citado emplea PyTorch/Ultralytics, lo que habilita inferencia con el runtime de Ultralytics; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio es una tarjeta de perfil y no un modelo, por lo que no existe una categoria comparable directa. Como referencia, el proyecto enlazado (YOLOv8s-Pose) pertenece a la familia YOLOv8-Pose de Ultralytics, pero no se aportan datos de rendimiento que permitan una comparativa cuantitativa con alternativas como YOLOv8m-Pose, YOLOv8l-Pose u otros estimadores de pose.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aymенmk7/aymenmk7 (este repositorio) | no disponible | no disponible | no disponible | no disponible | tarjeta de perfil, sin pesos |
| Wrist Pose Rehab (YOLOv8s-Pose) | no disponible | no aplica | no disponible | no disponible | repositorio enlazado |
| Alternativas YOLOv8-Pose | no disponible | no aplica | no disponible | no disponible | ecosistema Ultralytics |

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado ni pesos; no debe usarse como fuente de inferencia.
- No se declara licencia, lo que impide determinar condiciones de uso comercial o redistribucion.
- No se especifican idiomas ni pipeline, por lo que no hay garantia de soporte para tareas de NLP.
- El proyecto Wrist Pose Rehab se describe como orientado a investigacion en rehabilitacion; no se indica validacion clinica ni aprobacion regulatoria, por lo que no debe emplearse en decisiones medicas sin evaluacion adicional.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto, al no tratarse de un modelo de lenguaje.
- La informacion disponible es escasa y proviene unicamente de la model card del perfil; cualquier uso tecnico requiere consultar los repositorios enlazados.

## Enlaces

- Repositorio Hugging Face (perfil): https://huggingface.co/aymenmk7/aymenmk7
- Modelo Wrist Pose Rehab: https://huggingface.co/aymenmk7/wrist-pose-rehab
- Repositorio GitHub del proyecto: https://github.com/aymen0770/Wrist-Pose-Rehab
- Perfil GitHub del autor: https://github.com/aymen0770
- Perfil Hugging Face del autor: https://huggingface.co/aymenmk7
