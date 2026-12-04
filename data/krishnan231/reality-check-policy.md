# Krishnan231/reality-check-policy

## Resumen

Reality Check policy es un conjunto de pesos para robótica publicado por Krishnan231 en el marco del hackathon Reality Check 2026. No se trata de un modelo de lenguaje, sino de un paquete de artefactos para un pipeline de manipulación robótica: un modelo de cinemática inversa en formato MuJoCo (UR12e + pinza Robotiq 2F-140 con soporte de muñeca) y un detector de percepción basado en Mask R-CNN ResNet-50-FPN v2 de torchvision, ampliado con cabezas de keypoints y pose.

El modelo resuelve el problema de localizar y estimar la pose de componentes de ferretería (tornillería) en escenas renderizadas, de modo que una política de control pueda actuar sobre ellos. Es relevante por su carácter abierto y reproducible: los pesos se cargan directamente desde el repositorio del proyecto en GitHub, y el detector se ha afinado sobre renders propios de MuJoCo generados a partir del dataset SimReady Hardware.

El repositorio es muy pequeño (0,3 GB), no tiene descargas ni likes, y la información publicada es escasa: no se documentan parámetros totales, contexto, idiomas ni resultados de benchmarks. La licencia es "other", con componentes individuales bajo BSD-3-Clause, BSD-2-Clause y CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline robotico: detector Mask R-CNN ResNet-50-FPN v2 (torchvision) con cabezas de keypoints y pose; modelo MuJoCo de UR12e + Robotiq 2F-140 para cinematica inversa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/INT8 documentadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | other (componentes: BSD-3-Clause para mallas UR12e y torchvision, BSD-2-Clause para Robotiq 2F-140, CC BY 4.0 para el dataset SimReady Hardware) |
| Formato de pesos | safetensors (perception/model.safetensors) y MJB compilado para MuJoCo 4.0.1 (arm/arm.mjb) |

## Arquitectura y entrenamiento

El componente de percepción es un Mask R-CNN con backbone ResNet-50-FPN v2, tomado de torchvision e inicializado con los pesos COCO `MaskRCNN_ResNet50_FPN_V2`. Sobre esa base se añadieron cabezas de keypoints y de estimación de pose, entrenadas desde cero. El ajuste fino se realizó sobre renders propios de MuJoCo que muestran tornillería y habitaciones del dataset SimReady Hardware de projectsim, en la conversión preparada por los organizadores de Reality Check. No se especifican el número de imágenes, épocas, hiperparámetros ni si hubo aumentación de datos.

El componente de control se apoya en un modelo MuJoCo compilado para la versión 4.0.1 que representa un brazo UR12e con pinza Robotiq 2F-140 y un soporte de muñeca. Ese modelo se usa para cinemática inversa y para calcular la pose de la cámara de muñeca. No se documenta la política de control en sí (tipo de red, observaciones, acciones, algoritmo de entrenamiento); la model card solo indica que estos son los pesos que carga la política del repositorio de GitHub.

## Capacidades

- Detección de instancias de componentes de ferretería en imágenes renderizadas, con máscaras de segmentación.
- Estimación de keypoints y pose de los objetos detectados, gracias a las cabezas añadidas al detector.
- Cálculo de cinemática inversa para un brazo UR12e con pinza Robotiq 2F-140 mediante el modelo MuJoCo incluido.
- Cálculo de la pose de la cámara de muñeca a partir del modelo de brazo.
- Integración con un pipeline de robótica en MuJoCo 4.0.1, cargando los pesos desde el directorio `/weights`.
- No se documentan capacidades de generación de texto, tool calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento.

## Casos de uso

- Manipulación robótica de tornillería en simulación: el detector localiza los componentes y estima su pose, y el modelo MuJoCo proporciona la cinemática inversa para que la política genere comandos de agarre. Es el caso de uso principal del repositorio.
- Investigación en percepción 6D para robótica: sirve como punto de partida para experimentar con detección más estimación de pose en escenas sintéticas de ferretería.
- Reproducción de experimentos de hackathon: al cargar los pesos desde `/weights` del repositorio de GitHub, permite replicar el entorno del Reality Check 2026.
- Generación de datos sintéticos y evaluación: los renders de MuJoCo y el detector afinado permiten construir bucles de evaluación de pipelines de percepción antes de transferir a un robot real.
- Prototipado de agarre con pinza de dos dedos: el modelo de Robotiq 2F-140 y el UR12e permiten simular la aproximación y el cierre de la pinza sobre objetos detectados.
- Docencia y demostraciones de robótica simulada: el paquete es ligero (0,3 GB) y se apoya en herramientas estándar (MuJoCo, torchvision), lo que facilita su uso en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El detector Mask R-CNN ResNet-50-FPN es relativamente ligero, pero no se documenta el consumo real ni el tamaño de las imágenes de entrada.
- GPU recomendadas: no disponible. Por la arquitectura del detector, una GPU consumer con al menos 8 GB de VRAM sería suficiente en principio, pero no hay confirmación del autor.
- ¿Cabe en GPU consumer? Probablemente sí para el componente de percepción, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: carga directa de `perception/model.safetensors` con torchvision; simulación con MuJoCo 4.0.1 para el modelo de brazo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reality Check policy (Krishnan231) | Detector Mask R-CNN + modelo MuJoCo | no disponible | no aplica | other (componentes BSD/CC) | Hugging Face, 0 descargas |
| Mask R-CNN ResNet-50-FPN v2 (torchvision) | Detector de instancias COCO | no disponible | no aplica | BSD-3-Clause | torchvision |
| FoundationPose / pipelines de pose 6D | Estimación de pose 6D | no disponible | no aplica | varía | repositorios académicos |

La comparación con alternativas de la misma categoría no está documentada por el autor; los datos de la tabla para los modelos alternativos son genéricos y no se han verificado contra benchmarks comunes.

## Limitaciones y advertencias

- Información muy escasa: la model card no detalla parámetros, datos de entrenamiento, métricas ni limitaciones, lo que impide evaluar su calidad de forma rigurosa.
- El detector se ha afinado exclusivamente sobre renders sintéticos de MuJoCo; el rendimiento en imágenes reales no está documentado y probablemente presente una brecha de dominio.
- El dominio de objetos se limita a tornillería y habitaciones del dataset SimReady Hardware; no se garantiza su generalización a otras categorías.
- La licencia "other" exige revisar los términos de cada componente (BSD-3-Clause, BSD-2-Clause, CC BY 4.0) antes de cualquier uso comercial o redistribución.
- No hay descargas ni validación comunitaria: no existen informes independientes de funcionamiento.
- El modelo MuJoCo está compilado para MuJoCo 4.0.1; versiones distintas pueden requerir recompilación.
- No es un modelo de lenguaje: no debe evaluarse con métricas de MMLU, HumanEval o GSM8K, ni usarse para tareas de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Krishnan231/reality-check-policy
- Repositorio del proyecto: https://github.com/krishnanefx/reality-check-hack-2026
- Dataset SimReady Hardware: https://huggingface.co/datasets/projectsim/simready-hardware
- Mask R-CNN ResNet-50-FPN v2 (torchvision): https://pytorch.org/vision/stable/models/generated/torchvision.models.detection.maskrcnn_resnet50_fpn_v2.html
- MuJoCo: https://mujoco.org/
